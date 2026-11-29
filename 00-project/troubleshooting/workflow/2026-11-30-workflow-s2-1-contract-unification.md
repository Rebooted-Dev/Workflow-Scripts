# Unifying C-1 through C-14 workflow contracts and H06 explicit PROJECT.md check

**Date:** 2026-11-30
**Category:** workflow
**Status:** fixed

## Symptom
- Shared workflow documents and templates contained conflicting rules (`C-1`–`C-14`): hardcoded agent counts and multipliers vs host `AGENTS.md` caps, concrete model names in shared prose, conflicting troubleshooting triggers, conflicting single-file vs folder changelog guidance, `ACTIVE` learnings wording discrepancies, `✅ COMPLETED` markers in non-terminal docs, parallel reviewer prompts instructing direct appends to plan files, mandatory `@PROJECT.md` import check (`H06`) conflicting with the explicit-read rule, missing security review in comprehensive audit, and an unclosed Markdown code fence in `08-kaparthy-template.md`.
- Additionally, `check-active-markdown-links.sh` flagged prose Markdown-link examples in the S1.4 changelog/troubleshooting files as broken relative links.

## Root Cause
- Independent edits across stages and templates left contradictory rules (`C-1`–`C-14`) and legacy wording locks, while `check-active-markdown-links.sh` scans inline backticked `[label]` + `(target)` pairs as real links.

## Fix
- Applied Design 5 one-rule-per-contradiction edits across `00-Meta-Workflow/00-meta/`, `00-Meta-Workflow/00-orchestrator/`, `00-project-setup/`, `01-*`–`06-*`, `AGENTS.md`, `README.md`, and `scripts/validation/health-check{,-selftest}.sh` while keeping locked tokens expected by `check-*-policy.sh` intact until S3.3.
- Reworded the S1.4 changelog/troubleshooting prose references so they describe Markdown link cells without matching literal link syntax.

## Verification
- Verified all `scripts/validation/*-selftest.sh`, policy checks, `check-active-markdown-links.sh`, `health-check.sh RadioMan-Podcaster` (`14 PASS, 1 WARN, 0 FAIL`), and `wf-selftest.sh` (`45 tests OK`) pass.
