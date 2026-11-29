# BSD vs util-linux script and dangling symlink diff exits

**Date:** 2026-11-30
**Category:** tooling
**Status:** NOTED
**Source:** command: GitHub Actions Validation `46296794023` / `46297183932` failure logs vs macOS `health-check-selftest.sh` OK

---

## Situation
- ubuntu CI failed `health-check-selftest` after H17 dangling-symlink fixtures and repair `pty_run` landed; macOS stayed green.

## Pattern to avoid
- Assuming BSD `script -q typescript cmd args` and GNU `diff -qr` exit codes match util-linux behavior on Linux runners.

## Better approach
- Detect util-linux with `script -qefc 'true'` and use `script -qefc 'cmd' typescript`; disable `pipefail` while feeding answers.
- For read-only tree compares, treat GNU `diff` exit 2 plus matching dangling `readlink` targets as unchanged.

## Verification
- `bash scripts/validation/health-check-selftest.sh` → OK on macOS after the fix.
- GitHub Actions Validation run `46297659515` on `c428ef4` → success (health-check selftest green).

## Notes
- Filed with `c428ef4` selftest fixes; Validation `46297659515` success.
