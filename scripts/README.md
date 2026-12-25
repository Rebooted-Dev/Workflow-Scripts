# Workflow-Scripts — Shell Scripts

Executable helpers for syncing and maintaining this repository.

## Repository maintenance

| Script | Purpose |
|--------|---------|
| [`pull-workflows.sh`](./pull-workflows.sh) | `git pull --ff-only` in this repo (from a nested clone inside a host project) |
| [`update-workflows.sh`](./update-workflows.sh) | Commit staged changes and push (maintainers only) |
| [`sync-workflow-scripts.sh`](./sync-workflow-scripts.sh) | Pull Workflow-Scripts across multiple host projects |

### Typical usage

From a **host project root** (e.g. Podcast Studio):

```bash
./Workflow-Scripts/scripts/pull-workflows.sh
```

From **this repo** (maintainer):

```bash
./scripts/update-workflows.sh "docs: describe your change"
./scripts/sync-workflow-scripts.sh --status
```

## Validation

For new branches, the historical metadata audit starts at the merge base with `origin/v1.82` (or `origin/main` if unavailable). `WS_LOG_BASE_BRANCH` changes that first choice for a reviewed history migration, not a routine version bump. Changed-plan enforcement starts no earlier than the reviewed v1.83 foundation `e735726` on that line. For an explicit event base, scan plans from its merge base with HEAD so base-only edits do not enter the submission. Missing history is an error.
The [CI workflow](../.github/workflows/validation.yml) is the authoritative inventory. The table below is a selection. CI checks actual learning records and exercises model integrations with stubs only. A missing event commit or independent first-push base fails validation; no single-commit fallback.

| Script | Purpose |
|--------|---------|
| [`wf`](./wf) | Unified bookkeeping, plan lint/archive, symlink-safe `wf sync`, and policy/link validator (`python3 scripts/wf validate`) |
| [`validation/check-active-markdown-links.sh`](./validation/check-active-markdown-links.sh) | Active Markdown link checks |
| [`validation/check-orchestrator-review.sh`](./validation/check-orchestrator-review.sh) | Orchestrator review checks |
| [`validation/check-sync-workflow-scripts.sh`](./validation/check-sync-workflow-scripts.sh) | Sync helper behavior checks |
| [`validation/check-update-workflows.sh`](./validation/check-update-workflows.sh) | Update helper dirty-tree and staged-commit checks |
| [`validation/wf-selftest.sh`](./validation/wf-selftest.sh) | `wf` CLI, `wf archive`, and structural policy parity tests |
| [`validation/check-meta-logs.sh`](./validation/check-meta-logs.sh) | Changes outside `00-project/` must add a `00-project/changelog/` entry; `fixed/` entries need a troubleshooting entry or a recorded waiver; index rows required. `--staged` (pre-commit) or `--range A..B` (CI) |
| [`validation/check-meta-logs-selftest.sh`](./validation/check-meta-logs-selftest.sh) | Self-test for `check-meta-logs.sh` against a throwaway repository |

### Pre-commit hook

Enable once per clone: `git config --local core.hooksPath scripts/hooks`. The hook checks version, staged logs and workflow policies, and conditionally validates learning records and tiered plans.

### Prerequisites

Local checks require Bash, Git, Python 3 and Node.js 22. Live delegated workflows require a separately verified [offline runner](../00-Meta-Workflow/00-orchestrator/README.md) and trusted `timeout` or `gtimeout`; without them, use manual review.

Run the validation gates automatically on pushes and pull requests through [`.github/workflows/validation.yml`](../.github/workflows/validation.yml).

Setup and behaviour for sync: [`../00-project-setup/03-sync-workflow-scripts.md`](../00-project-setup/03-sync-workflow-scripts.md).  
Sharing model: [`../SHARING_AND_SYNC.md`](../SHARING_AND_SYNC.md).
