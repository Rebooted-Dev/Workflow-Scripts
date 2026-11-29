# Add VERSION check, wf --version and version references
**Date:** 2026-11-30
**Type:** added

## Summary
- Added the root `VERSION` file declaring `version=v1.83` (the `v1.82` line got its own declaration in commit `47cd99d`), making every checkout — master or worktree, direct or through a consumer symlink — self-identify its version line.
- Added `scripts/validation/check-version.sh`: compares the declaration against the checked-out branch, supports `--expect <version>` for CI (validation.yml now runs it, strict on `vX.Y` ref names), and reports-and-skips on detached HEAD. `scripts/hooks/pre-commit` runs it first, so a version/branch mismatch fails the commit.
- Added `scripts/validation/check-version-selftest.sh` (in-repo, `--expect`, non-git and git fixture cases) and the `wf --version` flag, which reads the declaration next to the running script — so `wf --version` through a consumer's `Workflow-Scripts` symlink reports that checkout's line.
- README and `00-project/AGENTS.md` now point at `VERSION` instead of restating a number (the previous `00-project/AGENTS.md` line still said `v1.81`, the drift class this replaces).

## Verification
- `bash scripts/validation/check-version.sh` → `check-version: OK (v1.83 on branch v1.83)`; selftest OK.
- `python3 scripts/wf --version` → `wf (Workflow-Scripts v1.83)`; through a consumer symlink → `v1.82`.
- `bash scripts/validation/wf-selftest.sh` → 23 tests OK (new version tests included); other validator selftests unchanged and green.
- Note for the pre-promotion merge: `v1.82` added `VERSION` with `version=v1.82` after this branch point, so merging `v1.82` into `v1.83` conflicts on that one file by design — resolve to `v1.83`.
