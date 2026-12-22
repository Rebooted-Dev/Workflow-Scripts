---
name: pasta-done
description: >-
  Act as the terminal completion gate: verify every plan task and criterion
  against code, reconcile logs/TODO, and archive completed plan packages. Use
  when asked to mark complete/done, verify claimed completions, check plan
  state, or close out an active plan. Do NOT use for implementing unfinished
  tasks (pasta-build) or general docs updates (pasta-docs).
---

# Pasta Done (`pasta-done`)

## Scope Guard & Checkout Resolution

1. Resolve `<workflow-scripts>` from the active workspace (repo root if working inside `Workflow-Scripts`; otherwise check `PROJECT.md` / `AGENTS.md` for `Workflow-Scripts/`, `Shared-Links/Workflow-Scripts/`, or `workflows/`).
2. If no `Workflow-Scripts` checkout exists, tell the user and verify claims directly against source code and tests before updating plan checkboxes.
3. Resolve `<metadata-root>` per `<workflow-scripts>/00-Meta-Workflow/00-meta/naming-conventions.md` (`00-project/` for `Workflow-Scripts` itself; `project/` or host-documented path for consumer repos).

## Intent Routing

Read the target plan/report (or locate active plans under `<metadata-root>/plans/`), then read and follow the terminal gate workflow in full:

| User intent | Workflow to read & follow |
|---|---|
| Verify completion claims, mark `[✅]`, reconcile logs/TODO, or archive a completed plan package | `<workflow-scripts>/04-documentation/03-mark-completed.md` |

Only `03-mark-completed.md` holds plan-level terminal authority: choosing **Full completion** (`Verified Complete`) vs. **Reconcile only** (`Not Eligible`), applying `**Status:** ✅ COMPLETED`, ticking the designated terminal filing pair, and moving the completed package.

## Required Contracts & Verification

- **Proof before ticking `[✅]`:** verify **both** live source/doc files **and** executed test/verification/smoke evidence (re-run checks if evidence is missing, stale, or only "build green"). Never accept a bare "completed" claim without proof; normalize `[x]`/`[✓]` to `[✅]` only when verified, otherwise reset to `[ ]` with flag notes and `Open:` reasons per `<workflow-scripts>/00-Meta-Workflow/00-meta/plan-template.md`.
- **Full log, learnings & doc reconciliation:** confirm `<metadata-root>/changelog/`, `<metadata-root>/troubleshooting/` (for verified fixes/incidents), `<metadata-root>/learnings/` (when present and the work surfaced mistakes, corrections, or verified non-obvious facts — recorded as `NOTED` with cited `**Source:**` and checked via `check-learnings.sh` when present), `docs/`, and host `TODO`/Deferred & Debt match verified reality.
- Always report flagged issues first (`P0→P3`, `S0→S3`), plus two distinct statuses and the plan's actual path after running:
  `Implementation verification: VERIFIED | NOT VERIFIED`
  `Package filing: PENDING | BLOCKED | PARTIAL | VERIFIED`
- Run `bash <workflow-scripts>/scripts/validation/check-plan.sh --require-tier --state <plan>` before any filing move and again at the final archived path.

## Handoff & Overlap Boundaries

- **Tasks still need coding or test fixes:** hand off to `pasta-build` (leave plan active in Reconcile-only mode).
- **Standalone docs/changelog work with no plan close-out:** hand off to `pasta-docs`.
- **Note:** `pasta-done` supersedes any standalone `mark-completed` skill when working in a `Workflow-Scripts` repository.
