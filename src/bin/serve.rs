//! capreg-serve — read-only query surface for the capability registry.
//!
//! Why a Unix socket and not localhost TCP: this sandbox intercepts
//! localhost TCP in ways that make TCP services unreliable here, while
//! Unix-domain sockets are local IPC, not TCP. Clients query with:
//!   curl --unix-socket <sock> http://localhost/list
//!   curl --unix-socket <sock> "http://localhost/query?term=nvidia"
//!   curl --unix-socket <sock> http://localhost/audit
//! Read-only by construction: only GET is served; anything else gets 405
//! and no write path exists in this binary at all. The store is re-read
//! on every request, so registrations appear without a restart.
//! Startup: CAPREG_STORE must point at registry.jsonl, CAPREG_SOCK at
//! the socket path. Binds, prints a ready line, serves forever.

use serde_json::{json, Value};
use sha2::{Digest, Sha256};
use std::env;
use std::fs;
use std::io::{Read, Write};
use std::os::unix::net::UnixListener;

fn sha256_hex(s: &str) -> String {
    let mut h = Sha256::new();
    h.update(s.as_bytes());
    h.finalize().iter().map(|b| format!("{b:02x}")).collect()
}

/// Python `json.dumps(..., ensure_ascii=True)` string escaping.
/// The registry chain of record was written with ASCII-escaped canonical
/// JSON; serde_json emits raw UTF-8, which produced different hashes for
/// every record containing non-ASCII text (123 of 295 records, found
/// 2026-12-01). The verifier must reproduce the writer's canonical form
/// byte-for-byte: short escapes for the standard controls, \uXXXX for
/// other control chars and for ALL non-ASCII (surrogate pairs above BMP).
fn py_escape(s: &str) -> String {
    let mut out = String::with_capacity(s.len() + 2);
    out.push('"');
    for c in s.chars() {
        match c {
            '"' => out.push_str("\\\""),
            '\\' => out.push_str("\\\\"),
            '\n' => out.push_str("\\n"),
            '\r' => out.push_str("\\r"),
            '\t' => out.push_str("\\t"),
            '\u{08}' => out.push_str("\\b"),
            '\u{0c}' => out.push_str("\\f"),
            c if (c as u32) < 0x20 => out.push_str(&format!("\\u{:04x}", c as u32)),
            c if (c as u32) < 0x7f => out.push(c),
            c if (c as u32) <= 0xffff => out.push_str(&format!("\\u{:04x}", c as u32)),
            c => {
                let n = c as u32 - 0x10000;
                out.push_str(&format!("\\u{:04x}\\u{:04x}", 0xd800 + (n >> 10), 0xdc00 + (n & 0x3ff)));
            }
        }
    }
    out.push('"');
    out
}

/// Canonical JSON: sorted keys, compact separators, ASCII-escaped strings
/// (the writer's form — see py_escape; must match src/main.rs exactly,
/// else /audit reports hash mismatch on every non-ASCII record).
fn canonical(v: &Value) -> String {
    match v {
        Value::Object(m) => {
            let mut keys: Vec<&String> = m.keys().collect();
            keys.sort();
            let parts: Vec<String> = keys
                .iter()
                .map(|k| format!("{}:{}", py_escape(k), canonical(&m[*k])))
                .collect();
            format!("{{{}}}", parts.join(","))
        }
        Value::Array(a) => {
            let parts: Vec<String> = a.iter().map(canonical).collect();
            format!("[{}]", parts.join(","))
        }
        Value::String(s) => py_escape(s),
        other => serde_json::to_string(other).unwrap(),
    }
}

fn read_records(path: &str) -> Vec<Value> {
    let Ok(text) = fs::read_to_string(path) else {
        return Vec::new();
    };
    text.lines()
        .filter(|l| !l.trim().is_empty())
        .filter_map(|l| serde_json::from_str(l).ok())
        .collect()
}

fn chain_ok(records: &[Value]) -> (bool, String) {
    let mut prev = "GENESIS".to_string();
    for r in records {
        let Some(ph) = r.get("prev_hash").and_then(|v| v.as_str()) else {
            return (false, "record missing prev_hash".into());
        };
        if ph != prev {
            return (false, format!("chain break: expected prev {prev}, got {ph}"));
        }
        let Some(h) = r.get("hash").and_then(|v| v.as_str()) else {
            return (false, "record missing hash".into());
        };
        let mut body = r.as_object().unwrap().clone();
        body.remove("hash");
        if sha256_hex(&canonical(&Value::Object(body))) != h {
            return (false, "hash mismatch on a record".into());
        }
        prev = h.to_string();
    }
    (true, format!("{} records, chain valid", records.len()))
}

fn query_param(path: &str, key: &str) -> Option<String> {
    let q = path.split('?').nth(1)?;
    for pair in q.split('&') {
        let mut it = pair.splitn(2, '=');
        if it.next() == Some(key) {
            return it.next().map(|v| v.to_string());
        }
    }
    None
}

fn main() {
    let store = env::var("CAPREG_STORE").expect("CAPREG_STORE must be set");
    let sock = env::var("CAPREG_SOCK").expect("CAPREG_SOCK must be set");
    let _ = fs::remove_file(&sock);
    let listener = UnixListener::bind(&sock).expect("bind socket");
    println!("capreg-serve ready sock={sock} store={store}");
    let _ = std::io::stdout().flush();
    for stream in listener.incoming() {
        let Ok(mut stream) = stream else { continue };
        let mut buf = [0u8; 4096];
        let Ok(n) = stream.read(&mut buf) else { continue };
        let req = String::from_utf8_lossy(&buf[..n]);
        let mut lines = req.lines();
        let request_line = lines.next().unwrap_or("");
        let mut parts = request_line.split_whitespace();
        let method = parts.next().unwrap_or("");
        let path = parts.next().unwrap_or("");
        // Route on the path without its query string; query params are
        // read separately by query_param(). Without this, /list?state=X
        // misses the /list route and falls through to 404.
        let route = path.split('?').next().unwrap_or("");
        let (status, body) = if method != "GET" {
            (405, json!({"error": "read-only: GET only"}).to_string())
        } else if route == "/health" {
            (200, json!({"ok": true, "service": "capreg-serve"}).to_string())
        } else if route == "/audit" {
            let recs = read_records(&store);
            let (ok, detail) = chain_ok(&recs);
            let mut by_state = serde_json::Map::new();
            for r in &recs {
                let s = r.get("state").and_then(|v| v.as_str()).unwrap_or("?");
                let n = by_state.get(s).and_then(|v| v.as_u64()).unwrap_or(0) + 1;
                by_state.insert(s.to_string(), json!(n));
            }
            (200, json!({"chain_ok": ok, "detail": detail, "by_state": by_state}).to_string())
        } else if route == "/list" {
            let mut recs = read_records(&store);
            // Current view, two rules. (1) Same-id versions: the registry
            // supersedes in place (new record, same id), so keep only the
            // LAST record per id in chain order. (2) Cross-id supersedes
            // (e.g. cm-001 superseding cm-reference): hide the old id.
            // Self-references must not hide the new record itself — that
            // bug ate organelle-host-rust from the view on 2026-10-26.
            let mut by_id: Vec<Value> = Vec::new();
            for r in recs {
                let id = r.get("id").and_then(|v| v.as_str()).unwrap_or("").to_string();
                if let Some(pos) = by_id
                    .iter()
                    .position(|x| x.get("id").and_then(|v| v.as_str()).unwrap_or("") == id)
                {
                    by_id[pos] = r;
                } else {
                    by_id.push(r);
                }
            }
            recs = by_id;
            if let Some(s) = query_param(path, "state") {
                recs.retain(|r| r.get("state").and_then(|v| v.as_str()) == Some(s.as_str()));
            }
            if let Some(p) = query_param(path, "provider") {
                recs.retain(|r| r.get("provider").and_then(|v| v.as_str()) == Some(p.as_str()));
            }
            let superseded: Vec<String> = recs
                .iter()
                .filter_map(|r| {
                    let s = r.get("supersedes").and_then(|v| v.as_str())?;
                    let own = r.get("id").and_then(|v| v.as_str()).unwrap_or("");
                    if s != own { Some(s.to_string()) } else { None }
                })
                .collect();
            recs.retain(|r| {
                !r.get("id")
                    .and_then(|v| v.as_str())
                    .map(|id| superseded.contains(&id.to_string()))
                    .unwrap_or(false)
            });
            (200, json!({"records": recs}).to_string())
        } else if route == "/query" {
            let term = query_param(path, "term").unwrap_or_default().to_lowercase();
            let recs = read_records(&store);
            let hits: Vec<Value> = recs
                .into_iter()
                .filter(|r| {
                    ["id", "name", "provider", "contract"].iter().any(|f| {
                        r.get(*f)
                            .and_then(|v| v.as_str())
                            .unwrap_or("")
                            .to_lowercase()
                            .contains(&term)
                    })
                })
                .collect();
            (200, json!({"term": term, "records": hits}).to_string())
        } else {
            (404, json!({"error": "unknown route; use /health, /list, /query?term=, /audit"}).to_string())
        };
        let reason = match status {
            200 => "OK",
            404 => "Not Found",
            405 => "Method Not Allowed",
            _ => "OK",
        };
        let resp = format!(
            "HTTP/1.0 {status} {reason}\r\nContent-Type: application/json\r\nContent-Length: {}\r\n\r\n{}",
            body.len(),
            body
        );
        let _ = stream.write_all(resp.as_bytes());
    }
}
