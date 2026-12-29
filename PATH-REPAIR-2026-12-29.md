# Registry path-rot repair — 2026-12-29

## Diagnosis (reproduced)
- Registry: 354 records / 354 ids. Path entries: 793.
- 271 entries resolved under NEITHER base (`~/workspace`, `~/workspace/organelles`):
  265 unique, across 102 records. Causes: owner-repo-relative paths
  (proof-ledger `rs/...`, kernel-bench/graphapp `src/...`, factory-takeover
  `evidence-*/...`), annotation suffixes (`path (note)`), directory/glob/brace/
  range/compound entries, renamed modules (ref-contracts-vm `src/contracts_vm/`),
  and a Louisiana-family set with no canonical live tree.
- 74 records had `paths: []` (all inside the signed 296).
- Remaining entries were mixed-base: 368 organelles-relative vs workspace-relative.

## Repair (append-only, no in-place edits)
Originals preserved in chain; signed 296 untouched. Same-id superseding records
appended (serve /list keeps last per id, so current view stays 354 ids):
- 102 neither-base rows: 227/271 entries resolved to verified existing
  workspace-relative paths; 44 unresolved kept verbatim + flagged in
  `path_repair.unresolved` (NOT pointed at audit/sprint/gate4 copies).
- 74 no-path rows classified in `path_repair.classification`:
  located-local 10, pack-only-span-located 14 (paths filled, existence-verified),
  pathless-external 37, pathless-retired 7, pathless-not-yet-existent 2,
  pathless-pack-only 2, pathless-unknown-local 2 (Drive CM bundle rows 94/96).
- 107 rows base-normalized organelles-relative -> workspace-relative.
- Total appended: 283. Chain: 354 -> 637 records.
- `src/bin/serve.rs`: canonical JSON now ASCII-escapes like `src/main.rs`
  (py_escape). Before: socket /audit chain_ok=false (hash mismatch on
  non-ASCII records). After: chain_ok=true.

## Unresolved 44 (UNKNOWN, not laundered)
- Louisiana-family crates (luci2ota-runtime/layer2/bin, router-core/empirical/
  compose, graphapp runtime/csr/kernels/...): canonical tree
  `OPERATION-LOUISIANA/src/crates/*` is empty husks; surviving copies live in
  audit/sprint/gate4/d3 trees only. Candidates recorded in repair workspace
  `resolved.json`/`locate.json`; registry not pointed at a copy.
- ontology validator modules graph/matching/pattern/project/store.rs: crate
  located at `full-throttle/ontology/validator-rs/` (src/lib.rs+main.rs only);
  named module files do not exist anywhere found. Equivalence UNKNOWN.
- Coverage caveat: file index was 1,532,573 entries from a timed-out
  `rg --files` pass (110s cap) — absence claims are bounded by that coverage
  plus targeted owner-dir checks, not estate-wide proof.

## Verification (invoked)
- `cargo test`: 4 unit + 1 wire e2e (row97) green.
- `capreg audit`: chain_ok=true, 637 records.
- capreg-serve restarted via serve-restart.sh; socket /health ok,
  /audit chain_ok=true (was false), /list current view = 354 records/354 ids,
  1,452 path entries, 1,408 exist workspace-relative, 44 missing = exactly the
  flagged unresolved set; 50 no-path remain, all classified pathless.
- Claimed-but-missing paths in appended records: 0 (checked pre-append).

## Holds
- Re-signing: registry.jsonl.sig predates this repair; custody Zack. HOLD.
- Zip counts: HOLD — no zip produced or counted in this wave.
- Push: not pushed in this wave.
