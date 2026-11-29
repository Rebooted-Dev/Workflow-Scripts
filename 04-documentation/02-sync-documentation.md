# Workflow: Sync Documentation

## Purpose
Audit `docs/` against the codebase and bring documentation into conformance using [`./00-doc-templates.md`](./00-doc-templates.md) and [`../00-Meta-Workflow/00-meta/severity-priority-rubric.md`](../00-Meta-Workflow/00-meta/severity-priority-rubric.md) (order fixes P0→P3; never include secret values, only env var names).

## Steps
1. **Scan codebase & inventory docs:** size any delegated scan via [`../00-Meta-Workflow/00-meta/workflow-applicability.md`](../00-Meta-Workflow/00-meta/workflow-applicability.md) (batch file reads per domain). Tag discrepancies P0 (wrong/unsafe usage) → P1 (missing critical flow) → P2 (structure/cross-links) → P3 (diagrams/polish).
2. **Fix in priority order:** resolve contradictions first, fill missing critical docs next, reorganize `docs/` only when navigation/duplication pain justifies it, and consider [`./09-optional.md`](./09-optional.md) add-ons and [`./ascii-art-prompts.md`](./ascii-art-prompts.md) diagrams where helpful.
3. **Normalize & log:** align touched files with [`./00-doc-templates.md`](./00-doc-templates.md) (or add a short "How to read this" note), cross-link related docs, and record changes via `wf log docs "<title>"`. Mark standalone sync reports `Complete` in their report header; only [`03-mark-completed.md`](./03-mark-completed.md) writes the plan-level `**Status:** ✅ COMPLETED` marker.

## Related
[`01-create-docs.md`](./01-create-docs.md) · [`00-doc-templates.md`](./00-doc-templates.md) · [`03-mark-completed.md`](./03-mark-completed.md) · [`../02-code-build/01-execution.md`](../02-code-build/01-execution.md)
