#!/bin/bash
# Batch helper for trusted host directories. See 00-project-setup/03-sync-workflow-scripts.md.
set -euo pipefail
unset CDPATH GIT_DIR GIT_WORK_TREE GIT_COMMON_DIR GIT_INDEX_FILE GIT_OBJECT_DIRECTORY GIT_ALTERNATE_OBJECT_DIRECTORIES
https=https://github.com/Rebooted-Dev/Workflow-Scripts
ssh=git@github.com:Rebooted-Dev/Workflow-Scripts
dry=false status=false verbose=false auto=false
for option in "$@"; do
  case "$option" in
    --dry-run|-n) dry=true ;;
    --status|-s) status=true ;;
    --verbose|-v) verbose=true ;;
    --auto|-a) auto=true ;;
    --help|-h)
      cat <<'EOF'
Usage: sync-workflow-scripts.sh [OPTIONS]
  --dry-run, -n   Validate locally without fetching (unless --status)
  --status, -s    Fetch and report only
  --verbose, -v   Show detailed Git output
  --auto, -a      Discover under WORKFLOW_SYNC_BASE_DIR instead of WORKFLOW_SYNC_PROJECTS
  --help, -h      Show help
WORKFLOW_SYNC_PROJECTS: colon-separated host directories
WORKFLOWS_BRANCH: required checkout branch (default: script repo branch or main)
NON_INTERACTIVE=true: auto-clone missing checkouts
EOF
      exit 0 ;;
    *) printf 'Unknown option: %s\n' "$option" >&2; exit 1 ;;
  esac
done

die() { printf '%s\n' "$*" >&2; exit 1; }
root=$(cd -P -- "$(dirname "${BASH_SOURCE[0]}")/.." && pwd -P)
if [ -z "${WORKFLOWS_BRANCH+x}" ]; then
  WORKFLOWS_BRANCH=main
  if [ -e "$root/.git" ]; then
    ref=$(git -C "$root" symbolic-ref -q HEAD) || die 'Detached script repository; specify WORKFLOWS_BRANCH'
    WORKFLOWS_BRANCH=${ref#refs/heads/}
  fi
fi
branch=$WORKFLOWS_BRANCH
head_ref="refs/heads/$branch"
# Reject revision shorthand (including @{-1}) rather than accepting its expansion.
git check-ref-format "$head_ref" && git check-ref-format --branch "$branch" >/dev/null ||
  die 'Invalid WORKFLOWS_BRANCH'

PROJECTS=(
  # Optional defaults: "/path/to/Project1"
)
if $auto; then
  base=${WORKFLOW_SYNC_BASE_DIR:?Set WORKFLOW_SYNC_BASE_DIR for --auto}
  base=$(cd -P -- "$base" && pwd -P) || die 'Invalid base directory'
  depth=${WORKFLOW_SYNC_MAX_DEPTH:-3}
  [[ "$depth" =~ ^[0-9]+$ ]] || die 'Invalid discovery depth'
  list=$(mktemp "${TMPDIR:-/tmp}/workflow-sync.XXXXXXXX")
  trap 'rm -f -- "$list"' EXIT
  # Finish discovery successfully before processing even the first result.
  find "$base" -maxdepth "$depth" \
    \( -name .git -o -name node_modules -o -name build -o -name dist -o -name backup -o -name backups \) -prune \
    -o -name Workflow-Scripts -print0 -prune >"$list" || die 'Project discovery failed'
  PROJECTS=()
  while IFS= read -r -d '' path; do
    PROJECTS+=("${path%/*}/")
  done <"$list"
  if [ "${#PROJECTS[@]}" -eq 0 ]; then echo 'No projects found'; exit 0; fi
elif [ -n "${WORKFLOW_SYNC_PROJECTS:-}" ]; then
  case "$WORKFLOW_SYNC_PROJECTS" in
    :*|*:|*::*|*$'\n'*) die 'Invalid project list' ;;
  esac
  IFS=: read -r -a PROJECTS <<< "$WORKFLOW_SYNC_PROJECTS"
fi
[ "${#PROJECTS[@]}" -gt 0 ] || die 'Set WORKFLOW_SYNC_PROJECTS or use --auto with WORKFLOW_SYNC_BASE_DIR'

quiet=--quiet
if $verbose; then quiet=--verbose; fi
seen=()
inspect() {
  local project=$1 path real prior origin current changes local_oid remote_oid base_oid response
  [ -d "$project" ] || { echo 'Project directory not found'; return 1; }
  path="$project/Workflow-Scripts"
  if [ ! -e "$path" ] && [ ! -L "$path" ] && ! $status; then
    if $dry; then echo '[DRY RUN] Would offer to clone'; return 2; fi
    if [ "${NON_INTERACTIVE:-false}" != true ]; then
      if [ ! -t 0 ]; then echo 'Missing checkout; skipping'; return 2; fi
      read -r -p 'Clone Workflow-Scripts? (y/n) ' response || return 1
      [[ "$response" =~ ^[Yy]$ ]] || return 2
    fi
    # clone --branch also accepts tags. Require an advertised branch first.
    git -C "$project" ls-remote --exit-code --heads -- "$https" "$head_ref" >/dev/null || return 1
    git -C "$project" clone --branch "$branch" -- "$https" Workflow-Scripts || return 1
  fi
  real=$(cd -P -- "$path" 2>/dev/null && pwd -P) || { echo 'Workflow-Scripts not found'; return 1; }
  if [ ! "$path" -ef "$real" ] || [ ! -e "$real/.git" ] || [ "$(git -C "$real" rev-parse --show-toplevel)" != "$real" ]; then
    echo 'Workflow-Scripts not a git repo root'
    return 1
  fi
  for prior in "${seen[@]+"${seen[@]}"}"; do
    if [ "$prior" = "$real" ]; then echo 'Shares symlinked checkout; already processed'; return 2; fi
  done
  seen+=("$real")
  origin=$(git -C "$real" remote get-url origin) || return 1
  case "$origin" in
    "$https"|"$https.git"|"$ssh"|"$ssh.git") ;;
    *) echo 'Origin remote mismatch'; return 1 ;;
  esac
  current=$(git -C "$real" symbolic-ref -q HEAD) || { echo 'Detached HEAD'; return 1; }
  [ "$current" = "$head_ref" ] || { echo "Wrong branch: $current"; return 1; }
  changes=$(git --no-optional-locks -C "$real" status --porcelain --untracked-files=normal --ignore-submodules=none) || return 1
  [ -z "$changes" ] || { echo 'Uncommitted changes detected'; return 1; }
  local_oid=$(git -C "$real" rev-parse --verify 'HEAD^{commit}') || return 1
  if $dry && ! $status; then echo '[DRY RUN] Would fetch and check fast-forward'; return 0; fi

  # Request exactly this head, even in single-branch clones. Never use a stale
  # tracking ref or pull a second, potentially different, remote revision.
  git -C "$real" fetch "$quiet" --no-tags --no-recurse-submodules --refmap= origin \
    "$head_ref:refs/remotes/origin/$branch" || { echo 'Fetch failed'; return 1; }
  remote_oid=$(git -C "$real" rev-parse --verify 'FETCH_HEAD^{commit}') || return 1
  if [ "$local_oid" = "$remote_oid" ]; then echo 'Up to date'; return 0; fi
  base_oid=$(git -C "$real" merge-base "$local_oid" "$remote_oid") || return 1
  if [ "$base_oid" = "$remote_oid" ]; then echo 'Ahead of remote'; return 2; fi
  if [ "$base_oid" != "$local_oid" ]; then echo 'Diverged from remote'; return 1; fi
  if $status; then
    printf 'Behind by '
    git -C "$real" rev-list --count "$local_oid..$remote_oid"
    return
  fi
  git -C "$real" merge "$quiet" --ff-only --no-autostash --no-overwrite-ignore -- "$remote_oid" || return 1
  echo 'Updated successfully'
}

success=0 failed=0 skipped=0
printf 'Branch: %s\n' "$branch"
for project in "${PROJECTS[@]}"; do
  printf 'Checking: %s\n' "$project"
  if inspect "$project"; then
    success=$((success + 1))
  elif [ "$?" = 2 ]; then
    skipped=$((skipped + 1))
  else
    failed=$((failed + 1))
  fi
done
printf 'Successful: %s  Skipped: %s  Failed: %s\n' "$success" "$skipped" "$failed"
[ "$failed" -eq 0 ]
