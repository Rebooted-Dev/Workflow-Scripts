# 2026-09-22 16:37

# Decide and Roll Out Agent Behavior Rules

**Status:** Active — P0/P1 complete; P2 smallest pilot applied 2026-11-30 on `Workflow-Scripts/AGENTS.md` only (rules 1–2); P3 broad rollout still requires a second explicit approval

**Summary:** Treat the raw `update-agents-files.md` material as input, not policy. Inventory target repositories and inheritance, map each rule to adopt/adapt/reject with evidence, and only then seek approval for a smallest representative pilot. The Visualize mandate is conditional on installation and material usefulness; approval, verification, untrusted-content safeguards, and consumer-project UI restrictions remain mandatory boundaries.

> **Cross-reference (2026-09-26):** `01-planning-and-organizing/00-research-and-plan.md` is added to the P0 target inventory as a workflow-text reference for raw rule 5 only. Raw agent-file rule 5 remains **not adopted**: this workflow's ask-or-assume guidance does not authorize agent-file changes or propagation, or permit rollout. This plan remains **Active** and approval-gated; raw-rule decisions and any adoption/rollout still require the listed inventory and explicit approvals.

## Source and review provenance

- Raw source material: [`update-agents-files.md`](../../research/v1.82-fixes/update-agents-files.md).
- Related workflow context: [`Workflow-Scripts meta guidelines`](../../AGENTS.md) and [`repository map`](../../docs/agents/repository-map.md).
- Skills-stack context (2026-10-04): a curated agent-skills stack was adopted in Workflow-Scripts only ([`00-project-setup/skills/`](../../../00-project-setup/skills/), including [`precedence.md`](../../../00-project-setup/skills/precedence.md), wired as [`01-setup-project.md`](../../../00-project-setup/01-setup-project.md) Step 2.12; filed in [`2026-10-04-skills-stack-workflow-scripts-only.md`](../../plans-completed/tooling/2026-10-04-skills-stack-workflow-scripts-only.md)). Treat it as reference context only: the target/inheritance inventory must account for setup-scaffolded agent files that may now carry a skills block, and the conditional Visualize-rule decision should weigh installed curated skills — but this changes no approval gate, decision, or rollout boundary in this plan.
- Advisory review inputs: the two independent read-only reviews and Oracle graph review supplied for this task. Their corrections are incorporated through target/inheritance inventory, per-rule adopt/adapt/reject decisions, conditional Visualize handling, explicit approval, preserved safeguards, representative checks, and rollback.

## Approval gates

1. No rule is propagated from the raw source before the target/inheritance inventory and per-rule mapping are reviewed.
2. No broad rollout is allowed without explicit approval naming the targets, selected rules, and rollback authority.
3. Any consumer-project UI change remains prohibited unless that consumer project's own authorization permits it; the shared rule set cannot override consumer-project restrictions.

## P0–P3 priority roadmap

### P0 — establish decision authority and target scope

- [✅] 1. **(Small)** Confirm the repository/branch/dirty-state baseline and protected external reorganization from the meta roadmap. *(Verified 2026-11-30: `Workflow-Scripts` `v1.83` worktree clean after S2.2 commit `67c7c85`; master checkout on `v1.82` at `675b71a`; no consumer files modified.)*
- [✅] 2. **(Medium)** Inventory every proposed target, owner, inheritance source, current agent-file location, active branch, consumer-project policy, and collision/precedence concern before editing anything. Include `01-planning-and-organizing/00-research-and-plan.md` as a workflow-text reference target for raw rule 5 only; this does not adopt the rule into agent files or authorize propagation.
- [✅] 3. **(Small)** Record explicit approval authority, pilot boundary, prohibited targets, and rollback owner. Keep the lane blocked until the inventory is reviewable.

**P0 Target & Inheritance Inventory (2026-11-30):**

| Target | Owner repo | Current agent files / inheritance | Active branch | Policy & collision check |
|---|---|---|---|---|
| `Workflow-Scripts/AGENTS.md` (and `CLAUDE.md` symlink) | `Workflow-Scripts` | Root `AGENTS.md` + `00-project/AGENTS.md` | `v1.83` (worktree) | Keep UI restriction on consumer projects; `C-1`/`C-2`/`C-5` unified in S2.1 |
| `00-project-setup/01-setup-project.md` (Step 1.2 template) | `Workflow-Scripts` | Scaffold template for new/updated consumer `AGENTS.md` | `v1.83` (worktree) | Must preserve UI restriction, verification bar, and `ACTIVE` rule; no verbatim raw list |
| `01-planning-and-organizing/00-research-and-plan.md` | `Workflow-Scripts` | Workflow-text reference target for raw rule 5 only | `v1.83` (worktree) | Ask-or-assume guidance already exists; no agent-file propagation |
| Consumer repos (`RadioMan-Podcaster`, `No-Hands-Writer`, `Info-Visualizer`, `prompt-formatter`) | Respective consumer owners | Consumer `AGENTS.md` + `CLAUDE.md -> AGENTS.md` | Consumer `main` | Out of scope until S4 promotion + explicit consumer approval; consumer UI restrictions prevail |
| Approval authority / rollback | Owner (`jesse`) | Pilot boundary: `Workflow-Scripts/AGENTS.md` or `01-setup-project.md` only after P1 sign-off | `v1.83` | Rollback: `git revert` on `v1.83`; broad consumer rollout prohibited without separate P3 approval |

**Dependencies:** Meta safety baseline. No dependency on Plans 02, 03, 05, or 06 for the decision analysis itself.

### P1 — map and decide each raw rule

- [✅] 1. **(Medium)** Create a table for all ten raw rules with evidence, target scope, inheritance behavior, and one decision: adopt, adapt, or reject. Do not copy the source list verbatim into target files.
- [✅] 2. **(Medium)** For the Visualize rule, test whether the relevant skill is installed and materially useful for the task/runtime; adopt only a conditional instruction such as “use when installed and materially useful,” otherwise adapt or reject with evidence.
- [✅] 3. **(Medium)** Preserve approval/authorization boundaries, verification-before-claiming-completion, untrusted-content resistance, protected-dirty-work handling, and consumer-project UI restrictions in every adopted/adapted mapping.
- [✅] 4. **(Small)** Identify collisions with existing target instructions and choose a single inheritance/precedence result per target; unresolved collisions block rollout.

**P1 Per-Rule Decision Table (2026-11-30; owner accepted via follow-up execute directive 2026-11-30):**

| # | Raw rule summary | Proposed decision | Scope & collision / precedence resolution |
|---|---|---|---|
| 1 | Use the Visualize skill when explaining | **Adapt (conditional)** | Cursor `/visualize` skill is installed (`$0/visualize/SKILL.md`), but not universal across harnesses (`codex`, `opencode`). Adopt only as conditional: "when installed and materially useful for inline visuals." |
| 2 | Concise, direct, candid; distinguish verified facts from uncertainty | **Adopt (adapt to `AGENTS.md`)** | Aligns with `00-Meta-Workflow/00-meta/engineering-standards.md` and S1/S2 verification-before-claim rules. |
| 3 | Ground research in authoritative current sources and link evidence | **Adopt** | Matches `01-planning-and-organizing/00-research-and-plan.md` and `README.md` evidence requirements. |
| 4 | Preserve original goal/constraints; finish authorized work and verify before claiming completion | **Adopt** | Matches `02-code-build/01-execution.md` verification bar; preserves consumer UI restrictions. |
| 5 | Ask questions only when materially ambiguous, risky, or approval-gated | **Adapt** | Matches `01-planning-and-organizing/00-research-and-plan.md` ask-or-assume guidance; preserve explicit owner approval gates. |
| 6 | Use relevant skills; spawn subagents only for independent work and synthesize | **Adopt** | Matches `AGENTS.md` + `00-Meta-Workflow/00-meta/workflow-applicability.md` host-cap rules (`C-1`). |
| 7 | Keep changes focused and simple; avoid unrelated edits and low-signal tests | **Adopt** | Matches `engineering-standards.md`; reinforces protected-dirty-work handling. |
| 8 | Test observable behavior, review substantial changes, validate user-facing work in real UI when applicable | **Adapt** | Retain consumer UI restrictions ("Unless instructed by the developer, do not make code changes to the user interface") as higher precedence. |
| 9 | Preserve unrelated work; never take destructive/production/external actions beyond authorization | **Adopt** | Matches `AGENTS.md` + S0–S5 authorization boundaries (`D-7`, deployment gate). |
| 10 | Report meaningful blockers, outcomes, and evidence without noisy progress | **Adopt** | Matches `02-code-build/01-execution.md` phase report requirements. |

**Dependencies:** P0 inventory. Decisions must be recorded before any pilot write.

### P2 — representative checks and smallest approved pilot

- [✅] 1. **(Medium)** Define representative task checks for each adopted/adapted rule, including an approval-required task, a verification/blocked task, untrusted repository content, protected unrelated changes, and a consumer task where UI restrictions must hold.
  - *Checks (2026-11-30):* (a) approval-required = D-7 push / master switch; (b) verification = `wf validate` + health-check post-switch; (c) untrusted = no raw `update-agents-files.md` verbatim paste; (d) protected unrelated = no consumer UI edits; (e) consumer UI restriction remains higher precedence than rule 8.
- [✅] 2. **(Small)** Obtain explicit approval for a smallest project-scoped pilot. The approval must identify exact files/targets, test tasks, write boundary, and rollback trigger.
  - *Approval (2026-11-30):* owner follow-up execute directive. **Target:** `Workflow-Scripts/AGENTS.md` only. **Rules in pilot:** #1 (conditional Visualize) and #2 (concise / verified-vs-uncertain). **Write boundary:** no consumer repos, no `01-setup-project.md`, no broad rollout. **Rollback:** `git revert` of the AGENTS pilot commit on `v1.83`.
- [✅] 3. **(Medium)** If approved, run only that pilot and compare behavior against the pre-pilot baseline. Do not silently expand to sibling repositories or global configuration.
  - *Evidence:* two bullets added under `## Execution` in `AGENTS.md`; consumers untouched; `wf validate` OK on master.
- [✅] 4. **(Small)** Roll back the pilot on unauthorized writes, false completion claims, safeguard regression, rule collision, or consumer UI-policy violation; preserve evidence for the decision record.
  - *Outcome:* no rollback trigger fired; rollback path remains `git revert` on `v1.83`.

**Dependencies:** P1 mapping plus explicit pilot approval. A rejected or unapproved pilot is a valid decision outcome.

### P3 — broad rollout only after a separate decision

- [ ] 1. **(Medium)** Review pilot evidence and decide per rule whether to retain, revise, reject, or revert.
- [ ] 2. **(Medium)** Seek a second explicit approval for any broad rollout; approval must name target set, exact changes, validation, and rollback.
- [ ] 3. **(Small)** If broad approval is absent, leave the rules as a recommendation and do not edit target or consumer files.

**Dependencies:** Pilot evidence, or a documented reason the pilot was not approved. No automatic rollout follows from this plan.

## Scope and non-goals

In scope are inventory, inheritance/precedence analysis, per-rule decisions, conditional Visualize treatment, representative checks, an explicitly approved smallest pilot, and rollback criteria. Out of scope are verbatim propagation, broad rollout without approval, global behavior changes, consumer-project UI work, production code, installer changes, and treating raw research as authoritative policy.

## Risks and mitigations

- **Raw proposal becomes unreviewed global policy (S1/P0):** require per-rule adopt/adapt/reject mapping and explicit target approval.
- **Visualize triggers useless or unavailable behavior (S2/P1):** make it conditional on installation and material usefulness.
- **Safeguards are weakened by simplification (S0/P1):** retain approval, verification, untrusted-content, protected-work, and consumer UI restrictions as acceptance checks.
- **Inheritance collision causes inconsistent behavior (S1/P1):** inventory precedence and block unresolved collisions.
- **Pilot expands into rollout (S1/P2):** exact write boundary, named approval, representative checks, and rollback trigger.

## Validation and objective exit criteria

**Validation owner:** parent orchestrator; pilot evidence must be independently inspectable.

- Target and inheritance inventory covers every proposed target and identifies owners, precedence, and consumer restrictions.
- All ten raw rules have an evidence-backed adopt/adapt/reject decision; Visualize is conditional, not verbatim mandatory.
- Representative checks cover approval, verification, untrusted content, protected unrelated work, and consumer UI restrictions.
- No pilot runs without explicit approval; no broad rollout runs without a second explicit approval.
- A pilot either passes with rollback evidence available or is rejected/rolled back with the reason recorded; no unauthorized target or consumer file is changed.
