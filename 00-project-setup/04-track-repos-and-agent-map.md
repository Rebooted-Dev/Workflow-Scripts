# Track Repositories and Update PROJECT.md

## Purpose

This workflow helps you:

1. **Discover and track** all Git repositories in the current project (root repo + any nested repos, e.g. Workflow-Scripts, submodules, or other nested checkouts).
2. **Write the repository map to `PROJECT.md`** — under [01-setup-project.md §1](./01-setup-project.md#1-agent-file-architecture-single-source-of-truth), the map lives only in `PROJECT.md`'s `## Repositories` section, not in `AGENTS.md` or `CLAUDE.md`.
3. **Verify** `AGENTS.md` still points to `PROJECT.md` and `CLAUDE.md` is still a symlink to `AGENTS.md`.
4. **Document sync, pull, and push** procedures for each repo and when to run them.

---

## Prerequisites

- Project root is a Git repository (or you are tracking multiple repos under a workspace).
- Bash (macOS/Linux) or Git Bash (Windows).
- Git installed.

**Placeholders** (replace with your values):

- `<PROJECT_PATH>` – Full path to project root (e.g. `/path/to/projects/my-app`).
- `<WORKFLOWS_DIR>` – Directory name for workflows if present (e.g. `Workflow-Scripts` or `workflows/`).

---

## Step 1: Discover Repositories in the Project

### 1.1 List All Git Repositories

From the project root, find every directory that contains a `.git` directory (actual repos, not submodule pointers only):

```bash
cd <PROJECT_PATH>

# List all .git directories (real repos)
find . -name .git -type d 2>/dev/null | grep -v /\.git/
```

To get **directory path** and **remote URL** for each repo:

```bash
cd <PROJECT_PATH>

find . -name .git -type d 2>/dev/null | while read -r g; do
  dir=$(dirname "$g")
  # Skip if this .git is inside another repo (nested .git in submodule is ok; we want repo root)
  if [ -f "$dir/.git" ]; then continue; fi  # submodule pointer file
  rel="${dir#./}"
  echo "--- $rel ---"
  (cd "$dir" && git remote get-url origin 2>/dev/null || echo "(no origin)")
  (cd "$dir" && git branch --show-current 2>/dev/null || echo "(detached)")
  echo ""
done
```

**Optional one-liner** to print a simple table (path, remote, branch):

```bash
cd <PROJECT_PATH>
find . -name .git -type d 2>/dev/null | while read -r g; do
  dir=$(dirname "$g")
  [ -f "$dir/.git" ] && continue
  rel="${dir#./}"
  url=$(cd "$dir" && git remote get-url origin 2>/dev/null)
  branch=$(cd "$dir" && git branch --show-current 2>/dev/null)
  printf "%-50s %-60s %s\n" "$rel" "$url" "$branch"
done
```

### 1.2 Record the Repo Map

Create a simple list for your own reference before editing `PROJECT.md`. Example:

| Directory        | Remote URL                                      | Branch | Purpose / notes        |
|-----------------|--------------------------------------------------|--------|------------------------|
| `.` (project root) | `https://github.com/org/main-project`         | main   | Primary application    |
| `Workflow-Scripts/` | `https://github.com/Rebooted-Dev/Workflow-Scripts` | main | Shared workflow docs   |

Use the discovery output to fill this table. You will use it to populate `PROJECT.md`'s Repositories section in Step 2.

---

## Step 2: Write the Repository Map to PROJECT.md

**Discovery is the only permitted source for repo maps.** Run Step 1 before editing `PROJECT.md`. Do not copy stale paths from another project.

Follow the [`PROJECT.md` template](./01-setup-project.md#projectmd-template): introduce independent checkouts with a short ownership note, then list Path, Repository, Remote and Purpose. Run Git commands in the owning checkout. Log Workflow-Scripts changes in its `00-project/`, never in the consumer's `project/`.

### 2.1 Update PROJECT.md

Open `PROJECT.md` at the project root and update `## Repositories` using the [setup template](./01-setup-project.md#projectmd-template). Add one row per repo found in Step 1. Adapt the ownership note to the actual checkouts; do not invent rows.

**Optional — long per-repo detail:** if a repo needs more than the table can hold (extended notes, a project-specific sync script, per-repo branch policy), put that detail in `docs/agents/repository-map.md` and link it from this section in `PROJECT.md`. The table stays the source of truth for path → remote → purpose either way.

### 2.2 Verify AGENTS.md and CLAUDE.md Are Still Correct

Verify the arrangement in [01-setup-project.md §1](./01-setup-project.md#1-agent-file-architecture-single-source-of-truth) without changing harness files:

- **AGENTS.md** — confirm it directs agents to read `PROJECT.md` before starting work, without duplicating the map.
- **CLAUDE.md** — confirm it links to `AGENTS.md` by symlink. It inherits the pointer; do not edit through the link. Claude-only overrides belong in `.claude/rules/claude-code.md`.

Report missing pointers, unexpected files or duplicate maps for separate review. In container workspaces, read each affected checkout's `AGENTS.md` explicitly; a workspace pointer does not replace it.

---

## Step 3: Syncing, Pulling, and Pushing

Discovery is read-only. Redact credentials from remotes before recording or sharing them. Treat the following as checkpoints, not authorization to sync, stage, commit or publish.

### 3.1 When to Sync / Pull

- **Before** installing or updating tools that depend on repo state (e.g. before changing `config.json` and regenerating scripts).
- **Before** starting work for the day or a task that touches multiple repos.
- **After** cloning or switching machines.

### 3.2 Per-Repository Commands

Enter the requested repo (project root or nested checkout) separately. Verify the root, branch and upstream; stop on unexpected changes, detached HEAD or missing upstream.

```bash
git rev-parse --show-toplevel
git status --short --branch --untracked-files=all
git branch -vv
```

For an authorized update on a clean branch use `git pull --ff-only`; stop on divergence. For an authorized commit, inspect each intended file (including new files) for secrets, generated content and unrelated edits. Stop if the index already contains unrelated changes. Example for one reviewed file:

```bash
git add -- PROJECT.md
git diff --cached --check
git diff --cached
```

Review the entire staged diff before committing. Push only on explicit user request after confirming the repo, remote, destination branch and outgoing commits.

### 3.3 If the Project Has a Sync Script

Some projects provide a **single-repo** sync helper (e.g. `scripts/utilities/sync-repo.sh`) that:

- Fetches from remote and compares local vs remote (e.g. by commit SHA).
- Optionally pulls if behind (`--auto-pull`).

Inspect it first. Only use auto-pull for an authorized clean, fast-forward-only update.

**Note the script in `PROJECT.md`'s Repositories section** (or in `docs/agents/repository-map.md` if you use that optional doc) so agents and users know to run it before install/update steps.

### 3.4 Syncing Workflow-Scripts Across Multiple Projects

If you use the same Workflow-Scripts repo in **multiple projects**, use the multi-project sync workflow instead of pulling in each project by hand:

- See [`03-sync-workflow-scripts.md`](./03-sync-workflow-scripts.md) for a script that finds all projects and runs `git pull` in each project's `<WORKFLOWS_DIR>`.

### 3.5 Push and Pull Best Practices

- **Pull before work** – Reduces merge conflicts and keeps you on latest.
- **Push only on explicit user request** for that repository and branch.
- **One repo per directory** – Always `cd` to the repo directory before `git pull` or `git push`; don't assume one command updates all repos.
- **Main vs nested** – Pushing from project root does **not** push nested repos; push each repo from its own directory.

---

## Step 4: Quick Reference for Agents and Humans

After completing this workflow, you should have:

1. **Discovery** – A list of all Git repos under the project (path, remote, branch).
2. **PROJECT.md** – The ownership note and `## Repositories` table reflect every discovered repo: Path, Repository, Remote, Purpose. This is the single canonical copy.
3. **Verified pointers** – `AGENTS.md` still has the "Read `PROJECT.md`" line; `CLAUDE.md` is still a symlink to `AGENTS.md`; neither restates the repo map.
4. **Sync/push/pull** – Documented when to sync, and per-repo commands (and any project-specific sync script for the primary repo).

---

## Troubleshooting

### Discovery finds no repos

- Ensure you run `find` from the project root and that at least the root has a `.git` directory.
- If the root is not a Git repo, treat the project as a workspace and run discovery from the parent directory that contains multiple repo roots.

### Wrong remote or branch in the map

- Re-run the discovery commands (Step 1) and fix the paths/URLs in `PROJECT.md`'s Repositories table.

### PROJECT.md is out of date with the actual repos

- Re-run discovery (Step 1), then update `PROJECT.md`'s Repositories table to match. Report any competing copies as described in §2.2.

### Push/pull from wrong directory

- Always `cd` to the repo's path before running `git push` or `git pull`. `PROJECT.md`'s Repositories table is the source of truth for "which directory is which repo."

### Nested repo ignored by main repo

- This is expected for directories like Workflow-Scripts that are in `.gitignore`. Document it in `PROJECT.md`'s Repositories section so agents don't try to commit the nested repo from the main repo root.

---

## For AI Agents Executing This Workflow

1. **Discover first** – Run the `find` + `git remote get-url` / `git branch --show-current` commands from the project root and collect the list of directories and their remotes/branches.
2. **Update PROJECT.md only** – Write the ownership note and `## Repositories` table (path, repository, remote, purpose) using discovered paths and credential-free remote URLs.
3. **Verify, don't duplicate** – Check that `AGENTS.md` points to `PROJECT.md` and `CLAUDE.md` is a symlink to `AGENTS.md`. Report discrepancies rather than editing harness files.
4. **Document sync/push/pull** – Include the when-to-sync rules and the per-repo commands (and any project-specific sync script) in Step 3, referenced from `PROJECT.md` if useful.
5. **Do not invent repos** – Only list repositories that the discovery step actually found; do not add placeholder "Repo 2" entries without corresponding directories.
