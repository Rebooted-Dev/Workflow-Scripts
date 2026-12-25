# Migrate Existing Project to Standard Structure

Use [setup](./01-setup-project.md) as the target and this workflow to preserve existing history. The examples assume `project/`; use the configured metadata root throughout instead of creating a second one.

## 1. Inventory and backup

From the consumer root, check `git rev-parse --show-toplevel` and `git status --short --branch --untracked-files=all`. Confirm the scope with the user. Stop on unrelated work or an unexpected branch. Identify separate checkouts with [the repo map](./04-track-repos-and-agent-map.md); leave them alone. If Workflow-Scripts is missing, follow setup separately with approval.

Inventory root and docs monoliths (`CHANGELOG.md`, `TROUBLESHOOTING.md`), log directories, active and completed plans, learnings and docs. Include hidden, ignored and untracked files. Record a source → destination manifest, including entries to split, files to retain and existing indexes to merge. Make a private backup **outside the checkout**, verify its contents and test recovery in a separate directory before editing. Never stage backups.

Inspect every source and destination component first. Stop on symlinks, nested checkouts, special files, unexpected types or ambiguous collisions; resolve with the owner. Work in a trusted directory without concurrent writers.

## 2. Scaffold missing directories and indexes

Run in Bash from the verified project root. Existing regular indexes are preserved; review their headings and columns against setup before importing rows.

```bash
(
  set -euC
  mkdir -p project/{KIV,research,build,plans} docs/agents
  mkdir -p project/changelog/{added,changed,fixed,improved,docs,refactor,config}
  mkdir -p project/troubleshooting/{build,runtime,data,environment,security}
  mkdir -p project/plans-completed/{implementation,investigation,migration,review,tooling}
  mkdir -p project/learnings/{code,communication,facts,tooling,workflow}
  index() {
    local file="project/$1/index.md"
    test ! -L "$file" || exit 1
    if [ -e "$file" ]; then
      test -f "$file" || exit 1
    else
      printf '# %s\n\n| Date | %s | Title | File | %s |\n|---|---|---|---|---|\n' \
        "$2" "$3" "$4" > "$file"
    fi
  }
  index changelog 'Changelog Index' Type Notes
  index troubleshooting 'Troubleshooting Index' Category Status
  index plans-completed 'Completed Plans Index' Category Notes
  index learnings 'Agent Learnings Index' Category Status
)
```

Stop on failure. Follow setup for `wf.conf` after the indexes exist. Preserve existing configuration and review proposed upgrades separately.

## 3. Import without deleting originals

Copy reviewed files one at a time to unused paths, checking each result. Merge indexes by hand, never by replacing the destination. Preserve dates, context, attachments, cross-links and historical status. For gradual migrations, record pending items and designate the new indexes as authoritative for new work.

| Source | Destination and action |
|---|---|
| Root or docs changelog, loose or organized changes | Extract one file per change in `project/changelog/<type>/`; use `fixed` for fixes, `changed` for changed behavior, `docs` for documentation. |
| Troubleshooting history | File investigations by category in `project/troubleshooting/`; retain a distinct user-facing guide in docs if needed. |
| Active plans | Consolidate in `project/plans/`; merge the map into `README.md` and active tasks into `TODO.md` under `## Active`. |
| Completed plans | File by category in `project/plans-completed/`, maintaining its README and index plus a `plan` row in the changelog. Use [archive conventions](../04-documentation/03-mark-completed.md) for future closures. |
| Learnings | Use [agent learnings](./11-agent-learnings.md). Import new notes as `NOTED`; only `wf learn approve` promotes them to `ACTIVE`. |
| Docs | Keep `docs/` at root by default. If the project uses `project/docs/`, adapt the scaffold and update all references consistently. |

For a project with only a changelog, scaffold once and import only that history. For each populated index merge newest first, deduplicating by destination and content. Resolve links **from the containing index**, not the repository root. For example, given `project/changelog/fixed/2026-01-01-bug.md`, the row in `project/changelog/index.md` is:

```markdown
| 2026-01-01 | fixed | Bug fix | [Entry](fixed/2026-01-01-bug.md) | |
```

A completed plan links as `migration/example.md` from its own index and `../plans-completed/migration/example.md` from the changelog. Recalculate links inside moved entries too.

## 4. Update pointers and verify

Merge setup's execution and logging rules into `AGENTS.md` and `docs/agents/changelog-and-troubleshooting.md`; update repository and layout facts in `PROJECT.md`. Preserve Claude-specific rules. If `CLAUDE.md` already links to `AGENTS.md`, edit the target only. Review ignore rules for separate checkouts.

1. Compare every manifest item with its destination (byte comparison for copies; reconcile every section for splits). Check all four indexes for missing or duplicate entries and resolve every file link to the intended file. Verify agent links, plans README/TODO and run `wf learn check` once configured.
2. Review status again, including untracked files, and inspect the diff. Stop on omissions, unexpected edits or failed checks. Keep originals by default. Retire only individually verified paths in a separate, explicitly approved cleanup after rechecking the backup and status.
3. Only if asked to commit, scan each intended file for secrets and unrelated content, check the existing index, and stage explicit reviewed paths only (e.g. `git add -- project/changelog/index.md project/changelog/fixed/2026-01-01-bug.md`). Review `git diff --cached --check` and `git diff --cached` before committing. Push only on a separate explicit request for the verified repo and branch.

**Recovery:** Stop and compare the manifest, current work and verified backup in isolation. Ask before restoring individual files or undoing an identified migration commit; never assume the latest commit or a stash belongs to the migration.
