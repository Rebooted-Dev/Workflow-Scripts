# Workflow: Plan Review

## Purpose
Review a draft plan for correctness, risk, feasibility, and contract compliance, appending a single consolidated addendum (or writing read-only `PLAN.reviews/` reports when parallel).

## Steps
1. **Contract, Change Surface, & Artifact Lifecycle:**
   - Re-run every Change Surface search and flag missing/stale sites.
   - Verify tier sections, `Decision` options/reversibility, `Files:`/`Verify:` fields, `## Artifact lifecycle` inventory, and exactly one gate-owned terminal filing pair via [`../00-Meta-Workflow/00-meta/plan-template.md`](../00-Meta-Workflow/00-meta/plan-template.md).
   - Run `wf plan lint --require-tier <plan>` (or `check-plan.sh --require-tier`) and report failures as findings.
   - Assess Design against [engineering standards §1–§3](../00-Meta-Workflow/00-meta/engineering-standards.md) and claims against [review evidence quality](../00-Meta-Workflow/00-meta/review-workflow-core.md#evidence-quality).
2. **Delegated validation & review lenses:** size any delegation via [`workflow-applicability.md`](../00-Meta-Workflow/00-meta/workflow-applicability.md) with non-overlapping read-only scopes. Assess defects, security, scope/over-engineering (push speculative refactors to P3; an enabling refactor is in scope when required to make the planned fix correct and verifiable), failure modes, pre-mortem, and feasibility.
3. **Score & record findings (P0→P3, S0→S3 per [`severity-priority-rubric.md`](../00-Meta-Workflow/00-meta/severity-priority-rubric.md)):**
   - Single-writer rule: only the plan owner writes to `PLAN.md`. Parallel reviewers always write read-only files under `PLAN.reviews/PLAN.review.<model>.YYYY-MM-DD-HH-MM.md`.
   - Start any appended addendum with `## Current state` (open items + disposition, or explicit none) and `YYYY-MM-DD HH:MM (local time, 24h) - Plan Review (Model: <model-name>)`. Write new tasks as `[ ]` checkboxes under `## Tasks` and re-run `wf plan lint <plan>` after editing.
   - Do not modify application source code during plan review.

## Related
[`02-finalise-plan.md`](./02-finalise-plan.md) · [`03-plan-review-and-finalise.md`](./03-plan-review-and-finalise.md) · [`../02-code-build/01-execution.md`](../02-code-build/01-execution.md)
