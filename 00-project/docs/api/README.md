# API / Interfaces

## What Interfaces Exist

Workflow-Scripts has **no external HTTP API**. Public interfaces are:

1. **Shell script CLIs** — sync and validation
2. **Orchestrator CLI** — optional isolated offline reviews
3. **Markdown workflows** — agent-executable instruction interfaces
4. **`python3 scripts/wf`** — setup, validation, planning, logging and sync. Use `--help` for supported commands.

## Shell Scripts

### `scripts/pull-workflows.sh`

Pull latest workflows in a nested clone.

```bash
./Workflow-Scripts/scripts/pull-workflows.sh
```

Behavior: refuses pull on dirty tree or detached HEAD; uses `git pull --ff-only`.

### `scripts/update-workflows.sh`

Maintainer helper — commits staged changes and pushes.

```bash
cd Workflow-Scripts
git add <files-to-publish>   # stage only what you intend to commit
./scripts/update-workflows.sh "docs: describe your change"
```

The script commits **staged changes only** and rejects unstaged tracked files or untracked files.

### `scripts/sync-workflow-scripts.sh`

Multi-project batch sync.

| Flag | Effect |
|------|--------|
| `--status` | Show sync state per configured project |
| `--dry-run` | Preview without pulling |
| `--verbose` | Detailed per-project output |
| `--auto` | Auto-discover host projects under `WORKFLOW_SYNC_BASE_DIR` |

Environment: `WORKFLOW_SYNC_BASE_DIR`, `WORKFLOW_SYNC_PROJECTS` (colon-separated paths), `WORKFLOW_SYNC_MAX_DEPTH`, `WORKFLOWS_BRANCH`, `NON_INTERACTIVE=true` (auto-clone when Workflow-Scripts missing).

Configure via `PROJECTS[]` in the script, `--auto`, or the env vars above.

## Orchestrator

### `orchestrator-review.sh`

```bash
./00-Meta-Workflow/00-orchestrator/orchestrator-review.sh <plan.md> [-m <model>] [options]
```

Requires a verified external [isolation runner](../../../00-Meta-Workflow/00-orchestrator/README.md) and a trusted timeout. The plan and any prompt must be beneath the working directory. Only new files directly in `<plan-name>.reviews/` are accepted.

## Workflow Interfaces

Each workflow Markdown file defines:

| Section | Content |
|---------|---------|
| Purpose | When to use |
| Inputs | Required context (paths, goals) |
| Steps | Phased execution with parallel agent guidance |
| Outputs | Report paths, changelog updates |
| Acceptance criteria | Completion checks |

Output reports follow `{type}-YYMMDD-HHMM-{model}.md` per [naming-conventions.md](../../../00-Meta-Workflow/00-meta/naming-conventions.md). **Plans** → `<metadata-root>/plans/`; **review/audit/research reports** → `<metadata-root>/research/`.

The former embedded package and skill bundles are [no longer distributed](../../../MOVED.md). The provider guides below are references, not installed modules.

## Reference Index

| Topic | Location |
|-------|----------|
| AI SDK integration guide | `08-API-Integration/02-AI-SDK/ai-sdk-integration-v2.md` |
| Service providers | `08-API-Integration/02-AI-SDK/service-providers/` |
| Genkit guide | `08-API-Integration/01-genkit/genkit-integration-guide.md` |
| Higgsfield MCP | `08-API-Integration/03-higgsfield-mcp/` |
| Gemini API reference | `10-technical-docs/Gemini/` |

## Authentication and Authorization

Not applicable at the Workflow-Scripts repo level. Consumer API keys are documented in `08-API-Integration/` provider guides — never commit secrets.

## Errors

Inspect exit status and diagnostics. Invalid orchestrator options can fail before a status file exists; inspect the JSON file only for a review that actually started.
