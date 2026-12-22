# Verify branch identity separately from hook success

**Date:** 2026-12-22
**Category:** workflow
**Status:** NOTED
**Source:** file: scripts/hooks/pre-commit at 64d3cb1

## Situation
- The commit hook passed without checking the branch against `VERSION`.

## Pattern to avoid
- Treating a successful hook as proof of checks it does not run.

## Better approach
- Compare the declaration with the branch explicitly when creating a version line.

## Verification
- The [branch check](../../troubleshooting/git/2026-12-22-git-inherited-version.md#verification) exited 1 on the clean checkout at `64d3cb1`.

## Notes
- [Version correction](../../changelog/fixed/2026-12-22-fixed-branch-version.md).
