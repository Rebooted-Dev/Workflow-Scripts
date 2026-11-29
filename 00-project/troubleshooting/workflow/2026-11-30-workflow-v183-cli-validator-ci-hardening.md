# Hardening v1.83 wf CLI concurrency, validator edge cases, and CI selftest gaps

**Date:** 2026-11-30
**Category:** workflow
**Status:** fixed

## Symptom
- `scripts/validation/health-check-selftest.sh` failed (`fatal: cannot change to '.../cases/healthy/Workflow-Scripts': No such file or directory`, `FAIL H02`, `FAIL H03`).
- `scripts/validation/check-plan.sh` misread lines mentioning `Open:` in task prose before the real `Open:` reason, and `--fix` rewrote `- [x]` checkboxes inside fenced code blocks and skipped lines containing `Open:` in prose.
- `wf` CLI (`scripts/wflib/`) had a no-op hash check in `prepend_row`, fixed `.wf-tmp` filename, unowned lock unlinking / TOCTOU stale-lock stealing, split-brain risk in `wf learn approve`, `wf learn check --fix` exiting `1` after fixing, newline injection in single-line index fields, and 12 `ResourceWarning`s in `test_wf_learn.py`.
- `.github/workflows/validation.yml` omitted 3 selftests (including `health-check-selftest.sh`), silently passed `check-version.sh` on `pull_request` merge refs, and fell back to `HEAD~1` on new branch pushes; `scripts/hooks/pre-commit` skipped plans with malformed `**Tier:**` headers.

## Root Cause
- Git does not track empty directories, so fixture copies lacked `healthy/Workflow-Scripts` and `project/troubleshooting/build` before `git init` and `health-check.sh` ran, and `local root="$(make_case ...)"` masked subshell errors under `set -e`.
- `check-plan.sh` used `index(line, "Open:")` (first match instead of last) and `--fix` lacked fence-state and field-boundary checks.
- `wflib/common.py` read the index twice inside `Lock` without accepting an external pre-read hash, used a deterministic temp path, and unlinked locks without verifying a lock token; `wflib/learncmd.py` flipped entry status before updating `index.md` without rollback.

## Fix
- Created missing fixture directories inside `health-check-selftest.sh` helpers and enforced `set -euo pipefail` inside subshells.
- Updated `check-plan.sh`, `check-learnings.sh`, `check-version.sh`, `scripts/hooks/pre-commit`, and `.github/workflows/validation.yml` with regression fixtures and tests.
- Hardened `wflib/common.py`, `wflib/learncmd.py`, `wflib/logcmd.py`, `scripts/wf`, and `scripts/wf_tests/` (running under `-W error`).

## Verification
- All 21 scripts in `scripts/validation/` (`check-active-markdown-links*.sh`, `check-version*.sh`, policy checks & selftests, `check-plan-selftest.sh`, `check-learnings-selftest.sh`, `check-meta-logs-selftest.sh`, `health-check-selftest.sh`, and `wf-selftest.sh` with 44 tests in 7.638s) exited `0`.

## Notes
- Findings originated from the post-S1 verification audit documented in `RadioMan-Podcaster/project/plans/orchestration-revamp/2026-11-30-workflow-scripts-v1-83-verification-and-review-report.md`.
