# Modules

## `scripts/` — Repository Maintenance

| Module | Path | Responsibility |
|--------|------|----------------|
| Pull | `scripts/pull-workflows.sh` | ff-only pull with dirty-tree and detached-HEAD guards |
| Update | `scripts/update-workflows.sh` | Maintainer staged-only commit + push |
| Sync | `scripts/sync-workflow-scripts.sh` | Multi-project batch pull (`PROJECTS[]`, flags, env vars) |
| Link check | `scripts/validation/check-active-markdown-links.sh` | Markdown link validation |
| Orchestrator check | `scripts/validation/check-orchestrator-review.sh` | Orchestrator workflow validation |
| Sync check | `scripts/validation/check-sync-workflow-scripts.sh` | Sync script portability and policy |
| Update check | `scripts/validation/check-update-workflows.sh` | Staged-only publish contract |
| Workflow CLI | `scripts/wf` and `scripts/wflib/` | Run `python3 scripts/wf validate --policy-only` for workflow policy checks |
| Changelog migrate (archived) | `00-project/build/archive/migrate-changelog.py` | One-time legacy CHANGELOG.md → `00-project/changelog/` |

## `00-orchestrator/` — Delegated Review

| Module | Path | Responsibility |
|--------|------|----------------|
| Review script | `00-Meta-Workflow/00-orchestrator/orchestrator-review.sh` | Request an offline review through the trusted runner |
| Workflow doc | `00-Meta-Workflow/00-orchestrator/orchestrator-plan-review.md` | Full orchestrator workflow |
| Index | `00-Meta-Workflow/00-orchestrator/README.md` | Usage, architecture, CI notes |

## Workflow Categories (Instruction Modules)

Each numbered directory is a **module group** of related workflows:

| Group | Path | Workflows |
|-------|------|-----------|
| Setup | `00-project-setup/` | Bootstrap, optimize, sync, MCP, skills, track repos, migrate — see [README](../../../00-project-setup/README.md) |
| Planning | `01-planning-and-organizing/` | Research, review, finalise |
| Build | `02-code-build/` | Execution, confirm |
| Debug | `03-debugging/` | Bug description, bug fix |
| Documentation | `04-documentation/` | Create docs, sync docs, mark completed |
| Review | `05-review/` | Code review, optimization, refactoring, website data refactoring, comprehensive audit |
| Security | `06-security/` | Security review, security fix |
| Deployment | `07-deployment/` | Electron, ports, checklists |
| API Integration | `08-API-Integration/` | Genkit, AI SDK, MCP, misc guides |

## Retired components

The former skill bundles and embedded SDK snapshot are not distributed here. See the [removal inventory](../../../MOVED.md).

## `00-project/` — Meta Modules

| Module | Path | Responsibility |
|--------|------|----------------|
| Changelog | `00-project/changelog/` | One file per change + `index.md` |
| Troubleshooting | `00-project/troubleshooting/` | Bug/issue entries + `index.md` |
| Plans | `00-project/plans/` | Active plans, `TODO.md` |
| Research | `00-project/research/` | Review/audit/research reports |
| Plans completed | `00-project/plans-completed/` | Filed completed plans |
| Docs | `00-project/docs/` | This documentation set |
| Agent rules | `00-project/AGENTS.md` | Slim agent instructions |

## Import / Export Patterns

- **Shell scripts**: sourced libs minimal; each script is self-contained with `REPO_ROOT` resolution
- **CLI:** `scripts/wf` dispatches into `scripts/wflib/`; integration tests live in `scripts/wf_tests/`.
- **Workflows**: cross-reference via relative Markdown links and shared rubric path
