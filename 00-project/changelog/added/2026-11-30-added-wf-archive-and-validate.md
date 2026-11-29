# Implement wf archive and wf validate with policy fixture parity (S3.1)

**Date:** 2026-11-30
**Type:** added

## Summary
- Added `scripts/wflib/archivecmd.py` implementing transactional, journaled `wf archive` (Design 4):
  - Supports both flat plans and hub bundles (`--bundle` / `--flat` / auto-detected from `Artifact lifecycle`).
  - Persists step state in `<meta-root>/.wf/archive-<slug>.json`, moves via `os.rename` without overwriting existing destinations, rebases outbound links in moved files and rewrites inbound links across active metadata and `docs/`, prepends idempotent lock-protected rows to `completed_index` and `changelog_index`, updates `TODO.md` under lock, marks `**Status:** ✅ COMPLETED`, ticks the filing pair, records `**Package filing:** VERIFIED`, runs `wf plan lint --require-tier --state` and scoped link validation on the final destination, and deletes the journal on success.
  - Supports `WF_ARCHIVE_FAIL_AFTER_STEP` for deterministic fault-injection testing (`AC-5`).
- Added `scripts/wflib/validatecmd.py` implementing `wf validate` (`--links-only`, `--policy-only`, `--scope`, `--staged`, `--range`):
  - Enforces structural workflow invariants (headings, columns, commands, status tokens, prohibited anti-patterns) without brittle exact-English sentence locks so S3.2 prose condensation preserves contract safety.
  - Implements repository active Markdown link validation and delegates version/meta-log checks cleanly.
- Added `scripts/wf_tests/test_wf_archive.py` (including AC-5 fault-injection recovery across steps 2–7 on both flat plans and hub bundles) and `scripts/wf_tests/test_wf_validate.py` (1:1 negative fixture parity with all four legacy policy selftests).

## Verification
- `bash scripts/validation/wf-selftest.sh`: Ran 57 tests OK under `-W error`.
- `python3 scripts/wf validate`: `wf validate: OK`.
- `bash scripts/validation/check-plan-selftest.sh`: `check-plan self-test OK`.
- **Troubleshooting:** not needed — straightforward feature implementation (`wf archive` and `wf validate`).
