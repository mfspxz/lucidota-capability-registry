# COVERAGE — what ground the consolidated capability registry actually rests on

Consolidated 2026-12-01 from three estate read passes (agents 1–2 in consolidation 1; agent 3 added in consolidation 2, see the agent 3 section below):

- **Agent 1** — `~/workspace/sun-eater/estate-read/agent1-core-neighborhood.md` (coverage ledger: `agent1-ledger.txt` in the same directory)
- **Agent 2** — `~/workspace/sun-eater/estate-read/agent2-wider-estate.md` (inventory: `agent2-inventory.tsv` in the same directory)
- **Agent 3** — `~/workspace/sun-eater/estate-read/agent3-continuation.md` + four sub-deliverables (inventory: `agent3-inventory.tsv` in the same directory)

**The rule:** an absence claim in `registry.jsonl` is valid ONLY over ground listed below as read. Anything enumerated-but-unread contributes no absence claims, and any capability whose I/O could not be determined from read code is recorded as UNKNOWN with the reason — never as absent, never as resolved.

---

## Agent 1 — core neighborhood

### Read at 100% (with named exceptions)

- **organelles/** — enumerated 360 files excl. .git/target. **.rs: 140/140 READ.** Four files read at signature/type level with all type definitions and public signatures captured verbatim: `ref-contracts-vm/src/vm.rs` (1,194 lines, opcode internals skimmed), `ref-mem0-client/src/lib.rs` (2,300, request-shaping bodies at signature level), `ref-model-call-live/src/lib.rs` (4,381, lane-walk internals at signature level), `ref-cf-storage/src/lib.rs` (2,124, wasm R2 tail + organelle handle tail at signature level); plus `surface-mcp/tests/mcp_stdio.rs` spawn helpers (lines ~14–86, fn-signature level). All I/O in agent 1's records is determined by the struct/trait definitions read verbatim. Non-rs: all root docs and all 24 APPLICATION.md files read/grep-checked. LISTED-NOT-READ (docs/data only; no capability answer depends on them): per-crate README.md files, waves/*/RESULTS.md (13), wreck-five-way *.manifest.json/*.execution.json (10), claim-reconciler.manifest.json, claim-reconciler.execution.json (empty), manifest-json-schema.json, gtfs parity fixtures, .cargo/config.toml, .github/workflows/ci.yml, Cargo.lock files, ref-guards/tests/logic-corpus.json remainder.
- **lucidota-core/** — 12 files, 1,759 LOC rs — READ IN FULL (all).
- **kernel-bench/graphapp/** (the estate's own code) — src READ IN FULL (lib, hlc, util, sha256, journal, backend, engine, classes, selfcorrect, merge at 2,801 lines; bins bench/digest_probe/sc_spike read). tests/ (8 files, 3,717 lines) read at test-name/assertion level — test NAMES are registry evidence; test bodies not verbatim. Top-level docs INDEX/PROGRAMME/VERIFY-A/VERIFY-B/SOURCE-AUDIT read; PLAN.md / RUSTGRAPH-RE.md / GRAPH-AS-APP.md / GRAPH-AS-APP-ARTICLE-TEXT.md / INVENTORY.md listed, not read (programme prose).
- **proof-ledger/** — 62 files, 9,510 LOC — READ with exceptions: rs/src all read; tests durability/rt_spree/wsign_guard_stress/cli_flags/envelope_vectors full; projection tests PARTIAL (test names + assertion shapes via grep). LISTED-NOT-READ: fixtures/*.json, ledger.jsonl variants, signatures/manifest.jsonl, evidence/chain-anchors.jsonl (data), docs/backup-programme-tooling/*.sh (8), SPREE-SUMMARY-PY-A1.md, SPREE-REDTEAM-PY-A2.md. `~/workspace/proof-ledger/pl` is a compiled ELF binary, not source.
- **dispatch-fabric/** — 165 files, 35,772 LOC, 13 crates — READ IN FULL (all 13 crates' src, root + 13 Cargo.tomls, spec, work-order docs; work-order/manifest.json read-struct). LISTED-NOT-READ: evidence/ (data), dogfood/run*/ (data), fabric-dispatch/src/idem.rs.sig (sidecar).
- **sun-eater/convergence/scaffold/** — host-boundary/src/lib.rs (98 LOC) READ; the real host-boundary (924 LOC) lives in the wave-2 tree and was read in full.
- **Composed path (outside the six trees, read in full):** ref-guards (13 src + tests/acceptance.rs + audit_regressions.rs + examples/bench.rs), guardwire (lib, sandbox, main, tests/runner, 10 scenario JSONs), host-boundary lib.rs (924), guardwire-graph COMPLETE (lib.rs, injection.rs, merge.rs, receipts.rs, bin/dispatcher.rs, Cargo.toml), ASSURANCE-REGISTER.md (all 225 rows).

### Census + spot reads only — NOT full-read ground

- **kernel-bench/repos/** — 312,919 LOC of third-party upstream code (FMAG, HVM2, HVM4, RustCompute, RingKernel, RustKernels, graph-as-app): census + spot reads only. Content coverage rests on the estate's own VERIFY-A.md / VERIFY-B.md / SOURCE-AUDIT.md. These are NOT estate capabilities; any claim about repos/ internals beyond those audits is UNKNOWN from this read.

---

## Agent 2 — wider estate

**COVERAGE VERDICT (agent 2's own): the read is NOT complete.** Enumeration reconciliation: full enumeration 233,245 paths; after environment-tree exclusion 161,200 paths; inventory rows 161,200 — enumerated == inventoried. Unique content: 81,918 sha256 among 161,199 paths; 26,491,533 unique-content lines; 51,876,203 lines across all paths; 679 top-level trees. Content was hash-deduped for reading: byte-identical copies are the same source.

### FULL READ (every in-scope source file, line-complete)

| Tree | Files | Notes |
|---|---|---|
| litebox-organelle-host | 23/23 | src 9 files (sandbox.rs 908, syscalls.rs 382, manifest.rs 435, main.rs 560, tarball.rs 441, receipt.rs 244, organelle_impl.rs 164, guest.rs 113, lib.rs 15) + tests incl. hostile/*.c ×10 |
| canon | 17/17 | src/{store,cjson,time,context,api,bm25,deploy,organelle,main,build}.rs + tests + scripts/seed-56.py |
| watchtower | 2/2 | src/main.rs 1,929 + acceptance.py |
| absurd-leadtime | 2/2 | src/lib.rs 686 + tests/leadtime_tests.rs (rest of tree is data/config) |
| evidence-desk-v03 | 7/7 unique | src/{engine,sota,wink,cli}.ts + test/{engine,sota,wink}.test.ts; out/engine-v0.4.ts byte-identical to src/engine.ts (diff-verified) |
| manualforge | 3/3 src+tests | src/main.rs 4,903 lines + tests/gen_organism.rs + tests/cli.rs. **Caveat:** tree was under concurrent edit by wave-3 lanes during the read; figures bind to inventory-time sha256. clauses-eval/worksheet.tsv is data, head-sampled only |
| eventd | main source + 3 scripts | src/main.rs 1,396 FULL + restart.sh + check-disk-free.sh + resource-governor.sh. **Named gap:** backups/pre-patch main.rs DIFFERS from live main.rs and was NOT read in full. test-inx110/ contains state data only. bin/eventd is a binary (excluded) |

### PARTIAL READ (files named, unread ranges named)

| File | Read | Unread |
|---|---|---|
| OPERATION-LOUISIANA/src/crates/luci2ota-runtime/src/router/executor.rs | 1–3,185 (FULL) | — |
| OPERATION-LOUISIANA/src/crates/luci2ota-core/src/gate.rs | 1–2,651 (FULL) | — |
| OPERATION-LOUISIANA/src/crates/luci2ota-core/src/identity.rs | 1–153 (FULL) | — |
| OPERATION-LOUISIANA/src/crates/luci2ota-runtime/src/gate_store.rs | 1–900 (all implementation) | test module ~901–1,691 |
| OPERATION-LOUISIANA/src/crates/luci2ota-core/src/policy.rs | 1–120 | 121–198 (ReadyQueue impl remainder) |
| OPERATION-LOUISIANA/src/crates/router-empirical/src/store.rs | 1–120 (schema + error surface) | 121–1,678 |

### ENUMERATED + INVENTORIED, NOT READ (named by tree)

679 trees total; the following dominate unique LOC and are **unread**: nura-tb300fu (4,372,157 uniq LOC), .local (3,199,453), OPERATION-NEPOTISM (2,136,632), falkordb-prac (1,441,007), go50-lab (1,429,543), organelle (1,275,130 — distinct from agent 1's organelles tree; unread), intendant-src (1,041,463), local-embed (1,003,094), OPERATION-SILK-HAT (947,653), exocortex (867,038), phone-agent (847,156), remote-migrations (767,825), .scratch (733,122), full-send (644,448), research (638,627), operation-ix (388,518), aiagentos-src (217,273), skidzontheblock (173,036), restored (150,339), casework-finish (148,014), full-throttle (140,725), mfspx-ingest-2026-11-27 (125,883), free-compute-fabric (112,592), litebox upstream tree (111,034 — foreign Microsoft LiteBox vendored copy; provenance-labelled, unread), apk-build (101,926), cute-city-wiring (91,273), factory-takeover-2026-11-24 (81,433), polymath-factory (77,967), reticulum-research (74,299), repomix-github-2026-11-20 (72,737), eval (70,575), pt-crypto-dive (70,571), compute (60,963), atop-source (55,425), the remainder of OPERATION-LOUISIANA (~72k of its ~78k canonical Rust lines beyond the 6 files above), and 448 small trees ≤2,000 uniq LOC each (160,972 uniq LOC total). Full per-tree counts: `agent2-inventory.tsv`.

**Addendum (agent 2, post-delivery):** the estate-wide landlock/seccomp keyword index completed after delivery. Landlock candidate set is now closed and exact: litebox-organelle-host (read; probe/name-only), its hash-family duplicate copies, agent 1's ref-guards files, foreign Go toolchain tables — plus two unread estate files: `full-send/wo-200/wo031-fixture/src/main.rs` and `panopticon/round12-append.py`. Seccomp: litebox-organelle-host + duplicates + the foreign litebox tree, plus two unread estate candidates: `filtertest/src/main.rs` and `rust-audit/rs/src/bin/enrich-graphs-rs.rs`. Estate-wide grades for both remain UNKNOWN pending those reads.

### Continuation manifest — agent 2's priority order, verbatim

> The read is incomplete by the numbers in §1: ~26.49M unique LOC enumerated, the FULL READ trees above account for a small fraction. Priority continuation order for whoever resumes: (1) factory trees for Q4/Q8 — `factory-takeover-2026-11-24`, `full-send`, `full-throttle`, `free-compute-fabric`, `polymath-factory`, `compute`; (2) keyword-index candidates — `pouw-mesh/rs/src/property.rs` (Q3), `panopticon/round3-scratch/subcanopy-guard/` (Q7); (3) remainder of OPERATION-LOUISIANA (~72k lines incl. gate_store tests, workflow2.rs, router.rs); (4) `go50-lab`, `operation-ix`, `exocortex`, `dogfood`; (5) the 448 small trees in bulk. Until those are read, the UNKNOWN grades in §2 stand and no estate-wide absence claim from this report is valid beyond its stated coverage.

---

## Agent 3 — continuation pass (added 2026-12-01, consolidation 2)

Source: `~/workspace/sun-eater/estate-read/agent3-continuation.md` plus sub-deliverables `agent3-louisiana.md`, `agent3-fullsend-polymath-throttle.md`, `agent3-fabric-compute.md`, `agent3-factory-takeover.md` in the same directory. Enumeration: `agent3-inventory.tsv` (13,976 in-scope files, hash-deduped). 117 records entered the registry from this pass.

### FULL READ

- **OPERATION-LOUISIANA remainder — 132/132 files, 70,513 lines** under `OPERATION-LOUISIANA/src/crates` (`target/` excluded; 5 generated files under `src/target/debug/build/` named as excluded). Agent 2's three fully-read files (gate.rs, identity.rs, executor.rs) relied on, not re-read; the three partials (gate_store.rs 901–1691, policy.rs 121–198, router-empirical store.rs 121–1678) completed in full. This closes agent 2's Louisiana partial-read gap: its `empirical_intent_observation_store` and `durable_completion_store` records are superseded by agent 3's full-read records.
- **full-send + polymath-factory + full-throttle named scope — 1,205/1,205 source files read in full** (chimney-etl 405/405, wo-200 262/262 except `wo031-fixture/src/main.rs` which the parent read, tools + brief-lint 4/4, waves source 8/8, polymath work-r1 85/85, polymath small subdirs 282/282, full-throttle in-scope 264/264), plus 5,651 bonus-ground source files across other full-send `projects/*`. Named exclusions: full-send `.backup-stage/` + backup/archive subtrees; full-throttle `downloads-lab/`, `sheaf-lab/`, `trufflepig-perf/`, `multiscale-lab/venv/` (foreign/test-corpus). Named unread: root report `.md` files, waves receipt files, data files.
- **Named candidates, parent-read in full:** `pouw-mesh/rs/src/property.rs` + `Cargo.toml` (2/2; the other 12 pouw-mesh source files were outside named scope and remain unread), `filtertest/src/main.rs` + `Cargo.toml`, `full-send/wo-200/wo031-fixture/src/main.rs` + `Cargo.toml` + committed `trace.txt`, `panopticon/round12-append.py`, `rust-audit/rs/src/bin/enrich-graphs-rs.rs`, `panopticon/round3-scratch/subcanopy-guard/` (src 8/8, bench 6/6, scripts 1/1 in full; tests 2/8 full-body, 6/8 at test-name index — foreign AGPL-3.0 clone, provenance-labelled).

### TIERED READ (partial ground — grades resting on it are annotated in-record)

- **free-compute-fabric + compute — TIERED.** 832 in-scope files / 174,695 lines enumerated, zero byte-identical duplicates. **Tier A: 18 files / 5,903 lines read in full** (capability-defining core of compute/ + fabric's write_guard + one attack script). **Tier A−: named substantial partials** (`compute/pipeline/driver.py` ranges, `allocate.py` 1–775 of 1,066, `worker.py`, `burn.py`, `cas_claim_proof.py`/`errors.py` heads+tails). **Tier B: the remaining 796 files at signature/docstring + def/class index + targeted greps — bodies NOT line-read.** Q4/Q8 verdicts for these trees rest on Tier A + A− + the 832-file vocabulary grep; a differently-named mechanism in a Tier B body is the named residual risk. The 21 INTEGRATION-VERIFIED records from this sub-read carry the tier caveat in their `source` field.
- **factory-takeover-2026-11-24 — TIERED.** 5,879 files / 1,511,972 lines enumerated (3,675 distinct contents); exclusions 4,660 files named by class (`scratch-w45-46/` extractions, `shared-target/` build output, one Vite bundle). **Read ground: 1,219 files / 279,027 lines. Tier A: 322 files / 32,167 lines full traversal.** Tier B: named large files read in full or large verbatim sections with complete symbol/schema extraction. **Tier C — NOT read in full, named by group in `agent3-factory-takeover.md` (~200k lines):** gis-ws crates other than pt-absurd workflow, scratch-A/A2, scratch-E2 `lib-*` crates, scratch-B2 + E2 remainder, rfc-omega-002 candidates B–E2 mains, evidence-w23-24 Proof Ledger modules beyond main.rs head, scratch-repair Mneme crate bodies, stage164 router bodies, scratch-w55-56 author_*.py family, scratch-pass13 litebox copy, evidence misc. Q4/Q8 keyword searches were run over all remaining ground including Tier C.

### Estate-wide closures recorded by this pass

- **Landlock: exactly ONE implementation in the estate** — `full-send/wo-200/wo031-fixture/src/main.rs` (real ruleset via raw syscalls 444/445/446, runtime-proven by its committed `trace.txt` PASS run; registry record INTEGRATION-VERIFIED). Every other candidate in agent 2's closed keyword index is probe/name-only, an ingested text mention, a byte-family duplicate, or foreign. This closes the UNKNOWN left open in agent 2's addendum above.
- **Seccomp: exactly TWO implementations** — litebox-organelle-host `sandbox.rs::apply_seccomp_filter` (agent 2, TEST-VERIFIED) and `filtertest/src/main.rs` (agent 3, IMPLEMENTED). `enrich-graphs-rs.rs`'s only seccomp occurrence is a task-label string in graph data.
- **proptest: FOUND** — `pouw-mesh/rs/src/property.rs` (six property tests, proptest 1.11.0). Agent 2's Q3 UNKNOWN for this candidate is resolved. Estate fuzzing (cargo-fuzz/libfuzzer targets) remains NOT FOUND on read ground.
- **SBOM generation: NOT FOUND over all ground read by agents 1–3.** Agent 2's Q7 candidate (subcanopy-guard) is a content-provenance scanner, not an SBOM tool; no `sbom`/`cyclonedx` anywhere in its sources. Residual UNKNOWN only over agent 2's still-unread trees (go50-lab, operation-ix, exocortex, dogfood, 448 small trees).
- **Q4 (durable job store) ANSWERED:** ref-lease-queue (organelles, agent 1's record) is the **only complete** durable job store with atomic claim + lease + fencing + heartbeat; agent 3 confirmed its copies on continuation ground (orl1-bench-work byte-identical; krampus-chimney/verify-orl1 rustfmt-only differences; indy-reads has none). The Exchange store (factory-takeover stage164 rollback copy) is partial — atomic claim + leases + zombie sweep but **no fencing, no heartbeat/renewal, and it cannot run as shipped** (`./envelope.js` import missing). compute/ holds three partial mechanisms (CAS claim without lease/fencing enforcement, run-directory claim, TTL quota reservations). Louisiana has none (full 132-file read confirms agent 2).
- **Q8 (cancellation / progress signals) ANSWERED:** cancellation authorization FOUND exactly once — pt-absurd `CancelTx`, recovery-key-only, over spend intents, **not jobs**. A typed progress-signal protocol is **NOT FOUND** anywhere on continuation ground; only terminal outcomes, untyped checkpoints, and state labels exist.

---

## What this means for registry.jsonl

- The 209 reader records (92 from agents 1–2, 117 from agent 3) rest on the read ground above and carry exact typed I/O as declared in the code that was read — with the tier bounds named for the fabric/compute and factory-takeover ground.
- The 74 carried-over prior-registry records rest on NO new read ground. They are prior claims, preserved verbatim under each record's `legacy` field, with `io_in`/`io_out` set to UNKNOWN and the reason stated. Several of their source trees (pt-* crates, palantour, little-people) sit inside agent 2's enumerated-but-unread mass — their absence from the reader records is a coverage fact, not a finding that they do not exist.
- No estate-wide absence claim of any kind is licensed by this registry beyond the read ground named above — with the closures now earned: Landlock (exactly one), seccomp (exactly two), and SBOM generation (NOT FOUND) hold over all ground read by agents 1–3, because they rest on agent 2's closed estate-wide keyword index with every estate candidate read in full.
