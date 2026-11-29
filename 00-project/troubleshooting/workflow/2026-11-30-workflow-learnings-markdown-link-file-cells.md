# Learnings validators rejected markdown-link File cells in consumer indexes

**Date:** 2026-11-30
**Category:** workflow
**Status:** fixed

## Symptom
- `check-learnings.sh` and `health-check.sh` (`H11`) rejected `No-Hands-Writer/project/learnings/index.md` row 1 (a self-linked Markdown cell for `facts/2026-11-29-facts-haru-quiet-nonzero-frames.md`) with `file '...' does not exist` even though `facts/2026-11-29-facts-haru-quiet-nonzero-frames.md` existed on disk, and flagged all 901 rows and files as missing/orphans.

## Root Cause
- All 901 rows in `No-Hands-Writer/project/learnings/index.md` store Markdown links (`[path]` + `(path)`) in the `File` column, while `check-learnings.sh` and `wflib/learncmd.py` treated the raw cell text verbatim as a filesystem path.

## Fix
- Added Markdown-link unwrapping (extracting `target` from `[label]` + `(target)`) to `check-learnings.sh` (line validation and orphan-row `awk` check) and `scripts/wflib/learncmd.py` (`_unwrap_file_cell` in `check`, `adopt`, `digest`, and `approve`), with regression tests in `check-learnings-selftest.sh` and `test_wf_learn.py`.

## Verification
- `bash scripts/validation/check-learnings-selftest.sh` passed.
- `bash scripts/validation/wf-selftest.sh` passed (`Ran 45 tests ... OK`).
- Running `check-learnings.sh` against `No-Hands-Writer/project/learnings` passes row 1 and reports zero missing-file or orphan-entry errors across all 901 rows.
