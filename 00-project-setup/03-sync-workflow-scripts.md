# Sync Workflow-Scripts across projects

Use the [maintained CLI](../scripts/README.md) from an approved Workflow-Scripts checkout. Do not install a second copy of a sync script. Updating one physical checkout updates every project that links to it.

## 1. Identify the checkouts without fetching

Get the project paths and branch from the owners. Check the host repository map first. A target may be a host containing `Workflow-Scripts` or the checkout itself. Prefer repeated `--target` arguments over scanning an entire workspace.

```bash
# From the approved Workflow-Scripts root. Supply real values explicitly.
: "${branch:?approved branch}" "${project_a:?first project}" "${project_b:?second project}"
python3 scripts/wf sync --branch "$branch" --target "$project_a" --target "$project_b" --dry-run
```

Plain `--dry-run` validates paths and remotes without fetching. It cannot tell you whether the branch exists remotely or whether the checkout is behind. Confirm each physical root and all listed consumers. Stop on an unexpected origin, broken alias, copied subfolder, unrecognized project or missing checkout. Never change the remote or clone into a host just to silence a check.

## 2. Check status with approval to fetch

```bash
python3 scripts/wf sync --branch "$branch" --target "$project_a" --target "$project_b" --status
```

`--status` fetches even with `--dry-run`. Read each result, not just the final exit code. In each physical checkout inspect `git status --short --branch`, `git rev-parse HEAD`, `git branch --show-current` and `git remote get-url origin`. Record the original commit and branch privately. Stop on dirty, detached, ahead, diverged or wrong-branch checkouts. Do not print credential-bearing URLs into logs.

## 3. Update only the approved set

Once every affected owner agrees, repeat the command without `--status` or `--dry-run`. The CLI can switch a behind checkout to the requested branch and pull fast-forward only; it does not guarantee that an up-to-date checkout is on the requested branch. It processes shared paths once. There is no cross-project transaction. On failure stop, record which paths changed and reconcile separately. Never reset or discard local work.

Verify HEAD, clean status and `bash scripts/validation/check-version.sh` in every updated checkout. Run each consumer's normal health check. If a shared checkout must be rolled back, coordinate all aliases and use the recorded prior state, not a guessed branch.

## Other helpers

For a single clean checkout, [pull-workflows.sh](../scripts/pull-workflows.sh) requires an attached branch and pulls fast-forward only. [update-workflows.sh](../scripts/update-workflows.sh) commits and pushes; it is not a sync preview.

The [batch shell helper](../scripts/sync-workflow-scripts.sh) takes **host directories**, not CLI targets. Set `WORKFLOW_SYNC_PROJECTS` (colon-separated) and `WORKFLOWS_BRANCH` explicitly. Alternatively `--auto` scans `WORKFLOW_SYNC_BASE_DIR` for `Workflow-Scripts` entries, including symlinks. Review every physical destination before authorizing updates. Missing checkouts may prompt for cloning; `NON_INTERACTIVE=true` authorizes automatic cloning.

Plain `--dry-run` checks local eligibility only. `--status` fetches the exact branch even with `--dry-run`. The helper never stashes or switches existing checkouts. Dirty, detached or wrong-branch checkouts fail before fetching; fetch failures and divergence also return nonzero. Ahead checkouts are skipped. Only clean, behind checkouts fast-forward to the fetched commit. Review skips and failures individually: other projects can still update.
