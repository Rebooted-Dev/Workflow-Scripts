#!/usr/bin/env bash
# Self-test for check-learnings.sh against a throwaway learnings tree.
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
CHECK="$ROOT_DIR/scripts/validation/check-learnings.sh"
temp_dir="$(mktemp -d)"
trap 'rm -rf "$temp_dir"' EXIT
base="$temp_dir/learnings"

entry() { # entry <file> <status> <category> [date]
  local approved="" d="${4:-2026-10-13}"
  [ "$2" = ACTIVE ] && approved="**Approved:** 2026-10-13"
  cat > "$1" <<E
# Lesson

**Date:** $d
**Category:** $3
**Status:** $2
**Source:** selftest fixture, written directly by the test
$approved

---

## Situation
- x

## Pattern to avoid
- x

## Better approach
- x

## Verification
- x

## Notes
- x
E
}

make_base() {
  rm -rf "$base"; mkdir -p "$base"/{workflow,code,tooling,facts,communication}
  printf '# Learnings\n' > "$base/README.md"
  cat > "$base/index.md" <<'IDX'
# Agent Learnings Index

| Date | Category | Title | File | Status |
|------|----------|-------|------|--------|
| 2026-10-13 | workflow | Newer lesson | workflow/2026-10-13-workflow-newer-lesson.md | ACTIVE; keep the rule short |
| 2026-10-12 | workflow | Older lesson | workflow/2026-10-12-workflow-older-lesson.md | NOTED; one-off |
IDX
  entry "$base/workflow/2026-10-13-workflow-newer-lesson.md" ACTIVE workflow
  entry "$base/workflow/2026-10-12-workflow-older-lesson.md" NOTED workflow 2026-10-12
}

run() { # run <expect pass|fail> <description> [output pattern]
  local out code
  set +e; out="$(bash "$CHECK" "$base" 2>&1)"; code=$?; set -e
  if [ "$1" = pass ] && [ "$code" -ne 0 ]; then echo "FAIL: $2 should pass: $out" >&2; exit 1; fi
  if [ "$1" = fail ] && [ "$code" -eq 0 ]; then echo "FAIL: $2 should fail" >&2; exit 1; fi
  if [ "$1" = fail ] && ! printf '%s' "$out" | grep -q -- "$3"; then
    echo "FAIL: $2 output lacks '$3': $out" >&2; exit 1; fi
}

insert_top_row() { # insert_top_row <row text>  (above the first data row, line 5)
  awk -v row="$1" 'NR==5{print row} {print}' "$base/index.md" > "$base/index.md.tmp" \
    && mv "$base/index.md.tmp" "$base/index.md"
}

make_base; run pass "valid tree"

make_base
cl_out="$(bash "$CHECK" "$base" 2>/dev/null)"
printf '%s' "$cl_out" | grep -Fq "2 legacy entries dated before" || { echo "FAIL: legacy count line missing: $cl_out" >&2; exit 1; }

make_base; sed -i.bak '3p' "$base/index.md"; rm -f "$base/index.md.bak"
run fail "duplicate header row" "header rows"

make_base; sed -i.bak '5{h;d;}; 6{G;}' "$base/index.md"; rm -f "$base/index.md.bak"
run fail "rows not newest first" "newest must be first"

make_base; sed -i.bak 's/^\*\*Status:\*\* ACTIVE/**Status:** NOTED/' "$base/workflow/2026-10-13-workflow-newer-lesson.md"; rm -f "$base/workflow/2026-10-13-workflow-newer-lesson.md.bak"
run fail "entry status differs from index" "index says 'ACTIVE'"

make_base; entry "$base/workflow/2026-10-11-workflow-orphan.md" NOTED workflow
run fail "entry without index row" "orphan entry"

make_base; sed -i.bak 's/| workflow | Older lesson/| code | Older lesson/' "$base/index.md"; rm -f "$base/index.md.bak"
run fail "row category differs from folder" "but file is in"

make_base; sed -i.bak '/^## Notes$/d' "$base/workflow/2026-10-12-workflow-older-lesson.md"; rm -f "$base/workflow/2026-10-12-workflow-older-lesson.md.bak"
run pass "legacy entry (pre-cutoff) without Notes is tolerated"

make_base; entry "$base/workflow/2026-11-30-workflow-new-lesson.md" NOTED workflow 2026-11-30
insert_top_row "| 2026-11-30 | workflow | New lesson | workflow/2026-11-30-workflow-new-lesson.md | NOTED; x |"
sed -i.bak '/^## Notes$/d' "$base/workflow/2026-11-30-workflow-new-lesson.md"; rm -f "$base/workflow/2026-11-30-workflow-new-lesson.md.bak"
run fail "post-cutoff entry without Notes" "missing section '## Notes'"

make_base; sed -i.bak 's/ACTIVE; keep the rule short/ACTIVE;/' "$base/index.md"; rm -f "$base/index.md.bak"
run fail "ACTIVE row without rule text" "no rule text"

make_base; entry "$base/workflow/Bad_Name.md" NOTED workflow
printf '| 2026-10-01 | workflow | Bad name | workflow/Bad_Name.md | NOTED; x |\n' >> "$base/index.md"
run fail "file name pattern" "name must be"

make_base; sed -i.bak '/^\*\*Source:\*\*/d' "$base/workflow/2026-10-13-workflow-newer-lesson.md"; rm -f "$base/workflow/2026-10-13-workflow-newer-lesson.md.bak"
run fail "entry without Source" "Source must be non-empty"

make_base; mkdir -p "$base/ui"
entry "$base/ui/2026-11-30-ui-lesson.md" NOTED ui 2026-11-30
insert_top_row "| 2026-11-30 | ui | UI lesson | ui/2026-11-30-ui-lesson.md | NOTED; x |"
run fail "unknown category without conf" "is not one of"
printf 'learnings_categories=workflow code tooling ui\n' > "$temp_dir/wf.conf"
run pass "category accepted from wf.conf"
rm -f "$temp_dir/wf.conf"

make_base; sed -i.bak 's/^\*\*Source:\*\* .*/**Source:** unverified: not checked/' "$base/workflow/2026-10-13-workflow-newer-lesson.md"; rm -f "$base/workflow/2026-10-13-workflow-newer-lesson.md.bak"
run fail "ACTIVE entry with unverified Source" "not unverified"

make_base; sed -i.bak 's/^\*\*Source:\*\* .*/**Source:** Unverified: capitalized/' "$base/workflow/2026-10-13-workflow-newer-lesson.md"; rm -f "$base/workflow/2026-10-13-workflow-newer-lesson.md.bak"
run fail "ACTIVE entry with capitalized Unverified Source" "not unverified"

make_base; sed -i.bak 's/^\*\*Source:\*\* .*/**Source:**    /' "$base/workflow/2026-10-12-workflow-older-lesson.md"; rm -f "$base/workflow/2026-10-12-workflow-older-lesson.md.bak"
run fail "entry with whitespace-only Source" "Source must be non-empty"

make_base
sed -i.bak 's/| workflow\/2026-10-13-workflow-newer-lesson.md |/|workflow\/2026-10-13-workflow-newer-lesson.md|/' "$base/index.md"
sed -i.bak 's/| workflow\/2026-10-12-workflow-older-lesson.md |/|  workflow\/2026-10-12-workflow-older-lesson.md  |/' "$base/index.md"
rm -f "$base/index.md.bak"
run pass "index file cell with optional whitespace around pipes"

make_base
sed -i.bak 's/| workflow\/2026-10-13-workflow-newer-lesson.md |/| [workflow\/2026-10-13-workflow-newer-lesson.md](workflow\/2026-10-13-workflow-newer-lesson.md) |/' "$base/index.md"
rm -f "$base/index.md.bak"
run pass "markdown link in File column is unwrapped"

make_base; sed -i.bak '/^\*\*Approved:\*\*/d' "$base/workflow/2026-10-13-workflow-newer-lesson.md"; rm -f "$base/workflow/2026-10-13-workflow-newer-lesson.md.bak"
run fail "ACTIVE entry without Approved" "needs an"

newer="$base/workflow/2026-10-13-workflow-newer-lesson.md"
make_base; sed -i.bak 's/ACTIVE; keep the rule short/ACTIVE/' "$base/index.md"
run fail "ACTIVE needs a semicolon" "no rule text"
for bad in bogus 2026-02-29 2026-10-13x; do
  make_base; sed -i.bak "s/Approved:\\*\\* .*/Approved:** $bad/" "$newer"
  run fail "invalid approval $bad" "needs an"
  make_base; sed -i.bak "s/| 2026-10-13 /| $bad /" "$base/index.md"
  run fail "invalid date $bad" "bad date"
done
make_base; sed -i.bak 's/Date:\*\* .*/Date:** 2026-10-11/' "$newer"
run fail "entry date mismatch" "entry date"
make_base; sed -i.bak 's|workflow/2026-10-13|workflow/../workflow/2026-10-13|' "$base/index.md"
run fail "traversal" "name must be"
make_base; mkdir "$base/code/nested"; cp "$newer" "$base/code/nested/lesson.md"
run fail "nested orphan" "orphan entry"
make_base; mv "$newer" "$temp_dir/outside.md"; ln -s "$temp_dir/outside.md" "$newer"
run fail "symlink entry" "symlink"
make_base; mv "$base/workflow" "$temp_dir/outside"; ln -s "$temp_dir/outside" "$base/workflow"
run fail "symlink category" "symlink"
echo "check-learnings-selftest: OK"
