# Ignore inline code spans in wf validate --links-only

**Date:** 2026-11-30
**Type:** fixed

## Summary
- Updated `_strip_fences()` in `scripts/wflib/validatecmd.py` to blank out inline Markdown code spans on non-fenced lines so literal Markdown link examples inside backticks are not flagged as broken relative links, matching `check-active-markdown-links.sh`.
- Added regression coverage in `scripts/wf_tests/test_wf_validate.py`.

## Verification
- `python3 scripts/wf validate` (`wf validate: OK`) and `bash scripts/validation/wf-selftest.sh` (`59 tests OK`).
- `python3 Workflow-Scripts/scripts/wf --root RadioMan-Podcaster validate --links-only --scope project/plans/orchestration-revamp --scope project/plans/TODO.md`: `wf validate: OK`.
- **Troubleshooting:** [`00-project/troubleshooting/workflow/2026-11-30-workflow-wf-validate-inline-code-links.md`](../../troubleshooting/workflow/2026-11-30-workflow-wf-validate-inline-code-links.md).
