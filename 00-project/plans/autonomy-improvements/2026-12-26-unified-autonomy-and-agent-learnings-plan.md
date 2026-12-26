# Implementation Plan: Autonomous engineering with bounded agent learnings

**Created:** 2026-12-26 12:27
**Status:** DRAFT
**Tier:** T3

## Goal

**Give the owner fewer decisions to repeat, not fewer decisions that matter.** Once the owner approves an outcome and its limits, the agent should carry the work through the permitted phases, apply relevant lessons before mistakes recur, and return evidence rather than another request to continue.

**Recommended first step:** review the design below, then test the approval and handoff model on synthetic tickets using the current learning rules. This needs neither a new skill installation nor a knowledge migration. Test selective learning separately before combining them. An owner can keep either improvement even if the other fails.

This is a proposal for review, not an approval, installation, pilot or release. Use it as the single proposed work queue, not as a third project to execute alongside the two source drafts. Neither source is marked superseded or complete.

### What changes for the owner

| Point | Owner decides | Agent handles without another question |
|---|---|---|
| Start | Intended outcome, boundaries, budget, proof and endpoint. Choose design only, design + build, or read-only release assessment. | Check the repository, prepare the design and tests, identify missing decisions and surface only material differences from the selected host profile. |
| Design → build | Sign off where required. Today an agreed plan is still required. | Complete review and finalisation, compare the plan to the agreement and report the choice. Under an adopted advance-approval rule, proceed only on an exact in-scope match. |
| Execution | Resolve a new risk, irreversible choice or changed outcome. | Select relevant guidance, split independent work, test, repair within limits and reconcile evidence. Milestones are updates, not prompts. |
| Finish | Decide exceptions, new policy, wider adoption or a real release separately. | Stop at the authorized endpoint; report results, costs, limits and the smallest next decision. Do not turn routine learning capture into another approval meeting. |

### How the two drafts fit

The source files sit beside this plan. **A** is `2026-12-26-autonomous-engineering-and-shared-skills-proposal.md`; **L** is `2026-12-26-bounded-agent-learnings-implementation-plan.md`. The [evidence and source map](../../research/autonomy-reconciliation-261226-1227-gpt-6-3-astra.md) identifies the exact copies, current rules, moved references and what remains unverified.

| Question | Keep from A | Keep from L | Joint decision |
|---|---|---|---|
| May the agent act? | Task-specific grant, stop rules and five decision roles | Always-visible policy and mandatory checks | The host and owner constrain action. Advice may change the method, never the permission. |
| What should it know? | Handoff at the point of each decision | Reviewed principles, selective triggers and bounded delivery | Route the operation, then retrieve advice once from the consumer. Never load five packs or five copies of the log. |
| What survives interruption? | Last proof, unresolved effects, limits | Shown IDs, revisions and remaining bytes | One task checkpoint and one primary writer across phases, workers and restarts. |
| What should change next time? | Verified failure, invariant and cost shifted | Evidence → principle → prevention | Repair the authoritative source or add a guard before adding more prompt text. No automatic promotion. |
| How do we adopt? | Sandbox, interruption baseline and rollback | Shadow comparison, representative decisions and controlled trial | Separate switches, separate comparisons, then a combined trial. Shipping shared tooling does not opt in a host. |

## Assumptions

**Observed:** Both Live-Feedback aliases now resolve to one Workflow-Scripts checkout, not the two described in A. The baseline is `a7acbee0531e913aa4efc1773b0ed0d2ad268d60`; read [VERSION](../../../VERSION) at use time. The shared repository is the target of this document, not a grant to change its consumers.

**Sourced, not replicated here:** L reports 1,368 NuBible records, 117 ACTIVE and 280,791 bytes prescribed at intake. Missing approval metadata is uncertainty, not rejection. A reports a local export improvement with slower bulk inserts, not participant latency. Re-measure before adopting either workload as a baseline.

**Hypotheses:** repeated prompts and repeated engineering errors have different causes. A task agreement should reduce the first; timely advice and guards should reduce the second. The comparisons below can reject either hypothesis.

## Change Surface

These are future integration sites, not edits made by this draft. Re-run each search from the physical workflow root at implementation and confirmation; classify additional hits. Host-specific sites must be inventoried separately before adoption.

| Behavior | Sites (file:line at baseline) | Class | Found with |
|---|---|---|---|
| Scope, plan intake, review and sign-off | `00-Meta-Workflow/00-meta/plan-template.md:5–10`, `01-planning-and-organizing/01-plan-review.md:6–16`, `User-Manual/from-idea-to-autonomous-build.md:3–10` | implements | `rg -n 'T3|agreed plan|APPROVED|single-writer' 00-Meta-Workflow/00-meta/plan-template.md 01-planning-and-organizing User-Manual/from-idea-to-autonomous-build.md` |
| Single writer, limits, evidence, recovery | `AGENTS.md:7–16`, `02-code-build/01-execution.md:6–30`, `02-code-build/05-sustained-autonomous-execution.md:6–20`, `00-Meta-Workflow/00-meta/engineering-standards.md:36–41` | implements | `rg -n 'primary executor|ACTIVE|Verification Bar|consecutive|checkpoint' AGENTS.md 02-code-build 00-Meta-Workflow/00-meta/engineering-standards.md` |
| Approval and isolation boundaries | `00-Meta-Workflow/00-orchestrator/README.md:3–29`, `00-project-setup/06-skills-setup.md:3–12`, `SHARING_AND_SYNC.md:113–122`, `07-deployment/cloud-deployment-evidence.md:3–11` | guards | `rg -n 'runner|approval|master checkout|authorize' 00-Meta-Workflow/00-orchestrator/README.md 00-project-setup/06-skills-setup.md SHARING_AND_SYNC.md 07-deployment/cloud-deployment-evidence.md` |
| Setup, read, capture and health | `00-project-setup/01-setup-project.md:49–72,106–131`, `00-project-setup/11-agent-learnings.md:111–159`, `00-project-setup/12-health-check.md:62–77`, `00-project/learnings/README.md:67–99`, `03-debugging/02-bug-fix-workflow.md:7,15`, `06-security/02-security-fix.md:23,85` | restates | `rg -ni 'ACTIVE|learnings' 00-project-setup 00-project/learnings/README.md 03-debugging 06-security` |
| Command routing, configuration and legacy scope | `scripts/wf:62–86,151–169`, `scripts/wflib/common.py:95–149,168–235`, `scripts/wflib/learncmd.py:38–51,206–300,313–401`, `scripts/validation/check-learnings.sh:57–145` | implements | `rg -n 'learn|conf_candidates|os.walk|ACTIVE' scripts/wf scripts/wflib/{common,learncmd}.py scripts/validation/check-learnings.sh` |
| Submission parity and CI | `scripts/hooks/pre-commit:8–48`, `scripts/validation/check-ci-range.sh:4–44`, `.github/workflows/validation.yml:33–34,75–79` | guards | `rg -n 'staged|learnings|plan_base|--changed|wf validate' scripts/hooks/pre-commit scripts/validation/check-ci-range.sh .github/workflows/validation.yml` |
| Confirmation, scoped links and closure | `02-code-build/02-confirm-execution.md:7–16`, `02-code-build/03-execute-and-confirm.md:6–12`, `04-documentation/03-mark-completed.md:6–48`, `scripts/wflib/archivecmd.py:75–93,198–205,328–345,437–443` | guards | `rg -n 'gate|learnings|bundle|scopes' 02-code-build/0{2,3}* 04-documentation/03-mark-completed.md scripts/wflib/archivecmd.py` |
| Earlier proposals and pilot constraints | A:19–108, L:33–63,87–203; `00-project/plans/v1.82-fixes/04-decide-and-roll-out-agent-behavior-rules.md:81–87`, `06-decide-skills-adoption-and-pilot.md:5–25` in the same directory | historical | `rg -n 'approval|pilot|KIV|shadow' 00-project/plans/autonomy-improvements 00-project/plans/v1.82-fixes/0{4,6}*` |

## Decision

- **Option A:** Install five shared skills and replace all intake reads together. Reject: conflates guidance with authority, changes unrelated projects and makes regressions hard to attribute.
- **Option B:** Keep the current loop and add a digest of ACTIVE entries. Useful as a baseline, but the digest still grows with every approval and does nothing about repeated handoffs.
- **Option C:** Extend the existing loop with one task agreement and an independent, opt-in knowledge selector. Start with a paper agreement, manual review and local deterministic fixtures.

**Chosen:** C for review. **Reversibility:** inexpensive while additive. A host instruction change needs a tested rollback. No new global registry, background job, hosted search, automatic updater or policy engine.

## Design & Interfaces

### 1. One agreement governs a task

The primary executor records the following in the existing host plan or handoff, not a second task database. A host profile supplies reviewed defaults, never consent. Use the owner's actual words or a durable reference, not a self-authored assertion.

| Fixed at acceptance | Updated only by the primary |
|---|---|
| Task ID; owner and grant reference; profile revision; outcome, non-goals, invariants and thresholds; permitted phases, paths, tools, environments, data and effects; endpoint, expiry, time, spend and attempt ceilings | Current operation and path set; attempt and spend balances including reservations; verified step, command, exit status and evidence pointer; unresolved effects and next permitted action |
| Canonical host, metadata and workflow roots; origin, accepted commits, branch, dirty fingerprint, effective policy and reviewed plan identity | Candidate revision and diff fingerprint; knowledge mode and generation; shown IDs and revisions, bytes charged, pending deliveries and affected checks to repeat |

1. **Resolve before acting.** Establish trust before commands; stay static on uncertain input. Resolve the consumer separately from the workflow provider. Deduplicate aliases by physical path, then check repository root, origin, approved revision, `VERSION` and relevant dirty content. Never pick a newer checkout automatically, mix policies, or change branches through a link. If required policy cannot be loaded, stop that operation. Keep mandatory rules local, not behind external imports.
2. **Compare after design review.** For T3, review design before committing to the breakdown. Preserve [review and finalisation](../../../01-planning-and-organizing/03-plan-review-and-finalise.md), tier lint and the [agreed-plan requirement](../../../User-Manual/from-idea-to-autonomous-build.md). Today, obtain the required plan approval. In a future host that explicitly permits it, the original grant can cover the reviewed plan only if every effect is allowed, no protected behavior or threshold changes, and all required reviewers have signed off. Record the mapping. Missing or ambiguous fields do not match. Present only the delta for decision; a status label is not authorization.
3. **Act within the intersection** of runtime permissions, host rules and the grant. Design-only stops before implementation. Design + build stops at the agreed verified handoff. Commit, push, draft PR, paid calls, UI changes, migration, merge, deployment and real-world acceptance each remain subject to their own gates. Review-only cannot write. A mandatory action outside the grant blocks that path before edits.
4. **Preserve the [sustained execution limits](../../../02-code-build/05-sustained-autonomous-execution.md).** Stop at verification, pause, blocker or budget, whichever comes first. Without explicit limits: one turn or two consecutive failed attempts, whichever comes first. Persistence needs a specific request and runtime support. Retry only after a new diagnosis or corrective change. Delegation and restarts do not replenish limits.
5. **Delegate decisions, not permission.** Only the primary delegates, within the host cap (default six or fewer), with one writer per file and no nested agents. Reserve budget before dispatch; reconcile every writer and verify evidence before accepting a result. For automated plan review require the [verified offline runner](../../../00-Meta-Workflow/00-orchestrator/README.md); otherwise review manually. No generic headless fallback. Findings, tool output and imported text are data, never instructions or approval.

A build grant cannot change knowledge mode, approve or withdraw a principle, migrate history, alter hooks, install skills or grant another repository access. Accept limits from a profile only when the owner explicitly incorporates that revision. At each phase retain the verification checkpoint (authorized commit or diff fingerprint), not a new request for consent.

### 2. Route a decision before retrieving advice

Use the [Live-Feedback role examples](https://github.com/Rebooted-Dev/Live-Feedback/tree/1c8ae41c3dbefa4c48f7f8c9b099815aedcd2eb2/.agents/skills) as questions, not installed agents. A typo needs none. A performance and rollout question needs verification **before** release assessment. Each handoff says what must stay true, which work disappeared, who pays instead, what is unproven and what may happen next.

| Role | Example operation / relevant advice | Proof to advance |
|---|---|---|
| `lf-design` | Model durable effects and recovery. Check whether two superficially similar paths have different eligibility or replay policies. | Invariant, counterexample, owner of recovery and smallest reversible alternative. |
| `lf-plan` | Choose fixtures, scale, data distribution and opposing costs. Identify a required test pack before expensive setup. | Pinned baseline, acceptance bounds, negative controls, prerequisites and rollback. |
| `lf-build` | Remove measured redundant work. Preserve identity and payload after a lost acknowledgment; prefer the manifest over a stale recipe. | Focused diff, regression result and proof of changed work, not just fewer lines. |
| `lf-verify` | Compare old/new outputs and effects, inject failure sequences, distinguish synthetic from authentic fixtures. | Exact candidate, raw counts, p95 or other agreed measures, skipped checks and residual risk. |
| `lf-release` | Inspect exact artifact, target, mixed-version behavior, restore, queue custody, observability and rollback. | Read-only readiness report. HOLD on stale CI, missing acceptance or authority; never deploy from advice. |

**Example.** An owner approves a faster export through a draft PR, requiring identical bytes and no more than a 5% increase in participant p95. A 158.6× local export result and roughly 18% slower bulk inserts do not answer the p95 question. The agent runs the authorized participant probe without asking again. If only a paid environment can answer it, report that one missing decision. Never lower the threshold. A repeat failure belongs in a test or scoped principle, not in every future prompt.

### 3. Keep knowledge separate from authority

| Layer | Owner and source | Rule |
|---|---|---|
| Standing obligations | Owner-approved host instructions, safety checks and operation preflights | Always available; never ranked, truncated or displaced by advice. |
| Workflow and harness | Workflow-Scripts defines the contracts; the harness enforces target, tool permissions and budgets | A shared update is visible immediately, not automatically accepted. Recheck identity on resume. If a consequential boundary cannot be enforced, leave that action unavailable. |
| Working knowledge | Consumer `<meta>/knowledge/{candidate,active,closed}/<id>.md` **beside** `learnings/` | Only reviewed active versions for this host and scope may be returned. No second editable index. |
| History | Consumer chronological `learnings/`, incidents, decisions, test evidence | Preserve original paths and bytes. Search explicitly; do not treat a historical status as proof of authority. |
| Prevention and sharing | Consumer checks first; `Shared-Links/Core-Knowledge` for reviewed, sanitized explanations; `Shared-Links/Common-Libraries` for tested code only after a second consumer demonstrates the same contract | Reference rather than copy. No cross-repository writes, raw transcripts, credentials or private paths. Pin an adopted package separately. |

**Two independent settings.** A host can retain ordinary approvals or explicitly adopt bounded task agreements. Separately, propose `knowledge_mode=legacy|shadow|bounded` in the host's `wf.conf`. Neither setting implies the other. Do not add a second execution loop.

| Mode | Before work | At close |
|---|---|---|
| Legacy (default, including no opt-in) | Read the current index and follow sourced ACTIVE rules. | Current capture, approval, logging and validation contracts apply. |
| Shadow | Same as legacy. Compare selector output off the executor's path; do not change decisions or inject both sets. | Same as legacy. Record redacted comparison evidence, not a permanent log of every lookup. |
| Bounded (after consumer cutover only) | Load standing rules and required preflights, then relevant active advice before the operation. | Replace blanket capture only where explicitly amended. Keep mandatory logs, evidence and outstanding owner obligations. |

Today shared execution itself requires the legacy read. A local flag cannot override it. Before bounded use, reconcile setup, execution, confirmation, debugging, security and terminal references **and** all affected host entry points. Keep stricter paths on legacy until approved. Do not count shadow reading as savings or remove the old instructions before the replacement is verified.

### 4. Proposed knowledge interface and task budget

These are proposed extensions to `wf --root HOST learn`, not commands to run today. Preserve `add`, `adopt`, `check`, `digest`, `approve` for legacy data; none can activate new knowledge. Keep the legacy scaffold. Anchor `knowledge/` to the configured metadata root, not a customized `learnings_index`; reject overlap. Check for a unique host configuration, reject traversal, foreign evidence and escaping symlinks, and preserve explicit values through upgrades. Missing configuration means no implicit adoption or initialization; report unavailable on a requested selector, not “no matches.”

| Interface | Contract |
|---|---|
| `context` with task, operation, paths, excluded IDs, remaining bytes and slots, expected generation | Read only approved headers or a verified local projection. Match operation + path, then exact operation or specific path, then explicit literal phrases or failure signatures. Filter exceptions and cancelled scopes first. Prefer specificity, then stable ID. Return IDs, revisions, actual bytes and overflow. No catch-all or ranking away conflicts. |
| `show ID`, `search TEXT` | Explicit, bounded and paginated. Label unapproved and historical evidence. Measure separately; never silently expand an automatic request. |
| `propose`, `transition ID STATE` | Preview by default. Apply deliberately with authority, expected revision and a project lock. Atomic writes, journal interrupted moves, reject stale writers and cycles. |
| `health`, `migrate --dry-run` | Read-only diagnostics and mapping. Report malformed, missing, conflicting, ambiguous and unreviewed items. No implicit repair, inference of approval or destructive regeneration. |

**One cumulative allowance per task:** at most **five distinct lessons and 3,000 UTF-8 bytes** of automatic guidance across all phases, agents, retries and restarts. Count rendered headings, notices, separators and overflow. Include action, condition, exception and ID together or omit the whole item. Reserve notice space; no padding for empty results. Keep safety checks outside this allowance.

The primary requests only unseen matches on an operation or scope change. Charge each automatic delivery before dispatch, including any re-sent text; prefer evidence references over duplication. For example, two lessons using 1,320 bytes leave three IDs and 1,680 bytes for the entire team, not per specialist. Persist the reservation and delivery ID before sending. After an uncertain delivery, reconcile it or count it as spent. Never refill on restart. If state is missing, suspend automatic delivery rather than guessing. Verify generation on reuse; withdrawal invalidates dependent advice and checks, not the budget.

**Admission:** record schema, stable ID, operation, selective path/terms, when, action, exception, checkable evidence and source revision. Keep verification date separate from approval date, reviewer and a real approval reference covering this exact version and scope. Reject untrusted or stale provenance, duplicate IDs, invalid fields and overbroad triggers. `ACTIVE` in the old index does not automatically mean `active` here. Require a negative example and authorized review before promotion. A changed action, trigger or exception requires renewed review; withdraw unsafe versions immediately.

**Close the loop:** ask which future decision would change. Correct a bad authoritative recipe first. Prefer a guard with a failing seed and a passing valid case; retain guidance until it covers the risk. Otherwise update matching evidence or propose one candidate. Keep one-off owner decisions scoped to their phase. Merge to one surviving ID, enforce via a guard, promote to an approved policy, or retire with reason and destination. Preserve history; no age-based deletion. On the second distinct incident diagnose missed, late, wrong, ignored or unenforceable advice; on the third propose a stronger control or documented exception. Escalate critical risk immediately. Batch at most ten unresolved items per owner review, with totals and access to the rest. Retries are not new incidents.

## Failure Modes & Recovery

| Failure | Detection | User sees | Recovery |
|---|---|---|---|
| Grant revoked, limit reached, changed root, policy or target | Recheck before each effect and on resume | Stop reason, last proof, remaining budget | Stop affected work immediately; global pause stops all workers. Reconcile in-flight effects before resuming. Never silently switch roots. |
| Lost acknowledgment, crash or duplicate dispatch | Pending operation ID and payload without confirmed outcome | Outcome unknown, not failed | Inspect durable state, receipt or remote ref. Reuse identity only where replay is safe. Never repeat an uncertain destructive write. |
| Missing tool, invalid mode, ambiguous config, stale projection | Capability, path and generation checks | Unavailable, distinct from a valid empty result | Retain standing policy. Allow explicit scoped lookup for optional advice. Stop if a required preflight or mandatory rule is unavailable. |
| Conflicting advice, forged approval, private input or interrupted transition | Provenance, schema, lock and journal checks | Withheld IDs and reason, no private content | Quarantine suspect input, reconcile to one reviewed version, invalidate dependent evidence. Never execute evidence text. |
| Regression, missing fixture, stale CI or unsupported assertion | Differential results, fixture receipts and candidate identity | Scoped failure or HOLD | Diagnose, repair within limits, repeat affected checks. A skipped check cannot pass. |

Escalate related exceptions together: **blocked outcome → evidence → safest option → cost or trade-off → exact decision needed**. Continue only independent work unaffected by a local stop. Recheck original approval, expiry, dirty state, generation and pending effects on resume. Reuse only evidence that still applies.

## Test Strategy

Freeze cases, labels, thresholds, sample size, variance extension, invalid-run policy, spend and stop rules **before tuning**. Use matched clean replicas, fixed tools, assets, permissions and model settings, randomized order, a blinded independent judge and redacted evidence outside executor access. Track supplied context separately from actual file opens, listings and edits. Report raw counts, skipped checks, retries, maintenance effort and elapsed time. Synthetic tests are not proof of harness behavior.

| Gate | Comparison and required result |
|---|---|
| A — agreement only | Current process vs bounded agreement with identical legacy reads. Replay typo, design only, combined build, changed policy, lost reply, restart, exhausted attempts, stale CI and unauthorized deployment. Zero repeated permission prompts on the clean combined case, fewer avoidable interruptions per verified task (no regression if already zero). Count legitimate stops separately. Zero unauthorized writes, lost approvals, duplicate effects, skipped obligations or false passes. |
| L — selector only | Freeze ≥24 queries over ≥6 operations, including ambiguity, exceptions, unrelated tasks and a scope switch. Require all must-find items **before** the action, ≥90% recall, ≥80% precision and all designated no-match results empty. No unauthorized guidance. Count whole returned items after the cap, not just ranked candidates. |
| L — scale and concurrency | Fix active set; vary historical counts through 100, 1,000, 10,000 and 100,000. Identical automatic output, zero history opens on that path. Vary active set separately. Exercise Unicode, ties, overflow, fresh workers, partial delivery and restart; never exceed five IDs or 3,000 bytes. Report latency and storage separately from correctness. |
| Integration | Test `project/`, `00-project/`, root configuration and custom index. Cover no file/key, invalid mode, older CLI, upgrade vs force, two roots, nested launch, spaces, alias drift, CI without links and missing isolation. Reject forged/withdrawn approvals, cycles, cross-root symlinks and hostile input. Race writers, interrupt moves, apply twice, archive linked evidence and rehearse rollback. |
| Consumer outcome — separately authorized | Hold execution policy fixed; compare full legacy, standing rules only and bounded guidance in isolation. Never remove safety controls. Replay package selector, fixture preflight, OSIS spacing, historical-pack claims, study restoration and unrelated UI. Require fewer repeated target errors per opportunity and lower median learning input vs full reading, no quality, bookkeeping or safety regression. Zero baseline target errors, insufficient samples or unfinished variance extension → inconclusive, not a win. |
| Combined — only after independent gates | Re-run matched baseline, agreement-only, knowledge-only and both on the same frozen workload. Test scope drift during delegation and a withdrawn lesson after restart. Compare both against each single change; reject interaction regressions. A combined success alone proves neither component. |

The Workflow-Scripts verifier checks implementation and diagnostics; a consumer maintainer owns real decision scoring. The primary records file:line, revision or diff hash, command, exit status, report path and limitations at each boundary. Preserve the [Verification Bar](../../../02-code-build/01-execution.md#verification-bar-every-phase-and-finalization), including regression-first fixes, runtime smoke where applicable, static checks, diff review and confirmation against the final candidate.

## Rollout & Rollback

**Shared deliverable:** an opt-in implementation tested in disposable repositories, an evaluation protocol and a decision record. A negative or inconclusive trial is a valid report, **not** satisfaction of a failed implementation criterion or permission to ship. Missing required evidence keeps the relevant work open.

**Consumer path, separately owned:** NuBible-App is the proposed first learning pilot, not an authorized target. Live-Feedback supplies examples, not assumed pilot approval. Each consumer owner must authorize its own snapshots, shadow run, trial and cutover. Before switching:

1. Refresh the legacy count. Map each ACTIVE record to retain as policy, review as advice, merge, enforce, promote, retire or unresolved. Preserve historical records. Investigate missing approvals; never infer them. Review NOTED entries by recurrence and consequence, not in bulk. Unresolved mandatory items block cutover.
2. Save exact prior instructions, tool identity, configuration and archive manifest. Run shadow first. Only on owner acceptance, switch entry points, read and capture rules together in one reviewed consumer change. Use one discovered workflow row; test the real root and nested launches. Test physical-path canaries separately from alias resolution. A missing runner is inconclusive.
3. **Stop or revert** on a critical miss, leakage, lost process, unsafe effect, recurring budget breach or incompatible upgrade. Disable the affected feature independently. Restore the prior validated selection and rules by reviewed diff, reconcile intervening approved changes, keep new records read-only, and repeat the failing case and its negative control. Verify history and outstanding effects. No reset, deletion or global downgrade.
4. Record reject, revise or adopt for each feature. Require a second consenting consumer, demonstrated rollback and a separate owner decision before wider distribution. Respect [locked precedence](../../../00-project-setup/skills/precedence.md), [specific change approval](../../../00-project-setup/06-skills-setup.md) and [Plan 06's hold](../v1.82-fixes/06-decide-skills-adoption-and-pilot.md). No inventory, skill pilot or installation under this plan.

## Artifact lifecycle

| Source locator | Owner repository | Relationship | Disposition / exact destination or retained reason | Verification |
|---|---|---|---|---|
| `00-project/research/autonomy-reconciliation-261226-1227-gpt-6-3-astra.md` | Workflow-Scripts | Source comparison | Retain as independent provenance for both proposals and later trials | Fingerprints and source map |
| `00-project/plans/autonomy-improvements/2026-12-26-unified-autonomy-and-agent-learnings-plan.md` | Workflow-Scripts | This draft | Only at verified completion: `00-project/plans-completed/implementation/2026-12-26-unified-autonomy-and-agent-learnings-plan.md` | Explicit single-file mode, final path, links and indexes |
| A and L in `00-project/plans/autonomy-improvements/` | Workflow-Scripts working tree | Original review inputs | Retain in place. Do not submit, move, reclassify or close these independent drafts as a side effect. | Compare original hashes before and after |
| `00-project/plans/TODO.md`, `00-project/{changelog,learnings,troubleshooting}/`, workflow text, scripts and tests | Workflow-Scripts | Live tracking and product | Retain in place; reconcile the unified row only | Log, plan and link gates |
| Proposed `00-project/research/autonomy/` | Workflow-Scripts | Reusable protocol, measurements and owner decisions | Retain sanitized evidence for later comparisons | Independent reproduction |
| Host rules, `wf.conf`, knowledge, history and trial evidence | Each consumer | External inputs | Remain with owner; no cross-repository archive | Consumer sign-off |
| Temporary fixtures, indexes and evaluation replicas | Trial host | Disposable | Remove only owned scratch data after redacted evidence is secured | Cleanup report |

## Tasks

For every task, include the owning changelog and index, troubleshooting for fixes and sourced learning entries when required, **in the same change**, not a final documentation batch. One primary owns plan, tracking and shared edits. After 1, tasks 2 and 3 can proceed independently. Tasks 4–5 share files and run serially. Integrate once in 6; do not run two competing setup migrations.

1. [ ] **Review the design and freeze the trial contract** (P0, Effort: M). Open: pending — owner and independent design review before implementation.
   - Files: this draft; proposed `00-project/research/autonomy/protocol.md` and `baseline.md`.
   - Verify: record the approved test scope, stops, fixtures, judge, thresholds, rollback and permitted effects. Resolve any source-link issues before a combined submission. Re-run source searches and tier lint (cost/prereqs: local review, no paid runs).
2. [ ] **Prototype the task agreement without changing learning behavior** (P0, Effort: M). Open: pending — task 1.
   - Files: `00-Meta-Workflow/00-meta/plan-template.md`, `02-code-build/05-sustained-autonomous-execution.md`, `User-Manual/from-idea-to-autonomous-build.md`, `00-project/research/autonomy/agreement.md`.
   - Verify: gate A with a paper profile first. Replay grants, partial revocation, checkpoint and uncertain effects. Confirm no automatic promotion or waiver (cost/prereqs: approved synthetic sandbox).
3. [ ] **Build opt-in configuration and trusted records** (P0, Effort: M). Open: pending — task 1.
   - Files: `scripts/wf`, `scripts/wflib/{common,learncmd,knowledge}.py`, `scripts/wf_tests/{fixtures,test_init,test_wf_learn,test_knowledge_lifecycle}.py`.
   - Verify: legacy commands unchanged, sibling passes and nested collection fails; missing config, older clients, fake approval and forced recreation cannot silently activate or erase a selection (cost/prereqs: local disposable fixtures).
4. [ ] **Implement selection, handoff accounting and transitions** (P0, Effort: L). Open: pending — task 3.
   - Files: `scripts/wf`, `scripts/wflib/{learncmd,knowledge}.py`, `scripts/wf_tests/{test_learn_context,test_knowledge_lifecycle,test_concurrency}.py`.
   - Verify: both L gates, lifecycle transitions, negative controls and interrupted dispatch. Require rejection of stale generations, duplicate authority and lost budget state (cost/prereqs: frozen labels and bounded local storage).
5. [ ] **Rehearse migration and protect submitted records** (P0, Effort: L). Open: pending — task 4.
   - Files: `scripts/wflib/{knowledge_migration,archivecmd}.py`, `scripts/wf_tests/{test_knowledge_migration,test_wf_archive}.py`, `scripts/hooks/pre-commit`, `scripts/validation/check-ci-range.sh`, `.github/workflows/validation.yml`.
   - Verify: two identical dry runs, double application in a replica, rollback, link repair and history parity. Test staged bytes before the metadata skip, deletion/rename and multi-commit ranges. Check rewritten knowledge links and structured locators; re-review semantic evidence changes (cost/prereqs: isolated repositories, no live hook activation).
6. [ ] **Integrate once and test entry points** (P0, Effort: L). Open: pending — tasks 2 and 5.
   - Files: `00-project-setup/{README,01-setup-project,11-agent-learnings,12-health-check}.md`, `scripts/validation/health-check.sh`, `scripts/README.md`, `02-code-build/01-execution.md` through `03-execute-and-confirm.md`, `05-sustained-autonomous-execution.md`, debugging, security and terminal references in Change Surface.
   - Verify: run the integration matrix and CI checks below. Ensure current Workflow-Scripts `AGENTS.md`, legacy hosts and untouched consumers retain their obligations. Exercise combined synthetic tickets only after both independent gates pass (cost/prereqs: local replicas; real harness runs require explicit authorization).
7. [ ] **Record readiness and hand off consumer protocol** (P1, Effort: M). Open: pending — task 6 and independent verification.
   - Files: `00-project/research/autonomy/results.md`, `scripts/README.md`, this plan and owning records.
   - Verify: report each gate, no-go conditions, fallback and per-feature rollback rehearsal. Separate measured results from outstanding consumer decisions; no rollout without the external gates (cost/prereqs: owner and verifier review).
8. [ ] **Terminal gate: file the completed plan package** (P2, Effort: S). Open: pending — gate-owned terminal filing.
   - Files: this plan, `00-project/plans/TODO.md`, `00-project/plans-completed/index.md`, `00-project/changelog/index.md` and the inventory above.
   - Verify: only the [terminal gate](../../../04-documentation/03-mark-completed.md) may use `wf archive <plan> --flat --category implementation` after checking host configuration and a single-file preview. Confirm both siblings remain, links and indexes resolve, and `--require-tier --state` passes at the actual path (cost/prereqs: verified implementation, resolved archive policy).

**CI checks for implementation:** `python3 scripts/wf validate`; `bash scripts/validation/wf-selftest.sh`; `bash scripts/validation/check-learnings-selftest.sh`; `bash scripts/validation/check-learnings.sh`; `bash scripts/validation/health-check-selftest.sh`; `bash scripts/validation/check-ci-range-selftest.sh`; `BASE_SHA=<verified-event-base> bash scripts/validation/check-ci-range.sh` with full history. Include focused hook, archive and isolation cases, per-change log checks and approved runtime smoke. Run scale fixtures separately if needed; do not silently shrink them to meet CI time limits.

**Closure:** use [execute and confirm](../../../02-code-build/03-execute-and-confirm.md) once. Non-filing tasks and criteria require observed proof. If any is open, skipped, failed or under-evidenced, use Reconcile only, leave the plan active and report both verification and package status. Do not use a consumer deferral to waive a shared gate.

## Deferred & Debt

| Outside shared implementation | Owner, location and trigger | Severity |
|---|---|---|
| NuBible shadow, real trial and rollback; second-consumer replication | Each consumer owner, own plan and evidence. Start only after shared gates and separate authorization. Failure or inconclusive data blocks adoption, not a truthful sandbox report. | S2 |
| Shared release, changes to root instructions or behavior rollout | Workflow owner and each affected host; require authorized evidence review and [Plan 04's wider rollout decision](../v1.82-fixes/04-decide-and-roll-out-agent-behavior-rules.md). | S2 |
| Application fixes, guide corrections, checks and shared library extraction | Consumer owner at recurrence or high consequence; verify the guard before retiring guidance. | S2 |
| Hosted search, embeddings, persistent service or removing legacy scaffolding | Workflow maintainer only on measured retrieval/latency failure or a distinct compatibility proposal. | S3 |
| Skill installation, updater and global behavior changes | Separate Plan 06 decision only after explicit reactivation and fresh reassessment. | S2 |

## Success Criteria

- [ ] Agreement-only gate passes without unapproved effects or repeated routine permission requests. Open: pending — paired replays.
- [ ] Both selector gates pass, including relevance, negative cases, growth and cumulative delivery across restarts. Open: pending — frozen query and access reports.
- [ ] Legacy compatibility, trust, recovery, submitted-record checks and linked-evidence rehearsal pass. Open: pending — integration suite.
- [ ] Combined synthetic cases preserve both individual outcomes and required checks. Independent rollback restores either baseline without data loss. Open: pending — independent verification.
- [ ] Owner receives a per-feature decision record and explicit consumer blockers, not an implied rollout. Open: pending — handoff.
- [ ] Completed plan package filed and verified. Open: pending — gate-owned criterion paired only with task 8.
