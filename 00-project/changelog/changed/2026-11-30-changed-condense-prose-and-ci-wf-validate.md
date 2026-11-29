# Condense workflow prose and swap CI/pre-commit to wf validate (S3.2, S3.3)

**Date:** 2026-11-30
**Type:** changed

## Summary
- **S3.2 prose condensation & personal-path removal:**
  - Reduced the AC-6 execution/confirm/gate/plan-template read path from **685 lines** to **190 lines** (`01-execution.md` 32 + `02-confirm-execution.md` 20 + `03-execute-and-confirm.md` 15 + `03-mark-completed.md` 49 + `plan-template.md` 74), a 72.3% reduction with every contract invariant preserved.
  - Condensed `03-mark-completed.md` to `wf archive` as the primary path plus a ≤40-line manual fallback.
  - Condensed `00-project-setup/01-setup-project.md` (1,477 → 102 lines), `01-planning-and-organizing/{00-research-and-plan,01-plan-review,02-finalise-plan}.md`, `03-debugging/02-bug-fix-workflow.md`, `04-documentation/02-sync-documentation.md`, `02-code-build/05-sustained-autonomous-execution.md`, and `User-Manual/from-idea-to-autonomous-build.md` around the `wf` CLI verbs.
  - Stripped personal paths from `00-project-setup/03-sync-workflow-scripts.md` and `00-project-setup/09-seo-skill-setup.md`.
- **S3.3 CI & pre-commit swap + legacy policy script retirement:**
  - Swapped `.github/workflows/validation.yml` and `scripts/hooks/pre-commit` to run `python3 scripts/wf validate` and `bash scripts/validation/wf-selftest.sh` (which runs 1:1 parity tests for all retired policy fixtures).
  - Deleted `check-artifact-lifecycle-policy{,-selftest}.sh`, `check-completion-chain-policy{,-selftest}.sh`, `check-planning-build-policy{,-selftest}.sh`, and `check-review-workflow-policy.sh`, and updated `scripts/README.md`, `05-review/{00-dependencies,05-comprehensive-audit}.md`, and `User-Manual/README.md`.

## Verification
- `python3 scripts/wf validate`: `wf validate: OK`
- `bash scripts/validation/wf-selftest.sh`: `Ran 57 tests ... OK` (with `-W error`)
- `bash scripts/validation/check-active-markdown-links.sh`, `check-plan-selftest.sh`, `check-learnings-selftest.sh`, `health-check-selftest.sh`, `check-version-selftest.sh`, `check-meta-logs-selftest.sh`, `check-orchestrator-review.sh`, `check-sync-workflow-scripts.sh`, `check-update-workflows.sh`, `check-artifact-filing-selftest.sh`, `check-codex-deployment-guidance-selftest.sh`: all passed.
- **Note:** GitHub Actions `ubuntu-latest` CI verification for `v1.83` awaits owner-authorized push (**D-7**).
- **Troubleshooting:** not needed — planned S3.2 documentation condensation and S3.3 CI swap.
