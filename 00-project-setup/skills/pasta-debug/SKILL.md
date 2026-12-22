---
name: pasta-debug
description: >-
  Diagnose and fix non-security bugs using Workflow-Scripts hypothesis-driven
  debugging. Use when triaging error logs, reproducing failures, isolating root
  causes, writing a bug description escalation report, or fixing failing
  behavior with regression tests. Do NOT use for security vulnerabilities
  (pasta-secure) or routine code reviews (pasta-review).
---

# Pasta Debug (`pasta-debug`)

## Scope Guard & Checkout Resolution

1. Resolve `<workflow-scripts>` from the active workspace (repo root if working inside `Workflow-Scripts`; otherwise check `PROJECT.md` / `AGENTS.md` for `Workflow-Scripts/`, `Shared-Links/Workflow-Scripts/`, or `workflows/`).
2. If no `Workflow-Scripts` checkout exists, tell the user and use systematic evidence-first debugging without inventing workflow paths.
3. Resolve `<metadata-root>` per `<workflow-scripts>/00-Meta-Workflow/00-meta/naming-conventions.md` (`00-project/` for `Workflow-Scripts` itself; `project/` or host-documented path for consumer repos).

## Intent Routing

Read the user's request and any error/log artifacts, then read and follow the matching workflow file:

| User intent | Workflow to read & follow |
|---|---|
| Investigate and fix a bug (default; mandatory immediate entry for P0/S0) | `<workflow-scripts>/03-debugging/02-bug-fix-workflow.md` |
| Write a reproduction-ready bug escalation report (without editing code) | `<workflow-scripts>/03-debugging/01-bug-description.md` |

For P0/S0 incidents, enter `02-bug-fix-workflow.md` immediately for containment/remediation; `01-bug-description.md` may run in parallel and is never a gate. If intent is unclear (report-only vs. fix), ask **one** short question with at most 2 options.

## Required Contracts & Verification

- **Evidence-first intake:** read `<metadata-root>/learnings/index.md` (`ACTIVE` entries) and inspect named runtime/error/console artifacts before editing code.
- **Proof-of-fix bar (never merely report fixed):** reproduce the failure first when feasible, implement the minimal root-cause fix, add/run a regression test when it fits, execute the project verify command + test suite + runtime smoke test, and cite observed pass/fail command output. Follow `<workflow-scripts>/00-Meta-Workflow/00-meta/workflow-applicability.md` and `severity-priority-rubric.md`.
- **Logs & learnings:** update **both** `<metadata-root>/changelog/fixed/` and `<metadata-root>/troubleshooting/<category>/` (+ indexes, newest row at top; waive troubleshooting only for typos/formatting with `**Troubleshooting:** not needed`), and record any mistake, correction, or verified non-obvious pitfall in `<metadata-root>/learnings/` as `NOTED` with cited `**Source:**` (link troubleshooting rather than duplicating it; run `check-learnings.sh` when present).
- **Plan close-out:** if the fix resolves or implements an active plan/report, mark and close it out via `<workflow-scripts>/04-documentation/03-mark-completed.md` (`pasta-done`) and `check-plan.sh --require-tier --state <plan>`.

## Handoff & Overlap Boundaries

- **Security vulnerability or exploit:** hand off immediately to `pasta-secure`.
- **Large multi-phase remediation needing a formal plan:** hand off to `pasta-plan`.
- **Closing out a bug-fix plan:** finish via `pasta-done`.
