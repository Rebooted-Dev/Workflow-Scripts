---
name: pasta-plan
description: >-
  Research, draft, review, or finalise tiered implementation plans under
  Workflow-Scripts contracts. Use when turning a goal into a plan, reviewing an
  existing plan, running delegated multi-model plan review, or structuring T1-T3
  tasks and Decision options. Do NOT use for implementing code (pasta-build) or
  closing out finished plans (pasta-done).
---

# Pasta Plan (`pasta-plan`)

## Scope Guard & Checkout Resolution

1. Resolve `<workflow-scripts>` from the active workspace (repo root if working inside `Workflow-Scripts`; otherwise check `PROJECT.md` / `AGENTS.md` for `Workflow-Scripts/`, `Shared-Links/Workflow-Scripts/`, or `workflows/`).
2. If no `Workflow-Scripts` checkout exists, tell the user and fall back to general engineering planning rather than fabricating workflow paths.
3. Resolve `<metadata-root>` per `<workflow-scripts>/00-Meta-Workflow/00-meta/naming-conventions.md` (`00-project/` for `Workflow-Scripts` itself; `project/` or host-documented path for consumer repos).

## Intent Routing

Read the user's request and any attached files, then read and follow the matching workflow file:

| User intent | Workflow to read & follow |
|---|---|
| Goal/idea with no plan yet ("research and plan X") | `<workflow-scripts>/01-planning-and-organizing/00-research-and-plan.md` |
| Existing plan needs critique/review only | `<workflow-scripts>/01-planning-and-organizing/01-plan-review.md` |
| Reviewed plan needs consolidation & phasing | `<workflow-scripts>/01-planning-and-organizing/02-finalise-plan.md` |
| Existing plan needs review + finalisation in one pass | `<workflow-scripts>/01-planning-and-organizing/03-plan-review-and-finalise.md` |
| Non-interactive review via another model (`opencode`) | `<workflow-scripts>/00-Meta-Workflow/00-orchestrator/orchestrator-plan-review.md` (`orchestrator-review.sh`) |

If intent is genuinely ambiguous (e.g., a draft plan is attached with *"check this"*), ask **one** short question with at most 3 options: review only (`01`), review + finalise (`03`), or delegated multi-model review (`orchestrator`).

## Required Contracts & Verification

- Every new or finalised plan MUST follow `<workflow-scripts>/00-Meta-Workflow/00-meta/plan-template.md` (`**Tier:** T1|T2|T3`, required sections, Change Surface, Decision options, Artifact lifecycle, terminal filing pair), `<workflow-scripts>/00-Meta-Workflow/00-meta/severity-priority-rubric.md`, and `<workflow-scripts>/00-Meta-Workflow/00-meta/workflow-applicability.md`.
- Validate plan structure before reporting a drafted, reviewed, or finalised plan:
  `bash <workflow-scripts>/scripts/validation/check-plan.sh --require-tier <plan>`
- Do not modify application code during planning unless the user explicitly moves into execution.

## Handoff & Overlap Boundaries

- **Ambiguous product requirements first:** use Matt Pocock `/grill-me`, `/to-spec`, or `pasta-setup` (`13-guided-project-intake.md`) before drafting a T2/T3 plan.
- **Ready to implement an approved plan:** hand off to `pasta-build`.
- **Plan already implemented and ready to verify/archive:** hand off to `pasta-done`.
