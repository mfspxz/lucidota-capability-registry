//! capreg — the capability graph's first projection: a queryable store.
//!
//! Contract §6: the answer to "what can the system do right now?" must
//! come from observed records, not model recollection. States are kept
//! distinct on purpose:
//!   advertised — someone claims it exists
//!   installed  — implementation is present locally
//!   reachable  — an endpoint answered (not proof of correct behavior)
//!   proven     — an independent check observed correct behavior
//! A manifest is not a live service. A provider listing is not permission.
//!
//! Store: JSONL, one record per line, hash-chained like the receipt
//! envelope (prev_hash, hash = sha256 of the canonical record minus hash).
//! No record is ever edited in place; a new version supersedes the old
//! one (supersedes field) and the chain keeps both.

use serde_json::{json, Map, Value};
use sha2::{Digest, Sha256};
use std::env;
use std::fs::{self, OpenOptions};
use std::io::Write;
use std::process::ExitCode;

const STATES: [&str; 4] = ["advertised", "installed", "reachable", "proven"];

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
/// (the writer's form — see py_escape). Hash = sha256 of this string.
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

fn store_path() -> String {
    env::var("CAPREG_STORE").unwrap_or_else(|_| {
        let exe = env::current_exe().unwrap_or_default();
        let dir = exe
            .parent()
            .and_then(|p| p.parent())
            .and_then(|p| p.parent())
            .map(|p| p.to_path_buf())
            .unwrap_or_else(|| std::path::PathBuf::from("."));
        // When run from cargo, fall back to the crate dir via env or cwd.
        if dir.join("Cargo.toml").exists() {
            dir.join("registry.jsonl").to_string_lossy().to_string()
        } else {
            "registry.jsonl".to_string()
        }
    })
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

fn arg(args: &[String], name: &str) -> Option<String> {
    let mut i = 0;
    while i < args.len() {
        if args[i] == format!("--{name}") && i + 1 < args.len() {
            return Some(args[i + 1].clone());
        }
        if let Some(v) = args[i].strip_prefix(&format!("--{name}=")) {
            return Some(v.to_string());
        }
        i += 1;
    }
    None
}

fn cmd_register(args: &[String], path: &str) -> Result<(), String> {
    let id = arg(args, "id").ok_or("register requires --id")?;
    let state = arg(args, "state").unwrap_or_else(|| "advertised".into());
    if !STATES.contains(&state.as_str()) {
        return Err(format!("unknown state {state}; one of {:?}", STATES));
    }
    let mut rec = Map::new();
    rec.insert("id".into(), json!(id));
    for f in ["name", "provider", "contract", "endpoint", "transport", "effects",
              "evidence", "last_verified", "cost", "limitations", "supersedes"] {
        if let Some(v) = arg(args, f) {
            rec.insert(f.into(), json!(v));
        }
    }
    rec.insert("state".into(), json!(state));
    let records = read_records(path);
    let prev = records
        .last()
        .and_then(|r| r.get("hash").and_then(|v| v.as_str()))
        .unwrap_or("GENESIS")
        .to_string();
    rec.insert("prev_hash".into(), json!(prev));
    let hash = sha256_hex(&canonical(&Value::Object(rec.clone())));
    rec.insert("hash".into(), json!(hash));
    let line = serde_json::to_string(&Value::Object(rec)).unwrap();
    let mut f = OpenOptions::new().create(true).append(true).open(path)
        .map_err(|e| e.to_string())?;
    writeln!(f, "{line}").map_err(|e| e.to_string())?;
    println!("registered {id} state={state} hash={}", &hash[..16]);
    Ok(())
}

fn print_records(records: &[Value]) {
    for r in records {
        println!("{}", serde_json::to_string(r).unwrap());
    }
}

fn main() -> ExitCode {
    let args: Vec<String> = env::args().collect();
    let path = store_path();
    let cmd = args.get(1).map(|s| s.as_str()).unwrap_or("");
    let rest = if args.len() > 2 { &args[2..] } else { &[] };
    let result: Result<(), String> = match cmd {
        "register" => cmd_register(rest, &path),
        "list" => {
            let mut recs = read_records(&path);
            if let Some(s) = arg(rest, "state") {
                recs.retain(|r| r.get("state").and_then(|v| v.as_str()) == Some(s.as_str()));
            }
            if let Some(p) = arg(rest, "provider") {
                recs.retain(|r| r.get("provider").and_then(|v| v.as_str()) == Some(p.as_str()));
            }
            print_records(&recs);
            Ok(())
        }
        "query" => {
            let term = rest.first().cloned().unwrap_or_default().to_lowercase();
            let recs = read_records(&path);
            let hits: Vec<Value> = recs
                .into_iter()
                .filter(|r| {
                    ["id", "name", "provider", "contract"]
                        .iter()
                        .any(|f| r.get(*f).and_then(|v| v.as_str()).unwrap_or("").to_lowercase().contains(&term))
                })
                .collect();
            print_records(&hits);
            Ok(())
        }
        "audit" => {
            let recs = read_records(&path);
            let (ok, msg) = chain_ok(&recs);
            let mut by_state = Map::new();
            for r in &recs {
                let s = r.get("state").and_then(|v| v.as_str()).unwrap_or("?");
                *by_state.entry(s.to_string()).or_insert(json!(0)) = json!(by_state.get(s).and_then(|v| v.as_u64()).unwrap_or(0) + 1);
            }
            println!("{}", serde_json::to_string(&json!({"chain_ok": ok, "detail": msg, "by_state": by_state})).unwrap());
            if ok { Ok(()) } else { Err(msg) }
        }
        _ => Err("usage: capreg <register|list|query|audit> [--store PATH via CAPREG_STORE env]".into()),
    };
    match result {
        Ok(()) => ExitCode::SUCCESS,
        Err(e) => {
            eprintln!("error: {e}");
            ExitCode::FAILURE
        }
    }
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn canonical_is_key_sorted_and_stable() {
        let a = json!({"b": 1, "a": {"d": 4, "c": 3}});
        let b = json!({"a": {"c": 3, "d": 4}, "b": 1});
        assert_eq!(canonical(&a), canonical(&b));
        assert_eq!(canonical(&a), r#"{"a":{"c":3,"d":4},"b":1}"#);
    }

    #[test]
    fn chain_round_trip_verifies() {
        let dir = std::env::temp_dir().join("capreg-test-chain");
        let _ = fs::create_dir_all(&dir);
        let path = dir.join("reg.jsonl").to_string_lossy().to_string();
        let _ = fs::remove_file(&path);
        cmd_register(&["--id".into(), "x".into(), "--state".into(), "proven".into()], &path).unwrap();
        cmd_register(&["--id".into(), "y".into(), "--state".into(), "reachable".into()], &path).unwrap();
        let recs = read_records(&path);
        assert_eq!(recs.len(), 2);
        let (ok, _) = chain_ok(&recs);
        assert!(ok);
    }

    #[test]
    fn chain_detects_tamper() {
        let mut recs = vec![json!({"id": "x", "prev_hash": "GENESIS", "hash": "deadbeef"})];
        let (ok, _) = chain_ok(&recs);
        assert!(!ok);
        recs[0]["hash"] = json!(sha256_hex(&canonical(&{
            let mut m = recs[0].as_object().unwrap().clone();
            m.remove("hash");
            Value::Object(m)
        })));
        let (ok2, _) = chain_ok(&recs);
        assert!(ok2);
    }

    #[test]
    fn bad_state_rejected() {
        let path = std::env::temp_dir().join("capreg-test-bad.jsonl").to_string_lossy().to_string();
        let r = cmd_register(&["--id".into(), "z".into(), "--state".into(), "magic".into()], &path);
        assert!(r.is_err());
    }
}
