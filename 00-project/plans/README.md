# Plans – Map to Project Directory

This directory holds the **map** to the `00-project/` structure and is the place for **active plan documents** for Workflow-Scripts meta work. Completed plans are filed under **`plans-completed/<category>/`** (default) or **`changelog/plans/`** when explicitly requested — not here.

## Project directory map

- **KIV/** – Keep in view / backlog
- **research/** – Research and discovery artifacts
- **build/** – Build artifacts (optional; active plans can live here or in this directory)
- **plans/** – **Active plan documents** (this directory). Put implementation plans, proposals, and in-progress plan docs here (e.g. `plans/yyyy-mm-dd-plan-name.md`). Also holds `README.md` (this file) and `TODO.md` (current task list).
- **plans-completed/** – **Default** completed-plan archive: category folders + `index.md` (see `plans-completed/README.md`)
- **changelog/** – Change entries by type. The terminal gate records filed plans in `changelog/index.md` with type `plan`.
- **troubleshooting/** – Troubleshooting entries by category and index
- **docs/** – Project documentation; **`docs/agents/`** holds agent-facing detailed guides

## Where to put things

- **Active implementation plan** → `plans/`; reviews, audits, investigation findings and standalone reports → `research/`. Keep existing historical material in place.
- **Change entry** → `changelog/<type>/` + row in `changelog/index.md`
- **Completed plan** → run the [terminal gate](../../04-documentation/03-mark-completed.md). Only the gate may verify and file the package under `plans-completed/<category>/` and update both indexes. Leave unverified work active.
- **Troubleshooting entry** → `troubleshooting/<category>/` + row in `troubleshooting/index.md`
- **Agent documentation** → `docs/agents/`

## Current tasks

See **plans/TODO.md** for the current task list. Keep it updated as tasks involving the project dir are completed.

Recently completed (2026-10-06): [Plan-artifact completion filing — T3 plan + retained proposal](../plans-completed/implementation/2026-10-06-plan-artifact-completion-filing-proposal-261006-1504-gpt6sol.md) — filed and **verified complete** via the terminal gate (✅ COMPLETED; Implementation VERIFIED + Package VERIFIED; final merged CI-equivalent suite green: scoped links 31 CLI cases, lifecycle 29 mutations + baseline, filing rehearsal S1–S5 + S2b; post-edit combined lint, archived scoped + full active link checks, and `git diff --check` all pass; committed (`c4b4d15`) and pushed to `v1.82`). Adoption logged in [`../changelog/fixed/2026-10-06-fixed-plan-artifact-completion-filing.md`](../changelog/fixed/2026-10-06-fixed-plan-artifact-completion-filing.md) with paired troubleshooting entry [`../troubleshooting/workflow/2026-10-06-workflow-plan-artifact-completion-filing.md`](../troubleshooting/workflow/2026-10-06-workflow-plan-artifact-completion-filing.md).
