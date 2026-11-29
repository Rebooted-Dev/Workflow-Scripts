# Workflow: Finalise Plan

## Purpose
Consolidate a draft plan, inline addenda, and any `PLAN.reviews/PLAN.review.*.md` reports into an execution-ready plan under `<metadata-root>/plans/` ([`naming-conventions.md`](../00-Meta-Workflow/00-meta/naming-conventions.md)).

## Steps
1. **Synthesize inputs:** read the source plan, addenda, and all `PLAN.reviews/PLAN.review.*.md` files. Size any codebase check via [`workflow-applicability.md`](../00-Meta-Workflow/00-meta/workflow-applicability.md) to verify dependencies and eliminate duplicates/contradictions.
2. **Structure roadmap:** order phases by dependency then risk; label and order tasks P0→P3 ([`severity-priority-rubric.md`](../00-Meta-Workflow/00-meta/severity-priority-rubric.md)) with S/M/L effort, dependencies, risks/mitigations, and `Files:`/`Verify:`. Push speculative refactors to P3; an enabling refactor is in scope when required to make the planned fix correct and verifiable.
3. **Write & lint finalised plan:**
   - Follow [`../00-Meta-Workflow/00-meta/plan-template.md`](../00-Meta-Workflow/00-meta/plan-template.md); convert any prose/todo items into `[ ]` checkboxes under `## Tasks`.
   - Update `## Artifact lifecycle` in place (add the superseded source plan and `PLAN.reviews-archive/`, preserve research/retained rows, keep one gate-owned filing pair).
   - Run `wf plan lint --require-tier <plan>` (or `check-plan.sh --require-tier`) on the saved file until it prints `OK`.
4. **Supersede & archive review inputs:** set the source plan to `**Status:** SUPERSEDED` (via `wf plan set-status <src> SUPERSEDED --reason "by <new-plan>"`) and move `PLAN.reviews/` to `PLAN.reviews-archive/` (record location in the new plan or `wf log`), never modifying application source code.

## Related
[`01-plan-review.md`](./01-plan-review.md) · [`03-plan-review-and-finalise.md`](./03-plan-review-and-finalise.md) · [`../02-code-build/01-execution.md`](../02-code-build/01-execution.md)
