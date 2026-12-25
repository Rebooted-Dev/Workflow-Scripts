#!/usr/bin/env bash
# Self-test for check-plan.sh using isolated plan fixtures.
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
CHECK="$ROOT_DIR/scripts/validation/check-plan.sh"
FIXTURES="$ROOT_DIR/scripts/validation/fixtures/check-plan"

# expect <pass|fail> <fixture> <message> [check-plan flags...]
expect() {
  local expected="$1" fixture="$2" message="$3" out code
  shift 3
  set +e
  out="$(bash "$CHECK" "$@" "$FIXTURES/$fixture" 2>&1)"
  code=$?
  set -e

  if [ "$expected" = pass ] && [ "$code" -ne 0 ]; then
    echo "FAIL: $fixture should pass: $out" >&2
    exit 1
  fi
  if [ "$expected" = fail ] && [ "$code" -eq 0 ]; then
    echo "FAIL: $fixture should fail" >&2
    exit 1
  fi
  if [ -n "$message" ] && ! printf '%s\n' "$out" | grep -Fq -- "$message"; then
    echo "FAIL: $fixture output lacks '$message': $out" >&2
    exit 1
  fi
}

expect pass t1-pass.md "OK (T1)"
expect pass t2-pass.md "OK (T2)"
expect fail missing-verify.md "task 1 is missing Verify:"
expect fail single-decision-option.md "at least two Option lines"
expect pass legacy-no-tier.md "warning: no **Tier:** header"
expect pass success-criteria-checkboxes.md "OK (T1)"
expect fail missing-files.md "task 1 is missing Files:"
expect fail malformed-tier.md "malformed Tier header"
expect fail child-verify-does-not-satisfy-parent.md "task 1 is missing Verify:"
expect fail phase-preamble-verify-does-not-satisfy-task.md "task 1 is missing Verify:"
expect pass phase-headings-group-tasks.md "OK (T1)"
expect pass parent-fields-after-child.md "OK (T1)"
expect fail nested-child-verify-does-not-satisfy-parent.md "task 1 is missing Verify:"
expect fail all-indented-sibling-missing-verify.md "task 2 is missing Verify:"
expect fail mixed-indent-sibling-missing-verify.md "task 2 is missing Verify:"
expect fail ambiguous-low-indent-child.md "ambiguous 0-3-space nesting"
expect fail orphan-four-space-task.md "without an active parent task"
expect fail tab-indented-task.md "uses tab indentation"
expect fail grandchild-verify-does-not-satisfy-parent.md "task 1 is missing Verify:"
expect pass parent-verify-after-grandchild.md "OK (T1)"

# Canonical ticks: [✅] is the only completion mark in a tiered plan.
expect fail noncanonical-x-tick.md "line 11: non-canonical tick [x]"
expect fail noncanonical-criterion-tick.md "line 16: non-canonical tick [✓]"

# --require-tier: authoring and intake steps reject tier-less plans.
expect fail legacy-no-tier.md "--require-tier needs exactly one" --require-tier
expect pass t1-pass.md "OK (T1)" --require-tier

# --state: no silently open box once execution has started.
expect pass state-silent-open-task.md "OK (T1)"
expect fail state-silent-open-task.md "line 14: unticked task has no Open: reason" --state
expect pass state-open-with-reason.md "OK (T1, state)" --state
expect pass state-phase-open.md "OK (T1, state)" --state
expect fail state-silent-open-criterion.md "line 17: unticked criterion has no Open: reason" --state
expect fail state-ticked-parent-open-child.md "unticked sub-task under a ticked parent" --state
expect pass state-child-inherits-parent-open.md "OK (T1, state)" --state
expect fail state-invalid-open-reason.md "Open: reason must start with" --state
expect fail t1-pass.md "unticked task has no Open: reason" --state

# Case-insensitive criteria headings: a lowercase '## Success criteria'
# section is tracked by --state exactly like the canonical casing.
expect pass criteria-lowercase.md "OK (T1)"
expect fail criteria-lowercase.md "unticked criterion has no Open: reason" --state

# Open: reason parsing checks the last Open: token, not the first prose mention.
expect pass state-open-in-prose-valid.md "OK (T1, state)" --state
expect fail state-open-in-prose-invalid.md "Open: reason must start with" --state

# Unicode non-canonical ticks (✓, ✔, ☑) are still recognized as task checkboxes.
expect fail noncanonical-unicode-ticks-task.md "line 11: non-canonical tick [✓]"
expect fail noncanonical-unicode-ticks-task.md "task 1 is missing Verify:"
expect fail noncanonical-unicode-ticks-task.md "task 2 is missing Files:"
expect fail noncanonical-unicode-ticks-task.md "task 3 is missing Files:"

# Top-level '# ' headings reset both in_tasks and in_decision.
expect pass h1-closes-tasks-pass.md "OK (T1, state)" --state
expect fail h1-resets-tasks-and-decision.md "at least two Option lines"
set +e
h1_out="$(bash "$CHECK" "$FIXTURES/h1-resets-tasks-and-decision.md" 2>&1)"
set -e
if printf '%s\n' "$h1_out" | grep -Fq "non-canonical tick"; then
  echo "FAIL: h1-resets-tasks-and-decision.md leaked Tasks section past '# Appendix': $h1_out" >&2
  exit 1
fi

# --fix demotes non-canonical ticks to [ ] plus an Open: pending reason and
# never writes the canonical verified tick [✅].
fix_tmp_plan="$(mktemp)"
cp "$FIXTURES/noncanonical-x-tick.md" "$fix_tmp_plan"
set +e
fix_out="$(bash "$CHECK" --fix "$fix_tmp_plan" 2>&1)"; fix_code=$?
set -e
[ "$fix_code" -eq 0 ] || { echo "FAIL: --fix should pass: $fix_out" >&2; exit 1; }
printf '%s\n' "$fix_out" | grep -Fq "normalized 1 non-canonical tick" || { echo "FAIL: --fix count missing: $fix_out" >&2; exit 1; }
grep -Fq '1. [ ]' "$fix_tmp_plan" || { echo "FAIL: --fix left no [ ] box" >&2; exit 1; }
grep -Fq 'Open: pending' "$fix_tmp_plan" || { echo "FAIL: --fix added no Open: reason" >&2; exit 1; }
if grep -Fq '[✅]' "$fix_tmp_plan"; then echo "FAIL: --fix wrote a [✅] tick" >&2; exit 1; fi
if grep -Fq '[x]' "$fix_tmp_plan"; then echo "FAIL: --fix left an [x] tick" >&2; exit 1; fi
bash "$CHECK" --state "$fix_tmp_plan" >/dev/null 2>&1 || { echo "FAIL: fixed plan should pass --state" >&2; exit 1; }
rm -f "$fix_tmp_plan"

# --fix skips fenced code blocks and still adds Open: pending when Open: appears only in prose.
fix_fence_plan="$(mktemp)"
cp "$FIXTURES/fix-fenced-and-open-prose.md" "$fix_fence_plan"
set +e
fix_fence_out="$(bash "$CHECK" --fix "$fix_fence_plan" 2>&1)"; fix_fence_code=$?
set -e
[ "$fix_fence_code" -eq 0 ] || { echo "FAIL: --fix fenced/prose should pass: $fix_fence_out" >&2; exit 1; }
printf '%s\n' "$fix_fence_out" | grep -Fq "normalized 2 non-canonical tick" || { echo "FAIL: --fix fenced/prose count wrong: $fix_fence_out" >&2; exit 1; }
grep -Fq -- '- [x] Example fenced task inside Tasks' "$fix_fence_plan" || { echo "FAIL: --fix rewrote backtick-fenced checkbox" >&2; exit 1; }
grep -Fq -- '1. [✓] Example tilde-fenced task inside Tasks' "$fix_fence_plan" || { echo "FAIL: --fix rewrote tilde-fenced checkbox" >&2; exit 1; }
grep -Fq -- '1. [ ] Fix Open: parser — Open: pending' "$fix_fence_plan" || { echo "FAIL: --fix skipped Open: pending on Open:-in-prose task" >&2; exit 1; }
grep -Fq -- '2. [ ] Keep explicit reason — Open: blocked' "$fix_fence_plan" || { echo "FAIL: --fix altered explicit Open: blocked reason" >&2; exit 1; }
if grep -Fq -- 'Open: blocked — Open: pending' "$fix_fence_plan"; then echo "FAIL: --fix appended duplicate Open: pending" >&2; exit 1; fi
bash "$CHECK" --state "$fix_fence_plan" >/dev/null 2>&1 || { echo "FAIL: --fix fenced/prose result should pass --state" >&2; exit 1; }
rm -f "$fix_fence_plan"

# Design 3 rules: no minimal vocabulary rule, Chosen required on approved/active T2/T3,
# DRAFT passes --state with unreasoned boxes, and outside checkboxes emit a warning count.
expect pass t2-no-minimal-pass.md "OK (T2, state)" --require-tier --state
expect fail t2-missing-chosen-fail.md "Decision must contain a Chosen line" --require-tier --state
expect pass t1-draft-unreasoned-pass.md "OK (T1, state)" --require-tier --state
expect pass boxes-outside-tasks-warn.md "2 checkbox(es) outside ## Tasks and ## Success Criteria" --require-tier --state

# Literal operands must survive both shell and argparse option processing.
(
  scratch="$(mktemp -d)"
  cd "$scratch"
  for name in 'in_fence=1.md' '--fix'; do
    cp "$FIXTURES/noncanonical-x-tick.md" "./$name"
    if out="$(bash "$CHECK" --require-tier -- "$name" 2>&1)" || [[ "$out" != *"non-canonical tick"* ]]; then
      echo "FAIL: literal plan argument $name: $out" >&2
      exit 1
    fi
    rm "./$name"
  done
  rmdir "$scratch"
)

# The changed-file gate must not inherit ordinary legacy-read semantics.
(
  scratch="$(mktemp -d)"
  cd "$scratch"
  archive=00-project/plans-completed
  mkdir -p "$archive"
  printf '# Plan\n\n## Tasks\n- [ ] open\n' > "$archive/open.md"
  bash "$CHECK" --state "$archive/open.md" >/dev/null
  if out="$(bash "$CHECK" --changed "$archive/open.md" 2>&1)" || [[ "$out" != *"no **Tier:**"* ]]; then
    echo "FAIL: tierless changed archive: $out" >&2
    exit 1
  fi
  rm "$archive/open.md"
  rmdir "$archive" 00-project "$scratch"
)

# Usage errors exit 2.
set +e
bash "$CHECK" --bogus "$FIXTURES/t1-pass.md" >/dev/null 2>&1
code=$?
set -e
[ "$code" -eq 2 ] || { echo "FAIL: unknown flag should exit 2, got $code" >&2; exit 1; }

echo "check-plan self-test OK"
