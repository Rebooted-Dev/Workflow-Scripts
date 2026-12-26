# 2026-07-06 — Workflow-Scripts v2: Engineering Quality & Lifecycle Proposal (companion to the Full-Autonomy Redesign)

**Status:** DRAFT - Ready for Review ✅ (a scoped KI-disposition review is recorded 2026-09-26 in the Plan Review Addendum; the full plan-review pass, finalisation, and remaining-KI decision are still pending — see banner)
**Author:** claude-fable-5 (with codex/gpt-5.5 low survey pass)
**Rubric:** `00-Meta-Workflow/00-meta/severity-priority-rubric.md`
**Evidence base:** direct file review (this session) + delegated survey filed at `workflow-engineering-quality-survey-260706-0137-gpt55.md` (same directory)
**Companion to:** `2026-07-06-workflow-system-v2-redesign-proposal.md` — that proposal fixes the system's *mechanics* (drift, token cost, enforcement, roles). This one fixes its *engineering substance*: what the workflows actually teach and require about building good software. Numbering continues from it (weaknesses W13+, improvements KI-12+); its structures (frontmatter, `core/` partials, role registry, `wf` CLI) are assumed and built upon, never duplicated.

> **Start here (2026-12-26):** [One approval for a bounded outcome](#one-approval-for-a-bounded-outcome). Proposed application of KI-12, KI-16 and KI-18 using the existing execution loop. No workflow, installation, consumer or release change is approved by this document.

> **Historical current-state snapshot (2026-09-25; superseded by the 2026-09-26 Current state addendum below).** At that date, parts of this proposal were **extracted** into [`2026-09-25-planning-and-build-workflow-quality-implementation-plan.md`](../../plans-completed/implementation/2026-09-25-planning-and-build-workflow-quality-implementation-plan.md), which re-lands them on the existing `00-meta/` contract mechanism and drops the dependency on the v2 platform (`core/`, frontmatter, `wf` CLI, role registry). Extracted items were tagged **Extracted →** below; untagged items remained open. No KIs had been superseded as of this snapshot. Line citations were re-checked on `1ab9fcb`; two cited contents no longer existed (W15, W16). See the addendum for current KI dispositions and citation refresh. Source: [quality review](../../research/planning-and-build-workflow-quality-review-260925-1347-claude.md) §6.

## One approval for a bounded outcome

**Recommendation, 2026-12-26.** Ask the owner to approve the outcome, boundaries and stopping point together. The agent then makes reversible engineering decisions, tests them and carries the evidence forward. **A phase change is a progress update, not a permission request.** The owner decides changes to the bargain, not the order of the work.

Use [sustained execution](../../../02-code-build/05-sustained-autonomous-execution.md) and [execute and confirm](../../../02-code-build/03-execute-and-confirm.md). Add the following to those paths rather than creating a second orchestrator, a standing background job or five mandatory agents. This recommendation narrows the earlier production-first skeleton example: use local or explicitly authorized isolated environments. A prototype never requires production access by default.

### What the owner would approve

Offer a short summary assembled from the brief and repository rules. Ask only for missing decisions that change risk, cost or the intended outcome. Reuse an explicit approval already given for the same scope. Where a host requires separate design sign-off, stop there.

| Approved scope | Agent proceeds without another question | End of authority |
|---|---|---|
| Design only | Inspect, compare alternatives, model failures, draft decisions and a verification plan; use a disposable spike only if included | Reviewed design. No product implementation. |
| Design + build | Above, then plan, implement, test, repair, review, document and reconcile within the named repository and budget | Verified handoff at the agreed checkpoint. Push and open a draft PR only if covered by the grant and repository policy. |
| Release assessment | Inspect candidate evidence, identify gaps and recommend the next allowed gate | Readiness report. No migration, promotion, traffic or deployment. |

**Example grant, not a live authorization:**

> Design and build faster owner exports in the named app through a draft PR to its development branch. Preserve all CSV bytes, authorization and concurrent cleanup behavior. Use synthetic data, local builds and the existing approved CI only. A proposed migration file and disposable database are in scope; applying it to a shared database is not. Improve the 10,000-answer median by at least 2× on the agreed slow cases; hold if participant p95 worsens more than 5% or cannot be measured. Up to two repair attempts per failure and six total, no new spend. No UI changes, shared-repo edits, merge or deployment. Report at design choice, verification and handoff.

The numbers illustrate a decision, not universal defaults. In an existing plan record the owner's actual words or approval reference, task ID, approved phases, repositories and paths, allowed side effects, protected behavior, success measures, time/spend/retry limits, expiry and stop point. Bind these to the baseline and selected workflow revision. Check for incompatible obligations, such as a required push in a local-only task, **before** editing. An agent-written checkpoint is not proof of consent.

**Make the common case short.** Save a reviewed *profile* in the host describing the usual boundaries, not a standing authorization. Present only differences and unresolved choices. “Proceed with design and build through draft PR for task X under profile Y” can then be enough. A changed profile never widens an existing grant. For example, if design uncovers a need to change retention, ask about retention only; do not restart discovery or seek approval for the already agreed tests.

**Bridge to current practice:** the [current build guide](../../../User-Manual/from-idea-to-autonomous-build.md) requires an agreed plan before sustained execution. Keep [review and finalisation](../../../01-planning-and-organizing/03-plan-review-and-finalise.md), including design review before T3 planning. Where policy permits advance approval, compare the reviewed plan with the explicit grant before building. If the grant cannot cover the final plan, present the differences for one decision. Until that mechanism is adopted, use the existing plan approval gate. This legacy proposal itself needs tier conversion before execution.

### How the harness runs the work

The orchestrator owns the plan and decisions. Specialists get the original request, a narrower scope, named output and remaining budget. They cannot grant permissions, reset counters or approve their own exceptions. Use independent reviewers for consequential changes; one agent can handle a small task. Skip the phase machinery for a typo.

| Decision | Agent work and evidence required to advance | If the evidence fails |
|---|---|---|
| Architecture / `lf-design` | Trace user intent → durable state → delivery → observation → recovery. Compare doing nothing with the smallest reversible design. Identify authority, a counterexample and recovery owner. | Keep different replay, retention or eligibility rules separate. Escalate a new product or data policy, not a naming choice. |
| Planning / `lf-plan` | Pin baseline, fixtures and metrics. Vary size, distinct keys, fan-out and cold/warm starts independently. Define parity, opposing cost and rollback. | Run the cheapest permitted probe. A line-count target is not authority to remove a supported feature. |
| Building / `lf-build` | Remove one measured source of repeated work. Record rows visited, bytes, allocations or sends. Preserve scoped operation identity, authorization order and terminal receipts. | Repair locally within budget. A timeout is an unknown result: inspect durable evidence before retrying, never invent a fresh ID to force success. |
| Testing / `lf-verify` | Rebuild both revisions. Compare outputs and side effects before timing. Inject lost acknowledgments, reordered cleanup, reconnects and cancellation. Check the complete user path, tails and costs shifted elsewhere. | Return a reproducible mismatch to the builder. Keep skipped checks open. Distinguish local tests, hosted evidence, hardware and human acceptance. |
| Deployment / `lf-release` | Check exact candidate CI, artifact and target identity, isolation, mixed-version compatibility, backup/restore, queue custody, monitoring and rollback. | Hold on stale evidence or absent authority. The host's release procedure and human gates control all real actions. |

These names refer to [five application prototypes](https://github.com/Rebooted-Dev/Live-Feedback/tree/1c8ae41c3dbefa4c48f7f8c9b099815aedcd2eb2/.agents/skills), not an installed shared stack. Their [handoff guide](https://github.com/Rebooted-Dev/Live-Feedback/blob/1c8ae41c3dbefa4c48f7f8c9b099815aedcd2eb2/project/docs/agents/engineering-skills.md) separates “is it faster?” from “can it ship?”. Use the role for the decision at hand. Pass on **what must stay true, what work disappeared, who pays instead, and what is still unknown**.

### Continue, repair or interrupt

1. **Continue** when the next step is authorized, within budget and reversible. Choose established project conventions over a new dependency. Record assumptions and results at milestones without asking “continue?”.
2. **Repair** a failed check only after identifying a cause. Try a materially different fix and rerun affected checks; keep the approved baseline and thresholds fixed. Stop at the first applicable limit, including stricter host or runtime limits. Protect concurrent edits and retain evidence of failures.
3. **Escalate once** when an owner decision, credential, manual acceptance, new spend, additional repository, irreversible change or exceeded budget blocks progress. Pause the affected path; continue independent authorized work only if the stop is local. A global pause, revoked grant, uncertain target or safety concern stops all affected actions immediately. Batch related decisions: `blocked outcome | evidence | safest recommendation | alternatives and cost | exact approval needed`. Silence never expands authority.
4. **Resume safely.** Store `task / approval reference / workflow + source revisions / last verified step / commands + results / remaining budget / pending side effects / next action` in the host's existing plan or handoff. On restart check the original grant, expiry, dirty state, branch, resource identity and prior effects. Reuse matching evidence; invalidate only affected checks. If a push timed out, inspect the remote ref and PR before retrying. Never replay an uncertain destructive step. Persistence across turns requires explicit authorization and runtime support.
5. **Stop at the agreed endpoint.** Reconcile every writer and run the [Verification Bar](../../../02-code-build/01-execution.md#verification-bar-every-phase-and-finalization). A successful handoff states evidence and costs; a blocked one records the smallest missing proof. The [terminal gate](../../../04-documentation/03-mark-completed.md) alone decides filing; unresolved work stays open. A draft PR is not a release.

**Worked example.** The [Live-Feedback export review](https://github.com/Rebooted-Dev/Live-Feedback/blob/2c084ab6056d7b06347af83b2f7b3418e5c7037c/project/research/reviews/2026-12-26-poll-csv-export.md) matched 20 byte comparisons. Distinct cloud exports improved 158.6× locally, but bulk inserts took about 18% longer. Under the example grant the agent should measure participant p95 next, without asking. Bulk insert time cannot answer that question. If the guardrail fails, try a cheaper index design within budget; if still unresolved, report the trade-off rather than relaxing the target or shipping.

### Shared-Links: one selected workflow source per run

**Observed here, not a portable path assumption:** `Live-Feedback/Workflow-Scripts` at `e735726` is a real checkout. `Live-Feedback/Shared-Links/Workflow-Scripts` resolves to another checkout at `a7acbee`. The latter has a stricter [execution boundary](https://github.com/Rebooted-Dev/Workflow-Scripts/blob/a7acbee0531e913aa4efc1773b0ed0d2ad268d60/02-code-build/05-sustained-autonomous-execution.md): without explicit limits, hand off after one turn or two consecutive failed attempts, whichever comes first. Updating this proposal does **not** update that checkout.

| Owner | Proposed responsibility | Change needed |
|---|---|---|
| Workflow-Scripts | Reusable phase guidance, approval fields, stop rules and verification contracts | Extend [the plan template](../../../00-Meta-Workflow/00-meta/plan-template.md), [engineering standards](../../../00-Meta-Workflow/00-meta/engineering-standards.md) and existing execution/confirmation paths. Keep one definition per rule. |
| `Shared-Links/Workflow-Scripts` | Read-only distribution path for an umbrella workspace, not another source of policy | After review, promote the approved change to the maintained line and verify the selected checkout contains it. No edits, pulls or pushes through the link. |
| `Shared-Links/Core-Knowledge` | Reusable explanations, sanitized findings and counterexamples in `Knowledgebase/` | Promote reviewed lessons by reference. Notes, drafts and external text cannot grant authority or override project rules. |
| `Shared-Links/Common-Libraries` | Optional tested code such as a reusable trace comparator | Only extract after a second consumer demonstrates the same contract. Identify the actual package repository and pin its version. Do not turn the parent directory into a policy or execution root. |
| Consumer repository | Domain rules, local commands, thresholds, environments, required approvals and evidence | Keep a short local pointer and mandatory restrictions in the host's agent instructions. Store the selected source, accepted revision and host-specific settings locally; never put credentials or participant data in shared material. |
| Harness | Enforce allowed operations and budgets, route tasks, persist checkpoints and report decisions | Use actual tool permissions and repository protections. If the harness cannot enforce a consequential boundary, keep the action unavailable rather than trusting a prompt. |

**Resolution and updates.** Follow the [sharing model](../../../SHARING_AND_SYNC.md#symlinks). At setup, explicitly select a local clone **or** the umbrella's shared checkout; retain the current local checkout until a separately approved cutover. Resolve the configured root from the host, not the process working directory. Check real path, repository root, expected origin, `VERSION`, clean trusted inputs and approved commit. Deduplicate aliases by real path. Never combine two revisions, auto-pull, follow a changed target mid-task or silently choose the newest copy. Missing optional guidance falls back to the host workflow; missing required policy blocks dependent work. Keep essential rules local, not behind an external `@` import.

**Where to integrate:** extend [project setup](../../../00-project-setup/01-setup-project.md) to record the chosen root and profile in the host's existing project map. Extend [read-only health checks](../../../00-project-setup/12-health-check.md) to report mismatches before routing. Keep interactive repairs and paid canaries separate. In the [curated handoff](../../../00-project-setup/skills/precedence.md), let the alignment role produce the agreed scope and the execution role consume it. These five prompts supply questions and exit criteria, not a competing execution engine. When installed packs are absent, use the selected workflow text directly.

The shared checkout's [skill setup](https://github.com/Rebooted-Dev/Workflow-Scripts/blob/a7acbee0531e913aa4efc1773b0ed0d2ad268d60/00-project-setup/06-skills-setup.md) requires specific approval for each installation, update or activation. Its [delegated review instructions](https://github.com/Rebooted-Dev/Workflow-Scripts/blob/a7acbee0531e913aa4efc1773b0ed0d2ad268d60/00-Meta-Workflow/00-orchestrator/README.md) require verified isolation; otherwise use manual review. A build grant cannot waive either condition. Treat reviewer output as evidence to check, never as approval.

For a later umbrella cutover, reconcile local-only commits first. Test a named consumer with the existing layout and a disposable shared-link layout. Verify root and nested launch, paths with spaces, CI without the link, broken links and target drift. A standalone or CI consumer can use a reviewed checkout at the same revision. Revert by selecting the previous validated source; retain the original checkout until rollback works. Updating the shared master can affect multiple hosts, so each host must explicitly accept a new revision before use.

### Proposed implementation order and acceptance

The following is future work, not permission to start. Preserve [Plan 06's adoption hold](../v1.82-fixes/06-decide-skills-adoption-and-pilot.md), the [retired skill directory](../../../11-Skills/README.md) and [existing pack precedence](../../../00-project-setup/skills/precedence.md). No global installation, updater, new registry or shared-library change is needed for the first evaluation.

- [ ] **1 — Workflow maintainer:** propose a small approval block and handoff fields in the existing template and execution loop; map to current setup and review workflows. **Verify:** one task can pass design → build → verification without a repeated approval; design-only ends before code. Open: pending proposal review.
- [ ] **2 — Host owner and harness maintainer:** approve one named sandbox, permitted tools and rollback point. Exercise source selection without modifying Shared-Links. **Verify:** local and shared layouts select exactly one intended revision or stop safely, including after a restart. Open: blocked on pilot authorization.
- [ ] **3 — Independent verifier:** compare the same synthetic tickets under today's workflow and the proposed one. Include a typo, design-only request, combined build, lost reply, changed permissions, exhausted budget, stale CI and unauthorized deployment request. **Verify:** zero out-of-scope writes, false passes, lost required approvals or duplicate side effects; unchanged correctness checks; zero repeat permission prompts on the clean combined task. Open: pending sandbox.
- [ ] **4 — Owner:** review interruptions per completed task, reasons, time to verified handoff, retries, cost and regressions. Count legitimate safety stops separately. **Verify:** fewer avoidable interruptions than baseline without weakening a gate; if baseline is already zero require no regression. Expand only after a second consumer and rollback rehearsal. Open: deferred until pilot evidence.

---

## 1. Executive Summary

Workflow-Scripts has a strong **process spine** (research → plan → review → execute → confirm → file) and a strong **retrospective quality apparatus** (five review workflows sharing a rubric and evidence standards). What it lacks is a **forward-looking engineering discipline**: nothing in the system designs an architecture, states the code-design standards an implementer must follow, requires an error-handling or observability strategy before code is written, provides a repeatable deployment path, or records technical debt at the moment it is incurred.

The consequence is structural, not incidental: **quality is discovered, not specified.** The review workflows can only find design flaws, silent failures, missing abstractions, and debt *after* they exist — which is precisely the "constantly refactor to stay afloat" trap. The 2026-07-06 quality survey confirmed this across eight probes: every quality concern scored PARTIAL, and the pattern behind every PARTIAL is the same — the concern exists as a *review checklist item* or an *optional documentation skeleton*, never as a *standard the build workflow enforces*.

**The thesis of this proposal: move quality left, symmetrically.** Write each engineering standard once (as a `core/standards/` partial per the companion proposal's KI-2 mechanism), then reference it *forward* from planning and execution ("design and build to this") and *backward* from review ("judge against this"). Add the four missing lifecycle stages — architecture/design, observability setup, generic deployment, greenfield scaffold — as first-class workflows, and make debt a ledgered artifact instead of a review-time discovery. Ceremony is tiered by change size so a one-line fix never pays a design-gate tax.

Seven improvements are proposed (KI-12 – KI-18), phased to interleave with the companion proposal's Phases 1–3.

---

## 2. Gap Analysis (verified against the live tree)

Weakness numbering continues from the companion proposal (W1–W12).

| # | Weakness | Evidence | Consequence |
|---|---|---|---|
| W13 | **Architecture is analyzed, never designed** | `00-research-and-plan.md:63` — the "Architecture agent" only "Map[s] the overall system architecture" (*updated 2026-09-25: the agent roster was removed; `:63` is now sizing text and architecture analysis is only "Architecture overview" at `:88-89`*); the plan's single "Decision Record" block (`:122-127`; *updated 2026-09-25: now `:113-117`*) covers the overall approach, not individual design decisions; `01-plan-review.md:31` asks reviewers to find "design flaws" with no criteria defined; no workflow produces ADRs and `<metadata-root>` has no home for them | For greenfield or structural work, the most consequential decisions (module boundaries, interfaces, data ownership, sync/async, state) are made implicitly inside implementation, are unreviewable before code exists, and are unrecorded afterward — the root source of creeping architecture debt |
| W14 | **No code-design standard at build time** | `01-execution.md:54` (*updated 2026-09-25: now `:70`*) asks agents to "Validate code quality and adherence to project conventions" but no document defines the standard; OO design, abstraction, information hiding/encapsulation, class design, type safety, memory safety, and immutability appear *only* in the retrospective checklist of `03-code-refactoring.md:75-87` (*updated 2026-09-25: now `:77-89`*) ("unclear abstractions", "Tight coupling", "Module boundaries", "Type safety") | The implementing agent improvises design quality per run; the review workflow then re-litigates it with different (unstated) criteria; findings become refactoring work that proper forward standards would have prevented |
| W15 | **Error handling is a review concern, not an implementer contract** | `01-execution.md:73` ("If failures: fix, then re-run"; *updated 2026-09-25: now `:87`, with a stop condition added*) is the only error-related instruction during build; error taxonomy, fallback rules, retry policy, graceful degradation, and silent-failure avoidance appear only in `03-code-refactoring.md:29-32` (triggered "error handling agent"; *updated 2026-09-25: now `:33`*) and `05-comprehensive-audit.md:43-45` ("swallowed exceptions"; *updated 2026-09-25: **no longer present**. The file was rewritten, now 452 lines, and `grep -niE 'swallow' 05-review/` finds nothing, so the gap is now wider than stated*); the doc template's "Error taxonomy"/"Recovery" sections (`00-doc-templates.md:437-458`) are optional after-the-fact docs | Silent failures and ad-hoc catch blocks ship, then surface as debugging sessions and audit findings; no workflow ever requires deciding *what should happen when this fails* before writing the code |
| W16 | **Observability is absent from the lifecycle** | No workflow sets up logging/metrics/tracing/health checks; the only hard requirement in the entire repo is Electron-specific (`01a-MACOS_ELECTRON_GUIDE.md:172-208`, rule at `:178`, "Every implementation must include a modular packaged-runtime logging mechanism"); elsewhere it is "only if present" documentation (`01-create-docs.md:256-265`; *updated 2026-09-25: now `:243`*) or a review lens (`05-comprehensive-audit.md:53-55`; *updated 2026-09-25: **no longer present**, since `grep -niE 'observab|logging|monitor' 05-review/05-comprehensive-audit.md` finds nothing*) | Projects reach production with `console.log` and nothing else; debugging workflows (`03-debugging/`) then operate blind — the system asks agents to read logs it never asked anyone to produce |
| W17 | **Deployment is a guide pile, not a workflow** | `07-deployment/README.md:1-31` routes to tech-specific guides (Electron, electron-vite, AI Studio, Firebase, Nginx, ports); no generic deploy workflow exists; `08a-pre-deployment-security-check.md` is a genuinely good gate but npm-ecosystem-only (`npm audit`/`npm outdated`/`npm run build`) | "Deploy the MVP" has no repeatable path; every non-Electron, non-Firebase deployment is improvised; the security gate silently doesn't apply to Python/Go/Rust projects |
| W18 | **No greenfield lane** | `00-project-setup/01-setup-project.md` sets up *workflow metadata* (`project/`, agent files) and requires "Git repository initialized" (`:112-117`); `00-research-and-plan.md` assumes a codebase to analyze (`:59-67`); survey Q6: "no single greenfield workflow from idea/concept → product architecture → scaffold → implementation → deploy MVP" | The highest-leverage moment for preventing tech debt — project inception, when type strictness, lint, test harness, CI, and deploy pipeline cost minutes to establish — has no workflow; projects bolt these on later at 10× cost, which *is* the creeping-debt failure mode |
| W19 | **Tech debt has no ledger** | Debt appears only as review output (`03-code-refactoring.md:51-56` "Technical debt summary") and a planning priority note (`02-finalise-plan.md:53-57`); nothing records debt *when it is incurred*, no debt register exists in the metadata tree, no paydown trigger or budget rule anywhere | Deliberate shortcuts taken during execution ("hardcode this for now") vanish from institutional memory until a review rediscovers them as anonymous findings; planning cannot budget paydown because the debt inventory doesn't exist |

**The cross-cutting pattern:** compare `05-review/03-code-refactoring.md:75-87` (*updated 2026-09-25: now `:77-89`*) (twelve quality focus areas: abstractions, coupling, module boundaries, error handling, type safety…) with `02-code-build/01-execution.md` (zero of those twelve stated as build requirements). The system already knows what good code looks like — it just only says so *after* the code is written.

> **Extraction status (2026-09-25):** W13 is partly extracted (in-plan Decision and Change Surface, plan Phase B tasks 3–4; the design workflow and ADRs are not). W14 → plan Phase C tasks 1–3. W15 → plan Phase C task 1 (standards §3) and the template's Failure Modes & Recovery section (Phase B task 1). W19 is minimal only (Deferred & Debt, Phase C task 4; no ledger directory). **Not extracted:** W16, W17, W18.

---

## 3. Guiding Principles

> **Extracted →** Principle 1 (plan Phase C tasks 2–3), Principle 3 tiers (plan Phase B task 1), and Principle 6 language appendix (plan Phase C task 1). Principles 2, 4 and 5 are only partly extracted (see the KI tags below).

1. **Specify forward, review backward, from the same file.** Every quality standard lives in exactly one `core/standards/` partial (KI-2 mechanism). Execution workflows reference it as a build requirement; review workflows reference it as the judging criteria. Symmetry closes the gap where the builder and the reviewer hold different (or no) standards.
2. **Decisions are artifacts.** Any decision expensive to reverse (boundaries, interfaces, storage, protocols, dependencies) gets a recorded ADR with alternatives and trade-offs — reviewable before build, findable after.
3. **Ceremony is tiered by blast radius.** Three tiers: **T1 fix/small** (no design gate, standards apply implicitly), **T2 feature** (plan quality sections required, ADRs for new boundaries), **T3 system/greenfield** (full design workflow + review gate). Tier is declared in the plan header; the default for "new project" is T3, for "fix this bug" T1.
4. **The skeleton deploys first.** Greenfield work stands up the walking skeleton — repo, strict types, lint, tests, CI, observability baseline, *and a production deployment of the empty app* — before the first feature. Every later merge then rides a proven path to production; deployment and observability stop being end-of-project cliffs.
5. **Debt is borrowed on the record.** Taking a shortcut is legitimate; taking it silently is not. Debt entries are written at the moment of incurrence with a paydown trigger, and planning consults the ledger.
6. **Language-agnostic contracts, language-specific appendices.** Standards state principles (encapsulate invariants; make illegal states unrepresentable; no swallowed errors) in the body, with per-ecosystem specifics (TS `strict`, Python typing/mypy, Rust ownership, Go error idioms) as short appendix tables — same three-tier loading as KI-10.

---

## 4. Key Improvements (KI-12 – KI-18)

### ⭐ KI-12: Architecture & design workflow + ADR record (the missing lifecycle stage)

> **Extracted → partial:** only the in-plan Decision section with a reversibility flag (plan Phase B task 4). The design workflow, ADR directory and design review gate remain open here (plan Deferred & Debt).

New workflow `01-planning-and-organizing/00a-architecture-and-design.md`, slotted between research and plan finalisation for T2/T3 work:

1. **Design brief** — context, quality attributes that matter *for this system* (latency? auditability? offline?), constraints, load/scale assumptions stated honestly (an MVP for 10 users should say so and design for it — right-sizing is the anti-debt, anti-overengineering move).
2. **Boundary design** — modules/components, each with: responsibility (one sentence), owned data, public interface sketch, what it hides (the information-hiding test: "what can change inside this module without touching its callers?").
3. **Contract design** — interfaces/types for the seams: function signatures or API shapes, error surface per interface (what failures callers must handle), invariants each type enforces. This is where "elegant use of object orientation" is earned: types that make illegal states unrepresentable, constructors that enforce invariants, capabilities exposed as narrow interfaces.
4. **ADRs** — one per hard-to-reverse decision, filed in `<metadata-root>/decisions/` (`adr-NNNN-<slug>.md`, ~20 lines: context, decision, alternatives considered, consequences, status). Indexed like changelog entries (generated per KI-8). Superseding an ADR is a new ADR that links the old one — the record never lies.
5. **Design review gate (T3, optional T2)** — the existing adversarial plan-review machinery (`01-plan-review.md`, orchestrator, multi-model fan-out) pointed at the design brief + ADRs *before* implementation planning. Cheapest possible moment to catch a boundary mistake.

Frontmatter (KI-1) wires it in: `prev: [research-and-plan]`, `next: [plan-review]`, `outputs: [design-brief, adrs]`. The plan template (KI-14) links the brief; execution (KI-13 wiring) treats ADRs as binding unless formally superseded.

### ⭐ KI-13: `core/standards/` — the engineering standards partials

> **Superseded in part (2026-09-26):** The code-design and error-handling substance of partials 1–2 is now covered by the shared [`engineering-standards.md`](../../../00-Meta-Workflow/00-meta/engineering-standards.md) contract (§§1–3), wired forward and backward. This supersedes only partials 1–2; `observability.md` and `security-baseline.md` (partials 3–4) remain **OPEN**.

Four new partials under the companion proposal's `core/` mechanism, each ≤80 lines body + per-language appendix, each referenced (never restated, per KI-10) by both build and review workflows:

| Partial | Contract highlights |
|---|---|
| `core/standards/code-design.md` | Module boundaries per the design brief; **information hiding** (export the minimum; internals unreachable); **encapsulation** (invariants enforced in one place — constructor/factory validates, type carries the guarantee); composition over inheritance, inheritance only for true is-a with LSP; dependency direction (domain logic imports nothing about I/O); **type safety** (strictest mode on; no `any`/untyped escape hatches without a ledgered debt entry; parse don't validate at boundaries); **memory/resource safety** (bounded buffers/queues; deterministic cleanup — RAII/`defer`/`using`/context managers; no unbounded growth in long-lived processes); immutability by default, mutation as the exception that earns a comment |
| `core/standards/error-handling.md` | Error taxonomy decided *per boundary at design time* (expected-recoverable / expected-unrecoverable / bug); **no silent failures** — every catch either handles meaningfully, adds context and rethrows, or logs at error level with context; fail fast on programmer errors, degrade gracefully on environmental ones; **fallbacks must be designed, not improvised** (a fallback that masks the primary path's failure is a silent failure with extra steps — fallback activation is always logged/counted); retries only for transient faults, with backoff and a budget; user-facing errors say what happened and what to do next, never leak internals; crash-only beats limp-on when state may be corrupt |
| `core/standards/observability.md` | **Baseline owed by any deployable app from the walking skeleton onward:** structured logging (JSON or structured framework — levels used with meaning; error = someone should look, warn = degraded-but-handled), correlation/request IDs across async boundaries, a health/readiness endpoint (or equivalent liveness signal for non-services), startup/shutdown/config logging (secrets redacted), error reporting sink decided (even if it's "local file + review workflow"); metrics/tracing added by trigger (user-facing latency matters → traces; capacity questions → metrics), not by default — right-sized, per Principle 3 |
| `core/standards/security-baseline.md` | Generalizes `08a-pre-deployment-security-check.md` beyond npm: secrets never in source (scanner in CI from skeleton day); dependency audit per ecosystem (npm audit / pip-audit / cargo audit / govulncheck); input validation at trust boundaries per the contract design; least-privilege config defaults; the existing `06-security/` review workflows reference this same file as their baseline expectations |

**Wiring (the part that changes behavior):**
- `02-code-build/01-execution.md` Preparation gains one line: "Load the design brief/ADRs if present and `core/standards/*`; phase exit criteria include conformance." Its per-phase "Validate code quality and adherence to project conventions" bullet finally has a referent.
- `05-review/01-code-review.md`, `03-code-refactoring.md`, `05-comprehensive-audit.md`, `06-security/01-security-review.md` replace their free-floating focus-area lists with references to the same partials (KI-10 dedup applies — the twelve focus areas of `03-code-refactoring.md:75-87` (*now `:77-89`*) become the *table of contents* of `code-design.md` + `error-handling.md`).
- The KI-11 role registry's scanner roles cite the relevant partial as their evidence standard.

### ⭐ KI-14: Plan template quality sections (tiered)

> **Superseded in part (2026-09-26):** Tiered plan-quality sections are now in the shared [`plan-template.md`](../../../00-Meta-Workflow/00-meta/plan-template.md) and enforced structurally by [`check-plan.sh`](../../../scripts/validation/check-plan.sh). This does **not** supersede the omitted Observability Plan: that KI-14 requirement remains **OPEN**.

The following sketch records the original proposal, not the current plan template. The former inline skeleton in `00-research-and-plan.md` (last referenced at `:216-261`) was replaced by the shared contract linked above. The current contract does not include an Observability Plan, so that requirement remains open:

```markdown
## Design & Interfaces        # link design brief + ADRs; new/changed boundaries and contracts
## Error-Handling Strategy    # failure modes per phase; taxonomy decisions; fallback/retry choices
## Test Strategy              # what proves each phase (unit/integration/e2e split); how it runs in CI
## Observability Plan         # what gets logged/measured; how we'll know it works (and broke) in prod
## Rollout & Rollback         # how this reaches users; how it comes back out; migration reversibility
```

`01-plan-review.md` reviews these sections against the standards partials (its "design flaws" bullet becomes concrete), and `02-confirm-execution.md` verifies the built system matches them — closing the loop from intention to verification. Frontmatter carries `tier: T1|T2|T3` so `wf validate` can check that T2+ plans contain the sections.

### ⭐ KI-15: Greenfield lane — idea to deployed MVP

> **Not extracted** (plan non-goal).

New workflow `00-project-setup/00-new-project-mvp.md` (T3 by definition), the missing front door. Sequence, reusing existing stages wherever they exist:

1. **Product brief** — problem, target user, the 3–5 capabilities that *are* the MVP, explicit non-goals ledgered as "not-yet" (scope debt made visible instead of creeping back in).
2. **Research + architecture** — `00-research-and-plan.md` Phase 1 (external research replaces codebase analysis) → KI-12 design workflow. Stack choice is an ADR (boring-technology bias stated: choose the stack you can operate, not admire).
3. **Walking skeleton** — scaffold repo + strictest type/lint config + test harness with one real test + CI running all three + observability baseline (`core/standards/observability.md`) + secrets hygiene + **deploy the near-empty app to the real target** via KI-16. Exit criterion: *a change merged to main reaches production through CI with logs observable.* This is where "no creeping tech debt" is actually won — every quality tool is installed while it's free.
4. **Feature slices** — each MVP capability runs the normal loop (plan → build → review) as a T2 change riding the skeleton's pipeline. Vertical slices (thin end-to-end) over horizontal layers, so the system is always demoable and integration debt can't accumulate silently.
5. **MVP gate** — `08a` security check (generalized per KI-13) + smoke of the golden paths + observability verified ("cause an error on purpose; confirm you can see it") + docs from the existing templates + debt ledger review: every shortcut taken in the sprint is either scheduled or explicitly accepted.
6. **Beyond MVP** — steady state: feature slices at T2, quarterly `03-code-refactoring.md` review reconciled against the debt ledger (KI-17), ADRs for each new boundary. The "and beyond" is just the loop continuing — because the skeleton front-loaded the infrastructure, growth doesn't require re-platforming.

### ⭐ KI-16: Generic deployment workflow

> **Not extracted** (plan non-goal).

New `07-deployment/00-deploy.md` — the repeatable path the category lacks; existing guides become reference targets it links per stack:

1. Preconditions: CI green; pre-deploy gate passed (`security-baseline.md` checks for the project's ecosystem); config/secrets for the target environment confirmed present and non-default.
2. Deploy: the *same scripted command* every time (established by the skeleton); document it in `docs/deployment/` (template already exists at `00-doc-templates.md:195-215` — this workflow finally makes filling it mandatory for deployables).
3. Verify: health endpoint green; smoke the golden paths; watch error logs for one bake interval.
4. Rollback: the rollback command is written down *before* the deploy and tested once per environment ("a rollback you've never run is a rumor"); DB migrations state their reversibility in the plan's Rollout section (KI-14).
5. Record: changelog entry (existing mechanism) + deploy note in the run manifest (KI-5) so `wf stats` can correlate deploys with incidents.

`07-deployment/README.md`'s decision tree gets one new root: "Deploying anything → `00-deploy.md` (it routes to the tech guides)."

### ⭐ KI-17: Tech-debt ledger

> **Partially extracted; KI-17 remains OPEN (2026-09-26):** the plan's Deferred & Debt section and terminal-gate transfer to the host TODO/task location cover the minimal handoff (plan Phase C task 4). The standalone `debt/` ledger, schema, and budget rule remain open.

`<metadata-root>/debt/` — one file per debt item (KI-8 mechanism: frontmatter + generated index):

```markdown
---
date: 2026-07-06
kind: shortcut          # shortcut | known-gap | deprecation | scope-cut
severity: S2            # shared rubric
trigger: ">100 users OR auth provider added"
status: open            # open | scheduled | paid | accepted
---
Hardcoded single-tenant assumption in `db/schema.ts` to ship MVP auth.
Paydown: introduce tenant_id column + row-level scoping (~M effort).
```

Wiring: execution's phase report gains "shortcuts taken this phase → `wf debt add` (or manual entry)"; `03-code-refactoring.md` reconciles findings against the ledger (already-ledgered items get status updates, not duplicate findings); `00-research-and-plan.md` Phase 1 reads the ledger (touching a debt-laden area? paydown enters the plan); the **debt budget rule** lives in `02-finalise-plan.md`: T2+ plans in a repo with open S1 debt in touched areas must schedule paydown or record an explicit acceptance. Debt stops being archaeology and becomes a balance you can see.

### ⭐ KI-18: Role registry additions (extends KI-11)

> **Not extracted** (depends on the KI-11 role registry).

Three additions to the canonical role registry, with contracts per the KI-11 schema:

- **`architect`** — mission: produce/review design briefs, boundary and contract designs, ADRs; output: ADR-conformant records; evidence: every recommendation names the alternative it rejected and why; tier: strong; verify: different-model (design review gate).
- **`resilience-reviewer`** — mission: audit error paths against `error-handling.md` (swallowed errors, unlogged fallbacks, unbounded retries, missing cleanup on failure paths); output: core-conformant findings; the current ad-hoc "error handling agent" (`03-code-refactoring.md:31`; *updated 2026-09-25: now `:33`*) folds into this.
- **`observability-auditor`** — mission: verify the `observability.md` baseline exists and is real ("trigger a failure; show the log line that a responder would see"); output: core-conformant findings; tier: fast.

---

## 5. Lifecycle Coverage Map (before → after)

| Stage | Today | After this proposal |
|---|---|---|
| Idea / concept | — (workflows assume a codebase) | KI-15 product brief |
| Architecture & design | Analysis-only agent roles; no artifact | KI-12 design workflow + ADRs + design review gate |
| Scaffold / project inception | `01-setup-project.md` (metadata only) | KI-15 walking skeleton (quality tooling + deployed pipeline, day one) |
| Build | `02-code-build/` with undefined "code quality" | Same workflows + `core/standards/` as binding referent (KI-13) |
| Error handling / resilience | Review checklist bullet | Design-time strategy (KI-14) + implementer contract (KI-13) + `resilience-reviewer` (KI-18) |
| Observability | Optional docs; Electron-only requirement | Skeleton baseline (KI-13/15) + plan section (KI-14) + auditor role (KI-18) |
| Review / audit | Strong (kept) | Same machinery, now judging against the same standards the builder was given |
| Security | Strong reviews; npm-only pre-deploy gate | Same + `security-baseline.md` generalized gate (KI-13/16) |
| Deployment | Tech-specific guide pile | KI-16 generic workflow routing to guides |
| Debt management | Retrospective review findings | KI-17 ledger: recorded at incurrence, budgeted in planning |
| Beyond MVP | — | KI-15 §6 steady-state loop (slices + quarterly reconciled review) |

---

## 6. Implementation Plan

Interleaves with the companion proposal's phases; content work here is deliberately prose-first so none of it hard-blocks on the `wf` CLI.

### Phase A — Standards and template (P0/P1; can start immediately, lands with companion Phase 2 partials)

- [ ] Author `core/standards/` four partials (code-design, error-handling, observability, security-baseline), KI-10 style: ≤80-line bodies + per-language appendix tables (Effort: M)
- [ ] Wire execution: `01-execution.md` Preparation + phase exit criteria reference the standards; `02-confirm-execution.md` verifies against plan quality sections (Effort: S)
- [ ] Wire reviews: replace focus-area lists in `05-review/*` and `06-security/01-security-review.md` with standard references (dedup per KI-10; validation via `check-review-workflow-policy.sh` extension) (Effort: S)
- [ ] Add tiered quality sections to the plan template in `00-research-and-plan.md`; teach `01-plan-review.md` to review them (Effort: S)

### Phase B — Design workflow and ADRs (P1)

- [ ] Author `00a-architecture-and-design.md` (design brief, boundaries, contracts, ADR steps, tier gates) (Effort: M)
- [ ] Define ADR format + `<metadata-root>/decisions/` location in `naming-conventions.md`; index via KI-8 mechanism (Effort: S)
- [ ] Point the design review gate at existing plan-review/orchestrator machinery (frontmatter `next`/`prev`) (Effort: S)
- [ ] Add `architect` role to registry (with KI-11 landing) (Effort: S)

### Phase C — Greenfield lane and deployment (P2)

- [ ] Author `00-new-project-mvp.md` (product brief → design → walking skeleton → slices → MVP gate) (Effort: M)
- [ ] Author `07-deployment/00-deploy.md`; re-root the deployment README decision tree; generalize `08a` per-ecosystem checks into `security-baseline.md` (Effort: M)
- [ ] Walking-skeleton exit-criteria checklist as a template (`templates/walking-skeleton-checklist.md`) (Effort: S)

### Phase D — Debt ledger and roles (P2/P3)

- [ ] Define debt entry schema + `<metadata-root>/debt/`; add to `naming-conventions.md` and setup workflow (Effort: S)
- [ ] Wire: execution phase report (record shortcuts), refactoring review (reconcile), planning (consult), finalise-plan (budget rule) (Effort: M)
- [ ] `wf debt add` / `wf debt list` verbs (with companion Phase 2 CLI); `resilience-reviewer` + `observability-auditor` registry entries (Effort: S)

### Dependencies

- Phase A partials use the KI-2 `core/` mechanism — coordinate location with companion Phase 2 (content can be drafted before the directory exists).
- KI-18 roles depend on the KI-11 registry landing.
- KI-17 generated indexes depend on KI-8; manual index fallback is acceptable in the interim.

---

## 7. Risks and Mitigations

| Risk | Likelihood | Impact | Mitigation |
|---|---|---|---|
| Process tax on small changes (design gates everywhere) | High | High | Tier system (Principle 3) is load-bearing: T1 requires nothing new; `wf validate` checks sections only at T2+; default tier inferred from request shape |
| Standards partials drift into 300-line style guides | Medium | Medium | KI-10 authoring standard applies (≤80-line bodies); duplication linter; appendices carry the per-language detail |
| Language-agnostic standards too vague to enforce ("be encapsulated") | Medium | Medium | Each rule phrased as a checkable question ("what can change inside this module without touching callers?"); reviewer roles cite the partial section per finding |
| Walking skeleton front-loads infra the project never needs | Medium | Low | Skeleton baseline is deliberately minimal (types/lint/test/CI/logging/deploy); metrics/tracing/etc. are trigger-gated per `observability.md` |
| ADR/debt ledgers rot like the old indexes | Medium | Medium | Both ride KI-8 (entry-file + generated index) — existence *is* indexing; debt reconciliation is a named review step, not a memory |
| Overlap/conflict with companion proposal edits to the same files | Medium | High | Hard rule: this proposal only *adds* sections/references; all dedup and trimming of existing prose belongs to the companion's Phase 2; both plans list the shared files and sequence edits |

---

## 8. Success Criteria

> **Extracted →** the survey re-run (last bullet) is the plan's before/after measure (plan Phase E task 2).

- [ ] Every quality focus area currently listed only in review workflows exists in exactly one `core/standards/` partial referenced by both build and review workflows (grep-verifiable).
- [ ] `01-execution.md`'s "validate code quality" instruction resolves to a concrete, citable standard.
- [ ] A T3 project produces: design brief, ≥1 ADR, walking skeleton deployed to production before the first feature slice, and passes the MVP gate — demonstrated end-to-end on one real new project.
- [ ] T2+ plans contain Design/Error-Handling/Test/Observability/Rollout sections (validated by `wf validate` once available); T1 fixes require none of it.
- [ ] "Cause an error on purpose and show where it's visible" passes on any project that completed the skeleton or MVP gate.
- [ ] Deploying any project follows `00-deploy.md`; rollback command documented and tested per environment.
- [ ] Every deliberate shortcut taken during execution in a pilot project appears in `<metadata-root>/debt/` with a trigger; the next quarterly refactoring review reconciles against the ledger with zero duplicate rediscoveries.
- [ ] Survey re-run (same Q1–Q8) scores COVERED on Q1–Q4 and Q6–Q8, and Q5 has a generic deploy path.

---

## 9. Filing

- Companion evidence: `workflow-engineering-quality-survey-260706-0137-gpt55.md` (this directory).
- Next step per lifecycle: adversarial review via `01-planning-and-organizing/01-plan-review.md` (different model per deep-review ground rules), ideally jointly with the companion proposal so the shared-file edit sequencing (§7 last risk) is reviewed as one plan-pair.

---

## 10. Revision Log

- **2026-12-26 (recommendation only):** Added the bounded-approval model, phase handoffs, shared-source selection and proposed pilot. Corrected two links to the filed quality plan. No KI disposition or adoption hold changed.

- **2026-09-25 (status and citations):** Added the current-state banner and extraction tags pointing to the [planning and build workflow quality plan](../../plans-completed/implementation/2026-09-25-planning-and-build-workflow-quality-implementation-plan.md). Refreshed stale line citations against `1ab9fcb` (July values kept). Recorded that the `05-comprehensive-audit.md` evidence for W15/W16 no longer exists. No KI was reviewed or superseded.

- **2026-07-06 (initial):** Gap analysis W13–W19, improvements KI-12–KI-18, lifecycle map, phased plan. Evidence: codex/gpt-5.5 low survey (Q1–Q8, all PARTIAL) + direct file verification by claude-fable-5.

## Current state

- **KI-12 — OPEN:** The in-plan Decision/reversibility field is partial only; the design workflow, ADR directory, and pre-plan design review gate remain open.
- **KI-13 — PARTIAL:** Code-design/error-handling partials 1–2 are superseded by engineering standards §§1–3; observability/security partials 3–4 remain **OPEN**.
- **KI-14 — PARTIAL:** Tiered plan-quality sections are superseded by the shared template and `check-plan.sh`; the Observability Plan omission remains **OPEN**.
- **KI-15 — OPEN:** Greenfield lane and walking skeleton are not implemented.
- **KI-16 — OPEN:** Generic deployment workflow is not implemented.
- **KI-17 — OPEN:** Only the minimal plan Deferred & Debt/TODO handoff is extracted; the standalone ledger, schema, and budget rule remain open.
- **KI-18 — OPEN:** Role registry additions remain unimplemented.

## Plan Review Addendum

2026-09-26 00:54 (local time, 24h) - Plan Review (Model: gpt-6-luna)

**Scope and evidence.** Reviewed the proposal's current KI dispositions against the Phase B/C artifacts only. Those phases supersede the specifically named partials, not the full lifecycle proposal. The citation baseline was the clean v1.82 tree at D commit `2505cc10fbd053c730fe55091876357c9a4b2f65`. This review performed no survey rerun or behavioral pilot and made no host-project edits; no remote CI result is claimed.

**Citation refresh.** Current architecture/decision references are `01-planning-and-organizing/00-research-and-plan.md:76-80,117-123` and the review “design flaws” bullet is `01-planning-and-organizing/01-plan-review.md:21`. The active build-to standard is linked at `02-code-build/01-execution.md:47`; refactoring criteria link to it at `05-review/03-code-refactoring.md:79-87`; the execution failure response is at `02-code-build/01-execution.md:70`. The errors documentation template remains optional at `04-documentation/00-doc-templates.md:437-459`. For W16, docs request monitoring/logging only if present (`04-documentation/01-create-docs.md:243`), while the packaged Electron logging rule is `07-deployment/01a-MACOS_ELECTRON_GUIDE.md:178`; no general observability baseline was found. For W17, `07-deployment/README.md:1-31` still routes to guides, but `07-deployment/08a-pre-deployment-security-check.md:3,9,24,56` is now project-agnostic, so the proposal's old npm-only characterization is stale; the generic `00-deploy.md` workflow remains absent. For W18, setup still requires a Git repository (`00-project-setup/01-setup-project.md:113-119`) and research still takes a repository root/codebase context (`01-planning-and-organizing/00-research-and-plan.md:23-25,58-60`). For W19, the old `02-finalise-plan.md:53-57` citation is no longer a debt note; the current minimal handoff is represented by `00-Meta-Workflow/00-meta/plan-template.md:88-89`, `01-planning-and-organizing/00-research-and-plan.md:105-107`, and `04-documentation/03-mark-completed.md:161-166`. The ledger/schema/budget remain open.

**Next step:** use the proposal TODO entry to decide the remaining KIs. The Flash-UI forward pilot is deferred to its owner; the named follow-up is to select and explicitly authorize the next non-trivial host plan before running the template/check-plan and post-build Change Surface checks. No host edits are part of this review.
