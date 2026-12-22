#!/usr/bin/env bash
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
SCRIPT="$ROOT_DIR/scripts/update-workflows.sh"

temp_dir="$(mktemp -d)"
trap 'rm -rf "$temp_dir"' EXIT

repo="$temp_dir/Workflow-Scripts"
mkdir -p "$repo/scripts"
cp "$SCRIPT" "$repo/scripts/update-workflows.sh"
git init -q "$repo"
git -C "$repo" config user.email "test@example.com"
git -C "$repo" config user.name "Test User"
printf 'base\n' > "$repo/README.md"
git -C "$repo" add README.md scripts/update-workflows.sh
git -C "$repo" commit -q -m init

printf 'loose\n' > "$repo/untracked.txt"
set +e
output="$(bash "$repo/scripts/update-workflows.sh" "docs: test" 2>&1)"
exit_code=$?
set -e
if [ "$exit_code" -eq 0 ]; then
  echo "Expected untracked file to fail" >&2
  exit 1
fi
printf '%s\n' "$output" | grep -q 'untracked.txt' || {
  echo "Expected output to name untracked.txt" >&2
  exit 1
}
rm "$repo/untracked.txt"

printf 'dirty\n' >> "$repo/README.md"
set +e
output="$(bash "$repo/scripts/update-workflows.sh" "docs: test" 2>&1)"
exit_code=$?
set -e
if [ "$exit_code" -eq 0 ]; then
  echo "Expected modified tracked file to fail" >&2
  exit 1
fi
printf '%s\n' "$output" | grep -q 'README.md' || {
  echo "Expected output to name README.md" >&2
  exit 1
}
git -C "$repo" checkout -- README.md

printf 'staged\n' >> "$repo/README.md"
git -C "$repo" add README.md

bin_dir="$temp_dir/bin"
mkdir -p "$bin_dir"
cat > "$bin_dir/git" <<'EOF'
#!/usr/bin/env bash
if [ "$1" = "push" ]; then
  echo "mock git push"
  exit 0
fi
exec /usr/bin/git "$@"
EOF
chmod +x "$bin_dir/git"

PATH="$bin_dir:$PATH" bash "$repo/scripts/update-workflows.sh" "docs: staged check" >"$temp_dir/check-update-workflows.out"
git -C "$repo" log --oneline -1 | grep -q 'docs: staged check' || {
  echo "Expected staged-only changes to reach commit step" >&2
  exit 1
}
grep -q 'mock git push' "$temp_dir/check-update-workflows.out" || {
  echo "Expected staged-only changes to reach mocked push" >&2
  exit 1
}

if grep -q 'git diff --name-only' "$SCRIPT"; then
  echo "scripts/update-workflows.sh must use git status --porcelain, not git diff --name-only" >&2
  exit 1
fi

# Non-git subdirectory inside a parent host repository must fail closed (never commit/push/pull the host repo).
host_repo="$temp_dir/host-app"
mkdir -p "$host_repo/Workflow-Scripts/scripts"
cp "$SCRIPT" "$host_repo/Workflow-Scripts/scripts/update-workflows.sh"
cp "$ROOT_DIR/scripts/pull-workflows.sh" "$host_repo/Workflow-Scripts/scripts/pull-workflows.sh"
git init -q "$host_repo"
git -C "$host_repo" config user.email "test@example.com"
git -C "$host_repo" config user.name "Test User"
printf 'host base\n' > "$host_repo/app.txt"
git -C "$host_repo" add app.txt
git -C "$host_repo" commit -q -m "host init"
printf 'host staged\n' >> "$host_repo/app.txt"
git -C "$host_repo" add app.txt
host_commits_before="$(git -C "$host_repo" rev-list --count HEAD)"

set +e
sub_update_out="$(bash "$host_repo/Workflow-Scripts/scripts/update-workflows.sh" "docs: host hijack" 2>&1)"
sub_update_code=$?
sub_pull_out="$(bash "$host_repo/Workflow-Scripts/scripts/pull-workflows.sh" 2>&1)"
sub_pull_code=$?
set -e
[ "$sub_update_code" -ne 0 ] || { echo "Expected non-git subdirectory update-workflows.sh to fail" >&2; exit 1; }
printf '%s\n' "$sub_update_out" | grep -q 'not its own git repository root' || {
  echo "Expected ancestor-repo refusal from update-workflows.sh, got: $sub_update_out" >&2
  exit 1
}
[ "$sub_pull_code" -ne 0 ] || { echo "Expected non-git subdirectory pull-workflows.sh to fail" >&2; exit 1; }
printf '%s\n' "$sub_pull_out" | grep -q 'not its own git repository root' || {
  echo "Expected ancestor-repo refusal from pull-workflows.sh, got: $sub_pull_out" >&2
  exit 1
}
host_commits_after="$(git -C "$host_repo" rev-list --count HEAD)"
[ "$host_commits_before" -eq "$host_commits_after" ] || {
  echo "Parent host repository commit count changed ($host_commits_before -> $host_commits_after)" >&2
  exit 1
}

# Detached HEAD must fail before creating a commit.
detached_repo="$temp_dir/detached-workflows"
mkdir -p "$detached_repo/scripts"
cp "$SCRIPT" "$detached_repo/scripts/update-workflows.sh"
git init -q "$detached_repo"
git -C "$detached_repo" config user.email "test@example.com"
git -C "$detached_repo" config user.name "Test User"
printf 'base\n' > "$detached_repo/README.md"
git -C "$detached_repo" add README.md scripts/update-workflows.sh
git -C "$detached_repo" commit -q -m init
git -C "$detached_repo" checkout -q --detach HEAD
printf 'staged on detached\n' >> "$detached_repo/README.md"
git -C "$detached_repo" add README.md
detached_before="$(git -C "$detached_repo" rev-parse HEAD)"

set +e
detached_out="$(bash "$detached_repo/scripts/update-workflows.sh" "docs: detached test" 2>&1)"
detached_code=$?
set -e
[ "$detached_code" -ne 0 ] || { echo "Expected detached HEAD update-workflows.sh to fail" >&2; exit 1; }
printf '%s\n' "$detached_out" | grep -q 'detached HEAD' || {
  echo "Expected detached HEAD refusal message, got: $detached_out" >&2
  exit 1
}
detached_after="$(git -C "$detached_repo" rev-parse HEAD)"
[ "$detached_before" = "$detached_after" ] || {
  echo "Detached HEAD commit was created despite error" >&2
  exit 1
}

echo "update-workflows checks OK"
