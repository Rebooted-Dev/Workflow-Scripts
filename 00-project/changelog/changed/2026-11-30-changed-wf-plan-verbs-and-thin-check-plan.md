# Implement wf plan verbs and thin check-plan wrapper (S2.2)

**Date:** 2026-11-30
**Type:** changed

## Summary
- Added `scripts/wflib/plancmd.py` and wired `wf plan {init,lint,set-status,tasks,split}` into `scripts/wf`:
  - `wf plan init --tier T1|T2|T3 <path>`: scaffolds tiered plans with `**Status:** DRAFT`, `## Artifact lifecycle`, and the terminal filing pair (per D-5).
  - `wf plan lint [--require-tier] [--state] [--fix] <plan>`: tracks `## Success criteria` case-insensitively, never promotes `[✅]` under `--fix`, skips unreasoned `Open:` enforcement when `**Status:**` is `DRAFT`, checks the last `Open:` token, removes the `minimal` Decision vocabulary requirement, requires `Chosen` on canonical active/approved `T2`/`T3` plans, normalizes `IN PROGRESS`/`IN_PROGRESS`, and warns with count for checkboxes outside `## Tasks` and `## Success Criteria`.
  - `wf plan set-status <plan> <status>`: validates transitions (`DRAFT`, `APPROVED`, `IN_PROGRESS`/`IN PROGRESS`, `COMPLETED`, `SUPERSEDED`, `RETIRED`), blocking `APPROVED`/`IN_PROGRESS`/`COMPLETED` while any box lacks an `Open:` reason or required tier/sections.
  - `wf plan tasks <plan> --format json`: exports structured tasks, sub-tasks, criteria, outside checkboxes, status, and `state_ok` matching `check-plan.sh --state`.
  - `wf plan split <plan> --tasks <ids> --to <new-plan>`: splits selected tasks to a child plan, marks parent tasks `Open: deferred — split to ...`, updates `## Artifact lifecycle` on both plans, and updates `TODO.md` under lock when configured.
- Converted `scripts/validation/check-plan.sh` into a thin wrapper calling `wf plan lint --prog check-plan`.
- Added unit tests (`scripts/wf_tests/test_wf_plan.py`) and fixtures (`t2-no-minimal-pass.md`, `t2-missing-chosen-fail.md`, `t1-draft-unreasoned-pass.md`, `boxes-outside-tasks-warn.md`).

## Verification
- `bash scripts/validation/wf-selftest.sh`: Ran 50 tests OK under `-W error`.
- `bash scripts/validation/check-plan-selftest.sh`: `check-plan self-test OK`.
- `bash scripts/validation/check-active-markdown-links.sh`: `Active markdown links OK`.
- AC-8 cross-check across all 25 active plans in `RadioMan-Podcaster/project/plans/`: 25/25 `wf plan tasks --format json` `state_ok` results matched `check-plan.sh --state` (25/25 passing).
- **Troubleshooting:** not needed — straightforward feature implementation (`wf plan` verbs) with no debugging workarounds.
