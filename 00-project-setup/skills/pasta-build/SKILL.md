---
name: pasta-build
description: >-
  Implement and verify an approved plan using Workflow-Scripts execution and
  confirmation gates. Use when executing plan phases, confirming code against a
  plan, running the review-finalise-commit-execute pipeline, or sustaining
  multi-turn plan execution. Do NOT use for creating/reviewing plans without
  building (pasta-plan) or standalone plan archival (pasta-done).
---

# Pasta Build (`pasta-build`)

## Scope Guard & Checkout Resolution

1. Resolve `<workflow-scripts>` from the active workspace (repo root if working inside `Workflow-Scripts`; otherwise check `PROJECT.md` / `AGENTS.md` for `Workflow-Scripts/`, `Shared-Links/Workflow-Scripts/`, or `workflows/`).
2. If no `Workflow-Scripts` checkout exists, tell the user and proceed carefully with project build/test commands without fabricating workflow paths.
3. Resolve `<metadata-root>` per `<workflow-scripts>/00-Meta-Workflow/00-meta/naming-conventions.md` (`00-project/` for `Workflow-Scripts` itself; `project/` or host-documented path for consumer repos).

## Intent Routing

Read the user's request and attached plan, then read and follow the matching workflow file:

| User intent | Workflow to read & follow |
|---|---|
| Execute phases of an approved plan | `<workflow-scripts>/02-code-build/01-execution.md` |
| Verify/confirm completed implementation against plan | `<workflow-scripts>/02-code-build/02-confirm-execution.md` |
| Execute plan and confirm completeness in one run (default) | `<workflow-scripts>/02-code-build/03-execute-and-confirm.md` |
| Review + finalise plan, commit planning checkpoint, then execute | `<workflow-scripts>/02-code-build/04-review-finalise-commit-execute.md` |
| Multi-turn / sustained autonomous execution from agreed plan | `<workflow-scripts>/02-code-build/05-sustained-autonomous-execution.md` |

If intent is genuinely ambiguous, ask **one** short question with at most 3 options before editing code.

## Required Contracts & Verification

- **Proof-of-implementation bar (never merely report completion):** Never mark a task `[✅]` or claim a phase/build complete solely because code was written or a single build passed. Execute and cite observed command output for: (a) project verify command (build/lint/typecheck per `AGENTS.md`/scripts), (b) automated tests (existing suite + new/updated tests covering the change), (c) runtime/acceptance smoke of the real changed flow when user-facing or runtime-dependent, and (d) `git diff` hygiene + re-running `## Change Surface` searches. Skipped or blocked checks are **unresolved evidence (not success)** — keep the box `[ ]` with `Open: blocked — <reason>`.
- **Mandatory logs, learnings & `03-mark-completed.md` close-out:**
  - Read `<metadata-root>/learnings/index.md` (`ACTIVE` entries) before non-trivial work.
  - After code changes, update owning-repo `<metadata-root>/changelog/`, `<metadata-root>/troubleshooting/` (when fixing a bug, issue, or non-trivial problem), and `<metadata-root>/learnings/` (record any mistake, user correction, or verified non-obvious fact as `NOTED` with cited `**Source:**` per `<workflow-scripts>/00-project-setup/11-agent-learnings.md`; run `check-learnings.sh` when present).
  - Follow `<workflow-scripts>/00-Meta-Workflow/00-meta/engineering-standards.md` and the Marking Contract in `plan-template.md`; **always** finish every build by running `<workflow-scripts>/04-documentation/03-mark-completed.md` (`pasta-done`) — **Full completion** mode when `Verified Complete`, **Reconcile only** mode when `Not Eligible` — and confirm `bash <workflow-scripts>/scripts/validation/check-plan.sh --require-tier --state <plan-at-actual-path>` prints `OK`. Never apply `**Status:** ✅ COMPLETED`, tick the terminal filing pair, or archive a plan directly inside `pasta-build`.

## Handoff & Overlap Boundaries

- **Execution discipline:** `pstack` (`/poteto-mode`) and TDD craft compose inside `pasta-build` phases; `pasta-build` owns proof-of-work verification, plan state, and the mandatory `03-mark-completed.md` terminal gate.
- **Standalone plan verification/archival:** hand off to `pasta-done`.
- **No plan exists yet:** hand off to `pasta-plan`.
