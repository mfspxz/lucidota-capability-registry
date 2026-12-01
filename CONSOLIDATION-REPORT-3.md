# CONSOLIDATION REPORT 3 — Sun Eater campaign close-out records, 2026-12-01

Inputs: prior `registry.jsonl` (281 records, post-consolidation-2); the Sun Eater campaign verification reports in `~/workspace/sun-eater/integration/` (`suneater-p3-fencing-report.md`, `suneater-p4-checkpoints-report.md`, `suneater-p6-boundary-report.md`, `suneater-p7-posture-report.md`, `suneater-p8-luci2ota-report.md`); source read in full for every capability registered here.
Output: `registry.jsonl` (rewritten, hash-chained, 287 records), this report.
Pre-consolidation-3 registry preserved byte-identical at **`registry-pre-consolidation3-2026-12-01.jsonl`**, sha256 **`bd78bb7106e191af1ef1c2550d83ec83f874cc203ca74cdbf56a7e0033bafcde`** (verified with `cmp` before the merge; identical to the hash consolidation 2 reported for its output file, confirming no drift since). The rewritten registry's sha256 is `e28effbdde3ad7d36e78fc0f84892fa2de2074c0e407950176ce8c83639726f7`.

## Why this consolidation exists

Consolidation 1 recorded the gap explicitly and invented nothing to fill it: *"Agent 1's 66 records contain no standalone record for the ref-guards kernel or the guardwire wire themselves, although both were read in full… it is flagged here for a future reader pass."* Consolidation 2's estate-wide closures (PL phase-8 signing does not exist; Landlock probe/name-only) were likewise statements about a tree the Sun Eater campaign has since changed. This consolidation is that future reader pass, scoped to exactly the gaps the campaign exposed and the capabilities it landed and independently verified on 2026-12-01. Nothing else was touched.

## Totals and reconciliation arithmetic

| | Count |
|---|---|
| Registry records in | 281 |
| Prior records superseded (removed, named below) | 1 |
| New records added | 7 |
| **Records out** | **287** (= 281 − 1 + 7) |

Cross-check by content: 280 carried records verified field-for-field identical to the pre-consolidation file in every field except `hash`/`prev_hash` (recomputed for the chain, as in consolidations 1–2); the 7 new records are appended in tasking order. No existing record's grade or text was altered outside the one documented supersession.

## Records added (7)

| # | Record (owner) | Grade | One-line evidence |
|---|---|---|---|
| 1 | Decision kernel (grant-sealed packet mint/verify, clause-set pinning, pipeline stages, taint, budgets) — `organelles/ref-guards`, id `6c3fd085952a…` | INTEGRATION-VERIFIED | Kernel source read in full (1,405 LOC, 13 modules); 56 tests in-crate; its packet/grant/clause-pin surface executes inside the production dispatcher on every governed run, proven through the real binary by the P2 fail-closed battery and the P5 seal battery |
| 2 | Scenario wire (every kernel primitive on one governed wire; frozen ten scenarios) — `organelles/guardwire`, id `8bdd9c71af9e…` | TEST-VERIFIED | Wire source read in full; `guardwire/tests/runner.rs` reproduces the frozen ten-verdict multiset exactly; kernel_wire harness pin 69 (56 kernel + 13 wire) |
| 3 | Execution boundary (Landlock + deny-by-default seccomp + rlimits; supervisor/confined-child dispatcher) — `guardwire-graph`, id `8b47173c32c1…` | INTEGRATION-VERIFIED | `suneater-p6-boundary-report.md`: independent reproduction — socket probe killed by SIGSYS with a receipted BoundaryViolation, `/etc/passwd` read refused EACCES by Landlock, RLIMIT_CPU kill receipted, fail-closed battery F1/F2/F3b, full dogfood suite confined with verdict equivalence, measured overhead +14 ms median (+20%) |
| 4 | Authenticated checkpoints (Ed25519 checkpoint v2 + independent verification from public material) — `proof-ledger`, id `0851763a5e1b…` | INTEGRATION-VERIFIED | `suneater-p4-checkpoints-report.md`: PL suite 127/127; tamper battery (rewrite+recompute+re-anchor, truncate, splice, wrong key) all fail checkpoint authentication; independent verification demonstrated in a scrubbed-environment process holding only the ledger copy and the public key |
| 5 | Publication fencing (durable intent-before-effect: PL publication_intent + fence scan + reconcile) — `guardwire-graph`, id `cf7a2d8e922b…` | INTEGRATION-VERIFIED | `suneater-p3-fencing-report.md`: independent reproduction of the full scratch dogfood (39-record chain, PL verify PASS, effect log exactly 4 lines) plus live crash injection at the after-anchor boundary (b1/b2) proving the orphaned-but-anchored fence arm |
| 6 | Production posture (host-config governor_policy enforces PERMISSION-01; fail-closed production defaults) — `guardwire-graph`, id `2aca74729c86…` | INTEGRATION-VERIFIED | `suneater-p7-posture-report.md`: through the real binary — legitimate merge COMPLETED under the enforcing gate; no-grant and expired-grant merges DENIED with PERMISSION-01 named in the PL chain; absent/false enforcement refused at config parse with nothing written; 26-entry switch inventory, all production switches verified ON |
| 7 | `luci2ota_bin_engine_invocation` — `luci2ota-bin`, id `d4f4a829f358…` | INTEGRATION-VERIFIED | `suneater-p8-luci2ota-report.md`: shipped-binary smoke (ingest → sealed gate receipt → new process reads observation back → second ingest extends the same stores and chain); permanent tests spawn the shipped binary via `CARGO_BIN_EXE_luci2ota`; frozen gate files sha256-identical before/after |

## Scoping decision — kernel and wire are TWO records

Consolidation 1/2 scoped records per capability, not per crate (the guardwire-graph seams are four separate records; organelle-host carries four). The kernel and the wire are distinct capabilities by that convention: the kernel (`ref-guards`) is the decision library every composition consumes; the wire (`guardwire`) is a fixture harness that exercises it against frozen scenarios and has no production caller. They are registered as two records (## 1–2 above), not grouped — the one grouping precedent in this registry ("Small ref organelles", 15 crates in one record) grouped crates too small to carry individual contracts, which is not the kernel's situation.

## Supersession (1, designated by the evidence)

| Superseded (removed) | Superseding (added) | Grade relation |
|---|---|---|
| `PL signed checkpoints — DO NOT EXIST`, id `ae17564af8d8e439b1e386d4a4a886604452a69425572753a140c0bb5b315a46`, owner `proof-ledger`, SPECIFIED, source `a1-estate-read` | Authenticated checkpoints (Ed25519 checkpoint v2 + independent verification from public material), owner `proof-ledger` | SPECIFIED → INTEGRATION-VERIFIED — **the prior record's central claim is falsified, and the supersession says so** |

The a1 record's finding — *"phase-8 signed checkpoints are NOT implemented anywhere in code"* — was true of the tree agent 1 read. P4 implemented Ed25519 checkpoint v2 in `proof-ledger/rs/src/checkpoint.rs` (`verify_checkpoints_v2`, `CheckpointAuthReport`), wired it into `pl checkpoint`, the organelle checkpoint op, and the `audit::integrity` gate. Per the documented supersession path, the new record carries `supersedes: [ae17564…]` and a `prior_registry` pointer (id, name, owner, ladder, source); the superseded record does not appear in the output; its text survives in the pre-consolidation backup and in this report.

## Grade reasoning

- **Composition-level items capped at INTEGRATION-VERIFIED** (records 3–7, and record 1's packet surface): each is exercised through the production entry point (the dispatcher binary, the `pl` binary, the shipped `luci2ota` binary) with independent verification reproduced by a lane other than the one that built it. Nothing in this campaign has sustained unattended operation, so OPERATIONALLY-VERIFIED is not claimed for anything, and SECURITY/PERFORMANCE-VERIFIED remain unclaimed as before.
- **Kernel (record 1) at INTEGRATION-VERIFIED, not merely TEST-VERIFIED**: the deciding evidence is not the crate suite (56 tests, which alone would be TEST-VERIFIED) but that the kernel's mint/verify/verify_pinned path is on the production path — the guardwire-graph composition's seams are INTEGRATION-VERIFIED records resting on it, and the P2/P5 batteries drove forged, stripped, foreign, and wrong-key packets through the real dispatcher binary against this code. The record's `ladder_note` scopes the grade: the packet/grant/clause-pin surface carries the integration evidence; the remaining modules are test-verified via the crate suite and the wire.
- **Wire (record 2) at TEST-VERIFIED**: a fixture harness with a frozen verdict sweep; it has no production caller, and the P7 census caveat (its completion-predicate defaults would become bypasses verbatim if production-wired) is carried in its `callers` field.

## Flags recorded, not acted on

- **`system1_engine_intake_routing`'s callers field is stale.** It states the engine is "NOT called by luci2ota-bin (bin does not construct System1Engine)". Record 7 falsifies that as of the P8 landing. Per this consolidation's discipline the record's text was **not** edited; the staleness is named in record 7's `note` and here. A future consolidation may supersede it with a record whose callers include the binary's engine composition.
- **The Louisiana suite now couples to this registry's size.** `router-capindex --test real_index` hard-codes the pre-consolidation registry state (137 rows) and fails 5 tests against the 281-row file — pre-existing since consolidation 1/2 rewrote the file, unchanged by this consolidation (287 rows will fail it identically). Re-pinning vs fixture-pinning is an operator decision (P8 report §1); this consolidation neither re-pins the test nor apologizes for the registry's growth.
- **P10 (cancellation/leases)** landed in the composition during the campaign (dispatcher `worklease.rs`) but has no independent verification report among this consolidation's inputs; it is **not** registered here. Registering it on the build lane's receipt alone would repeat the error this campaign exists to correct.
- `registry.jsonl.sig` still signs the **pre-consolidation-1** file and does not match the current registry. Re-signing requires the operator-held wsig key and was not attempted (out of scope, as in consolidations 1–2).

## Ladder distribution, before vs after

| Grade | Before (281) | Removed (1) | Added (7) | After (287) |
|---|---|---|---|---|
| DISCOVERED | 31 | 0 | 0 | 31 |
| SPECIFIED | 3 | 1 | 0 | 2 |
| IMPLEMENTED | 58 | 0 | 0 | 58 |
| BUILD-VERIFIED | 0 | 0 | 0 | 0 |
| TEST-VERIFIED | 145 | 0 | 1 | 146 |
| INTEGRATION-VERIFIED | 44 | 0 | 6 | 50 |
| SECURITY-VERIFIED | 0 | 0 | 0 | 0 |
| PERFORMANCE-VERIFIED | 0 | 0 | 0 | 0 |
| OPERATIONALLY-VERIFIED | 0 | 0 | 0 | 0 |
| COMPLETE | 0 | 0 | 0 | 0 |

## Validation

- Output `registry.jsonl`: **287/287 lines re-parse as JSON** after writing; every line is byte-identical to the canonical serialization (sorted keys, compact separators, ensure_ascii).
- **Required fields**: every record carries id, name, owner, ladder, io_in, io_out, hash, prev_hash, source, paths, symbols, tests, callers, last_verified — 0 missing.
- **Hash chain**: recomputed under the file's own convention — `hash` = sha256 hex of the canonical JSON of the record minus its `hash` field; `prev_hash` links each record to its predecessor, head = `GENESIS` — and **verified end-to-end after writing (287/287)**. The same recomputation was run against the pre-merge file first and matched 281/281, confirming the convention before it was applied.
- **Uniqueness**: (name, owner) pairs unique across all 287 records; record ids unique; new ids computed by the workspace stable-id rule (`id` = sha256 hex of canonical JSON of `{"name","owner"}` — the rule was re-verified against all 207 reader records from consolidations 1–2 before use, 207/207 match).
- **Carried-record integrity**: all 280 carried records are identical to the pre-consolidation file in every field except `hash`/`prev_hash` (mechanical diff, 0 content changes).
- **Ordering**: prior records in their previous order (minus the 1 superseded), then the 7 new records in tasking order.
