# CONSOLIDATION REPORT — capability registry merge, 2026-12-01

Inputs: `agent1-core-neighborhood.md` (66 records), `agent2-wider-estate.md` (26 records), prior `registry.jsonl`.
Output: `registry.jsonl` (rewritten, hash-chained), `COVERAGE.md`, this report.
Pre-consolidation registry preserved byte-identical at `registry-pre-consolidation-2026-12-01.jsonl`, sha256 `94311ed2e7462ca8b0397b85472f14c79b95353c61cf64043aa94b0f2fb1566f`.

## Totals

| | Count |
|---|---|
| Prior registry lines in | 137 |
| Prior registry distinct capability ids | 126 (11 lines were in-chain history revisions of 10 ids) |
| Agent 1 records in | 66 |
| Agent 2 records in | 26 |
| Reader records in, total | 92 |
| **Records out** | **166** |
| — reader records | 92 |
| — prior-registry records carried over | 74 |
| Prior effective records superseded by reader records | 52 (51 individually + 1 collectively) |
| Reader records carrying a supersession | 36 |
| Reader records with no prior-registry counterpart (new) | 56 |

Every reader record was kept, including all discoveries the prior registry had no entry for. No reader grade was upgraded or downgraded; no reader UNKNOWN was resolved.

## Supersession mechanics

- Dedupe key: capability name + owner. Where a reader record and a prior record describe the same capability, the reader record wins and carries `supersedes: [prior ids]` plus a `prior_registry` pointer (id, prior state, prior name). The prior record does not appear in the output.
- `organelle/organelle-host` is superseded by agent 1's "Host invocation pipeline" record, which also supersedes the duplicate prior entry `organelle-host-rust`. Agent 1's three further organelle-host records (GrantAuthority, ORL1 receipt log, group-commit batch API) are additional capabilities of the same crate with no separate prior entries.
- `organelle/organelle-typed` is superseded by agent 1's "Typed dispatcher" record; agent 1's "Extension seams" record (SPECIFIED) is an additional record for the same crate.
- One agent 1 record — "Small ref organelles" — supersedes 15 prior entries at once: ref-common, ref-entropy-source, ref-file-cas, ref-geo-point, ref-hash-seal, ref-http-fetch, ref-json-validate, ref-kv-store, ref-ledger-append, ref-model-call, ref-notify, ref-scrape-extract, ref-text-transform, ref-time-oracle, ref-truth-store. The grouping is the reader's own and is kept as delivered.
- `organelles-local-crates` (an umbrella record over the organelle library crates) is superseded **collectively** by agent 1's per-crate records; no single output record carries it in `supersedes`. It is counted in the 52 above and does not appear in the output.
- The other 4 prior records with prose contracts that gained exact typed I/O via supersession: `proof-ledger-wsign` (→ PL wsign), `canon-cli` (→ canon_organelle), `organelle-host-rust` (→ Host invocation pipeline), `organelle/ref-device-discovery` (→ Device discovery + signed compute advertisement).

## The UNKNOWN-I/O reconciliation

**On the "79" figure:** the previously cited count of 79 capabilities with UNKNOWN I/O does **not** reconcile to any field test on the prior registry file as it stands. Tests run on the 126 effective prior records: no `contract` field = 55; no `effects` field = 85; no contract OR state advertised = 77; no contract OR no transport = 61. The provenance of the exact figure 79 is therefore recorded as UNKNOWN. The operational set used for this reconciliation — stated openly so it can be re-run — is: **effective prior records carrying no `contract` field** (the prior registry's only I/O-bearing field) = **55**.

### Resolved by the readers: 47 of 55

Each prior id below had no I/O description at all; the named reader record now supplies exact typed I/O as declared in code.

| Prior id | Resolved by reader record |
|---|---|
| `eventd` | event_bus_daemon |
| `organelle/claim-reconciler` | Claim Reconciler (append-only defeat/supersession book) |
| `organelle/organelle-equivalence` | Equivalence harness (multi-surface differential: host vs MCP vs REST vs unix, receipt-payload comparison) |
| `organelle/organelle-host` | Host invocation pipeline (binding, egress gate, write-path resolution, one receipt per path incl. denials) |
| `organelle/organelle-manifest` | Manifest law (fail-closed manifest + input-schema validation, canonical JSON #4) |
| `organelle/organelle-typed` | Typed dispatcher (GO-50 staged dispatch: envelope→manifest+lock→PT Coin→oracle→govern→host→read-back) |
| `organelle/ref-breaker-quota` | Breaker + quota (no presets; atomic check-and-consume; replay-deterministic trace) |
| `organelle/ref-cf-storage` | Cloudflare storage face (KV/D1/R2/Queue over REST v4 + wasm bindings; credentials injected, never read) |
| `organelle/ref-code-graph-parse` | Code graph parse (syn-only Rust parser emitting graph-store assertions) |
| `organelle/ref-common` | Small ref organelles (grouped record — see supersession mechanics) |
| `organelle/ref-contracts-vm` | Contracts VM (Bitcoin-Script-lineage predicate VM, ~35 opcodes, no loops, fixed gas) |
| `organelle/ref-credential-broker` | Credential broker (header-only secret placement, scoped single-purpose grants, caller-bearing receipts) |
| `organelle/ref-edge-worker-shell` | Edge worker shell (gate-before-routing, fail-closed secret gate, timing-safe compare) |
| `organelle/ref-entropy-source` | Small ref organelles (grouped record) |
| `organelle/ref-epistemic-gate` | Epistemic gate / Oracle (signed receipts; promotion counts only own-key receipts) |
| `organelle/ref-evidence-gate` | Evidence gate (claim/status classification, case-sensitive by design; no signing in crate) |
| `organelle/ref-file-cas` | Small ref organelles (grouped record) |
| `organelle/ref-geo-point` | Small ref organelles (grouped record) |
| `organelle/ref-graph-store` | Graph store (ternary assertions, temporal validity, byte-identical memory/SQLite backends) |
| `organelle/ref-gtfs-rt-decode` | GTFS-RT decode (byte-parity Rust port of production JS) |
| `organelle/ref-hash-seal` | Small ref organelles (grouped record) |
| `organelle/ref-http-fetch` | Small ref organelles (grouped record) |
| `organelle/ref-https-transport` | HTTPS transport (one trait, native ureq+rustls / wasm fetch; any HTTP status is data) |
| `organelle/ref-json-validate` | Small ref organelles (grouped record) |
| `organelle/ref-keystore` | Keystore (Ed25519 seeds, Argon2id+XChaCha20-Poly1305 at rest, AAD-bound entries) |
| `organelle/ref-kv-store` | Small ref organelles (grouped record) |
| `organelle/ref-lease-queue` | Lease queue — CAS claim with content-derived fencing token (the estate's real fencing mechanism) |
| `organelle/ref-ledger-append` | Small ref organelles (grouped record) |
| `organelle/ref-mem0-client` | Mem0 client (version is caller data; add returns PENDING events, not memories) |
| `organelle/ref-model-call-live` | Model call live (pin contract: substitution NEVER silent) |
| `organelle/ref-model-call` | Small ref organelles (grouped record) |
| `organelle/ref-notify` | Small ref organelles (grouped record) |
| `organelle/ref-ontology-terms` | Ontology terms (GO-50 canonical valence + 50-term bootstrap; O-25/C-25 UNIMPLEMENTED) |
| `organelle/ref-payout-split` | Payout split (exact integer split + append-only verified ledger; real payouts refused by construction) |
| `organelle/ref-policy-gate` | Policy gate (caller-supplied policy data, no presets by doctrine) |
| `organelle/ref-replay-registry` | Replay registry (atomic single-use seal registry, TTL/capacity, fail-closed saturation) |
| `organelle/ref-scrape-extract` | Small ref organelles (grouped record) |
| `organelle/ref-template-engine` | Template engine (Jinja2 subset, byte-identical harvest from Regulator Router) |
| `organelle/ref-text-transform` | Small ref organelles (grouped record) |
| `organelle/ref-time-oracle` | Small ref organelles (grouped record) |
| `organelle/ref-truth-store` | Small ref organelles (grouped record) |
| `organelle/ref-typed-commit` | Typed commit (content-addressed commit ids; in-memory only) |
| `organelle/ref-typed-hash` | Typed hash (GO-50 F3; input_bytes is a size field) |
| `organelle/ref-verified-context` | Verified context + signed verdicts (Ed25519 verified BEFORE parsing) |
| `organelle/surface-mcp` | MCP surface (data-driven tool generation from Host manifests) |
| `organelle/surface-rest` | REST surface (hand-rolled std HTTP/1.1, OpenAPI from manifests) |
| `organelle/surface-unix` | Unix-socket surface (deny_unknown_fields wire protocol) |

### Still UNKNOWN: 8 of 55

| Prior id | Reason it remains UNKNOWN |
|---|---|
| `capreg-serve` | The capability registry's own Unix-socket query surface. The capability-registry tree was in neither reader's scope, and the prior record carried no contract. |
| `organelle-host-health-2026-10-27` | A dated live-run health **event** record, not a capability description; carries no contract. Agent 1 read the organelle-host source — a different thing; no reader record supersedes this event record. |
| `little-people/atlas` | Retired v1 agent (Cloudflare). Prior record carried no contract; no source for it was read at 100% by either reader. |
| `little-people/beacon` | Retired v1 agent (Cloudflare). Same as above. |
| `little-people/cinder` | Retired v1 agent (Cloudflare). Same as above. |
| `little-people/dune` | Retired v1 agent (Cloudflare). Same as above. |
| `little-people/fable` | Retired v1 agent (Cloudflare). Same as above. |
| `little-people/ember` | Retired v1 daemon (lucidota-vm). Same as above. |

### Second tier — prose contracts

71 effective prior records carried a prose `contract` but no typed I/O. Of those, 5 were superseded by reader records and now have exact typed I/O (listed under supersession mechanics). The remaining **66** are carried over with the prose preserved verbatim under `legacy.contract`; their exact typed I/O is **not established** and their output records say so (`io_unknown_reason`). In total, 74 carried-over records have UNKNOWN typed I/O (66 prose-only + the 8 above).

## Final ladder distribution (166 records)

| Grade | All | Reader records | Carried-over |
|---|---|---|---|
| DISCOVERED | 28 | 0 | 28 |
| SPECIFIED | 3 | 3 | 0 |
| IMPLEMENTED | 27 | 4 | 23 |
| BUILD-VERIFIED | 0 | 0 | 0 |
| TEST-VERIFIED | 94 | 71 | 23 |
| INTEGRATION-VERIFIED | 14 | 14 | 0 |
| SECURITY-VERIFIED | 0 | 0 | 0 |
| PERFORMANCE-VERIFIED | 0 | 0 | 0 |
| OPERATIONALLY-VERIFIED | 0 | 0 | 0 |
| COMPLETE | 0 | 0 | 0 |

Carried-over grades use one conservative mapping from prior registry state, stated here so it can be audited: `advertised → DISCOVERED`, `installed → IMPLEMENTED`, `reachable → IMPLEMENTED`, `proven → TEST-VERIFIED`. No carried-over record is graded above TEST-VERIFIED, and each carries a `ladder_note` naming the mapping and that it is not reader-verified. Reader grades are the readers' own, normalized only by stripping parenthetical qualifiers — the full original wording is preserved verbatim in `ladder_note` wherever a qualifier existed.

## Grade conflicts

**Reader-vs-reader grade conflicts: none.** The exact (name, owner) intersection of the two reader record sets is empty — their scopes were disjoint. Near-miss pairs examined and determined to be distinct capabilities, both kept:

- Agent 1 "Claim gate" (owner `lucidota-core`) vs agent 2 "completion_gate" (owner `OPERATION-LOUISIANA / luci2ota-core`) — different trees, different gates.
- Agent 1 "PL wsign" (owner `proof-ledger`) vs agent 2 "manual_signing_wsig1" (owner `manualforge`) — different implementations of the wsig1 format in different crates.
- Agent 1 "PL ledger append" (owner `proof-ledger`) vs agent 2 "context_receipt" (owner `canon`) — producer vs consumer; distinct.

**Tensions preserved, not conflicts** (grade kept exactly as the reader stated; caveat carried in the record's `ladder_note`):

- Agent 1 grades the graphapp self-correction substrate and the production dispatcher INTEGRATION-VERIFIED while noting in the same breath that whether the dogfood run executed outside tests was NOT established within its trees (the evidence lives in `~/workspace/sun-eater/integration/dogfood/`, outside its scope). Both records keep the grade and the caveat.
- Agent 1's epistemic-gate record carries a dual grade ("TEST-VERIFIED (pure API); organelle surface IMPLEMENTED-but-broken-by-construction") — normalized to TEST-VERIFIED with the full wording in `ladder_note`. Same treatment for the ontology-terms record (GO-50 slice TEST-VERIFIED; O-25/C-25 SPECIFIED-only, preserved in the note).

## Observations recorded, not acted on

- Agent 1's 66 records contain **no standalone record for the ref-guards kernel or the guardwire wire themselves**, although both were read in full. Their capabilities enter the registry through the composition records (graphapp kernel export, merge seam, injection seam, receipt flow, production dispatcher, host boundary). No record was invented to fill this; it is flagged here for a future reader pass.
- Every "UNKNOWN" string inside reader records' I/O fields is the trinary verdict value *Unknown* appearing in a typed signature — not an indeterminacy. All 92 reader records supply exact I/O as declared in code.

## Validation

- Output `registry.jsonl`: **166/166 lines parse as JSON** (verified by re-parse after writing).
- Hash chain: recomputed under the file's own established convention — `hash` = sha256 hex of the canonical JSON (sorted keys, compact separators) of the record minus its `hash` field; `prev_hash` links each record to its predecessor, head = `GENESIS` — and verified end-to-end after writing.
- Record ids: carried-over records keep their prior ids. Reader records carry `id` = sha256 hex of the canonical JSON of `{"name","owner"}`, per the workspace stable-id rule.
- Ordering: agent 1 records (report order), then agent 2 records (report order), then carried-over records (prior-file order).
- `registry.jsonl.sig` signs the **pre-consolidation** file and no longer matches the rewritten registry. Re-signing requires the operator-held wsig key and was not attempted.
