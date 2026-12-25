#!/usr/bin/env bash
# Structural plan linter — thin wrapper delegating to `wf plan lint`.
#
#   check-plan.sh <plan>                 structure + canonical tick marks
#   check-plan.sh --require-tier <plan>  also fail when the Tier header is absent
#   check-plan.sh --state <plan>         fail on unticked open boxes without Open: (skipped on DRAFT)
#   check-plan.sh --fix <plan>           demote non-canonical ticks to [ ] + Open: pending
#   check-plan.sh --changed <repo-relative-path>  enforce the hook/CI plan policy
#
# The marking contract lives in 00-Meta-Workflow/00-meta/plan-template.md.
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
WF="$SCRIPT_DIR/../wf"

usage() {
  echo "check-plan: usage: check-plan.sh [--require-tier] [--state] [--fix] <plan>" >&2
}

if [[ "${1:-}" == --changed ]]; then
  [[ $# == 2 ]] || { usage; exit 2; }
  exec python3 -c '
import sys
sys.path.insert(0, sys.argv[1])
from wflib.plancmd import lint_changed_plan
sys.exit(lint_changed_plan(sys.argv[2]))
' "$SCRIPT_DIR/.." "$2"
fi

flags=()
while [ "$#" -gt 0 ]; do
  case "$1" in
    --require-tier|--state|--fix) flags+=("$1"); shift ;;
    --) shift; break ;;
    -*) usage; exit 2 ;;
    *) break ;;
  esac
done

if [ "$#" -ne 1 ]; then
  usage
  exit 2
fi

plan="$1"
if [ "${#flags[@]}" -gt 0 ]; then
  exec python3 "$WF" plan lint --prog check-plan "${flags[@]}" -- "$plan"
else
  exec python3 "$WF" plan lint --prog check-plan -- "$plan"
fi
