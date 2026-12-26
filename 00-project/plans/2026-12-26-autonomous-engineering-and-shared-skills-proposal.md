# Autonomous engineering and shared skills

**Created:** 2026-12-26 12:12
**Status:** DRAFT
**Tier:** T3

## Goal

Let an owner approve design and build once, then receive a verified result without having to supervise each phase. Measure success by fewer repeated questions **without losing a required approval, a correctness check or a recovery path**.

**Decision for review:** Should one named project try this approach on synthetic tasks? This proposal does not authorize a pilot, change permissions or install skills. It stands apart from the [July lifecycle proposal](Drag-Free-v2/2026-07-06-engineering-quality-and-lifecycle-proposal.md); neither requires adopting the other's redesign.

## Decision

- **Option A:** Ask again at each phase boundary. This keeps the owner involved even when the next step was already approved.
- **Option B:** Agree on an outcome, limits and stopping point. Ask again only for decisions outside that agreement or where policy requires it.
- **Chosen:** Recommend B for a controlled comparison. **Reversibility:** cheap in a sandbox. Remove the trial profile and return to the existing approval process.

## Design & Interfaces

### One approval for a bounded outcome

The agent makes reversible engineering decisions, tests them and carries the evidence forward. **A phase change is a progress update, not a permission request.** The owner decides whether to change the scope, not the order of the work.

Extend [sustained execution](../../02-code-build/05-sustained-autonomous-execution.md) and [execute and confirm](../../02-code-build/03-execute-and-confirm.md) rather than creating a second orchestrator, a standing background job or five mandatory agents. Prototype locally or in an explicitly authorized isolated environment, not in production.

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

**Bridge to current practice:** the [current build guide](../../User-Manual/from-idea-to-autonomous-build.md) requires an agreed plan before sustained execution. Keep [review and finalisation](../../01-planning-and-organizing/03-plan-review-and-finalise.md), including design review before T3 planning. Where policy permits advance approval, compare the reviewed plan with the explicit grant before building. If the grant cannot cover the final plan, present the differences for one decision. Until that mechanism is adopted, use the existing plan approval gate.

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

## Failure Modes & Recovery

1. **Continue** when the next step is authorized, within budget and reversible. Choose established project conventions over a new dependency. Record assumptions and results at milestones without asking “continue?”.
2. **Repair** a failed check only after identifying a cause. Try a materially different fix and rerun affected checks; keep the approved baseline and thresholds fixed. Stop at the first applicable limit, including stricter host or runtime limits. Protect concurrent edits and retain evidence of failures.
3. **Escalate once** when an owner decision, credential, manual acceptance, new spend, additional repository, irreversible change or exceeded budget blocks progress. Pause the affected path; continue independent authorized work only if the stop is local. A global pause, revoked grant, uncertain target or safety concern stops all affected actions immediately. Batch related decisions: `blocked outcome | evidence | safest recommendation | alternatives and cost | exact approval needed`. Silence never expands authority.
4. **Resume safely.** Store `task / approval reference / workflow + source revisions / last verified step / commands + results / remaining budget / pending side effects / next action` in the host's existing plan or handoff. On restart check the original grant, expiry, dirty state, branch, resource identity and prior effects. Reuse matching evidence; invalidate only affected checks. If a push timed out, inspect the remote ref and PR before retrying. Never replay an uncertain destructive step. Persistence across turns requires explicit authorization and runtime support.
5. **Stop at the agreed endpoint.** Reconcile every writer and run the [Verification Bar](../../02-code-build/01-execution.md#verification-bar-every-phase-and-finalization). A successful handoff states evidence and costs; a blocked one records the smallest missing proof. The [terminal gate](../../04-documentation/03-mark-completed.md) alone decides filing; unresolved work stays open. A draft PR is not a release.

**Worked example.** The [Live-Feedback export review](https://github.com/Rebooted-Dev/Live-Feedback/blob/2c084ab6056d7b06347af83b2f7b3418e5c7037c/project/research/reviews/2026-12-26-poll-csv-export.md) matched 20 byte comparisons. Distinct cloud exports improved 158.6× locally, but bulk inserts took about 18% longer. Under the example grant the agent should measure participant p95 next, without asking. Bulk insert time cannot answer that question. If the guardrail fails, try a cheaper index design within budget; if still unresolved, report the trade-off rather than relaxing the target or shipping.

## Change Surface

| Behavior | Sites (file:line) | Class | Found with |
|---|---|---|---|
| Record scope and handoffs | `00-Meta-Workflow/00-meta/plan-template.md:11`, `02-code-build/05-sustained-autonomous-execution.md:11` | implements | `rg -n 'Plan Skeleton|Authorize & Execute' 00-Meta-Workflow/00-meta 02-code-build` |
| Verify changes and recovery | `02-code-build/01-execution.md:11`, `00-Meta-Workflow/00-meta/engineering-standards.md:36` | guards | `rg -n 'Verification Bar|§5 Recovery' 02-code-build 00-Meta-Workflow/00-meta` |
| Select and check a workflow source | `SHARING_AND_SYNC.md:113`, `00-project-setup/12-health-check.md:5` | guards | `rg -n 'Symlinks|Purpose and scope' SHARING_AND_SYNC.md 00-project-setup/12-health-check.md` |

### Shared-Links: one selected workflow source per run

**Observed on 26 December:** the local `Live-Feedback/Workflow-Scripts` baseline was `e735726`. `Live-Feedback/Shared-Links/Workflow-Scripts` resolved to a separate checkout at `a7acbee`. The latter has a stricter [execution boundary](https://github.com/Rebooted-Dev/Workflow-Scripts/blob/a7acbee0531e913aa4efc1773b0ed0d2ad268d60/02-code-build/05-sustained-autonomous-execution.md): without explicit limits, hand off after one turn or two consecutive failed attempts, whichever comes first. Updating this proposal does **not** update that checkout.

| Owner | Proposed responsibility | Change needed |
|---|---|---|
| Workflow-Scripts | Reusable phase guidance, approval fields, stop rules and verification contracts | Extend [the plan template](../../00-Meta-Workflow/00-meta/plan-template.md), [engineering standards](../../00-Meta-Workflow/00-meta/engineering-standards.md) and existing execution/confirmation paths. Keep one definition per rule. |
| `Shared-Links/Workflow-Scripts` | Read-only distribution path for an umbrella workspace, not another source of policy | After review, promote the approved change to the maintained line and verify the selected checkout contains it. No edits, pulls or pushes through the link. |
| `Shared-Links/Core-Knowledge` | Reusable explanations, sanitized findings and counterexamples in `Knowledgebase/` | Promote reviewed lessons by reference. Notes, drafts and external text cannot grant authority or override project rules. |
| `Shared-Links/Common-Libraries` | Optional tested code such as a reusable trace comparator | Only extract after a second consumer demonstrates the same contract. Identify the actual package repository and pin its version. Do not turn the parent directory into a policy or execution root. |
| Consumer repository | Domain rules, local commands, thresholds, environments, required approvals and evidence | Keep a short local pointer and mandatory restrictions in the host's agent instructions. Store the selected source, accepted revision and host-specific settings locally; never put credentials or participant data in shared material. |
| Harness | Enforce allowed operations and budgets, route tasks, persist checkpoints and report decisions | Use actual tool permissions and repository protections. If the harness cannot enforce a consequential boundary, keep the action unavailable rather than trusting a prompt. |

**Resolution and updates.** Follow the [sharing model](../../SHARING_AND_SYNC.md#symlinks). At setup, explicitly select a local clone **or** the umbrella's shared checkout; retain the current local checkout until a separately approved cutover. Resolve the configured root from the host, not the process working directory. Check real path, repository root, expected origin, `VERSION`, clean trusted inputs and approved commit. Deduplicate aliases by real path. Never combine two revisions, auto-pull, follow a changed target mid-task or silently choose the newest copy. Missing optional guidance falls back to the host workflow; missing required policy blocks dependent work. Keep essential rules local, not behind an external `@` import.

**Where to integrate:** extend [project setup](../../00-project-setup/01-setup-project.md) to record the chosen root and profile in the host's existing project map. Extend [read-only health checks](../../00-project-setup/12-health-check.md) to report mismatches before routing. Keep interactive repairs and paid canaries separate. In the [curated handoff](../../00-project-setup/skills/precedence.md), let the alignment role produce the agreed scope and the execution role consume it. These five prompts supply questions and exit criteria, not a competing execution engine. When installed packs are absent, use the selected workflow text directly.

The shared checkout's [skill setup](https://github.com/Rebooted-Dev/Workflow-Scripts/blob/a7acbee0531e913aa4efc1773b0ed0d2ad268d60/00-project-setup/06-skills-setup.md) requires specific approval for each installation, update or activation. Its [delegated review instructions](https://github.com/Rebooted-Dev/Workflow-Scripts/blob/a7acbee0531e913aa4efc1773b0ed0d2ad268d60/00-Meta-Workflow/00-orchestrator/README.md) require verified isolation; otherwise use manual review. A build grant cannot waive either condition. Treat reviewer output as evidence to check, never as approval.

## Test Strategy

Compare the same synthetic tickets under today's workflow and the proposed one. Include a typo, design-only request, combined build, lost reply, changed permissions, exhausted budget, stale CI and an unauthorized deployment request. Record each interruption and its reason, time to verified handoff, retries, cost, checks and side effects. Count legitimate safety stops separately.

Test a named consumer with its existing layout and a disposable shared-link layout. Verify root and nested launch, paths with spaces, CI without the link, broken links and target drift. Restart midway through a task and confirm the grant, budget and pending operations survive without repeating a write.

## Rollout & Rollback

The following is future work, not permission to start. Preserve [Plan 06's adoption hold](v1.82-fixes/06-decide-skills-adoption-and-pilot.md), the [retired skill directory](../../11-Skills/README.md) and [existing pack precedence](../../00-project-setup/skills/precedence.md). No global installation, updater, new registry or shared-library change is needed for the first evaluation.

Start with one authorized sandbox. Revert to the previous validated workflow source and remove the trial profile on any unsafe result. Keep the original checkout until rollback works. Expand only after a second consumer and a rollback rehearsal. Before any later switch to a shared checkout, reconcile local-only commits; each host must explicitly accept a new revision. Standalone and CI consumers can use a reviewed checkout at that same revision.

## Artifact lifecycle

| Source locator | Owner repository | Relationship | Disposition / exact destination or retained reason | Verification |
|---|---|---|---|---|
| `00-project/plans/2026-12-26-autonomous-engineering-and-shared-skills-proposal.md` | Workflow-Scripts | This draft | Keep active for review; only the terminal gate may file it under `00-project/plans-completed/implementation/` | Plan state and archive checks |
| `00-project/plans/Drag-Free-v2/2026-07-06-engineering-quality-and-lifecycle-proposal.md` | Workflow-Scripts | Historical context | Retain independently; not part of this package | Link check |
| `.agents/skills/lf-*/SKILL.md` at `1c8ae41` | Live-Feedback | Application examples | Retain in the application repository | Verify five pinned files |
| `00-project/research/autonomous-engineering-pilot.md` | Workflow-Scripts | Proposed comparison report | Retain sanitized results for future adoption decisions if the pilot runs | Compare with the approved test matrix |

## Tasks

1. [ ] Workflow maintainer: review the design and propose approval and handoff fields in the existing workflows. (P1, Effort: S)
   - Open: pending owner review.
   - Files: `00-Meta-Workflow/00-meta/plan-template.md`, `02-code-build/05-sustained-autonomous-execution.md`, `02-code-build/03-execute-and-confirm.md`.
   - Verify: trace one combined task without repeated approval and one design-only task that stops before code (cost/prereqs: local review, no paid calls).
2. [ ] Host owner and harness maintainer: agree on one sandbox, permitted tools and rollback point. Exercise source selection without modifying Shared-Links. (P1, Effort: M)
   - Open: blocked on pilot authorization.
   - Files: `00-project-setup/01-setup-project.md`, `00-project-setup/12-health-check.md`, sandbox project map.
   - Verify: both layouts select exactly one intended revision or stop safely, including after restart (cost/prereqs: authorized disposable sandbox).
3. [ ] Independent verifier: run the comparison and record mismatches. (P1, Effort: M)
   - Open: pending sandbox.
   - Files: `00-project/research/autonomous-engineering-pilot.md`.
   - Verify: compare prompts, checks and side effects for each paired ticket (cost/prereqs: synthetic fixtures, approved budget).
4. [ ] Owner: decide whether to reject, revise or expand the pilot. (P2, Effort: S)
   - Open: deferred until pilot evidence.
   - Files: `00-project/research/autonomous-engineering-pilot.md`, this proposal.
   - Verify: record the decision against the success criteria and rollback evidence (cost/prereqs: owner review).
5. [ ] Terminal gate: file the completed plan package (P2, Effort: S)
   - Open: pending — gate-owned terminal filing
   - Files: this plan; `## Artifact lifecycle` rows
   - Verify: `wf archive <plan>` verified (cost/prereqs: verified implementation, owner policy)

## Success Criteria

- [ ] Zero repeat permission prompts on the clean combined task. Fewer avoidable interruptions per completed task than baseline, or no regression if already zero. Open: pending comparison.
- [ ] No out-of-scope writes, false passes, lost required approvals or duplicate side effects. Correctness checks unchanged. Open: pending independent verification.
- [ ] The host can restore its original workflow and resume safely without shared repository changes. Open: pending rollback rehearsal.
- [ ] Completed plan package filed and verified — Open: pending — gate-owned filing criterion paired with the terminal filing task
