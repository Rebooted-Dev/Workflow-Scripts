---
name: pasta-review
description: >-
  Run evidence-backed code, dependency, performance, refactoring, or comprehensive
  repository audits under Workflow-Scripts standards. Use when reviewing
  branches/PRs, auditing dependencies/upgrades, profiling bottlenecks,
  identifying refactor candidates, or running a full repo audit. Do NOT use for
  plan reviews (pasta-plan) or dedicated security audits (pasta-secure).
---

# Pasta Review (`pasta-review`)

## Scope Guard & Checkout Resolution

1. Resolve `<workflow-scripts>` from the active workspace (repo root if working inside `Workflow-Scripts`; otherwise check `PROJECT.md` / `AGENTS.md` for `Workflow-Scripts/`, `Shared-Links/Workflow-Scripts/`, or `workflows/`).
2. If no `Workflow-Scripts` checkout exists, tell the user and run an evidence-backed code review without fabricating workflow paths or `research/` filing rules.
3. Resolve `<metadata-root>` per `<workflow-scripts>/00-Meta-Workflow/00-meta/naming-conventions.md` (`00-project/` for `Workflow-Scripts` itself; `project/` or host-documented path for consumer repos).

## Intent Routing

Read the user's request and target scope, then read and follow the matching workflow file:

| User intent | Workflow to read & follow |
|---|---|
| Routine pre-merge or general code review | `<workflow-scripts>/05-review/01-code-review.md` |
| Dependency inventory, CVEs, or upgrade sequencing | `<workflow-scripts>/05-review/00-dependencies.md` (and `briefs/dependency-security-scan.md` when deep security scan is needed) |
| Performance bottlenecks & optimization analysis | `<workflow-scripts>/05-review/02-code-optimization.md` |
| Code quality, tech debt, or restructuring roadmap | `<workflow-scripts>/05-review/03-code-refactoring.md` (and `briefs/identify-refactor-candidates.md` for scored work packages) |
| Scattered/untyped static website data cleanup | `<workflow-scripts>/05-review/04-website-data-refactoring.md` |
| Full multi-domain repository audit | `<workflow-scripts>/05-review/05-comprehensive-audit.md` |

If intent is genuinely ambiguous (e.g., *"review this repo"*), ask **one** short question with at most 3 options (routine code review, dependency/refactoring focus, or comprehensive audit).

## Required Contracts & Verification

- Follow `<workflow-scripts>/00-Meta-Workflow/00-meta/review-workflow-core.md`, `<workflow-scripts>/00-Meta-Workflow/00-meta/severity-priority-rubric.md` (order findings P0→P3, ties broken S0→S3), `<workflow-scripts>/00-Meta-Workflow/00-meta/agent-spawning-policy.md`, and `<workflow-scripts>/00-Meta-Workflow/00-meta/workflow-applicability.md`.
- Reviews are **read-only** on source code unless remediation is separately requested.
- Save reports to `<metadata-root>/research/{report-type}-YYMMDD-HHMM-{model}.md` per `naming-conventions.md`.

## Handoff & Overlap Boundaries

- **Plan review:** hand off to `pasta-plan`.
- **Dedicated application security audit (auth, secrets, injection):** hand off to `pasta-secure`.
- **Convert verified findings into a remediation plan:** hand off to `pasta-plan`.
