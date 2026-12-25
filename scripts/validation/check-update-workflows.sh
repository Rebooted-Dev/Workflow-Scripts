#!/usr/bin/env bash
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
SCRIPT="$ROOT_DIR/scripts/update-workflows.sh"

temp_dir="$(mktemp -d "${TMPDIR:-/tmp}/check-update.XXXXXXXX")"
trap 'rm -rf "$temp_dir"' EXIT

repo="$temp_dir/Workflow-Scripts"
mkdir -p "$repo/scripts"
cp "$SCRIPT" "$repo/scripts/update-workflows.sh"
cp "$ROOT_DIR/scripts/pull-workflows.sh" "$repo/scripts/"
git init -q "$repo"
git -C "$repo" config user.email "test@example.com"
git -C "$repo" config user.name "Test User"
printf 'base\n' > "$repo/README.md"
git -C "$repo" add README.md scripts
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
case "$*" in
  push*|*' pull '*|*' fetch '*|fetch*|pull*)
    echo "$*" >> "$CALLS"
    echo "mock git $*"
    exit 0 ;;
esac
exec /usr/bin/git "$@"
EOF
chmod +x "$bin_dir/git"

export PATH="$bin_dir:$PATH" CALLS="$temp_dir/calls"
bash "$repo/scripts/update-workflows.sh" "docs: staged check" >"$temp_dir/update.out"
git -C "$repo" log --oneline -1 | grep -q 'docs: staged check' || {
  echo "Expected staged-only changes to reach commit step" >&2
  exit 1
}
grep -q 'mock git push' "$temp_dir/update.out" || {
  echo "Expected staged-only changes to reach mocked push" >&2
  exit 1
}

if grep -q 'git diff --name-only' "$SCRIPT"; then
  echo "scripts/update-workflows.sh must use git status --porcelain, not git diff --name-only" >&2
  exit 1
fi

linked="$temp_dir/linked checkout"
git -C "$repo" worktree add -q -b linked "$linked"
ln -s "$linked" "$temp_dir/alias"
bash "$temp_dir/alias/scripts/pull-workflows.sh"
grep -q 'pull --ff-only' "$CALLS"
printf 'linked\n' >> "$linked/README.md"
git -C "$linked" add README.md
bash "$temp_dir/alias/scripts/update-workflows.sh" "docs: linked"

failures=0
refuse() {
  : > "$CALLS"
  if bash "$1" "docs: refusal" >"$temp_dir/error" 2>&1 ||
     ! grep -q "$2" "$temp_dir/error" || [ -s "$CALLS" ]; then
    echo "Expected refusal ($2) without network: $1" >&2
    cat "$temp_dir/error" "$CALLS" >&2
    failures=$((failures + 1))
  fi
}

host="$temp_dir/host"
copy="$host/Workflow-Scripts"
git clone -q "$repo" "$host"
git -C "$host" config user.email test@example.com
git -C "$host" config user.name Test
mkdir "$copy"
cp -R "$host/scripts" "$copy/"
git -C "$host" add Workflow-Scripts
git -C "$host" commit -qm copy
snapshot() {
  git -C "$host" show-ref --head
  git -C "$host" ls-files --stage
  git -C "$host" diff HEAD --binary
  git -C "$host" status --porcelain
}
snapshot > "$temp_dir/before"
refuse "$copy/scripts/pull-workflows.sh" 'not its own git repository root'
snapshot | cmp "$temp_dir/before" -
printf 'host\n' >> "$host/README.md"
git -C "$host" add README.md
snapshot > "$temp_dir/before"
refuse "$copy/scripts/update-workflows.sh" 'not its own git repository root'
snapshot | cmp "$temp_dir/before" - || failures=$((failures + 1))

git -C "$repo" checkout -q --detach
before="$(git -C "$repo" rev-parse HEAD)"
refuse "$repo/scripts/pull-workflows.sh" 'detached HEAD'
printf 'dirty\n' >> "$repo/README.md"
refuse "$repo/scripts/pull-workflows.sh" 'uncommitted changes'
git -C "$repo" add README.md
refuse "$repo/scripts/update-workflows.sh" 'detached HEAD'
[ "$before" = "$(git -C "$repo" rev-parse HEAD)" ]
[ "$failures" -eq 0 ]
echo "update-workflows checks OK"
