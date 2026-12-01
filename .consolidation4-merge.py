#!/usr/bin/env python3
"""Consolidation 4 merge — follows consolidations 1-3 conventions exactly.
Canonical JSON: sorted keys, compact separators, ensure_ascii.
hash = sha256 hex of canonical JSON of record minus its `hash` field.
prev_hash chain, head = GENESIS. id = sha256 hex of canonical JSON of {"name","owner"}.
"""
import json, hashlib, sys

REG = '/home/hatch/workspace/capability-registry/registry.jsonl'
PRE = '/home/hatch/workspace/capability-registry/registry-pre-consolidation4-2026-12-01.jsonl'

def canon(o):
    return json.dumps(o, sort_keys=True, separators=(',', ':'), ensure_ascii=True)

def rid(name, owner):
    return hashlib.sha256(canon({"name": name, "owner": owner}).encode()).hexdigest()

pre = [json.loads(l) for l in open(PRE)]
assert len(pre) == 287, len(pre)

# --- verify pre-merge chain under the convention before applying it ---
prev = 'GENESIS'
for r in pre:
    assert r['prev_hash'] == prev, ('prev', r['id'][:8])
    h = hashlib.sha256(canon({k: v for k, v in r.items() if k != 'hash'}).encode()).hexdigest()
    assert h == r['hash'], ('hash', r['id'][:8])
    prev = r['hash']
print('pre-merge chain verified 287/287')

ANNOTATIONS = {
    '6c3fd085952a': " [consolidation-4 annotation: P1 audit (suneater-p1-audit-report.md, 2026-12-01) exercised this kernel's predicate evaluator and verify_pinned against the production compiled clause set (11 constraints, digest b0094808\u2026af8ba) through the production dispatcher: every constraint passes conforming input and catches its violating input (ref-guards examples/p1_predicate_check.rs, 0 failures); ClauseSetMismatch denied in both directions \u2014 grade unchanged; the composed policy-enforcement capability is registered separately in consolidation 4]",
    'c98004e5f636': " [consolidation-4 annotation: P10 audit (suneater-p10-audit-report.md, 2026-12-01) re-ran this crate's suite 23/23 and reproduced its claim/heartbeat/complete fencing end-to-end through the guardwire-graph worklease composition \u2014 grade unchanged; the composition is registered separately in consolidation 4]",
}

NEW = [
{
 "name": "Executable manual policy (generated-manual clause set compiled + digest-pinned; dispatcher predicate enforcement)",
 "owner": "guardwire-graph",
 "ladder": "INTEGRATION-VERIFIED",
 "io_in": "production host config naming a Manual Forge compile report (clause_set.compile_report); the dispatcher loads the sibling constraints.json/predicates.json, recomputes clause_set_digest over their bytes and refuses the config unless it equals the pinned digest; governed inputs on four surfaces: raw run request, raw + parsed presented packet, prepared packet pre-mint, each journal record pre-anchor",
 "io_out": "conforming runs proceed with report fields policy_constraints + clause_set_digest; a violated constraint denies before effect (exit 2) with a PL pipeline_outcome Denied receipt naming the constraint id (K001\u2013K011) and governor_applied: false; cross-policy packets denied ClauseSetMismatch by verify_pinned in both directions; production posture refuses genesis/bare-digest/absent clause sets at config load",
 "paths": [
   "manualforge/src/main.rs (generator \u00a79 Production policy, generated from canonical source facts)",
   "manualforge/manuals/composed-organism/compiled/{compile-report.json, constraints.json, predicates.json} (clause_set_digest b0094808585d1c67652e02225eb90a9fb66f1687642be3dc169135864ebaf8ba; 11 constraints, 173 clauses, 162 uncompiled, 0 errors)",
   "organelles/crates/guardwire-graph/src/bin/dispatcher.rs (parse_clause_set, evaluate_policy, constraint_applies + four call sites)",
   "organelles/crates/ref-guards/src/packet.rs (clause_set_digest framing lucidota-clause-set-v1)",
   "sun-eater/integration/dogfood/host-config.json (production pin)"
 ],
 "symbols": ["evaluate_policy", "parse_clause_set", "constraint_applies", "CompiledConstraint", "clause_set_digest", "mf gen-organism / mf compile / mf check"],
 "tests": [
   "P1 audit (suneater-p1-audit-report.md): independent SHA-256 recomputation of the pinned digest over the on-disk artifacts reproduces b0094808\u2026af8ba exactly; the same framing over canonical empty artifacts reproduces genesis 901801db\u2026ececf",
   "kernel-side: ref-guards examples/p1_predicate_check.rs over the committed predicates.json \u2014 all 11 constraints pass a conforming input and catch their violating input (predicate checks failed: 0, exit 0)",
   "through the audit-rebuilt production dispatcher (audit scratch, fresh ledgers/key, production-shaped config): conforming merge COMPLETED with policy_constraints: 11 and digest bound; planted-grant request DENIED naming K009 (forbid grant); packet without clause_set DENIED naming K004 (require clause_set) \u2014 both PL-receipted, governor_applied: false",
   "cross-policy: genesis packet at the P1 host and P1 packet at the genesis host both DENIED ClauseSetMismatch (exit 2), outcomes recorded in both ledgers",
   "baseline harness OVERALL PASS on the audited tree (guardwire_graph 65/65; frozen scenario multiset exact)"
 ],
 "callers": ["production dispatcher (run request, injection, merge, journal-anchor paths)"],
 "ladder_note": "INTEGRATION-VERIFIED: independently audited through the real dispatcher binary at the scopes the audit states. Named residuals (audit \u00a76, P1B receipt): journal-surface evaluation (K001\u2013K003) runs pre-anchor over struct-produced records that cannot violate today; nested (non-top-level) forbidden fields are outside the compiled predicates' scope; 162 of 173 manual clauses remain uncompiled; the regenerated manual is UNSIGNED (operator-held wsig key) \u2014 signing remains a named high deficiency and is not part of this grade.",
 "source": "consolidation-4 P1-MANUAL-POLICY-RECEIPT.md + P1B-PREDICATE-WIRING-RECEIPT.md + suneater-p1-audit-report.md",
 "last_verified": "2026-12-01"
},
{
 "name": "Durable work leases + governed cancellation (workrun/cancel seam: worklease composition over ref-lease-queue, termination_verified receipts)",
 "owner": "guardwire-graph",
 "ladder": "INTEGRATION-VERIFIED",
 "io_in": "dispatcher workrun --config --ledger --leases --work-id --duration-ms [--stubborn true] and cancel --config --ledger --leases --work-id [--reason]; host-stated work_lease {lease_ms, cancel_grace_ms, max_attempts} from host config (never defaulted); cancel token = durable file (tmp + fsync + rename + dir fsync) in the host cancel directory naming the live lease",
 "io_out": "the worker publishes its effect artifact only through lease completion (publish = ref-lease-queue complete: holder identity + expiry re-checked first); the supervisor appends a PL termination_verified record {work_id, lease_id, cause, death, effect_published, lease_state} only after wait() reaps the worker and the lease is fenced; cancel appends a PL cancellation_request record {work_id, lease_id} and refuses unknown work items (exit 1); exit codes 0 completed/cooperative, 2 cancelled-killed, 3 crashed, 4 fenced worker",
 "paths": [
   "organelles/crates/guardwire-graph/src/worklease.rs (new)",
   "organelles/crates/guardwire-graph/src/receipts.rs (KIND_CANCELLATION_REQUEST, KIND_TERMINATION_VERIFIED + record fns)",
   "organelles/crates/guardwire-graph/src/bin/dispatcher.rs (workrun supervisor + worker; cancel mode)",
   "organelles/crates/ref-lease-queue (consumed unmodified: LeaseQueue<SqliteStore, SystemClock>, pure API + sqlite feature only)"
 ],
 "symbols": ["WorkLeases::{register, claim, heartbeat, publish, retire, reap, get}", "write_cancel_token", "record_cancellation_request", "record_termination_verified", "GUARDWIRE_DISPATCHER_WORK_CHILD / _WORK_CRASH_MS / _WORK_PAUSE_MS (env-only fault injection)"],
 "tests": [
   "P10 lane scratch dogfood (run-p10-tests.sh, one PL chain, 14 records, live state untouched): cooperative cancel (worker stops, publishes nothing, cause cancelled-cooperative); stubborn worker killed after the 1500 ms grace (cancelled-killed, termination still verified + receipted); holder crash (SIGABRT) \u2192 item re-claimed attempt 2 and COMPLETED with the effect existing exactly once; stalled holder fenced (heartbeat refused 'not the lease holder', exit 4, published nothing; successor's effect is the single artifact); dispatcher verify PASS by a separate process",
   "P10 independent audit (suneater-p10-audit-report.md): full source read of worklease.rs, the queue's claim/heartbeat/complete/fail/reap gate and the CAS store; run-p10-tests.sh re-run from a wiped state in auditor-owned scratch \u2014 ALL PASS; record-level inspection of the PL chain, per-item lease stores and effect out-dir",
   "audit suite re-runs: ref-lease-queue 23/23 (incl. claim_is_single_winner_under_parallel_race, sqlite_cross_instance_claim_race_has_one_winner, sqlite_file_survives_reopen_with_lease_intact); guardwire-graph 65/65"
 ],
 "callers": ["dispatcher workrun/cancel modes (the seam's only consumers; worklease is consumed nowhere else)"],
 "ladder_note": "INTEGRATION-VERIFIED for the workrun/cancel seam only \u2014 the independent audit's stated grade candidate, reproduced end-to-end. Scope limits (receipt \u00a74, audit-concurred): the pre-existing run seams (injection/merge) hold no lease and have no cancellation surface; E09 is NOT closed at register level (litebox-organelle-host still cancels SIGKILL-only \u2014 P10 proves E09's acceptance shape on the composed path, not in the litebox host); A08 (Exchange claims leases) untouched. Residuals: termination verification is supervisor-witnessed (a supervisor dying with its worker leaves no record \u2014 absence is the honest UNKNOWN, and no independent terminator exists); the cancel token is unauthenticated (write access to the cancel directory can stop work \u2014 denial of service only, publication remains lease-fenced); claimant identity is a supervisor-chosen string (dispatcher-<work_id>), not principal-bound; lease clocks are wall-clock host-local; workrun's published effect is a durable out-dir artifact, not a graphapp engine injection.",
 "source": "consolidation-4 P10-CANCELLATION-LEASES-RECEIPT.md + suneater-p10-audit-report.md",
 "last_verified": "2026-12-01"
},
{
 "name": "Typed tool errors (ErrorKind contract + ToolError; agent/developer message split enforced by construction)",
 "owner": "guardwire-graph",
 "ladder": "TEST-VERIFIED",
 "io_in": "governed failure sites in the dispatcher (compiled-policy denial, hook denial, P7 provenance denial, fail-closed post-hook failure) and upstream HTTP failures via ToolError::from_http_response (see the adapter-tables record)",
 "io_out": "report.json error projection {kind (SCREAMING_SNAKE wire name), message (agent-facing), can_retry} on governed denials; agent_projection() omits developer_message and status_code as absent keys; ToolError::unmapped exposes only the error's type name agent-side, full detail developer-side; governed_denial is the terminal, non-retryable refusal shape",
 "paths": [
   "organelles/crates/guardwire-graph/src/toolerr.rs",
   "organelles/crates/guardwire-graph/src/bin/dispatcher.rs (governed-denial report wiring)"
 ],
 "symbols": ["ErrorKind (21 values; name/from_name/who/when)", "Who (Toolkit/Tool/Upstream/Network/Unknown)", "When (Load/Definition/Runtime)", "ToolError::{agent_projection, unmapped, governed_denial, from_http_response}"],
 "tests": [
   "13 unit tests in toolerr::tests (part of guardwire-graph 65/65): wire-name roundtrip over all 21 kinds, axis/wire-name structural consistency, status-table derivation, leak policy (planted sk-live-999 / hunter2 in an upstream body / exception detail appears in no agent projection), governed-denial terminality",
   "production-path presence in the build lane's C5 proof runs: h1/h2b/h6 reports carry the typed projection (kind TOOL_RUNTIME_FATAL, can_retry false) \u2014 build-lane harness, not independently audited"
 ],
 "callers": ["dispatcher governed-denial paths (report.json error field)"],
 "ladder_note": "TEST-VERIFIED: unit-verified and wired into the production dispatcher's denial reports by the build lane (ARCADE-C1-C6-RECEIPT.md); no independent verification lane has reproduced it, so INTEGRATION-VERIFIED is not claimed \u2014 the standard consolidation 3 applied to P10 before its audit. Deficiency (receipt \u00a7C1): only the dispatcher's pre-seam denial paths and post-hook failure emit the projection today; the injection/merge seam outcome paths still surface the kernel's string details in the report (the typed detail is in the PL record; the report field is not yet uniform). Clean-room Rust re-implementation of Arcade's arcade_core/errors.py contract shape (arcade-mcp, MIT); the source enum has 21 values, not the 24 stated in HARVEST-ARCADE.md \u00a74.",
 "source": "consolidation-4 ARCADE-C1-C6-RECEIPT.md \u00a7C1 (harvest: HARVEST-ARCADE.md \u00a76 C1, ADOPT)",
 "last_verified": "2026-12-01"
},
{
 "name": "Provider error adapter tables (per-provider status normalization + shared kind/retry derivation + Retry-After parsing)",
 "owner": "guardwire-graph",
 "ladder": "TEST-VERIFIED",
 "io_in": "provider failure data: HTTP status + headers (rate-limit family; retry-after / x-ratelimit-reset / x-ratelimit-reset-ms), provider exception type names (google), GraphQL extensions.code (Apollo table), microsoft error codes on 503",
 "io_out": "a normalized (real or synthetic) HTTP status feeding one shared table \u2014 kind_for_status: 401/403\u2192Auth, 404\u2192NotFound, 429\u2192RateLimit, \u2265500\u2192ServerError, other 4xx\u2192BadRequest, else Unmapped; can_retry = status >= 500 || status == 429 (derived, not guessed); retry_after_ms with header precedence retry-after > x-ratelimit-reset > x-ratelimit-reset-ms, IMF-fixdate differenced against a caller-supplied clock, absent/unparseable \u2192 the adapter's 1000 ms default; a 403 is rate-limit only when is_rate_limit_403 proves quota exhaustion (a *-ratelimit-remaining: 0 header, or a meaningful retry-after alongside a *-ratelimit-limit header)",
 "paths": ["organelles/crates/guardwire-graph/src/toolerr.rs (PROVIDER_ADAPTERS + mapping functions)"],
 "symbols": ["PROVIDER_ADAPTERS (google exception\u2192status table; microsoft status-driven, 503 + TooManyRequests/ServiceUnavailable \u2192 rate limit; slack status-driven, default 500; graphql extensions.code\u2192status, 10 entries)", "kind_for_status", "map_http_status", "is_rate_limit_403", "parse_retry_after_ms"],
 "tests": [
   "6 unit tests within toolerr::tests (part of guardwire-graph 65/65): status table; rate-limit-403 detection (positive + 3 negative shapes); retry parsing (seconds / ms header / HTTP-date / garbage\u2192default); provider normalization (graphql UNAUTHENTICATED\u2192auth, RATELIMITED\u2192rate-limit, google 502\u2192server-error, slack default-500, unknown provider unadapted); microsoft 503 quota special case (positive, other-code, wrong-status)"
 ],
 "callers": ["ToolError::from_http_response (the C1 type) \u2014 no live provider call site yet"],
 "ladder_note": "TEST-VERIFIED at the candidate's stated scope (the tables are implemented, tested, and consumed by the C1 error type). Named deficiency (receipt \u00a7C2): no live provider call site consumes the adapters yet \u2014 the estate's HTTP/model organelles (ref-http-fetch, ref-model-call) return their own error types and cannot depend on the composition crate (guardwire-graph is depended on by nothing, WIRING-DESIGN \u00a72); wiring means moving the contract to a shared crate or adapting at the surface-mcp call boundary, a follow-on decision the lane did not make.",
 "source": "consolidation-4 ARCADE-C1-C6-RECEIPT.md \u00a7C2 (harvest: HARVEST-ARCADE.md \u00a76 C2, ADAPT)",
 "last_verified": "2026-12-01"
},
{
 "name": "Tool requirements + behavior annotation layer (ToolRequirements triple, Behavior flags, fail-closed validation, MCP _meta surfacing)",
 "owner": "organelles/organelle-manifest",
 "ladder": "TEST-VERIFIED",
 "io_in": "ManifestAnnotations: per-op ContractAnnotations {ToolRequirements {authorization: ToolAuthRequirement {provider_id, provider_type, oauth2_scopes}, secrets: Vec<key>, metadata: Vec<key>}, Behavior {operations, read_only, destructive, idempotent, open_world}} bound to one manifest by its C6 tool identity (fqn + digest); all four Behavior flags required when the block is present (absent flag = malformed, not defaulted)",
 "io_out": "validate_annotations verdict, fail-closed in the manifest validator's discipline: identity binding must verify, every annotated op must exist, identifiers must be well-formed names, Behavior must not contradict the manifest's own authority for the op (read_only vs a mutating class; destructive vs ReadOnly); surface-mcp generate_tools_annotated surfaces an annotation set as a tool's _meta in tools/list only if its identity binding verifies AND it validates \u2014 unverified annotations are never advertised",
 "paths": [
   "organelles/crates/organelle-manifest/src/lib.rs (ToolRequirements, Behavior, ManifestAnnotations, validate_annotations)",
   "organelles/crates/surface-mcp/src/lib.rs (generate_tools_annotated, McpTool.meta, tool_json)"
 ],
 "symbols": ["ToolRequirements", "ToolAuthRequirement", "Behavior", "ManifestAnnotations", "ContractAnnotations", "validate_annotations", "generate_tools_annotated"],
 "tests": [
   "organelle-manifest 22/22 (+3 annotation tests: accepted + projection; bad identifiers + unknown op refused; behavior contradictions + cross-version binding refused)",
   "surface-mcp 19 lib + 6 bin (+1 test: verified meta surfaces on the annotated tool only, incl. the wire shape; wrong-digest annotations surface nothing)"
 ],
 "callers": ["surface-mcp tools/list serializers (host + typed dispatch, through one tool_json helper)"],
 "ladder_note": "TEST-VERIFIED as a validated annotation layer \u2014 deliberately NOT a manifest schema change: Contract is constructed literally at 134 sites across ~48 files, and the estate's own precedent for extending v1 manifests is a wrapping layer (organelle-typed's typed projection). Named deficiencies (receipt \u00a7C3): this capability registry was NOT backfilled with annotations and per-manifest annotation authoring is follow-on work; no surface yet REQUIRES requirements \u2014 generate_tools_annotated advertises them, but enforcement (refusing a call whose grant lacks a declared scope/secret) is A-series integration work, not claimed here.",
 "source": "consolidation-4 ARCADE-C1-C6-RECEIPT.md \u00a7C3 (harvest: HARVEST-ARCADE.md \u00a76 C3, ADAPT)",
 "last_verified": "2026-12-01"
},
{
 "name": "Eval scoring framework (weighted critics + rubric thresholds, capture mode, comparative tracks)",
 "owner": "sun-eater/arcade-c4",
 "ladder": "SPECIFIED",
 "io_in": "declared (spec): EvalCase {name, system_message, user_message, additional_messages, expected_tool_calls (tool fqn by C6 identity + arguments), critics, rubric} \u2014 NOT IMPLEMENTED; no eval/rubric/critic surface exists in the estate to extend (searched organelles/crates, manualforge, organelle-equivalence, dispatch-fabric)",
 "io_out": "declared (spec): per-case normalized 0..1 score (expected\u2194actual tool calls matched by cost-matrix assignment, never positional pairing; weighted critic scores, weights normalized per case) and EvalVerdict Passed|Warned|Failed against suite-supplied rubric thresholds (policy data, never hardcoded constants in the scorer); multi-run pass rule is suite policy data; capture mode records a production run unscored as a draft case carrying reviewed: false; comparative tracks report per-track results naming both track identities by C6 tool identity + digest; the result record is labelled eval_result",
 "paths": ["sun-eater/integration/ARCADE-C4-EVAL-SPEC.md"],
 "symbols": ["EvalCase", "CriticSpec::{Binary, Numeric, Similarity, Datetime, None}", "Rubric {fail_threshold, warn_threshold, fail_on_tool_selection, fail_on_tool_call_quantity}", "EvalVerdict::{Passed, Warned, Failed}"],
 "tests": ["none \u2014 SPECIFIED only; the spec states five acceptance criteria for a future implementing lane (five critic types score hand-computed fixtures exactly incl. cost-matrix matching on a permuted-call fixture; rubric-as-data flips the same case Passed/Failed with no code change; capture round-trip reproduces recorded calls and scores 1.0; comparative tracks over identical seeds carry both C6 identities; result record labelled eval_result)"],
 "callers": ["none (no implementation; the spec names extending organelle-equivalence as a candidate host, a decision for the implementing lane)"],
 "ladder_note": "SPECIFIED: the specification is the deliverable (ARCADE-C4-EVAL-SPEC.md); building a new eval subsystem on speculation would violate the one-canonical-implementation discipline. Hard non-goal carried from the spec: an eval score is not evidence on the verification ladder, does not satisfy any assurance-register acceptance test, and must never be written into the closure matrix as a verification receipt; scoring is deterministic over recorded calls \u2014 a live model may generate the calls under test, it may not judge them.",
 "source": "consolidation-4 ARCADE-C4-EVAL-SPEC.md (harvest: HARVEST-ARCADE.md \u00a76 C4, ADAPT \u2192 SPECIFIED)",
 "last_verified": "2026-12-01"
},
{
 "name": "CATE hook contract (Access/Pre/Post hooks with per-hook failure_mode as stated policy data)",
 "owner": "guardwire-graph",
 "ladder": "TEST-VERIFIED",
 "io_in": "host-config hooks array parsed by parse_hook_configs into ResolvedHooks (handler/point mismatches, unknown handlers and malformed entries are config errors; nothing is silently skipped); Access evaluated on the request's seam, Pre before admission, Post over the run report after the audit verdict is bound",
 "io_out": "any non-OK ResponseCode (CHECK_FAILED / RATE_LIMIT_EXCEEDED) stops the pipeline as a governed denial (exit 2, PL pipeline_outcome Denied naming the hook, C1 error projection, governor_applied: false); production posture REFUSES a hook with no stated failure_mode at config load (exit 1, before any run) \u2014 development resolves an omission to FailClosed, and no path resolves silence to fail-open; an explicitly stated fail_open is policy data, accepted and named in every run report; fail-open failures are recorded as HookIncidents, never silent; Post-hook redaction governs the delivered report only, never the ledger",
 "paths": [
   "organelles/crates/guardwire-graph/src/hooks.rs",
   "organelles/crates/guardwire-graph/src/bin/dispatcher.rs (HostSettings.hooks; Access/Pre/Post wiring)"
 ],
 "symbols": ["HookPoint::{Access, Pre, Post}", "ResponseCode::{OK, CHECK_FAILED, RATE_LIMIT_EXCEEDED}", "FailureMode::{FailClosed, FailOpen}", "ResolvedHook", "HookChain", "HookIncident", "parse_hook_configs", "built-in handlers: forbid_fields, require_fields (Pre), seam_access (Access), redact_fields (Post), webhook (declared-but-unevaluated)"],
 "tests": [
   "7 unit tests in hooks::tests (part of guardwire-graph 65/65): posture law incl. the development resolution and explicit-fail_open preservation; malformed configs; forbid/require; only-wins-over-deny (Access); webhook failure under both modes; redaction + invalid override under both modes; report description",
   "build-lane production-path proof (scratch/arcade-c1-c6/run-proof.sh, release dispatcher, scratch ledger/effects/key; live dogfood untouched): access denial exit 2 receipted naming the hook; a planted-field request goes from unreceipted schema error (exit 1, control) to governed hook denial (exit 2) with the Pre hook; conforming merge COMPLETES with the Post hook redacting pl_head in the delivered report while separate-process dispatcher verify PASSes on the unredacted ledger (19 records, checkpoint authenticated, journal anchor audit PASS); production config with a hook missing failure_mode refused at load; fail-open webhook completes with the incident recorded; fail-closed webhook denies; campaign baseline OVERALL PASS after the change"
 ],
 "callers": ["production dispatcher (Access+Pre in run_mode after the compiled-policy evaluation and before admission; Post over the report)"],
 "ladder_note": "TEST-VERIFIED: unit tests plus a production-binary proof harness run by the build lane; no independent verification lane has reproduced the proof, so INTEGRATION-VERIFIED is not claimed \u2014 the standard consolidation 3 applied to P10 before its audit. Named deficiencies (receipt \u00a7C5): no webhook transport (CATE's hooks are external services; the webhook handler is a declared-but-unevaluated shape whose stated failure mode decides \u2014 it can never silently pass); the Pre input-override exists in the chain contract but no built-in handler produces one; Post hooks transform the run report only, not the seams' own delivered artifacts (journal.json). Contract shape read from the CATE OpenAPI schema (ArcadeAI/schemas); the Go examples were NOT used (license UNKNOWN \u2014 harvest candidate C8 already REJECTED). These are gate/transform hooks, not compensation hooks \u2014 assurance E13 is not claimed.",
 "source": "consolidation-4 ARCADE-C1-C6-RECEIPT.md \u00a7C5 (harvest: HARVEST-ARCADE.md \u00a76 C5, ADAPT)",
 "last_verified": "2026-12-01"
},
{
 "name": "Versioned tool identity (ToolIdentity name@version + derived SHA-256 digest; host registration pinning)",
 "owner": "organelles/organelle-manifest",
 "ladder": "TEST-VERIFIED",
 "io_in": "an OrganelleManifest, from which identity is derived (fqn = name@version; digest = SHA-256 over the manifest's canonical JSON \u2014 derived, never stored, since a stored digest could be edited with the content it claims to pin; fqn equality case-insensitive, the source contract's rule) and operator pins (Host::pin_tool_identity, keyed by lowercased fqn)",
 "io_out": "verify_identity_pin verdict failing closed naming the mismatched field (identity.fqn / identity.digest) \u2014 verify at the boundary, before any governed stage consumes it (the P5 posture); Host::register enforces pins after manifest validation and before the entry exists: a pin mismatch is a registration refusal and the tool never enters the registry, so no invocation path can reach it; Host::tool_identity_of reports the routed manifest's identity",
 "paths": [
   "organelles/crates/organelle-manifest/src/lib.rs (ToolIdentity, OrganelleManifest::tool_identity, verify_identity_pin)",
   "organelles/crates/organelle-host/src/lib.rs (pin registry + registration gate)"
 ],
 "symbols": ["ToolIdentity {fqn, name, version, digest}", "ToolIdentityPin", "OrganelleManifest::tool_identity", "verify_identity_pin", "Host::{pin_tool_identity, tool_identity_of}"],
 "tests": [
   "organelle-manifest 22/22 (+2 identity tests: shape/stability \u2014 a version bump and any content change move the digest; pin verification incl. case-insensitive fqn, digest mismatch, wrong version)",
   "organelle-host 88 lib + 28 integration (+1 identity_pin_gates_registration: unpinned registers; correct pin admits; wrong digest refuses naming identity.digest with the tool absent afterwards; an unrelated pin does not gate)"
 ],
 "callers": ["organelle-host registration (MCP/REST/unix surfaces)", "the C3 annotation layer (identity binding for ManifestAnnotations)"],
 "ladder_note": "TEST-VERIFIED. Named deficiencies (receipt \u00a7C6): pins are in-process operator state (Host::pin_tool_identity calls) \u2014 no host config file declares pins yet, and the dispatcher's host config does not consume organelle manifests, so pinning governs the organelle-host surfaces, not the dispatcher path; this capability registry does not yet carry C6 identities for its records (backfill work shared with the C3 record's deficiency 1); Arcade's catalog/discovery half of C6 was not adopted (the estate keeps manifest-resolved composition).",
 "source": "consolidation-4 ARCADE-C1-C6-RECEIPT.md \u00a7C6 (harvest: HARVEST-ARCADE.md \u00a76 C6, ADAPT)",
 "last_verified": "2026-12-01"
}
]

REQUIRED = ["id","name","owner","ladder","io_in","io_out","hash","prev_hash","source","paths","symbols","tests","callers","last_verified"]

# uniqueness of (name, owner) across pre + new
pairs = {(r['name'], r['owner']) for r in pre}
for n in NEW:
    assert (n['name'], n['owner']) not in pairs, ('dup pair', n['name'])
    pairs.add((n['name'], n['owner']))
    n['id'] = rid(n['name'], n['owner'])
    assert all(n['id'] != r['id'] for r in pre), ('id collision', n['name'])
print('new ids computed, (name,owner) unique:', [n['id'][:12] for n in NEW])

# build output: carried records in previous order (2 annotated in source), then new in tasking order
out = []
annotated = []
for r in pre:
    r2 = dict(r)
    for prefix, note in ANNOTATIONS.items():
        if r['id'].startswith(prefix):
            r2['source'] = r['source'] + note
            annotated.append(r['id'][:12])
    out.append(r2)
assert len(annotated) == 2, annotated
out.extend(NEW)
assert len(out) == 295, len(out)

# chain
prev = 'GENESIS'
for r in out:
    r['prev_hash'] = prev
    r['hash'] = hashlib.sha256(canon({k: v for k, v in r.items() if k != 'hash'}).encode()).hexdigest()
    prev = r['hash']

# validations — presence for all records (the established convention: consolidation 3
# reported 0 missing; legacy carried records may hold null values, e.g. capreg-serve's
# last_verified: null, and carried records are not edited). New records: non-empty.
for r in out:
    for f in REQUIRED:
        assert f in r, (r['id'][:8], f)
for r in out[287:]:
    for f in REQUIRED:
        assert r[f] not in (None, ''), (r['id'][:8], f)
assert len({r['id'] for r in out}) == 295
assert len({(r['name'], r['owner']) for r in out}) == 295
# carried-record integrity: identical except hash/prev_hash (+ source for the 2 annotated)
for i, r in enumerate(pre):
    o = out[i]
    for k in set(r) | set(o):
        if k in ('hash', 'prev_hash'):
            continue
        if r['id'][:12] in ('6c3fd085952a', 'c98004e5f636') and k == 'source':
            assert o[k].startswith(r[k]) and len(o[k]) > len(r[k])
            continue
        assert r.get(k) == o.get(k), ('carried diff', r['id'][:8], k)
print('carried-record integrity: 285 identical, 2 source-annotated, 0 other changes')

with open(REG, 'w') as f:
    for r in out:
        f.write(canon(r) + '\n')

# re-verify from disk
recs = [json.loads(l) for l in open(REG)]
raw = open(REG).read()
assert raw == '\n'.join(canon(r) for r in recs) + '\n'
prev = 'GENESIS'
for r in recs:
    assert r['prev_hash'] == prev
    assert hashlib.sha256(canon({k: v for k, v in r.items() if k != 'hash'}).encode()).hexdigest() == r['hash']
    prev = r['hash']
print('post-write chain verified %d/%d' % (len(recs), len(recs)))
from collections import Counter
print(Counter(r['ladder'] for r in recs))
print('registry sha256:', hashlib.sha256(raw.encode()).hexdigest())
