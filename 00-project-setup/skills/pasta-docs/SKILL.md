---
name: pasta-docs
description: >-
  Create or synchronize repository documentation, changelog/troubleshooting
  logs, and architecture diagrams under Workflow-Scripts rules. Use when writing
  initial docs, syncing docs after code changes, updating
  changelog/troubleshooting/learnings, or generating ASCII diagrams. Do NOT use
  for verifying plan completion or archiving finished plans (pasta-done).
---

# Pasta Docs (`pasta-docs`)

## Scope Guard & Checkout Resolution

1. Resolve `<workflow-scripts>` from the active workspace (repo root if working inside `Workflow-Scripts`; otherwise check `PROJECT.md` / `AGENTS.md` for `Workflow-Scripts/`, `Shared-Links/Workflow-Scripts/`, or `workflows/`).
2. If no `Workflow-Scripts` checkout exists, tell the user and update repository documentation cleanly using local project conventions.
3. **Owning repository first:** resolve `<metadata-root>` from the git repository that owns the **changed files** per `<workflow-scripts>/00-Meta-Workflow/00-meta/naming-conventions.md` (`00-project/` for changes to `Workflow-Scripts`; `project/` or host-documented path for consumer repos). Never cross-log across repos.

## Intent Routing

Read the user's request, then read and follow the matching workflow or reference:

| User intent | Workflow / guide to read & follow |
|---|---|
| Generate documentation from scratch for a repo | `<workflow-scripts>/04-documentation/01-create-docs.md` |
| Sync existing docs after code changes | `<workflow-scripts>/04-documentation/02-sync-documentation.md` |
| Choose doc structure templates or optional checklists | `<workflow-scripts>/04-documentation/00-doc-templates.md` & `09-optional.md` |
| Generate ASCII architecture/flow diagrams | `<workflow-scripts>/04-documentation/ascii-art-prompts.md` |
| "Update the logs" (changelog, troubleshooting, learnings) | Host `AGENTS.md` + `<workflow-scripts>/00-project/docs/agents/changelog-and-troubleshooting.md` (if in `Workflow-Scripts`) or host `docs/agents/changelog-and-troubleshooting.md` + `<workflow-scripts>/00-project-setup/11-agent-learnings.md` |

If intent is ambiguous (create from scratch vs. sync existing docs vs. log update), ask **one** short question with at most 3 options.

## Required Contracts & Verification

- Follow `<workflow-scripts>/00-Meta-Workflow/00-meta/naming-conventions.md` and `sync-summary-template.md`.
- Add changelog entries for every code/workflow/doc change and troubleshooting entries **only** for bugs, investigations/workarounds, or non-trivial problems (newest row at **top** of `index.md`).
- For `<metadata-root>/learnings/`: read `ACTIVE` entries in `learnings/index.md` before non-trivial work; record new mistakes, corrections, or verified non-obvious facts under `learnings/<category>/` as `NOTED` (never `ACTIVE` without developer approval) with cited `**Source:**`, update `learnings/index.md` at top, and run `bash <workflow-scripts>/scripts/validation/check-learnings.sh <metadata-root>/learnings` when present.
- Do not modify application source code during a documentation-only task; run `check-active-markdown-links.sh` and `check-meta-logs.sh` when editing `Workflow-Scripts`.

## Handoff & Overlap Boundaries

- **Verifying plan tasks or archiving a finished plan:** hand off immediately to `pasta-done` (`<workflow-scripts>/04-documentation/03-mark-completed.md`).
- **API/library reference site style:** Matt Pocock `perfect-docs` can guide prose craft while `pasta-docs` enforces Workflow-Scripts structure and logs.
