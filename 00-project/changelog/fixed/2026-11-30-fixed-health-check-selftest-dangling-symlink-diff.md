# Tolerate dangling symlinks in health-check selftest tree compare

**Date:** 2026-11-30
**Type:** fixed

## Summary
- Added `trees_unchanged` so the read-only fixture compare no longer treats GNU `diff -qr` exit 2 on identical dangling symlinks (`GEMINI.md`, `.agents/skills/*`) as a content change.
- Fixed `pty_run` for util-linux `script -qefc` and disabled `pipefail` during answer injection so H03 decline prompts are captured on ubuntu.

## Verification
- Local `bash scripts/validation/health-check-selftest.sh` → `OK`.
- Unit check: matching dangling links report unchanged; a real file add reports changed.
- Paired troubleshooting: `00-project/troubleshooting/workflow/2026-11-30-workflow-health-check-selftest-dangling-symlink-diff.md`.
