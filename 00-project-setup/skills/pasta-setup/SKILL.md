---
name: pasta-setup
description: >-
  Bootstrap, migrate, sync, or health-check a project using Workflow-Scripts
  conventions. Use when starting project intake, setting up project/ logs and
  AGENTS.md, mapping multi-repo boundaries, configuring MCP/skills/learnings, or
  syncing Workflow-Scripts. Do NOT use for feature planning (pasta-plan) or
  writing product docs (pasta-docs).
---

# Pasta Setup (`pasta-setup`)

## Scope Guard & Checkout Resolution

1. Resolve `<workflow-scripts>` from the active workspace (repo root if working inside `Workflow-Scripts`; otherwise check `PROJECT.md` / `AGENTS.md` for `Workflow-Scripts/`, `Shared-Links/Workflow-Scripts/`, or `workflows/`).
2. If no `Workflow-Scripts` checkout exists, tell the user and proceed with general project-setup best judgment instead of inventing workflow paths.
3. For consumer setup or migration, inspect existing `PROJECT.md`, `AGENTS.md`, `project/`, and `.gitignore` read-only before creating or editing files.

## Intent Routing

Read the user's request, then read and follow the matching workflow file:

| User intent | Workflow / script to read & follow |
|---|---|
| Rough idea / guided project intake before planning | `<workflow-scripts>/00-project-setup/13-guided-project-intake.md` |
| New project setup or refresh existing setup/harness (front door) | `<workflow-scripts>/00-project-setup/01-setup-project.md` |
| Migrate existing repo into `project/` structure | `<workflow-scripts>/00-project-setup/07-migrate-project-structure.md` |
| Read-only consumer setup health check (or confirmed repairs) | `<workflow-scripts>/00-project-setup/12-health-check.md` (`scripts/validation/health-check.sh`) |
| Discover nested repos & update `PROJECT.md` repo map | `<workflow-scripts>/00-project-setup/04-track-repos-and-agent-map.md` |
| Add or check `project/learnings/` | `<workflow-scripts>/00-project-setup/11-agent-learnings.md` |
| Set up `pasta-*` workflow skills in the current harness | `<workflow-scripts>/00-project-setup/14-pasta-skills-setup.md` |
| Curated global engineering/design skills stack (Step 2.12) | `<workflow-scripts>/00-project-setup/skills/README.md` & `precedence.md` |
| Skills catalog discovery / troubleshooting | `<workflow-scripts>/00-project-setup/06-skills-setup.md` |
| Install/wire `iannuttall/seo` CLI, skill & MCP | `<workflow-scripts>/00-project-setup/09-seo-skill-setup.md` |
| Configure MCP servers or agent model defaults | `<workflow-scripts>/00-project-setup/05-mcp-and-config-setup.md` |
| Claude Code prompt-cache status line (per machine) | `<workflow-scripts>/00-project-setup/10-claude-cache-statusline.md` |
| Sync Workflow-Scripts across repos or optimize workflows | `<workflow-scripts>/00-project-setup/03-sync-workflow-scripts.md` (`scripts/sync-workflow-scripts.sh`) or `02-optimize-workflow-scripts.md` |

If intent is genuinely ambiguous, ask **one** short question with at most 3 options before making edits.

## Required Contracts & Verification

- Never wipe or overwrite populated `changelog/`, `troubleshooting/`, or `learnings/` indexes; back up monolithic files before migrating.
- Ask for explicit permission before writing outside the repo (`~/.claude/`, `~/.agents/`, `~/.codex/`, etc.) or running `health-check.sh --repair` / `--canary`.
- Never fabricate `PRODUCT.md` (use `/impeccable init` per `<workflow-scripts>/00-project-setup/skills/03-project-scaffold.md`).
- Run `bash <workflow-scripts>/scripts/validation/health-check.sh <PROJECT_PATH>` after consumer setup/repair.

## Handoff & Overlap Boundaries

- **Ready to plan a feature or refactor:** hand off to `pasta-plan`.
- **Creating or syncing `docs/` after setup:** hand off to `pasta-docs`.
