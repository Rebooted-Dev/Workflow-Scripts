---
name: pasta-ship
description: >-
  Prepare releases and runtime environments using Workflow-Scripts deployment,
  packaging, port, SEO/GEO, and safe-publish workflows. Use for pre-deploy
  security checks, macOS Electron/electron-vite builds, dev port conflicts,
  SEO/GEO launch checklists, Firebase/Nginx/Next.js setup, or safe commits in
  dirty/nested worktrees. Do NOT use for broad code audits (pasta-review).
---

# Pasta Ship (`pasta-ship`)

## Scope Guard & Checkout Resolution

1. Resolve `<workflow-scripts>` from the active workspace (repo root if working inside `Workflow-Scripts`; otherwise check `PROJECT.md` / `AGENTS.md` for `Workflow-Scripts/`, `Shared-Links/Workflow-Scripts/`, or `workflows/`).
2. If no `Workflow-Scripts` checkout exists, tell the user and proceed with safe repo-boundary and release checks without fabricating workflow paths.
3. Never deploy, push to a remote, kill unrelated processes, or expose secret values unless the user explicitly authorizes that specific action.

## Intent Routing

Read the user's request, then read and follow the matching workflow or checklist:

| User intent | Workflow / checklist to read & follow |
|---|---|
| Pre-deployment security & hygiene gate | `<workflow-scripts>/07-deployment/08a-pre-deployment-security-check.md` |
| Package/debug macOS Electron desktop app | `<workflow-scripts>/07-deployment/01a-MACOS_ELECTRON_GUIDE.md` |
| Migrate Electron app to `electron-vite` (or AI Studio → desktop) | `<workflow-scripts>/07-deployment/01b-electron-vite.md` or `02-ai-studio-to-desktop.md` |
| Fix dev server port conflicts (`EADDRINUSE`) or browser auto-open | `<workflow-scripts>/07-deployment/08-port-relocation/port-management-guide.md` & `browser-auto-open.md` |
| Firebase Hosting, Nginx, or Next.js/React version updates | `<workflow-scripts>/08-API-Integration/10-firebase-setup.md`, `11-nginx.md`, or `09-nextjs-react-update.md` |
| Website SEO/GEO launch & monitoring checklists | `<workflow-scripts>/12-SEO-GEO-checklist/01-fully-automated-tasks.md` through `04-routine-monitoring-tasks.md` |
| Commit/push safely in a dirty or nested-repo worktree | Confirm owning `git rev-parse --show-toplevel`, check branch/remote, stage only intended files, run `git diff --check`, never push unasked |

If intent is ambiguous, ask **one** short question with at most 3 options before running destructive or publish commands.

## Required Contracts & Verification

- Inspect `.env` handling without printing secret values; run and report build, lint, typecheck, test, and packaged-app/runtime smoke evidence before declaring release readiness.
- If a release or publish closes out an active implementation plan, confirm `<workflow-scripts>/04-documentation/03-mark-completed.md` (`pasta-done`) has verified and closed it and that `changelog/`, `troubleshooting/` (when applicable), and `learnings/` (when applicable) are up to date.
- For nested-repo workspaces (`Workflow-Scripts/`, `Shared-Links/`, submodules), commit from the owning repository root only; when editing `Workflow-Scripts`, follow `<workflow-scripts>/00-project/AGENTS.md` logging rules (`check-meta-logs.sh`).

## Handoff & Overlap Boundaries

- **Live SEO/Search Console/GA4 tool audits:** defer technical SEO CLI/MCP execution to the `seo` skill when installed, using `12-SEO-GEO-checklist/` for launch tracking.
- **Package dependency inventory/upgrades:** hand off to `pasta-review` (`05-review/00-dependencies.md`).
- **Broad security or code review:** hand off to `pasta-secure` or `pasta-review`.
