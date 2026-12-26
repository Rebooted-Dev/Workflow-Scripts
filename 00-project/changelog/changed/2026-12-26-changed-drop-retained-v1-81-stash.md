# Drop retained v1.81 stash

**Date:** 2026-12-26
**Type:** changed

## Summary
- Dropped `stash@{0}` on `v1.81` (2026-09-23, "PROJECT.md single-source scheme", 8 tracked files, +214/-399, plus one untracked changelog draft) after the owner approved cleanup.
- Confirmed the exported backup at `/Users/jesse/Development/Personal/backup/Workflow-Scripts/2026-12-05-stash-v1.81-tracked.patch` still matches the stash diff by SHA-256 (`c17d39d2109125470b3f838ff05f136a9521dfa45275fa02de2d041101039a77`), alongside the untracked draft export.
- No Workflow-Scripts source or workflow content changed.

## Verification
- `git stash show -p stash@{0} | shasum -a 256` -> matched the backup patch before dropping.
- `git stash list` -> empty after the drop.
- `bash scripts/validation/check-meta-logs.sh --staged` -> OK.
- `python3 scripts/wf validate --staged` -> OK.
