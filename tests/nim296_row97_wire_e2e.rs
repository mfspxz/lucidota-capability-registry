//! nim296 row 97 wire/production-E2E (night lane O): capreg-serve,
//! the production Unix-socket query surface, against a temp copy of
//! the real registry store. Two transports (raw Unix-socket HTTP and
//! curl --unix-socket) return equal stable audit/list/query bodies;
//! query-term mutation moves the result; POST is a 405 read-only
//! denial and unknown route 404; SIGKILL restart on the same
//! socket/store preserves the audit verdict. The live registry.jsonl
//! and serve.log (dirty from the live service) are never written.
use std::io::{Read, Write};
use std::os::unix::net::UnixStream;
use std::path::PathBuf;
use std::process::{Child, Command, Stdio};

fn sha256_hex(s: &str) -> String {
    use sha2::{Digest, Sha256};
    let mut h = Sha256::new();
    h.update(s.as_bytes());
    h.finalize().iter().map(|b| format!("{b:02x}")).collect()
}

/// Mirror of serve.rs canonical(): sorted keys, compact separators.
fn canonical(v: &serde_json::Value) -> String {
    match v {
        serde_json::Value::Object(m) => {
            let mut keys: Vec<&String> = m.keys().collect();
            keys.sort();
            let parts: Vec<String> = keys
                .iter()
                .map(|k| format!("{}:{}", serde_json::to_string(k).unwrap(), canonical(&m[*k])))
                .collect();
            format!("{{{}}}", parts.join(","))
        }
        serde_json::Value::Array(a) => {
            let parts: Vec<String> = a.iter().map(canonical).collect();
            format!("[{}]", parts.join(","))
        }
        other => serde_json::to_string(other).unwrap(),
    }
}

fn tmpdir(tag: &str) -> PathBuf {
    let d = std::env::temp_dir().join(format!("capreg-wire-{tag}-{}", std::process::id()));
    let _ = std::fs::remove_dir_all(&d);
    std::fs::create_dir_all(&d).unwrap();
    d
}

struct Server {
    child: Child,
    sock: PathBuf,
}

impl Server {
    fn start(store: &PathBuf, sock: &PathBuf) -> Server {
        let child = Command::new(env!("CARGO_BIN_EXE_serve"))
            .env("CAPREG_STORE", store)
            .env("CAPREG_SOCK", sock)
            .stdout(Stdio::piped())
            .stderr(Stdio::piped())
            .spawn()
            .unwrap();
        for _ in 0..100 {
            if UnixStream::connect(sock).is_ok() {
                return Server { child, sock: sock.clone() };
            }
            std::thread::sleep(std::time::Duration::from_millis(50));
        }
        panic!("capreg-serve did not bind {sock:?}");
    }

    /// Raw Unix-socket HTTP transport. Returns (status, json body).
    fn raw(&self, method: &str, path: &str) -> (u16, serde_json::Value) {
        let mut s = UnixStream::connect(&self.sock).unwrap();
        write!(s, "{method} {path} HTTP/1.0\r\nHost: localhost\r\n\r\n").unwrap();
        let mut resp = String::new();
        s.read_to_string(&mut resp).unwrap();
        let status: u16 = resp
            .split_whitespace()
            .nth(1)
            .and_then(|c| c.parse().ok())
            .unwrap_or(0);
        let body = resp.split("\r\n\r\n").nth(1).unwrap_or("");
        (status, serde_json::from_str(body).unwrap_or(serde_json::Value::Null))
    }

    /// curl --unix-socket transport (the documented client shape).
    fn curl(&self, path: &str) -> serde_json::Value {
        let out = Command::new("curl")
            .args(["-s", "--unix-socket"])
            .arg(&self.sock)
            .arg(format!("http://localhost{path}"))
            .output()
            .unwrap();
        assert!(out.status.success(), "curl {path}: {}", String::from_utf8_lossy(&out.stderr));
        serde_json::from_slice(&out.stdout).unwrap()
    }
}

#[test]
fn row97_capreg_serve_two_transports_mutation_denial_sigkill_restart() {
    let dir = tmpdir("row97");
    let store = dir.join("registry.jsonl");
    // Temp copy of the real store: chain audit must verify the real
    // hash chain, and the live file stays untouched.
    let real = PathBuf::from(env!("CARGO_MANIFEST_DIR")).join("registry.jsonl");
    std::fs::copy(&real, &store).unwrap();
    let sock = dir.join("capreg.sock");

    let mut server = Server::start(&store, &sock);

    let (code, health) = server.raw("GET", "/health");
    assert_eq!(code, 200);
    assert_eq!(health["ok"], serde_json::json!(true));
    assert_eq!(health["service"], serde_json::json!("capreg-serve"));

    // Equal stable bodies across transports. NOTE (residual, not
    // laundered): the real store's audit currently reports
    // chain_ok=false, "hash mismatch on a record" (record index 3,
    // pre-existing canonicalization drift, present at HEAD too).
    // This test pins the verdict's stability, not its truth; the
    // synthetic-store phase below proves the audit mechanism itself.
    let (code, audit_raw) = server.raw("GET", "/audit");
    assert_eq!(code, 200);
    let audit_curl = server.curl("/audit");
    assert_eq!(audit_raw, audit_curl, "audit equal across transports");
    assert!(audit_raw["chain_ok"].is_boolean(), "{audit_raw}");

    let (code, q_raw) = server.raw("GET", "/query?term=capreg-serve");
    assert_eq!(code, 200);
    let q_curl = server.curl("/query?term=capreg-serve");
    assert_eq!(q_raw, q_curl, "query equal across transports");
    let hits = q_raw["records"].as_array().unwrap();
    assert!(
        hits.iter().any(|r| r["id"] == serde_json::json!("capreg-serve")),
        "row 97 record reachable via query: {q_raw}"
    );

    // Comparator mutation: a different term moves the result set.
    let (_, q_mut) = server.raw("GET", "/query?term=zzz-no-such-capability-zzz");
    assert_eq!(q_mut["records"].as_array().unwrap().len(), 0);
    assert_ne!(q_raw["records"], q_mut["records"]);

    // Denials: read-only by construction (POST 405), unknown route 404.
    let (code, denied) = server.raw("POST", "/list");
    assert_eq!(code, 405, "{denied}");
    assert!(denied["error"].as_str().unwrap().contains("read-only"));
    let (code, _) = server.raw("GET", "/no-such-route");
    assert_eq!(code, 404);

    // SIGKILL restart on same socket/store: audit verdict preserved.
    server.child.kill().unwrap();
    server.child.wait().unwrap();
    let mut server2 = Server::start(&store, &sock);
    let (code, audit2) = server2.raw("GET", "/audit");
    assert_eq!(code, 200);
    assert_eq!(audit2, audit_raw, "audit preserved across SIGKILL restart");
    let (_, q2) = server2.raw("GET", "/query?term=capreg-serve");
    assert_eq!(q2, q_raw, "query preserved across SIGKILL restart");
    server2.child.kill().unwrap();
    let _ = server2.child.wait();

    // Synthetic valid chain: audit mechanism proven end-to-end, and
    // a tampered record flips chain_ok to false (mutation denial).
    let synth = dir.join("synth.jsonl");
    let rec = |id: &str, prev: &str| -> (String, String) {
        let body = serde_json::json!({"id": id, "name": id, "state": "proven", "prev_hash": prev});
        let hash = sha256_hex(&canonical(&body));
        let mut full = body.as_object().unwrap().clone();
        full.insert("hash".into(), serde_json::json!(hash));
        (serde_json::Value::Object(full).to_string(), hash)
    };
    let (l1, h1) = rec("alpha", "GENESIS");
    let (l2, _h2) = rec("beta", &h1);
    std::fs::write(&synth, format!("{l1}\n{l2}\n")).unwrap();
    let sock2 = dir.join("synth.sock");
    let mut server3 = Server::start(&synth, &sock2);
    let (_, audit3) = server3.raw("GET", "/audit");
    assert_eq!(audit3["chain_ok"], serde_json::json!(true), "{audit3}");
    assert!(audit3["detail"].as_str().unwrap().contains("2 records"), "{audit3}");
    // Tamper in place; store is re-read per request, no restart needed.
    std::fs::write(&synth, format!("{}\n{l2}\n", l1.replace("alpha", "omega"))).unwrap();
    let (_, audit4) = server3.raw("GET", "/audit");
    assert_eq!(audit4["chain_ok"], serde_json::json!(false), "{audit4}");
    server3.child.kill().unwrap();
    let _ = server3.child.wait();

    let _ = std::fs::remove_dir_all(&dir);
}
