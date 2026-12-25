# Code Architecture

Workflow-Scripts is primarily a **Markdown instruction library**, supported by the Python CLI and shell helpers.

## Entry Points

| Entry | Path | Role |
|-------|------|------|
| Repository hub | `README.md` | Category index, quick-start, conventions |
| Sync model | `SHARING_AND_SYNC.md` | Multi-repo clone documentation |
| Pull updates | `scripts/pull-workflows.sh` | Consumer pull helper |
| Maintainer push | `scripts/update-workflows.sh` | Commit + push staged changes |
| Multi-project sync | `scripts/sync-workflow-scripts.sh` | Batch pull across host projects |
| Orchestrator | `00-Meta-Workflow/00-orchestrator/orchestrator-review.sh` | Delegated plan review |
| Workflow CLI | `scripts/wf` and `scripts/wflib/` | Validation, setup, planning, logging and sync |

## High-Level Layout

```
Workflow-Scripts/
├── *.md workflows (by category)     ← primary instructions
├── scripts/                         ← Python CLI, shell helpers and tests
├── 00-Meta-Workflow/                ← orchestrator, meta templates, reports
├── 00-project/                      ← meta changelog, plans, docs, troubleshooting
├── 11-Skills/README.md              ← removal notice
└── 08-API-Integration/              ← reference material
```

## Layers and Boundaries

### Layer 1: Workflow instructions

Markdown files define agent-executable processes. They are **not compiled** — correctness is enforced by review, link validation, and convention.

Conventions:
- Numbered prefixes (`01-`, `02-`) indicate sequence within a category
- **Plans** → `<metadata-root>/plans/`; **review/audit/research reports** → `<metadata-root>/research/` per [naming-conventions.md](../../../00-Meta-Workflow/00-meta/naming-conventions.md)
- Parallel agents follow [agent-spawning-policy.md](../../../00-Meta-Workflow/00-meta/agent-spawning-policy.md): honor the host limit, default six when absent, no nested trees.

### Layer 2: Shell automation

All scripts use `set -euo pipefail` (or equivalent strict mode). Scripts resolve repo root via `REPO_ROOT` rather than assuming cwd.

| Script | Pattern |
|--------|---------|
| `pull-workflows.sh` | Safety gates → `git pull --ff-only` |
| `update-workflows.sh` | Stage → commit → push (maintainer) |
| `sync-workflow-scripts.sh` | Iterate `PROJECTS[]` with `--status`, `--dry-run`, `--auto` |

Environment variables: `WORKFLOW_SYNC_BASE_DIR`, `WORKFLOWS_BRANCH`, `NON_INTERACTIVE`, `WORKFLOW_SYNC_PROJECTS`.

### Layer 3: Validation

| Script | Checks |
|--------|--------|
| `check-active-markdown-links.sh` | Active Markdown link integrity (skips archives) |
| `check-orchestrator-review.sh` | Orchestrator review workflow consistency |
| `check-sync-workflow-scripts.sh` | Sync script portability (bash 3.2, `git -C`, env-var handling) |
| `check-update-workflows.sh` | Staged-only commit contract for maintainer publish |
| `python3 scripts/wf validate --policy-only` | Workflow structure, routing and gate ownership |

### Retired components

The former skill bundles and embedded SDK snapshot are not distributed here. See the [removal inventory](../../../MOVED.md).

## Conventions

- **Priority ordering**: P0 → P3 across all workflows
- **Severity ordering**: S0 → S3 within same priority
- **Task marking**: `- [✅]` complete, `- [ ]` pending (see `04-documentation/03-mark-completed.md`)
- **Changelog**: One file per change in `00-project/changelog/<type>/`
- **No secrets in docs**: Document env var names only

## Key Abstractions

| Abstraction | Implementation |
|-------------|----------------|
| Workflow category | Top-level numbered directory + README |
| Rubric | `00-Meta-Workflow/00-meta/severity-priority-rubric.md` |
| Report naming | `{type}-YYMMDD-HHMM-{model}.md` |
| Meta vs consumer paths | `00-project/` ↔ host `project/` (plans, research, changelog, troubleshooting) |
| Agent spawning | `00-Meta-Workflow/00-meta/agent-spawning-policy.md` |

## Extension Points

- Add workflow: new `.md` in appropriate category + update category README
- Add validation: new script under `scripts/validation/`
