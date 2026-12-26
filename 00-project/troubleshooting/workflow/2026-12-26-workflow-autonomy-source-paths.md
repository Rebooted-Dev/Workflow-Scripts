# Original autonomy drafts use paths from the parent directory

**Date:** 2026-12-26
**Category:** workflow
**Status:** OPEN — pre-existing source references

## Symptom
Both source drafts passed T3 state lint. The scoped link check found 24 missing targets before the unified draft was created.

## Root Cause
The two files are under `00-project/plans/autonomy-improvements/` but their references assume `00-project/plans/`. The prior TODO and changelog still point to a file directly in `plans/`. The lifecycle inventories use that location too.

## Fix
The new plan uses the actual folder depth. For the original files, preserve the untracked inputs pending owner reconciliation. Before submitting those inputs, rebase relative destinations by one directory, update both source locators and correct the inbound TODO and changelog targets. Do not move siblings together by default.

## Verification
Run `bash scripts/validation/check-active-markdown-links.sh --scope 00-project/plans/autonomy-improvements --scope 00-project/plans/TODO.md --scope 00-project/changelog/docs/2026-12-26-docs-bounded-agent-learnings-plan.md`. The original counts were 16 engineering, six learning and two inbound. Require zero before a combined submission.

## Notes / Lessons
Structural plan lint and Markdown link validation test different things. See the [input fingerprints](../../research/autonomy-reconciliation-261226-1227-gpt-6-3-astra.md).
