# Testing

## Testing Strategy

Workflow-Scripts uses **three verification layers**:

1. **Shell validation scripts** — link integrity, orchestrator consistency, sync/publish contracts, review workflow policy
2. **CLI tests** — the Python `wf` command and policy checks
3. **Workflow verification conventions** — build/test steps defined in consumer execution workflows

Use the [CI workflow](../../../.github/workflows/validation.yml) for the full command list. The commands below are focused checks.

## Validation Scripts

Run from Workflow-Scripts root:

```bash
./scripts/validation/check-active-markdown-links.sh
./scripts/validation/check-orchestrator-review.sh
./scripts/validation/check-sync-workflow-scripts.sh
./scripts/validation/check-update-workflows.sh
python3 scripts/wf validate --policy-only
bash scripts/validation/wf-selftest.sh
./scripts/validation/check-meta-logs-selftest.sh
bash scripts/validation/check-learnings.sh
: "${base:?set verified base commit or ref}"
git rev-parse --verify "$base^{commit}" && bash scripts/validation/check-meta-logs.sh --range "$base..HEAD"
```

| Script | Scope |
|--------|-------|
| `check-active-markdown-links.sh` | Active Markdown links (skips `backups/`, `old-reviews/`) |
| `check-orchestrator-review.sh` | Orchestrator review workflow paths, exit codes, output routing |
| `check-sync-workflow-scripts.sh` | Sync script portability (bash 3.2, `git -C`, SSH remote, env vars) |
| `check-update-workflows.sh` | Staged-only commit contract; rejects unstaged/untracked files |
| `wf validate --policy-only` | Routing, workflow contracts and terminal-gate ownership |
| `wf-selftest.sh` | CLI integration and policy regression tests |
| `check-meta-logs.sh` | Changes outside `00-project/` add a changelog entry + index row; `fixed/` entries need a troubleshooting entry (or `**Troubleshooting:** not needed — <reason>`); troubleshooting entries need an index row. `--staged` runs as the pre-commit hook (`git config core.hooksPath scripts/hooks`); `--range` runs in CI on new commits |
| `check-meta-logs-selftest.sh` | Staged changes and commit ranges, including invalid refs and a valid empty range |

## Workflow Verification (Consumer Projects)

Execution workflows (`02-code-build/01-execution.md`) assume consumer projects have project-specific verification commands (build, test, dev). These steps apply to **host application code**, not Workflow-Scripts Markdown. Discover the host project's verification commands rather than assuming a universal `npm run build`.

## Writing New Tests

| Change type | Add test when |
|-------------|---------------|
| Shell script behavior change | Manual verification + consider shellcheck; extend validation script if policy-critical |
| Workflow instruction change | Link validation pass; spot-check acceptance criteria |
| Bug fix in scripts | Regression note in `00-project/troubleshooting/` |

## Test Coverage

No aggregate coverage report is produced.

## Best Practices

- Run the link and policy checks after renaming directories or moving files
- Run orchestrator check after editing `00-orchestrator/` files
- Run sync/update checks after editing publish or sync scripts
- For bug fixes, add troubleshooting entry per `00-project/AGENTS.md`
- Prefer `set -euo pipefail` in new shell scripts (matches existing convention)
