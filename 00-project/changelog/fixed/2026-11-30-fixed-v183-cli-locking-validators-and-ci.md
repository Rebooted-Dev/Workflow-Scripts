# Harden wf CLI locking, validator edge cases, CI coverage, and README parity

**Date:** 2026-11-30
**Type:** fixed

## Summary
- **wf CLI (`scripts/wf`, `scripts/wflib/*.py`):**
  - Replaced the fixed `.wf-tmp` path in `_atomic_write` with unique `tempfile.NamedTemporaryFile` writes, added PID+nonce ownership checks and serialized stale-lock (`>60s`) reclaim in `Lock`, and added optional `expected_hash` external-write detection in `prepend_row`.
  - Protected `wf learn approve` against split-brain updates by validating upfront, catching `LockError`, tolerating trailing whitespace on `| NOTED |`, and rolling back the entry file if updating `index.md` fails.
  - Added `os.makedirs` in `wf learn add`, moved `wf log` / `wf trouble` existence checks inside `Lock` (restoring orphan index rows when an entry file already exists), rejected `\n`/`\r` in single-line fields (`title`, `rule`, `notes`, `symptom`, `source`), validated calendar dates with `datetime.date.fromisoformat`, added `Conf` defaults for `completed_dir` and index paths, guarded `wf init` against silent overwrite (`--upgrade` / `--force` and non-empty category validation), and fixed `wf learn check --fix` exit status, heading regex detection, malformed row flagging, and the legacy summary line.
  - Fixed 12 `ResourceWarning` file leaks and added 21 regression tests in `scripts/wf_tests/` (44 tests total, running under `-W error` in `wf-selftest.sh`).
- **Validators, hooks & CI (`scripts/validation/`, `scripts/hooks/pre-commit`, `.github/workflows/validation.yml`):**
  - Fixed `health-check-selftest.sh` (`mkdir -p` for missing fixture dirs `Workflow-Scripts` and `project/troubleshooting/build`, plus `set -euo pipefail` in subshell helpers).
  - Fixed `check-plan.sh` to read the *last* `Open:` token (`open_reason_ok`), skip fenced code blocks and prose `Open:` collisions in `--fix`, recognize Unicode ticks (`✓`, `✔`, `☑`) in `is_checkbox_line`, and reset `in_tasks`/`in_decision` on `# ` headings, with 6 new fixtures in `check-plan-selftest.sh`.
  - Fixed `check-learnings.sh` (`entry_source` whitespace trim, case-insensitive `unverified*` check, `awk` column matching for `index.md` links) and `check-version.sh` (missing/empty `--expect` argument exits `2`).
  - Added `health-check-selftest.sh`, `check-codex-deployment-guidance-selftest.sh`, and `check-completion-chain-policy-selftest.sh` to `.github/workflows/validation.yml`; fixed `pull_request` version-branch resolution (`GITHUB_HEAD_REF`/`GITHUB_BASE_REF`) and all-zeros `BASE_SHA` fallback; updated `scripts/hooks/pre-commit` to validate any staged plan with a `**Tier:**` line.
- **Docs (`00-Meta-Workflow/README.md`):**
  - Removed the unplanned `"runtime-neutral adapters"` claim at line 24 to match the `v1.83` revamp v2 plan.

## Cross-repo link
- Paired host record: `RadioMan-Podcaster/project/changelog/docs/2026-11-30-docs-reconcile-project-symlink-and-v2-plan-parity.md`.

## Verification
- All 21 validator and selftest scripts in `scripts/validation/` passed (exit `0`), including `health-check-selftest.sh` (`OK`) and `wf-selftest.sh` (`Ran 44 tests in 7.638s OK` under `-W error`).
- Paired troubleshooting entry: `00-project/troubleshooting/workflow/2026-11-30-workflow-v183-cli-validator-ci-hardening.md`.
