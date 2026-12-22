# P0 defects across Workflow-Scripts tooling, templates, and live skill state

**Date:** 2026-12-18
**Category:** workflow
**Status:** RESOLVED

## Symptom

A full adversarial review ([`2026-12-18-workflow-scripts-adversarial-review-261218-1740-gemini4neon.md`](../../plans/2026-12-18-workflow-scripts-adversarial-review-261218-1740-gemini4neon.md)) uncovered 14 P0 defects (`WS-01`–`WS-14`), including premature global `pasta-*` installs across 6 harnesses, committed client PII, `health-check.sh --repair` H06 doubling `AGENTS.md`, `orchestrator-review.sh` `--timeout`/`--focus` injection/traversal, `pull-workflows.sh`/`update-workflows.sh` mutating parent host repos, BSD-only `stat`/`script` breaking Linux CI, Electron `app://` path traversal and `process.execPath` fork-bomb templates, stale `be4430a` master state with unset `core.hooksPath`, `01-setup-project.md` / `03-sync-workflow-scripts.md` contradictions/crashes, and the legacy-plan `--require-tier` deadlock.

## Root Cause

- Untracked `pasta-*` drafts and unsafe inline mutation/uninstall blocks in `14-pasta-skills-setup.md` were invoked before T3 installer safety work (`WS-01`, `WS-05`).
- Client project plans were committed into `12-SEO-GEO-checklist/2026-03-18-SEO-Dashboard/` (`WS-02`).
- Tooling scripts trusted unvalidated CLI flags (`orchestrator-review.sh`), omitted physical Git-root checks (`pull-workflows.sh`, `update-workflows.sh`), copied `$target_abs` twice in `health-check.sh` H06, and relied on BSD-only utilities (`stat -f`, `script -q /dev/null <cmd>`).
- Shared templates (`01a-MACOS_ELECTRON_GUIDE.md`, `01b-electron-vite.md`, `01-setup-project.md`, `03-sync-workflow-scripts.md`, `plan-template.md`, `02-code-build/01-execution.md`) drifted from security and lifecycle invariants.

## Fix

Applied and verified all 14 P0 fixes across Waves 0–1 (see [`2026-12-18-fixed-p0-adversarial-review-remediation.md`](../../changelog/fixed/2026-12-18-fixed-p0-adversarial-review-remediation.md)) and updated the review report and `TODO.md`.

## Verification

- Confirmed `0` `pasta-*` entries remain across all 6 global harness directories with `mark-completed` and `.codex/skills/.system` untouched.
- Confirmed zero client-PII grep hits in the working tree, `HEAD == origin/v1.82` (`f0c0347`), and `core.hooksPath == scripts/hooks`.
- Ran the full validation & self-test suite including new regression tests in `check-orchestrator-review.sh`, `health-check-selftest.sh`, and `check-update-workflows.sh`.

## Notes / Lessons

- Rewrite Git history before pushing `Workflow-Scripts` to any public or newly shared remote if `12-SEO-GEO-checklist/2026-03-18-SEO-Dashboard/` commits must be purged from history.
