---
name: pasta-help
disable-model-invocation: true
description: Show the Workflow-Scripts pasta-* skill cheat-sheet and recommend the right skill or reference folder for a task.
---

# Workflow-Scripts Skill Menu (`pasta-help`)

When run with no argument, print the cheat-sheet below concisely.
When run with a task description, recommend the single best `pasta-*` skill (or offline reference folder) and give a one-line example prompt.

## The 9 + 1 Suite

| Invoke | Use when you want to… |
|---|---|
| `pasta-setup` | Guided intake, scaffold `project/` + `AGENTS.md`, map repos, run `health-check`, setup MCP/skills/learnings, or sync `Workflow-Scripts` |
| `pasta-plan` | Research a feature, draft a tiered plan, review a plan, finalise a plan, or run delegated multi-model review |
| `pasta-build` | Execute an approved plan, confirm execution, run review→finalise→commit→execute, or run sustained autonomous execution |
| `pasta-debug` | Triage error/execution logs, diagnose and fix a bug, or write a reproduction-ready bug escalation report |
| `pasta-review` | Run code review, dependency/CVE upgrade review, performance optimization, refactoring audit, or full repo audit |
| `pasta-secure` | Run a dedicated application security audit or remediate security vulnerabilities |
| `pasta-docs` | Generate docs from scratch, sync docs with code, update changelog/troubleshooting/learnings, or draw ASCII diagrams |
| `pasta-done` | Verify plan completion claims against code, tick `[✅]`, reconcile TODO/debt, and archive completed plan packages |
| `pasta-ship` | Run pre-deploy security checks, build macOS Electron/electron-vite, fix dev ports, run SEO/GEO checklists, or safely publish a dirty worktree |

## Offline Reference Folders (attach only when needed)

- `<workflow-scripts>/08-API-Integration/` (`01-genkit/`, `02-AI-SDK/`, `03-higgsfield-mcp/`, `gemini-token-caching-analysis.md`)
- `<workflow-scripts>/10-technical-docs/Gemini/` (offline Gemini API docs)
- `<workflow-scripts>/User-Manual/README.md` & `from-idea-to-autonomous-build.md`
