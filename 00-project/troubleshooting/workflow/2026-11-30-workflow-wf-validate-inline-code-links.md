# wf validate flagged literal Markdown link examples inside inline code spans

**Date:** 2026-11-30
**Category:** workflow
**Status:** fixed

## Symptom
Running `python3 Workflow-Scripts/scripts/wf --root RadioMan-Podcaster validate --links-only --scope project/plans/orchestration-revamp` reported broken links `-> rel` and `-> target` on backtick-quoted Markdown link examples, whereas `check-active-markdown-links.sh` passed.

## Cause
`_strip_fences()` in `scripts/wflib/validatecmd.py` stripped fenced code blocks (` ``` ` / `~~~`) only and left inline code spans (`` `...` ``) intact, so `_LINK_PATTERN` matched literal link syntax inside backticks.

## Fix
- Blanked out inline code spans (`` `[^`\n]+` ``) on non-fenced lines in `_strip_fences()` in `scripts/wflib/validatecmd.py`.
- Added an inline-code-span regression assertion in `scripts/wf_tests/test_wf_validate.py`.

## Verification
- `bash scripts/validation/wf-selftest.sh`: `Ran 59 tests ... OK`.
- `python3 Workflow-Scripts/scripts/wf --root RadioMan-Podcaster validate --links-only --scope project/plans/orchestration-revamp --scope project/plans/TODO.md`: `wf validate: OK`.
