# Initial Setup Workflows

This directory contains workflows for setting up new projects and optimizing existing workflow scripts.

## Workflow Index

| File | Purpose | When to Use |
|------|---------|-------------|
| [`13-guided-project-intake.md`](./13-guided-project-intake.md) | Guide an idea into project context with focused questions and documented assumptions | Starting or clarifying an idea before research and planning |
| [`01-setup-project.md`](./01-setup-project.md) | **Front door:** set up or update a project (multi-repo, `project/` logs, agent harness) **including** curated skills Step 2.12 | New projects, migrating or refreshing an existing project’s setup and harness |
| [`12-health-check.md`](./12-health-check.md) | Bounded consumer-project setup checks with a read-only default and individually confirmed mechanical repairs | Checking a consumer setup or explicitly repairing supported structural findings |
| [`12-health-check.md`](./12-health-check.md) | Bounded consumer-project setup checks with read-only default and individually confirmed mechanical repairs | Checking a consumer setup or explicitly repairing supported structural findings |
| [`02-optimize-workflow-scripts.md`](./02-optimize-workflow-scripts.md) | Analyze, optimize, and verify workflow scripts | Periodic maintenance, after workflows accumulate, before sharing workflows |
| [`03-sync-workflow-scripts.md`](./03-sync-workflow-scripts.md) | Automate syncing Workflow-Scripts across multiple projects | When managing multiple projects, want to update all at once, or need to track sync status |
| [`04-track-repos-and-agent-map.md`](./04-track-repos-and-agent-map.md) | Discover repos in the project and write the repository map to `PROJECT.md`, with sync/push/pull instructions | New projects with multiple repos, onboarding agents, or when adding a new nested repo |
| [`05-mcp-and-config-setup.md`](./05-mcp-and-config-setup.md) | MCP and config setup: Google Developer Knowledge MCP (Cursor + OpenCode), fix Cursor stdio PATH, OpenCode default model, oh-my-opencode overrides | Setting up or fixing MCP servers, adding Gemini docs MCP, or setting default model (e.g. GLM 5) |
| [`06-skills-setup.md`](./06-skills-setup.md) | Skills discovery catalog: personal vs project skills, storage locations, Top-N / Top-250 recommendations | Exploring skills.sh, onboarding to skills-based workflows, troubleshooting skill loading |
| [`skills/`](./skills/) | Detail playbook for **01 Step 2.12** (global install, scan, Matt/Impeccable scaffold, precedence) | Invoked from `01-setup-project.md`; also machine-only reinstall of curated packs |
| [`09-seo-skill-setup.md`](./09-seo-skill-setup.md) | SEO skill setup: install the `seo` CLI + agent skill + MCP across Cursor/Claude Code/Codex/OpenCode/pi, guided Google/Search Console wiring, verification checklist | Setting up the iannuttall/seo toolchain, SEO evidence reports, or troubleshooting the seo skill/MCP |
| [`11-agent-learnings.md`](./11-agent-learnings.md) | Agent learnings in `project/learnings/`: README, `index.md`, and category folders (same scheme as changelog and troubleshooting); ACTIVE entries are the rules agents follow; AGENTS.md pointer; migration of a root `AGENT_LEARNINGS.md` | Adding the agent learnings log to a project, or **Step 2.8.5** of `01-setup-project.md` calls it |
| [`10-claude-cache-statusline.md`](./10-claude-cache-statusline.md) | Claude Code prompt-cache status line: check the local install, then (with the user's permission) add the cache countdown on line 2; user-level, once per machine | Setting up or checking the cache countdown in Claude Code's status line; **Step 2.13** of `01-setup-project.md` calls it |
| [`14-pasta-skills-setup.md`](./14-pasta-skills-setup.md) | **DRAFT / INSPECTION-ONLY** — Inspect `<WORKFLOWS_DIR>`, `skills/pasta-*`, and harness skill dirs read-only; write/refresh/uninstall paths are blocked pending `scripts/install-workflow-skills.sh` (T3 Phases 1–4) | Inspecting local `pasta-*` setup state read-only without mutating harness skill directories |

## Quick Decision Guide

**Are you setting up a new project or updating an existing project’s setup / harness (including curated skills)?**
- Yes → Use [`01-setup-project.md`](./01-setup-project.md) (skills are Step 2.12; detail in [`skills/`](./skills/); cache status line is Step 2.13)

**Do you want the agent learnings log (`project/learnings/`) in a project?**
- Yes → Use [`11-agent-learnings.md`](./11-agent-learnings.md) (or Step 2.8.5 of [`01-setup-project.md`](./01-setup-project.md))

**Do you want the Claude Code prompt-cache countdown in the status line, or is it already set up and needs checking?**
- Yes → Use [`10-claude-cache-statusline.md`](./10-claude-cache-statusline.md) (it checks the local install first and asks before changing `~/.claude/`)

**Are you reviewing/cleaning up existing workflow scripts?**
- Yes → Use [`02-optimize-workflow-scripts.md`](./02-optimize-workflow-scripts.md)

**Do you have multiple projects and want to sync Workflow-Scripts across all of them?**
- Yes → Use [`03-sync-workflow-scripts.md`](./03-sync-workflow-scripts.md)

**Do you need to list all repos in this project and document them in `PROJECT.md` with sync/push/pull instructions?**
- Yes → Use [`04-track-repos-and-agent-map.md`](./04-track-repos-and-agent-map.md)

**Are you setting up MCP servers (e.g. Google Developer Knowledge), fixing Cursor MCP errors, or setting OpenCode/oh-my-opencode default model?**
- Yes → Use [`05-mcp-and-config-setup.md`](./05-mcp-and-config-setup.md)

**Are you browsing the skills catalog, storage locations, or troubleshooting "the agent didn't use my skill"?**
- Yes → Use [`06-skills-setup.md`](./06-skills-setup.md)

**Are you setting up, wiring, refreshing, or verifying the `pasta-*` Workflow-Scripts skills across your coding harnesses?**
- Yes → Use [`14-pasta-skills-setup.md`](./14-pasta-skills-setup.md)

## Workflow Summaries

### 01-setup-project.md

**Front door** for project setup. Sets up dual repo management, a **`project/`** container (KIV, research, build, **changelog**, troubleshooting), and **`plans/`** (README map + TODO). Changelog is merged: `project/changelog/` holds type folders plus a `plans/` subdir for completed plan docs, with a single index (Type includes `plan`). Troubleshooting lives under `project/troubleshooting/`. Agent files split by role: slim `AGENTS.md` (rules only, with `docs/agents/` links), `PROJECT.md` (project facts, including the repo map), and thin `CLAUDE.md`/`GEMINI.md` that import both plus harness-only instructions. Includes backups, verification, and **Step 2.12 (Agent skills stack)** — global install if needed, then scan + Matt/Impeccable gaps via [`skills/`](./skills/). Run [04-track-repos-and-agent-map.md](./04-track-repos-and-agent-map.md) as Step 2.11 to populate the repo map in `PROJECT.md`.

### 02-optimize-workflow-scripts.md

Provides a systematic process for:
- **Eliminating redundancy** - Consolidate overlapping content
- **Resolving contradictions** - Remove conflicting instructions
- **Clarifying ambiguities** - Make instructions precise
- **Improving organization** - Better navigation and structure

Phases:
1. Analysis and Assessment
2. Strategy Development
3. Implementation
4. Verification
5. Documentation

### 03-sync-workflow-scripts.md

Automates syncing Workflow-Scripts across multiple projects:
- **Multi-Project Management** - Update all projects with one command
- **Status Checking** - See which projects are behind or ahead
- **Safety Features** - Handles uncommitted changes, detached HEAD, conflicts
- **Flexible Options** - Dry-run, verbose, status-only modes

Key features:
1. Automated git pull across all projects
2. Error handling and reporting
3. Status checking without making changes
4. Auto-discovery of projects (optional)
5. Integration with existing workflows

### 04-track-repos-and-agent-map.md

Discover all Git repositories in the project and write the map to `PROJECT.md`:
- **Repo discovery** – Find all `.git` directories and list path, remote URL, branch
- **Repository map** – Write the `## Repositories` table (directory → remote, purpose) to `PROJECT.md` — the single canonical copy; verify `AGENTS.md` still points to it and `CLAUDE.md` is still a symlink to `AGENTS.md`
- **Sync / push / pull** – Document when to sync and per-repo Git commands; reference project-specific sync scripts (e.g. `sync-repo.sh`) and multi-project Workflow-Scripts sync (03)

Key steps:
1. Run discovery commands to list all repos
2. Update the Repositories table in `PROJECT.md` (optionally link a longer `docs/agents/repository-map.md`)
3. Verify `AGENTS.md`/`CLAUDE.md` only point to `PROJECT.md` rather than duplicating the map
4. Document sync, pull, and push procedures for each repo

### skills/ (detail for 01 Step 2.12)

Detail playbook for the locked agent-skills stack. **Enter via [`01-setup-project.md`](./01-setup-project.md)** (Step 2.12). Open this folder directly only for machine-only reinstall or deep dive:

- **[skills/README.md](./skills/README.md)** — phases and verification (points back to 01)
- **[skills/01-global-install.md](./skills/01-global-install.md)** — install Impeccable, official shadcn, React Doctor, find-skills, Pocock; disable clashers; pstack
- **[skills/02-project-scan.md](./skills/02-project-scan.md)** — probe project files, then decide what to run
- **[skills/03-project-scaffold.md](./skills/03-project-scaffold.md)** — fill Matt / Impeccable gaps (`/setup-matt-pocock-skills`, `/impeccable init`)
- **[skills/precedence.md](./skills/precedence.md)** — clash rules and Pocock ↔ pstack handoff

### 05-mcp-and-config-setup.md

Task list for MCP and configuration setup:
- **Workflow-Scripts sync** – Pull latest workflows (e.g. `scripts/pull-workflows.sh` or `git pull` in Workflow-Scripts)
- **Google Developer Knowledge MCP** – Enable API, enable MCP, create key; add to Cursor and OpenCode
- **Cursor MCP** – Add remote MCP; fix stdio server errors with full paths to npx/uvx
- **OpenCode** – Add MCP, set default `model` (e.g. `zai-coding-plan/glm-5`), ensure Z.AI auth
- **oh-my-opencode** – Override Sisyphus and unspecified categories to desired model when plugin overrides OpenCode default
- **Verification** – Confirm tools enabled, UI shows correct model, Developer Knowledge tools respond

### 14-pasta-skills-setup.md

Draft inspection workflow for the `pasta-*` Workflow-Scripts skill suite (`pasta-setup`, `pasta-plan`, `pasta-build`, `pasta-debug`, `pasta-review`, `pasta-secure`, `pasta-docs`, `pasta-done`, `pasta-ship`, and user-invoked `pasta-help`):
- **Read-only inspection only (`Step 1`):** Locate the physical `<WORKFLOWS_DIR>` (`pwd -P`), check `skills/pasta-*`, and inspect detected harness skill directories without writing
- **Mutation paths blocked (`Steps 3, 5, 6`):** Fresh install, refresh, and uninstall are blocked pending the manifest/receipt-backed `scripts/install-workflow-skills.sh` in [`2026-12-18-workflow-skills-suite-proposal-and-plan.md`](../00-project/plans/2026-12-18-workflow-skills-suite-proposal-and-plan.md) (T3 Phases 1–4)

## Related Workflows

- [Sync Documentation](../04-documentation/02-sync-documentation.md) - Keep documentation in sync with code
- [Code Review](../05-review/01-code-review.md) - Code quality review

## Notes

- **Backup before changes** – All workflows preserve existing data; setup backs up single-file CHANGELOG/TROUBLESHOOTING when present.
- **Placeholders** – In 01 and 04, replace `<PROJECT_PATH>`, `<WORKFLOWS_DIR>`, etc. with your values (see Prerequisites in each file).
- **02-optimize** – Applicable to any workflow directory. **03-sync** – Requires bash and git; customize the PROJECTS array with your paths.
