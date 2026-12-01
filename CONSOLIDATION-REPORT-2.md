# CONSOLIDATION REPORT 2 — capability registry merge of the agent-3 continuation pass, 2026-12-01

Inputs: `~/workspace/sun-eater/estate-read/agent3-continuation.md` (117 records: 6 parent-read + 111 incorporated from the four sub-deliverables), prior `registry.jsonl` (166 records, post-consolidation-1).
Outputs: `registry.jsonl` (rewritten, hash-chained, 281 records), `COVERAGE.md` (agent-3 section added), this report.
Pre-consolidation-2 registry preserved byte-identical at **`registry-pre-consolidation2-2026-12-01.jsonl`**, sha256 **`6e847083d558a47bdda261f0f7eca63217b1900c45371f23aa8cbe5efd28ed3d`** (verified with `cmp` before the merge; the rewritten registry's sha256 is `bd78bb7106e191af1ef1c2550d83ec83f874cc203ca74cdbf56a7e0033bafcde`).

## Totals and reconciliation arithmetic

| | Count |
|---|---|
| Registry records in | 166 |
| Agent-3 records in | 117 (all located in the two `jsonl` fences of `agent3-continuation.md`; all 117 parse as JSON; all carry name/owner and every required field) |
| — parent-read records (`source: agent3-continuation (parent read)`) | 6 |
| — from `agent3-louisiana.md` | 25 |
| — from `agent3-fullsend-polymath-throttle.md` | 23 |
| — from `agent3-fabric-compute.md` | 43 |
| — from `agent3-factory-takeover.md` | 20 |
| Prior records superseded by agent-3 records (removed, named below) | 2 |
| Agent-3 records that are new (no prior counterpart) | 115 |
| **Records out** | **281** (= 166 − 2 + 117) |

Cross-check by `source` in the output file: carried-over prior-registry 74 + a1-estate-read 66 + a2-estate-read 24 (26 − 2 superseded) + agent-3 sources 117 (6 + 25 + 23 + 43 + 20) = 281. ✓

Sub-deliverable reconciliation: the records in each sub-deliverable's own `jsonl` fences parse to exactly 25 + 23 + 43 + 20 = 111, matching the incorporated counts one-for-one (an earlier raw line count of 24 `{`-initial lines in the fullsend file includes one non-record line; parseable records are 23, as incorporated). No record was dropped, and no record exists in a sub-deliverable that is missing from the continuation set.

No reader grade was upgraded or downgraded by this consolidation; no reader UNKNOWN was resolved. Every agent-3 ladder grade is carried verbatim.

## Supersessions (2, both designated by agent 3 itself)

Agent 3's §(d) determinations designate exactly two of its records as the successors of existing registry records. Both are Louisiana stores that agent 2 had read only partially; agent 3 read them in full. The owner strings differ only by agent 2's `OPERATION-LOUISIANA / ` prefix — the paths name the same files (`crates/router-empirical/src/store.rs`, `crates/luci2ota-runtime/src/gate_store.rs` under `OPERATION-LOUISIANA/src`). Each superseding record carries `supersedes: [prior id]` and a `prior_registry` pointer (id, name, owner, ladder, source); the superseded records do not appear in the output.

| Superseded (agent 2, removed) | Superseding (agent 3) | Grade relation |
|---|---|---|
| `empirical_intent_observation_store`, id `a0d2d9f94c5929ef38e0fdcbdc14d293736fc14cd576425ad980d0822ab21b23`, owner `OPERATION-LOUISIANA / router-empirical`, IMPLEMENTED | same name, owner `router-empirical`, TEST-VERIFIED | **differs — see the contradiction note below** |
| `durable_completion_store`, id `055835ace2f49fd460b9830bb0858d59b1a83303dddcaaea207af321a08c22b6`, owner `OPERATION-LOUISIANA / luci2ota-runtime`, TEST-VERIFIED | same name, owner `luci2ota-runtime`, TEST-VERIFIED | same grade; agent 3's "no change" determination is accurate |

Agent 3's remaining determinations required no registry action and were confirmed as stated: ref-lease-queue CONFIRMED at TEST-VERIFIED (no new record; variant-copy evidence only), `seccomp_deny_by_default_filter` unchanged (filtertest enters as a second, distinct record), Landlock had no prior record (wo031-fixture enters new).

### Contradiction in the inputs, recorded not smoothed over

Agent 3 labels the `empirical_intent_observation_store` supersession "NO CHANGE — UPGRADE EVIDENCE ONLY" (in the record's own `grade_change` field, preserved verbatim), and the continuation prose calls it a "full-read confirmation of agent 2's partial-read grade." The grades as delivered do not support "no change": agent 2 graded the capability **IMPLEMENTED** (original wording: "IMPLEMENTED (partial read)", normalized to IMPLEMENTED in consolidation 1), and agent 3's record grades it **TEST-VERIFIED**. The capability characterization *is* confirmed (record store, no claim/lease/fence/heartbeat semantics — now over the full 1,678 lines instead of the 120-line schema head, and with 28 store tests agent 2 had not inspected). But the ladder value changed between the two reader records. This consolidation changed neither grade: the agent-3 record enters at its own delivered grade, the delta is visible in-record via `prior_registry[0].ladder = IMPLEMENTED`, and the "no change" label is flagged here as inaccurate as a grade statement.

## The vendored-graphapp determination (rule: resolve explicitly)

**Determination: DISTINCT CODE — both record sets kept, nothing folded.**

Agent 3's Louisiana set contains three graphapp records (owner `graphapp`, paths under `OPERATION-LOUISIANA/src/crates/graphapp/`): `graphapp_adaptive_runtime_and_actor_engine` (INTEGRATION-VERIFIED), `graphapp_graph_kernels_focal_anytime_dzig` (TEST-VERIFIED), `graphapp_merge_and_permission_grants` (TEST-VERIFIED). Agent 1's five records (owner `kernel-bench/graphapp`) describe `~/workspace/kernel-bench/graphapp`. Evidence, from sha256 + line counts over the ten module names the two trees share:

- **5 of 10 shared modules are byte-identical**: `hlc.rs` (104), `journal.rs` (219), `selfcorrect.rs` (591), `sha256.rs` (131), `util.rs` (42) — same lineage, a vendored copy.
- **5 of 10 differ**: `backend.rs` 204 → 415 lines, `engine.rs` 426 → 474, `classes.rs` 427 → 430, `lib.rs` 65 → 104, `merge.rs` 2,801 → 2,583.
- **The Louisiana copy carries ~6,908 lines in 9 modules that do not exist in kernel-bench/graphapp at all**: `runtime.rs` (545), `kernels.rs` (504), `focal.rs` (1,533), `anytime.rs` (1,890), `dzig.rs` (525), `commitment.rs` (708), `veil.rs` (314), `evidence.rs` (293), `csr.rs` (596) — plus different bins (`research_bench`, `spec0005_bench` vs `digest_probe`, `sc_spike`).
- The capabilities agent 3 records (AdaptiveGraphRuntime, the focal/anytime/dzig kernels) **do not exist in the kernel-bench copy**; its callers are Louisiana-side (`luci2ota-bin`), not the kernel-bench/graphapp consumers agent 1 recorded. Even the one thematically overlapping pair — agent 3's merge record vs agent 1's Governor records — rests on different code (merge.rs differs) and different evidence (agent 3: "graphapp tests only on this ground (no bin/runtime caller found)", TEST-VERIFIED; agent 1: INTEGRATION-VERIFIED on the canonical tree).

The Louisiana graphapp is a divergent vendored fork: shared ancestry, materially different code and different capabilities. Folding it into agent 1's records would misattribute Louisiana-only capabilities to the canonical tree and vice versa. Both sets stand; this determination and its evidence are the record of why.

## Annotated records (21) — coverage caveat added to `source`, grades untouched

Per the consolidation instructions, every agent-3 fabric/compute record graded INTEGRATION-VERIFIED (all carry `source: agent3-fabric-compute.md`) was annotated in its `source` field — no grade changed — with: *"[consolidation-2 annotation: INTEGRATION-VERIFIED grade rests on Tier A/A− partial ground (Tier A: 18 files read in full; Tier A−: named partial reads; remaining 796 files at signature/grep level only) — see COVERAGE.md]"*. The 21 records:

1. Deterministic lexicographic compute router with replayable decision receipts
2. Compute governor (allocation authority over the router)
3. Source registry with evidence-gated measured capabilities + hard-constraint feasibility filter
4. Scarce-budget enforcer + quota burn policy
5. Hash-chained append-only log integrity + snapshot sealing + receipt binding
6. Universal execution ledger with identity gate + receipt-envelope emission
7. Dispatch supervision protocol (supervised async handoff with deadlines)
8. Consistent corrupt/missing/partial input-file policy
9. War-room prompt packer for scarce Ultra calls
10. Provider adapters (describe/register/execute per source)
11. Pipeline feature flags + global kill switch
12. Tiered quota allocator with TTL reservations, idempotency, fairness caps, kill-and-replay log
13. Work-order structural parser (plain text -> lucidota-sched/1#typed-work-order)
14. Deterministic partition/group of goals into T3 units and T2 bundles
15. Worker runtime: tier envelopes + supervised single-unit execution with sealed attempt receipts
16. Pipeline driver CLI (dry-run / shadow / live batch-compile pipeline)
17. Deterministic tier check ops (PIPE-007)
18. Fixed per-class retry policy + dead-letter
19. Shadow plan builder + divergence comparator (PIPE-010)
20. Prompt registry: content-addressed distribution, never authoring (PIPE-001)
21. Guarded JSON dump for research state files (write-guard)

## Ladder distribution, before vs after

| Grade | Before (166) | Agent-3 in (117) | Removed (2) | After (281) |
|---|---|---|---|---|
| DISCOVERED | 28 | 3 | 0 | 31 |
| SPECIFIED | 3 | 0 | 0 | 3 |
| IMPLEMENTED | 27 | 32 | 1 | 58 |
| BUILD-VERIFIED | 0 | 0 | 0 | 0 |
| TEST-VERIFIED | 94 | 52 | 1 | 145 |
| INTEGRATION-VERIFIED | 14 | 30 | 0 | 44 |
| SECURITY-VERIFIED | 0 | 0 | 0 | 0 |
| PERFORMANCE-VERIFIED | 0 | 0 | 0 | 0 |
| OPERATIONALLY-VERIFIED | 0 | 0 | 0 | 0 |
| COMPLETE | 0 | 0 | 0 | 0 |

(Grades with no row movement — BUILD/SECURITY/PERFORMANCE/OPERATIONALLY-VERIFIED and COMPLETE — remain at zero, as before.)

## Format normalization (content preserved verbatim)

63 agent-3 records (the fabric-compute and factory-takeover sets) delivered `tests` as a single string; the registry convention is a list. Each such string was wrapped into a single-element list, text unchanged. No other field was reformatted. Agent-3 records also gained the registry-standard `id` (= sha256 hex of canonical JSON of `{"name","owner"}`, the workspace stable-id rule) and `last_verified: "2026-12-01"`, matching consolidation 1's treatment of reader records.

## Validation

- Output `registry.jsonl`: **281/281 lines re-parse as JSON** after writing.
- **Required fields**: every record carries id, name, owner, ladder, io_in, io_out, hash, prev_hash, source, paths, symbols, tests, callers, last_verified — 0 missing.
- **Hash chain**: recomputed under the file's own convention — `hash` = sha256 hex of the canonical JSON (sorted keys, compact separators) of the record minus its `hash` field; `prev_hash` links each record to its predecessor, head = `GENESIS` — and **verified end-to-end after writing**. (The same recomputation was run against the pre-merge file first and matched, confirming the convention before it was applied.)
- **Uniqueness**: (name, owner) pairs unique across all 281 records; record ids unique; the two superseding records' computed ids collide with nothing.
- **Ordering**: prior records in their previous order (minus the 2 superseded), then the 117 agent-3 records in continuation order (6 parent, then louisiana 25, fullsend 23, fabric-compute 43, factory-takeover 20).
- `registry.jsonl.sig` still signs the **pre-consolidation-1** file and does not match the current registry. Re-signing requires the operator-held wsig key and was not attempted (out of scope).

## Notes

- COVERAGE.md gained the agent-3 section: Louisiana 132/132 full; full-send/polymath/full-throttle named scope 1,205/1,205; fabric/compute and factory-takeover tier bounds as read; and the estate-wide closures (Landlock exactly one implementation — wo031-fixture, INTEGRATION-VERIFIED; seccomp exactly two; proptest FOUND at pouw-mesh; SBOM generation NOT FOUND over agents 1–3 ground; Q4 and Q8 answered as recorded there).
- A scratch extraction file, `.a3-records.tmp.json`, was created in this directory during the merge and left in place (no files were deleted in this consolidation, per instructions); it is a working artifact, not a registry input.
