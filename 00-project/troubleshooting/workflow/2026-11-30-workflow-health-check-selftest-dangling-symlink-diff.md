# health-check selftest fails on ubuntu (dangling symlinks + util-linux script)

**Date:** 2026-11-30
**Category:** workflow
**Status:** resolved

## Symptom
GitHub Actions `Validation` on `v1.83` failed at `Check consumer health-check self-test` in two stages:
1. `diff: .../GEMINI.md: No such file or directory` → `FAIL: broken-gemini-symlink read-only run changed its copied fixture`.
2. After that fix: `printf: write error: Broken pipe` → `FAIL: H03 decline was not reported`.
macOS local runs stayed green.

## Root Cause
1. H17 fixtures create dangling symlinks. GNU `diff -qr` exits 2 when it cannot open the target even if both trees share the same link text; BSD diff exits 0 with a warning. The selftest treated any non-zero as “fixture changed.”
2. `pty_run` used BSD `script -q /dev/null bash …` under `set -o pipefail`. util-linux `script` needs `-c 'cmd'`; without it the child exits early, the answer writer gets SIGPIPE, and the H03 decline prompt never appears in the captured output.

## Fix
1. `trees_unchanged` tolerates matching dangling-symlink `diff:` noise.
2. `pty_run` detects util-linux (`script -qefc 'true'`) and runs `script -qefc …`, and temporarily disables `pipefail` so SIGPIPE on the answer writer is harmless.

## Verification
- `bash scripts/validation/health-check-selftest.sh` → `OK` on macOS.
- Re-push `v1.83` and confirm `Check consumer health-check self-test` is green on ubuntu.

## Notes / Lessons
Portable PTY harnesses must branch BSD vs util-linux `script`, and read-only tree compares must not trust cross-platform `diff` exit codes on dangling links.
