# health-check selftest fails on ubuntu when comparing dangling symlinks

**Date:** 2026-11-30
**Category:** workflow
**Status:** resolved

## Symptom
GitHub Actions `Validation` on `v1.83` failed at `Check consumer health-check self-test` with:
`diff: .../before-broken-gemini-symlink/GEMINI.md: No such file or directory` and
`health-check-selftest: FAIL: broken-gemini-symlink read-only run changed its copied fixture`.
macOS local runs printed the same `diff:` lines but still exited 0.

## Root Cause
H17 fixtures create dangling symlinks (`GEMINI.md` → `MISSING.md`, broken entries under `.agents/skills/`). The selftest used `diff -qr` to assert the health-check is read-only. GNU diff on ubuntu returns exit status 2 when it cannot open a dangling symlink target, even when both trees have the same link text. The selftest treated any non-zero exit as “fixture changed.” BSD diff on macOS returns 0 with a stderr warning, so the bug was Linux-only.

## Fix
Replace the bare `diff -qr` check in `run_case` with `trees_unchanged`, which accepts exit 0, fails on exit 1 (real differences), and on exit ≥2 only ignores `diff: …: No such file or directory` lines when both sides still have matching dangling symlink targets.

## Verification
- `bash scripts/validation/health-check-selftest.sh` → `OK` on macOS.
- Re-push `v1.83` and confirm `Check consumer health-check self-test` is green on ubuntu.

## Notes / Lessons
Portable selftests that assert “read-only” must not rely on GNU vs BSD `diff` exit codes for dangling symlinks; compare link text explicitly when diff reports trouble.
