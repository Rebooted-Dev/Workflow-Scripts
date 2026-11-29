# Support markdown-link File cells in check-learnings and wf learn

**Date:** 2026-11-30
**Type:** fixed

## Summary
- Updated `scripts/validation/check-learnings.sh` (row validation and orphan-entry `awk` match) and `scripts/wflib/learncmd.py` (`_unwrap_file_cell` across `check`, `adopt`, `digest`, and `approve`) to unwrap Markdown links (`[label]` paired with `(target)`) in the `File` column of `learnings/index.md` while keeping bare paths as the canonical written format.
- Added regression coverage in `scripts/validation/check-learnings-selftest.sh` and `scripts/wf_tests/test_wf_learn.py` (`test_markdown_link_file_cell_accepted_across_learn_verbs`).

## Verification
- `bash scripts/validation/check-learnings-selftest.sh`: OK.
- `bash scripts/validation/wf-selftest.sh`: Ran 45 tests OK under `-W error`.
- `bash scripts/validation/check-learnings.sh /Users/jesse/Development/Personal/No-Hands-Writer/project/learnings`: row 1 (`facts/2026-11-29-facts-haru-quiet-nonzero-frames.md`) and all canonical self-linked Markdown file references pass; 0 orphan/missing-file errors across 901 rows (remaining warnings are NHW's out-of-scope custom categories and pre-cutoff sections).
- Paired troubleshooting entry: `00-project/troubleshooting/workflow/2026-11-30-workflow-learnings-markdown-link-file-cells.md`.
