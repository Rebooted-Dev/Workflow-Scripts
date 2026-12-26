# Lifecycle proposal pointed to the former active quality plan

**Date:** 2026-12-26
**Category:** workflow
**Status:** RESOLVED

## Symptom
The scoped Markdown check reported two missing targets in the engineering-quality proposal, originally at lines 9 and 260. The learnings check separately reported absent `code/` and `communication/` directories.

## Root Cause
The historical banner and revision log still referenced the active directory after the September quality plan was filed. Neither empty learning category had a tracked file to preserve it on checkout.

## Fix
Point both references to the [archived implementation plan](../../plans-completed/implementation/2026-09-25-planning-and-build-workflow-quality-implementation-plan.md). Preserve its status and the review history. Use `.gitkeep` files in both empty learning categories, as in the linked checkout.

## Verification
`bash scripts/validation/check-active-markdown-links.sh --scope 00-project/plans/Drag-Free-v2/2026-07-06-engineering-quality-and-lifecycle-proposal.md --scope 00-project/plans/TODO.md` returned `Active markdown links OK`.
`bash scripts/validation/check-learnings.sh` returned `OK (28 rows, 28 entries)` after adding the category markers.

## Notes / Lessons
Check the actual consuming checkout. The linked checkout already had the corrected targets.
