# Workflow: Research and Create Implementation Plan

## Purpose
Research the codebase and options, then produce a tiered implementation plan under `<metadata-root>/plans/` (or host-permitted `build/`) using [`naming-conventions.md`](../00-Meta-Workflow/00-meta/naming-conventions.md) and [`plan-template.md`](../00-Meta-Workflow/00-meta/plan-template.md).

## Phase 1: Deep Research and Discovery
1. **Clarify goal & scope:** confirm success criteria, constraints, and in-scope vs out-of-scope. Ask only when ambiguity materially changes scope, risk, correctness, or approval; otherwise record assumptions with confirmation paths in `## Assumptions`.
2. **Codebase & external research:** size discovery via [`workflow-applicability.md`](../00-Meta-Workflow/00-meta/workflow-applicability.md); batch reads across non-overlapping scopes. Use external research when it can change the architecture/library decision.
3. **Synthesize findings:**
   - **Evidence quality:** tag claims `observed` (direct local check), `sourced` (primary source + date/version), or `hypothesis` (unverified + how to confirm) per [`review-workflow-core.md` §Evidence Quality](../00-Meta-Workflow/00-meta/review-workflow-core.md#evidence-quality). On dirty trees record `HEAD`, dirty/untracked paths, and a diff fingerprint. State what was not checked.
   - **Change Surface:** record `file:line`, search command, and class (`implements`, `restates`, `guards`, `historical`) for every site.
   - **Carry open debt:** inspect prior plans' open `## Deferred & Debt`; carry intersecting entries into scope/dependencies/debt (a trigger prompts reassessment, never silent closure).

## Phase 2: Plan Development
1. **Scaffold:** run `wf plan init --tier T1|T2|T3 <metadata-root>/plans/YYYY-MM-DD-<name>.md` (per [`plan-template.md`](../00-Meta-Workflow/00-meta/plan-template.md) and [`severity-priority-rubric.md`](../00-Meta-Workflow/00-meta/severity-priority-rubric.md)).
2. **Structure:** order phases by dependency then risk; label and order tasks P0→P3 with effort (S/M/L), `Files:`, and `Verify:` (including cost/prereqs). For T2/T3, document ≥2 `Option` lines + `Chosen` + reversibility, `Design & Interfaces`, `Failure Modes & Recovery`, `Test Strategy`, and `Rollout & Rollback`.
3. **Artifact lifecycle:** list the Phase 3 research file first in `## Artifact lifecycle`, retain live/shared records with reasons, and keep the single gate-owned terminal filing pair ([Artifact Lifecycle and Terminal Filing](../00-Meta-Workflow/00-meta/plan-template.md#artifact-lifecycle-and-terminal-filing)) without raising tier.

## Phase 3: Save & Lint
1. Save the research findings under `<metadata-root>/research/{report-type}-YYMMDD-HHMM-{model}.md`.
2. Keep the new plan `**Status:** DRAFT` (or `Research Complete ✅ - Plan in Progress`) and run `wf plan lint --require-tier <plan>` (or `check-plan.sh --require-tier`) until it prints `OK` ([Marking Contract](../00-Meta-Workflow/00-meta/plan-template.md#marking-contract)).
3. Do not modify application source code during planning.

## Related
[`01-plan-review.md`](./01-plan-review.md) · [`02-finalise-plan.md`](./02-finalise-plan.md) · [`../02-code-build/01-execution.md`](../02-code-build/01-execution.md)
