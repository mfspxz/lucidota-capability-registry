# CONSOLIDATION REPORT 4 — P10 + Arcade C1–C6 registration, audit-evidence consolidation, 2026-12-01

Inputs: prior `registry.jsonl` (287 records, post-consolidation-3); the Sun Eater campaign evidence in `~/workspace/sun-eater/integration/` — `P10-CANCELLATION-LEASES-RECEIPT.md`, `suneater-p10-audit-report.md`, `P1-MANUAL-POLICY-RECEIPT.md`, `P1B-PREDICATE-WIRING-RECEIPT.md`, `suneater-p1-audit-report.md`, `ARCADE-C1-C6-RECEIPT.md`, `ARCADE-C4-EVAL-SPEC.md`.
Output: `registry.jsonl` (rewritten, hash-chained, 295 records), this report.
Pre-consolidation-4 registry preserved byte-identical at **`registry-pre-consolidation4-2026-12-01.jsonl`**, sha256 **`e28effbdde3ad7d36e78fc0f84892fa2de2074c0e407950176ce8c83639726f7`** (verified with `cmp` before the merge; identical to the hash consolidation 3 reported for its output file, confirming no drift since). The rewritten registry's sha256 is `af41eaab498a646b2ca92e158eb1d9bc6fa5d3999527f80dbf47826e0a4f6530`.

## Why this consolidation exists

Consolidation 3 closed with three explicit deferrals: P10 was landed but deliberately **not** registered ("Registering it on the build lane's receipt alone would repeat the error this campaign exists to correct"); a PRAXIS-lane flag claimed a live contradiction between a registry record and P4's checkpoints; and the campaign review named "P1/P10 audit evidence not consolidated" as a High deficiency. Since then, independent audits of P1 and P10 have landed, and the Arcade C1–C6 lane has delivered its receipt. This consolidation registers exactly what that evidence supports, consolidates the audit evidence, and disposes of the checkpoint flag — on inspection, below.

## Totals and reconciliation arithmetic

| | Count |
|---|---|
| Registry records in | 287 |
| Prior records superseded (removed) | 0 |
| Prior records annotated in `source` (grades and all other fields untouched) | 2 |
| New records added | 8 |
| **Records out** | **295** (= 287 − 0 + 8) |

Cross-check by content: 285 carried records verified field-for-field identical to the pre-consolidation file in every field except `hash`/`prev_hash` (recomputed for the chain, as in consolidations 1–3); 2 carried records differ additionally in `source` by exactly the appended consolidation-4 annotation (see "Audit-evidence consolidation"); the 8 new records are appended in tasking order. No existing record's grade was altered. **No supersession was required by this consolidation** — the one candidate case is disposed of in the next section.

## The ae17564 checkpoint contradiction — already reconciled by consolidation 3; verified, no action taken

The PRAXIS founding lane flagged a contradiction: registry entry `ae17564af8d8…` ("PL signed checkpoints — DO NOT EXIST", SPECIFIED) versus Sun Eater P4's implemented and proved authenticated checkpoints, and the campaign review repeated it. Inspection of the current registry shows the flag is **stale**: consolidation 3 (registry rewritten 2026-12-01 11:40Z, after the PRAXIS lane's inventory pass) already performed this exact supersession through the documented path —

- `ae17564af8d8e439b1e386d4a4a886604452a69425572753a140c0bb5b315a46` does **not** appear in the current registry (verified by full-file scan in this consolidation);
- its successor, "Authenticated checkpoints (Ed25519 checkpoint v2 + independent verification from public material)", id `0851763a5e1b…`, owner `proof-ledger`, INTEGRATION-VERIFIED, carries `supersedes: [ae17564af8d8…]` and a `prior_registry` pointer (id, name, owner, ladder, source) to the removed record;
- the superseded record's text survives in the pre-consolidation-3 backup and in CONSOLIDATION-REPORT-3.md's supersession table, which states the grade relation plainly (SPECIFIED → INTEGRATION-VERIFIED; "the prior record's central claim is falsified, and the supersession says so").

Neither side was silently edited then, and nothing is edited now. This consolidation records the verification so the flag does not propagate into a fifth report as an open item. (One wording note, recorded not acted on: the P4 build receipt describes the checkpoint authentication it first landed as host-key HMAC, while consolidation 3's record — written from the later `suneater-p4-checkpoints-report.md` — names Ed25519 checkpoint v2. Reconciling that wording is a claim about the P4 evidence chain, not a registry-mechanics question; it is flagged here for whoever next audits P4, and this consolidation changes neither text.)

## Records added (8)

| # | Record (owner) | Grade | One-line evidence |
|---|---|---|---|
| 1 | Executable manual policy (generated-manual clause set compiled + digest-pinned; dispatcher predicate enforcement) — `guardwire-graph`, id `6da1085a9e81…` | INTEGRATION-VERIFIED | `suneater-p1-audit-report.md`: independent digest recomputation reproduces the production pin `b0094808…af8ba` (11 constraints); kernel predicate checks 0 failures; audit-rebuilt production dispatcher denies planted-grant (K009) and clause_set-less packet (K004) by constraint ID, PL-receipted; ClauseSetMismatch denied in both directions; baseline OVERALL PASS |
| 2 | Durable work leases + governed cancellation (workrun/cancel seam) — `guardwire-graph`, id `e79731386c68…` | INTEGRATION-VERIFIED | `suneater-p10-audit-report.md`: full source read + the lane's proof suite re-run from a wiped state in auditor-owned scratch, ALL PASS (cooperative cancel, stubborn kill, crash reclaim with effect exactly once, stale-holder fencing); ref-lease-queue 23/23, guardwire-graph 65/65 on audit re-runs |
| 3 | Typed tool errors (ErrorKind contract + ToolError) — `guardwire-graph`, id `4dca648346ef…` | TEST-VERIFIED | `ARCADE-C1-C6-RECEIPT.md` §C1: 13 unit tests in `toolerr::tests` (wire-name roundtrip over all 21 kinds, leak policy with planted secrets, governed-denial terminality); wired into the production dispatcher's denial reports by the build lane |
| 4 | Provider error adapter tables — `guardwire-graph`, id `23df5cf231a8…` | TEST-VERIFIED | §C2: 6 unit tests (status table, rate-limit-403 detection, Retry-After parsing, provider normalization, microsoft 503 quota case); consumed by the C1 type; no live provider call site (named deficiency, in-record) |
| 5 | Tool requirements + behavior annotation layer — `organelles/organelle-manifest`, id `1d7c971802cf…` | TEST-VERIFIED | §C3: organelle-manifest 22/22 (+3 annotation tests), surface-mcp 19+6 (+1 surfacing test); fail-closed `validate_annotations`; `_meta` surfaces only when identity binding + validation pass |
| 6 | Eval scoring framework — `sun-eater/arcade-c4`, id `b169f9180fac…` | SPECIFIED | `ARCADE-C4-EVAL-SPEC.md`: no existing eval surface exists to extend (searched; none found), so the specification is the deliverable, with five acceptance criteria for a future lane and the hard non-goal that an eval score is never ladder evidence |
| 7 | CATE hook contract (Access/Pre/Post, per-hook failure_mode as policy data) — `guardwire-graph`, id `92a90439db84…` | TEST-VERIFIED | §C5: 7 unit tests in `hooks::tests`; build-lane production-path proof (7 cases on the release dispatcher + separate-process verify PASS); production posture refuses an unstated failure mode at config load |
| 8 | Versioned tool identity (ToolIdentity + host registration pinning) — `organelles/organelle-manifest`, id `78a88b02141c…` | TEST-VERIFIED | §C6: organelle-manifest 22/22 (+2 identity tests), organelle-host 88+28 (+1 registration-gate test: wrong digest refuses, tool absent afterwards); digest derived from canonical manifest JSON, never stored |

## Audit-evidence consolidation (the review's High deficiency, discharged)

The P1 and P10 independent audit reports existed only as files in the integration directory; no registry record cited them. They are now consolidated in the established formats:

- **As the evidence base of the new records.** Records 1–2 above carry the landing receipts *and* the audit reports in `source`, with the audits' reproductions itemized in `tests` — the audits, not the build receipts alone, are what carry both grades to INTEGRATION-VERIFIED.
- **As consolidation-2-style `source` annotations on the two existing records the audits most directly re-verified** (the consolidation-2 mechanism: caveat/evidence appended to `source`, grades untouched, nothing else altered):
  - Decision kernel (`6c3fd085952a…`, `organelles/ref-guards`): annotated with the P1 audit's kernel-side exercise — predicate evaluator and `verify_pinned` against the production compiled clause set, 0 failures, ClauseSetMismatch in both directions.
  - Lease queue (`c98004e5f636…`, `organelles/ref-lease-queue`): annotated with the P10 audit's 23/23 suite re-run and its end-to-end reproduction of the queue's fencing through the worklease composition.

No other existing record was annotated: the audits' remaining subjects are the new records themselves, and annotating further records would dilute the mechanism past what the evidence designates.

## Grade reasoning

- **P1 and P10 at INTEGRATION-VERIFIED** — the consolidation-3 standard, now met: each is exercised through the production entry point (the dispatcher binary) with independent verification reproduced by a lane other than the one that built it (the two audit reports). Both records' `ladder_note`s carry the audits' own scope limits verbatim in substance: P10's grade covers the workrun/cancel seam only (the `run` seams remain unleased; E09 is **not** closed at register level; A08 untouched); P1's grade does not extend to the manual's signature (the regenerated manual is UNSIGNED — a named High deficiency) or to the 162 uncompiled clauses.
- **Arcade C1/C2/C3/C5/C6 capped at TEST-VERIFIED.** The evidence is the build lane's own receipt: unit suites (all passing, counts in-record) plus, for C1/C5, a production-binary proof harness run by the same lane. That is precisely the evidence posture consolidation 3 refused to register P10 on before its audit; the consistent treatment is registration at the grade the evidence supports, with the cap and its reason stated in each record's `ladder_note`. An independent Arcade audit, if run, is the path to INTEGRATION-VERIFIED for C1/C5; C2 additionally needs a live call site, C3 an enforcement surface, C6 a config-declared pin path — all named in-record as deficiencies, none smoothed over.
- **C4 at SPECIFIED.** Nothing is built; the record's I/O is marked "declared (spec)" following the registry's existing SPECIFIED convention (cf. `clause_extraction_cli`), and its `ladder_note` carries the spec's hard non-goal: an eval score is never verification-ladder evidence.
- **Nothing above INTEGRATION-VERIFIED**, as before: nothing in this campaign has sustained unattended operation, and no security- or performance-specific verification campaign has run. SECURITY-VERIFIED, PERFORMANCE-VERIFIED, OPERATIONALLY-VERIFIED and COMPLETE remain at zero, deliberately.

## Flags recorded, not acted on

- **Registry signing remains stale and operator-held (High).** `registry.jsonl.sig` still signs the **pre-consolidation-1** file and does not match the current registry — as flagged in consolidations 1, 2 and 3. Re-signing requires the operator's wsig key. **It was not attempted in this consolidation and must not be attempted by any lane**; the deficiency is restated here so it stays visible on the current record set, not inherited silently from prior reports.
- **Production manual unsigned (High).** The P1 record's grade covers compilation, pinning and enforcement of the clause set; the regenerated MANUAL.md itself carries no `MANUAL.md.sig` (both P1 receipts and the audit state signing was not attempted — operator-held wsig key). Unchanged by this consolidation.
- **Baseline pin drift found by the P10 audit** (`run-baseline.sh` pinning guardwire_graph at exactly 45 tests against a 65-test tree): the P1 audit and the Arcade receipt both record the harness in the current tree reading 65 with the measured count matching it exactly, i.e. the pin was updated by the tree's own lanes after the P10 audit. Recorded here as resolved-by-others; this consolidation neither edited the harness nor re-ran it.
- **Registry-size-coupled tests remain brittle (Medium, carried from consolidation 3).** The Louisiana `router-capindex --test real_index` hard-codes a pre-consolidation registry state and fails against the grown file; at 295 records it will fail identically. Re-pinning vs fixture-pinning remains an operator decision; this consolidation does not re-pin it.
- `system1_engine_intake_routing`'s stale `callers` field (flagged in consolidation 3) is unchanged: still named, still not edited — its correction belongs to a consolidation whose inputs include a fresh read of that surface.

## Ladder distribution, before vs after

| Grade | Before (287) | Annotated (2) | Added (8) | After (295) |
|---|---|---|---|---|
| DISCOVERED | 31 | 0 | 0 | 31 |
| SPECIFIED | 2 | 0 | 1 | 3 |
| IMPLEMENTED | 58 | 0 | 0 | 58 |
| BUILD-VERIFIED | 0 | 0 | 0 | 0 |
| TEST-VERIFIED | 146 | 0 | 5 | 151 |
| INTEGRATION-VERIFIED | 50 | 0 | 2 | 52 |
| SECURITY-VERIFIED | 0 | 0 | 0 | 0 |
| PERFORMANCE-VERIFIED | 0 | 0 | 0 | 0 |
| OPERATIONALLY-VERIFIED | 0 | 0 | 0 | 0 |
| COMPLETE | 0 | 0 | 0 | 0 |

TEST-VERIFIED or higher: **196/287 (68.3%) before → 203/295 (68.8%) after**. INTEGRATION-VERIFIED: 50 (17.4%) → **52 (17.6%)**.

## Validation

- Output `registry.jsonl`: **295/295 lines re-parse as JSON** after writing; every line is byte-identical to the canonical serialization (sorted keys, compact separators, ensure_ascii).
- **Required fields**: every record carries id, name, owner, ladder, io_in, io_out, hash, prev_hash, source, paths, symbols, tests, callers, last_verified — 0 missing. (Presence is the established convention: legacy carried records may hold null values — e.g. `capreg-serve`'s `last_verified: null` from consolidation 1's carry-over — and carried records are not edited. This consolidation's first merge run asserted non-null, halted on that record **before writing anything** — the file's sha256 was confirmed unchanged — and the assertion was corrected to the file's own convention. All 8 new records carry non-empty values in every required field.)
- **Hash chain**: recomputed under the file's own convention — `hash` = sha256 hex of the canonical JSON of the record minus its `hash` field; `prev_hash` links each record to its predecessor, head = `GENESIS` — and **verified end-to-end after writing (295/295)**. The same recomputation was run against the pre-merge file first and matched 287/287, confirming the convention before it was applied.
- **Uniqueness**: (name, owner) pairs unique across all 295 records; record ids unique; new ids computed by the workspace stable-id rule (`id` = sha256 hex of canonical JSON of `{"name","owner"}` — re-verified against the current file's records before use).
- **Carried-record integrity**: 285 carried records identical to the pre-consolidation file in every field except `hash`/`prev_hash`; the 2 annotated records differ additionally only by the appended `source` annotation (mechanical diff, verified in the merge).
- **Ordering**: prior records in their previous order (none removed), then the 8 new records in tasking order (P10-era records first per the tasking: P1 policy, P10 workrun/cancel, then Arcade C1, C2, C3, C4, C5, C6).
- **No git operations, no deletions**: the pre-consolidation backup is preserved alongside the prior three; the merge script (`.consolidation4-merge.py`) is left in place as a working artifact, per the consolidation-2 precedent for `.a3-records.tmp.json`.
