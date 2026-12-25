#!/usr/bin/env bash
# Self-test for check-meta-logs.sh against a throwaway repository.
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
temp_dir="$(mktemp -d)"
trap 'rm -rf "$temp_dir"' EXIT

repo="$temp_dir/Workflow-Scripts"
mkdir -p "$repo/scripts/validation" "$repo/00-project/changelog/fixed" "$repo/00-project/changelog/docs" \
  "$repo/00-project/troubleshooting/workflow"
cp "$ROOT_DIR/scripts/validation/check-meta-logs.sh" "$repo/scripts/validation/"
git init -q "$repo"
git -C "$repo" config user.email "test@example.com"
git -C "$repo" config user.name "Test User"
for d in changelog/fixed changelog/docs troubleshooting/workflow; do : > "$repo/00-project/$d/.gitkeep"; done
printf 'x\n' > "$repo/workflow.md"
printf '# Changelog Index\n' > "$repo/00-project/changelog/index.md"
printf '| date | docs | Old | docs/old.md | note |\n' >> "$repo/00-project/changelog/index.md"
printf '# Old\n' > "$repo/00-project/changelog/docs/old.md"
printf '# Troubleshooting Index\n' > "$repo/00-project/troubleshooting/index.md"
git -C "$repo" add -A && git -C "$repo" commit -q -m init

CHECK="$repo/scripts/validation/check-meta-logs.sh"
reset() { git -C "$repo" reset -q --hard; git -C "$repo" clean -qfd; }
expect() { # expect <pass|fail> <description> [grep-pattern]
  set +e; out="$(bash "$CHECK" --staged 2>&1)"; code=$?; set -e
  if [ "$1" = pass ] && [ "$code" -ne 0 ]; then echo "FAIL: $2 should pass: $out" >&2; exit 1; fi
  if [ "$1" = fail ] && [ "$code" -eq 0 ]; then echo "FAIL: $2 should fail" >&2; exit 1; fi
  if [ -n "${3:-}" ] && ! printf '%s' "$out" | grep -q "$3"; then echo "FAIL: $2 output lacks '$3': $out" >&2; exit 1; fi
  reset
}
stage() { git -C "$repo" add -A; }
row() {
  local rel="${2:-fixed/f.md}"
  if [ "$1" = troubleshooting ]; then rel=workflow/t.md; fi
  printf '| 2026-12-23 | %s | Title | %s | note |\n' "${rel%%/*}" "$rel" >> "$repo/00-project/$1/index.md"
}

# 1. Workflow change with no changelog entry fails.
printf 'y\n' >> "$repo/workflow.md"; stage
expect fail "unlogged workflow change" "no 00-project/changelog"

# 2. Workflow change + docs entry + index row passes.
printf 'y\n' >> "$repo/workflow.md"; printf '# d\n' > "$repo/00-project/changelog/docs/d.md"; row changelog docs/d.md; stage
expect pass "logged workflow change"

# 3. Changelog entry added without index row fails.
printf 'y\n' >> "$repo/workflow.md"; printf '# d\n' > "$repo/00-project/changelog/docs/d.md"; stage
expect fail "entry without index row" "changelog/index.md not updated"

# 4. Fixed entry without troubleshooting fails.
printf 'y\n' >> "$repo/workflow.md"; printf '# f\n' > "$repo/00-project/changelog/fixed/f.md"; row changelog; stage
expect fail "fix without troubleshooting" "has no troubleshooting entry"

# 5. Fixed entry with the waiver line passes.
printf 'y\n' >> "$repo/workflow.md"
printf '# f\n**Troubleshooting:** not needed — typo only\n' > "$repo/00-project/changelog/fixed/f.md"; row changelog; stage
expect pass "fix with waiver"

# 6. Fixed entry + troubleshooting entry + both index rows passes.
printf 'y\n' >> "$repo/workflow.md"; printf '# f\n' > "$repo/00-project/changelog/fixed/f.md"; row changelog
printf '# t\n' > "$repo/00-project/troubleshooting/workflow/t.md"; row troubleshooting; stage
expect pass "fix with troubleshooting"

# 7. Troubleshooting entry without its index row fails.
printf 'y\n' >> "$repo/workflow.md"; printf '# f\n' > "$repo/00-project/changelog/fixed/f.md"; row changelog
printf '# t\n' > "$repo/00-project/troubleshooting/workflow/t.md"; stage
expect fail "troubleshooting without index row" "troubleshooting/index.md not updated"

# 8. Meta-only change (plans, research) needs no changelog entry.
mkdir -p "$repo/00-project/plans"; printf 'p\n' > "$repo/00-project/plans/p.md"; stage
expect pass "meta-only change"

cl="$repo/00-project/changelog"
echo y >> "$repo/workflow.md"; rm "$cl/docs/old.md"; stage
expect fail "deleted changelog" "no 00-project/changelog"
echo d > "$cl/docs/d.md"; rm "$cl/index.md"; stage
expect fail "deleted index" "index.md not updated"
echo d > "$cl/docs/d.md"; echo >> "$cl/index.md"; stage
expect fail "blank index change" "index.md not updated"
echo d > "$cl/docs/café.md"; row changelog docs/café.md; stage
expect pass "Unicode path"
for line in 'not needed' 'not needed —   ' 'not needed — <reason>' 'not needed — bogus' $'not needed — typo only\n```'; do
  [[ "$line" != *'```'* ]] || echo '````' > "$cl/fixed/f.md"
  printf '**Troubleshooting:** %s\n' "$line" >> "$cl/fixed/f.md"
  row changelog; stage
  expect fail "invalid waiver $line" "has no troubleshooting"
done
echo f > "$cl/fixed/f.md"; row changelog
echo g > "$cl/fixed/g.md"; row changelog fixed/g.md
echo t > "$repo/00-project/troubleshooting/workflow/t.md"; row troubleshooting; stage
expect fail "two fixes with one troubleshooting entry" "has no troubleshooting"
for fix in f g; do
  echo '**Troubleshooting:** [incident](../../troubleshooting/workflow/t.md)' > "$cl/fixed/$fix.md"
  row changelog "fixed/$fix.md"
done
echo t > "$repo/00-project/troubleshooting/workflow/t.md"; row troubleshooting; stage
expect pass "two write-ups explicitly link one new incident"
if bash "$CHECK" --range --all; then echo 'FAIL: flag as range' >&2; exit 1; fi

# 9. Range mode flags an unlogged commit and skips merges.
printf 'y\n' >> "$repo/workflow.md"; stage; git -C "$repo" commit -q -m "unlogged"
set +e; out="$(bash "$CHECK" --range HEAD~1..HEAD 2>&1)"; code=$?; set -e
[ "$code" -ne 0 ] && printf '%s' "$out" | grep -q "commit " || { echo "FAIL: range mode missed unlogged commit: $out" >&2; exit 1; }

# 10. A failed revision lookup is not an empty, successful range.
if bash "$CHECK" --range missing-base..HEAD >"$temp_dir/invalid.log" 2>&1; then
  echo 'FAIL: invalid base reported success' >&2
  exit 1
fi
if grep -q 'meta log checks OK' "$temp_dir/invalid.log"; then
  echo 'FAIL: contradictory success message for an invalid range' >&2
  exit 1
fi
bash "$CHECK" --range HEAD..HEAD >/dev/null

# A producer that prints plausible output and then fails must still fail the check.
mkdir "$temp_dir/bin"
export REAL_GIT="$(command -v git)"
cat > "$temp_dir/bin/git" <<'SH'
#!/bin/bash
for arg; do
  if [ "$arg" = "$FAIL_GIT" ]; then
    "$REAL_GIT" "$@"
    exit 75
  fi
done
exec "$REAL_GIT" "$@"
SH
chmod +x "$temp_dir/bin/git"
printf '**Troubleshooting:** not needed — formatting only\n' > "$cl/fixed/f.md"
row changelog; stage
git -C "$repo" commit -q -m "logged"
printf '**Troubleshooting:** not needed — typo only\n' > "$cl/fixed/g.md"
row changelog fixed/g.md; stage
for producer in rev-parse diff show rev-list diff-tree; do
  args=(--staged)
  case "$producer" in rev-list|diff-tree) args=(--range HEAD~1..HEAD) ;; esac
  if PATH="$temp_dir/bin:$PATH" FAIL_GIT="$producer" bash "$CHECK" "${args[@]}"; then
    echo "FAIL: git $producer failure ignored" >&2; exit 1
  fi
done

echo "check-meta-logs self-test OK"
