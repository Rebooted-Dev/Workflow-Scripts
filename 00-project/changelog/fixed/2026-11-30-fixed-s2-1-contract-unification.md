# Unify S2.1 workflow contracts (C-1 through C-14)

**Date:** 2026-11-30
**Type:** fixed

## Summary
- Unified the `C-1`–`C-14` contract contradictions across `00-Meta-Workflow/00-meta/`, `00-Meta-Workflow/00-orchestrator/`, `00-project-setup/`, `01-planning-and-organizing/`, `03-debugging/`, `04-documentation/`, `05-review/`, `06-security/`, `AGENTS.md`, `README.md`, and `scripts/validation/health-check{,-selftest}.sh`:
  - `C-1`/`CP-5`: bounded parallel fan-out to the host cap declared in the host `AGENTS.md` (default 6 when unset) and removed per-item agent multipliers and hardcoded 13-agent/3–6-agent mandates.
  - `C-2`: removed concrete model names (`gpt-*`, `claude-*`, `gemini`) from active shared workflow prose, examples, and orchestrator docs.
  - `C-3`/`D-1`: unified the troubleshooting trigger to "investigation was needed to find the cause" with recorded waiver line.
  - `C-4`: standardized folder-based changelogs (`<metadata-root>/changelog/`) and marked single-file `CHANGELOG.md` as legacy.
  - `C-5`: required developer approval (`**Approved:**` date + non-`unverified` source) for `ACTIVE` learnings across `AGENTS.md` and `01-setup-project.md`.
  - `C-6`/`C-7`/`D-4`/`D-5`: updated `plan-template.md` with the D-4 status set, `wf plan init` T1 inventory/filing generation, and removal of the `minimal` Decision vocabulary requirement while keeping policy-checked tokens intact until S3.3.
  - `C-8`: restricted `✅ COMPLETED` status writing to `03-mark-completed.md`.
  - `C-9`: updated `orchestrator-review.sh`, `orchestrator-plan-review.md`, and `01-plan-review.md` so parallel reviewers write read-only files under `PLAN.reviews/` rather than appending directly to the plan file.
  - `C-11`: clarified single naming rules per artifact in `naming-conventions.md` and `glossary.md`.
  - `C-12`: updated `01-setup-project.md`, `12-health-check.md`, and `health-check.sh` (`H06`) so `Read \`PROJECT.md\` before starting work` passes directly (`@PROJECT.md` remains optional).
  - `C-13`: added `06-security/01-security-review.md` to `05-comprehensive-audit.md` and reconciled test-file inspection in `01-code-review.md`.
  - `C-14`: closed the unclosed Python fence and updated the heading in `00-project-setup/08-kaparthy-template.md`.
- Also avoided literal broken-link prose patterns in the S1.4 changelog and troubleshooting entries so `check-active-markdown-links.sh` passes cleanly.

## Verification
- Active-workflow `rg` confirmed no remaining concrete model names or `3–6` caps across `00-Meta-Workflow/00-meta`, `00-Meta-Workflow/00-orchestrator`, `00-project-setup`, `01-*`–`06-*`, `AGENTS.md`, `README.md`, and `User-Manual`.
- `bash scripts/validation/check-active-markdown-links.sh`, all policy checks (`check-{artifact-lifecycle,completion-chain,planning-build,review-workflow}-policy.sh`), `health-check-selftest.sh`, `health-check.sh RadioMan-Podcaster` (`14 PASS, 1 WARN, 0 FAIL`), and `wf-selftest.sh` (`Ran 45 tests ... OK`) passed.
- Paired troubleshooting entry: `00-project/troubleshooting/workflow/2026-11-30-workflow-s2-1-contract-unification.md`.
