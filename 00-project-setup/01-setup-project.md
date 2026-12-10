# Project Initial Setup Workflow

## Purpose
Bootstrap or update a consumer repository to use `Workflow-Scripts`: slim `AGENTS.md` + `CLAUDE.md` symlink, `PROJECT.md`, `project/` metadata directories, `wf.conf`, and `docs/agents/` conventions.

## Quick Start
```bash
# 1. From consumer project root, ignore the workflows directory
grep -qxF "<WORKFLOWS_DIR>/" .gitignore || printf '\n# Workflow-Scripts (separate repo)\n<WORKFLOWS_DIR>/\n' >> .gitignore

# 2. Scaffold metadata dirs (if missing) + index files, then bind wf.conf
mkdir -p project/{plans,plans-completed/{implementation,investigation,migration,review,tooling},research,build,KIV} \
  project/changelog/{added,changed,fixed,improved,docs,refactor,config} \
  project/troubleshooting/{build,runtime,data,environment,security} \
  project/learnings/{code,communication,facts,tooling,workflow} docs/agents

# 3. Initialize wf.conf once index files exist
python3 <WORKFLOWS_DIR>/scripts/wf init .

# 4. Run repo discovery and consumer health check
# Follow: <WORKFLOWS_DIR>/00-project-setup/04-track-repos-and-agent-map.md
bash <WORKFLOWS_DIR>/scripts/validation/health-check.sh .
```

## 1. Agent File Architecture (Single Source of Truth)
Keep each rule or fact in **one** file:
- `AGENTS.md` (≤ 40 lines): universal execution rules, learnings pointer, slim change-management pointer, and links to `docs/agents/`. `CLAUDE.md` is a symlink (`ln -s AGENTS.md CLAUDE.md`); Claude-only overrides go in `.claude/rules/claude-code.md` without repeating `AGENTS.md`.
- `PROJECT.md`: project facts, **Repositories** multi-repo table (`04-track-repos-and-agent-map.md`), layout, and project constraints.
- `docs/agents/*.md`: detailed agent guides (`changelog-and-troubleshooting.md`, `development-workflow.md`, etc.).
- `project/learnings/`: `index.md` + category folders (`NOTED` by default; `ACTIVE` only by `wf learn approve`).
- **Container workspaces (nested checkouts):** Agent runtimes auto-load only the workspace root `AGENTS.md`. Lift the logging completion gate and an explicit read trigger for nested checkout `AGENTS.md` files into the workspace root `AGENTS.md` (or `@`-import the nested file).

### `AGENTS.md` Template
Replace `<workflow-scripts>` with the repo's actual checkout path (e.g. `Workflow-Scripts` or `Shared-Links/Workflow-Scripts`, per [`naming-conventions.md`](../00-Meta-Workflow/00-meta/naming-conventions.md#workflow-scripts-checkout)).

```markdown
# Agent Guidelines

Read `PROJECT.md` before starting work: it holds this project's facts (repositories, layout, constraints). Put project facts there, not here.

## Execution
- Use parallel sub-agents only for independent non-overlapping scopes (ceiling: **12 concurrent sub-agents** per task, subject to runtime limits). Verify sub-agent findings before acting.
- Define any sub-agent model or reasoning-effort preferences only in this host `AGENTS.md` (optional).
- **Bugs:** add regression test when it fits.
- **Deployment:** Before deploying, changing deployment config, or troubleshooting a hosted deployment, read `<workflow-scripts>/07-deployment/cloud-deployment-evidence.md` and the applicable project deployment procedure; record unverified checks.
- **Plans:** Every task and success criterion is a checkbox (`[✅]` verified; `[ ]` with `Open:` `pending|blocked|deferred|retired` once past `DRAFT`). Run `python3 <workflow-scripts>/scripts/wf plan lint --state <plan>` (or `bash <workflow-scripts>/scripts/validation/check-plan.sh --state <plan>`) before reporting.

## Agent Learnings
- **Before non-trivial work:** read `project/learnings/index.md` and follow each entry marked `ACTIVE`.
- **After a mistake, correction, or verified non-obvious fact:** record it via `wf learn add <category> "<title>"` (creates `NOTED`); promote to `ACTIVE` only when the developer approves via `wf learn approve`.

## Change Management
- Unless instructed by the developer, do not make code changes to the user interface.
- **Completion gate — after code, config, or debugging changes (including quick follow-up fixes):** Before reporting completion, log via `wf log <type> "<title>"` in `project/changelog/` and add `wf trouble <category> "<title>"` **whenever investigation was needed to find the cause** (skip only for zero-investigation fixes with `**Troubleshooting:** not needed — <reason>`). Cite the created/updated log file(s) in your final reply (or `Logs: N/A` for read-only turns). See **[Changelog & Troubleshooting](docs/agents/changelog-and-troubleshooting.md)**.

## Detailed Documentation
- [Changelog & Troubleshooting](docs/agents/changelog-and-troubleshooting.md) – logs, "update the logs", plans-completed filing
```

### `PROJECT.md` Template
```markdown
# <PROJECT_NAME>
<PROJECT_DESCRIPTION>

## Repositories
This project has **multiple independent git repositories**; run git commands and log `Workflow-Scripts` changes in `<WORKFLOWS_DIR>/00-project/`, never in this project's `project/`.

| Path | Repository | Remote | Purpose |
|------|------------|--------|---------|
| `.` | <PROJECT_NAME> | `<GIT_REMOTE>` | Application code and project docs |
| `<WORKFLOWS_DIR>/` | Workflow-Scripts | `<WORKFLOWS_REMOTE>` | Shared workflows (gitignored here) |

## Layout
- <Commands/workspace layout; link docs/agents/development-workflow.md.>
- **Agent learnings:** `project/learnings/` (`index.md` + category folders).
```

## 2. Metadata Subsystems (`project/` & `docs/agents/`)

### 2.1 Index Files & Templates
Create each index only if missing (run `wf init --upgrade .` afterward if adding `wf.conf` keys):
- `project/changelog/index.md`: `# Changelog Index` + `| Date | Type | Title | File | Notes |` (folder changelog is the standard; single-file `CHANGELOG.md` is legacy). Use `wf log <type> "<title>"`.
- `project/troubleshooting/index.md`: `# Troubleshooting Index` + `| Date | Category | Title | File | Status |`. Use `wf trouble <category> "<title>"` only when investigation was needed.
- `project/learnings/index.md`: `# Agent Learnings Index` + `| Date | Category | Title | File | Status |`. Use `wf learn {add,check,digest,approve}` (see [`11-agent-learnings.md`](./11-agent-learnings.md)).
- `project/plans-completed/index.md`: `# Completed Plans Index` + `| Date | Category | Title | File | Notes |`. File completed plans via `wf archive <plan>` (per [`03-mark-completed.md`](../04-documentation/03-mark-completed.md)).
- `project/plans/README.md` and `project/plans/TODO.md`: map active plans (`## Active`, plus `wf archive` filing note).

### 2.2 `docs/agents/changelog-and-troubleshooting.md` Template
```markdown
# Changelog & Troubleshooting (Agent Conventions)

- **Changelog (`project/changelog/`):** One file per change via `wf log <type> "<title>"` (`added|changed|fixed|improved|docs|refactor|config`) + Type=`plan` rows for filed plans (`../plans-completed/<category>/...`). Do not use a single `CHANGELOG.md`.
- **Troubleshooting (`project/troubleshooting/`):** One file per bug/issue needing investigation via `wf trouble <category> "<title>"` (`build|runtime|data|environment|security`). Skip for routine refactors/straightforward features.
- **Learnings (`project/learnings/`):** `wf learn add` creates `NOTED`; only `wf learn approve` marks `ACTIVE`.
- **Plans completed (`project/plans-completed/`):** Default destination for completed plans via [`03-mark-completed.md`](../../<WORKFLOWS_DIR>/04-documentation/03-mark-completed.md) / `wf archive` (categories: `implementation/`, `investigation/`, `migration/`, `review/`, `tooling/`).
```

## 3. Verification & Migration
- **Automated health check:** run `bash <WORKFLOWS_DIR>/scripts/validation/health-check.sh .` (verifies `.gitignore`/repo boundary `H03`, `AGENTS.md`/`CLAUDE.md`/`PROJECT.md` `H04`–`H08`, `changelog`/`troubleshooting`/`learnings` `H09`–`H11`, skills `H15`, deployment trigger `H16`).
- **Validators:** run `python3 <WORKFLOWS_DIR>/scripts/wf validate --links-only` and `python3 <WORKFLOWS_DIR>/scripts/wf learn check`.
- **Diff-time log check (recommended):** Add a pre-commit or PR check that warns/fails when application code or config changes lack an accompanying `project/changelog/` entry, so logging compliance does not rely on memory alone.
- **Migrating legacy single-file logs (`CHANGELOG.md` / `TROUBLESHOOTING.md`):** back up the old file into the folder before extracting entries, import entries into dated files/indexes, and update links (`wf validate --links-only`).
