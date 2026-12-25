#!/usr/bin/env bash
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
SCRIPT="$ROOT_DIR/scripts/sync-workflow-scripts.sh"

fail() {
  echo "sync-workflow-scripts check failed: $*" >&2
  exit 1
}

if grep -q 'mapfile' "$SCRIPT"; then
  fail "mapfile is not bash 3.2 compatible"
fi

if grep -Eq '\(\([A-Za-z_][A-Za-z0-9_]*\+\+\)\)' "$SCRIPT"; then
  fail "post-increment counters can exit under set -e"
fi

if grep -q 'cd "$workflows_path"' "$SCRIPT"; then
  fail "main loops must use git -C instead of cd into Workflow-Scripts"
fi

if ! grep -q 'git@github.com:Rebooted-Dev/Workflow-Scripts' "$SCRIPT"; then
  fail "SSH Workflow-Scripts remote is not accepted"
fi

temp_dir="$(mktemp -d "${TMPDIR:-/tmp}/check-sync.XXXXXXXX")"
trap 'rm -rf "$temp_dir"' EXIT
export WORKFLOWS_BRANCH=main GIT_ALLOW_PROTOCOL=ssh
unset WORKFLOW_SYNC_PROJECTS WORKFLOW_SYNC_BASE_DIR WORKFLOW_SYNC_MAX_DEPTH
reject() {
  if bash "$SCRIPT" "$@" >"$temp_dir/rejected" 2>&1; then fail "unexpected success: $*"; fi
}

empty_base="$temp_dir/empty"
mkdir -p "$empty_base"
WORKFLOW_SYNC_BASE_DIR="$empty_base" bash "$SCRIPT" --auto --status >"$temp_dir/empty.out"
grep -q 'No projects found' "$temp_dir/empty.out" || fail "empty auto-discovery did not exit cleanly"

project="$temp_dir/project"
mkdir -p "$project"
git init -q -b main "$project/Workflow-Scripts"
git -C "$project/Workflow-Scripts" config user.email "test@example.com"
git -C "$project/Workflow-Scripts" config user.name "Test User"
printf 'x\n' > "$project/Workflow-Scripts/README.md"
git -C "$project/Workflow-Scripts" add README.md
git -C "$project/Workflow-Scripts" commit -q -m init
git -C "$project/Workflow-Scripts" remote add origin git@github.com:Rebooted-Dev/Workflow-Scripts.git

cat > "$temp_dir/ssh" <<'EOF'
#!/bin/bash
echo called >> "$SSH_LOG"
exit 1
EOF
chmod +x "$temp_dir/ssh"
export GIT_SSH_COMMAND="\"$temp_dir/ssh\"" GIT_SSH_VARIANT=ssh SSH_LOG="$temp_dir/ssh.log"
export WORKFLOW_SYNC_PROJECTS="$project"
reject --status
grep -q 'Fetch failed' "$temp_dir/rejected" || fail "SSH remote handling failed"
[ -s "$SSH_LOG" ] || fail "local failing SSH stub was not invoked"

host="$project/Workflow-Scripts"
mkdir "$host/Workflow-Scripts"
: > "$SSH_LOG"
snapshot() {
  git -C "$host" show-ref --head
  git -C "$host" ls-files --stage
  git -C "$host" diff HEAD --binary
  git -C "$host" status --porcelain
}
snapshot > "$temp_dir/before"
WORKFLOW_SYNC_PROJECTS="$host" reject --status
grep -q 'not a git repo' "$temp_dir/rejected" || fail "copied directory accepted"
[ ! -s "$SSH_LOG" ] || fail "attempted parent fetch"
snapshot | cmp "$temp_dir/before" - || fail "parent changed"

for branch in '-n' 'bad..ref' '@{-1}' 'main:other' ''; do
  WORKFLOWS_BRANCH="$branch" reject
done
WORKFLOW_SYNC_BASE_DIR="$temp_dir/missing" reject --auto
mkdir "$temp_dir/bin"
printf '#!/bin/bash\nprintf "%%s\\0" "$WORKFLOW_SYNC_PROJECTS/Workflow-Scripts"\nexit 1\n' >"$temp_dir/bin/find"
chmod +x "$temp_dir/bin/find"
PATH="$temp_dir/bin:$PATH" WORKFLOW_SYNC_BASE_DIR="$temp_dir" reject --auto
bash "$SCRIPT" --dry-run
[ ! -s "$SSH_LOG" ] || fail "unexpected fetch"

export SOURCE="$temp_dir/source"
git init -q -b main "$SOURCE"
GIT_ALLOW_PROTOCOL=file git -C "$host" push -q "$SOURCE" HEAD:refs/heads/seed
git -C "$SOURCE" checkout -q -B main seed
git -C "$SOURCE" -c user.name=Test -c user.email=test@example.com commit -qm next --allow-empty
cat >"$temp_dir/ssh" <<'EOF'
#!/bin/bash
echo called >> "$SSH_LOG"
exec git-upload-pack "$SOURCE"
EOF
unchanged() {
  snapshot >"$temp_dir/before"
  reject
  snapshot | cmp "$temp_dir/before" - || fail "unsafe checkout changed"
}
echo old >>"$host/README.md"
git -C "$host" stash push -q
git -C "$host" config status.showUntrackedFiles no
echo keep >"$host/local"
unchanged
rm "$host/local"
git -C "$host" checkout -qb other
unchanged
git -C "$host" checkout -q --detach
unchanged
git -C "$host" checkout -q main
[ ! -s "$SSH_LOG" ] || fail "unsafe checkout fetched"

mkdir -p "$temp_dir/aliases/a" "$temp_dir/aliases/b"
for alias in a b; do ln -s "$host" "$temp_dir/aliases/$alias/Workflow-Scripts"; done
WORKFLOW_SYNC_BASE_DIR="$temp_dir/aliases" bash "$SCRIPT" --auto
[ "$(wc -l <"$SSH_LOG" | tr -d ' ')" = 1 ] || fail "alias fetch count"
[ "$(git -C "$host" rev-parse HEAD)" = "$(git -C "$SOURCE" rev-parse HEAD)" ] || fail "fast-forward"
git -C "$host" worktree add -q -b seed "$temp_dir/linked/Workflow-Scripts" HEAD
WORKFLOW_SYNC_PROJECTS="$temp_dir/linked" WORKFLOWS_BRANCH=seed bash "$SCRIPT" --status
git -C "$host" commit -qm local --allow-empty
git -C "$SOURCE" -c user.name=Test -c user.email=test@example.com commit -qm remote --allow-empty
reject
grep -q Diverged "$temp_dir/rejected" || fail "divergence not reported"
git -C "$SOURCE" branch -m renamed
unchanged
grep -q 'Fetch failed' "$temp_dir/rejected" || fail "used stale remote ref"

echo "sync-workflow-scripts checks OK"
