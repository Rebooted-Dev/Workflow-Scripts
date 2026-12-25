#!/usr/bin/env bash
# Meta-log validator: Workflow-Scripts changes must be logged in 00-project/.
#
# Rules, applied per change set (the staged tree, or each non-merge commit):
#   1. A change to any path outside 00-project/ must add or update a
#      00-project/changelog/<type>/*.md entry. An added entry must also
#      update 00-project/changelog/index.md.
#   2. Every added 00-project/changelog/fixed/*.md entry needs an added
#      00-project/troubleshooting/<category>/*.md entry in the same change
#      set, unless the fixed entry carries the waiver line
#      "**Troubleshooting:** not needed — <reason>".
#   3. Every added troubleshooting entry must update
#      00-project/troubleshooting/index.md.
#
# Usage:
#   check-meta-logs.sh --staged          # pre-commit (scripts/hooks/pre-commit)
#   check-meta-logs.sh --range A..B      # CI or manual audit of new commits
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
META="00-project"
CL_TYPES='added|changed|fixed|improved|docs|refactor|config'
WAIVER='**Troubleshooting:** not needed'

errors=0
err() { echo "check-meta-logs: $*" >&2; errors=$((errors + 1)); }

# Only newly written File cells count, not a deleted row or a mention in Notes.
check_row() {
  local label="$1" ref="$2" path="$3" index="${3%/*/*}/index.md" rows
  local diff=(diff --cached)
  if [ "$ref" != : ]; then diff=(diff-tree --root -r --no-commit-id "${ref%:}"); fi
  rows=$(git -C "$ROOT_DIR" "${diff[@]}" --no-renames --no-ext-diff --no-textconv -U0 -- "$index")
  awk -F'|' -v file="${path#*/*/}" '
    /^\+[[:space:]]*\|/ {
      cell=$5
      gsub(/^[[:space:]]+|[[:space:]]+$/, "", cell)
      if (cell ~ /^\[[^][]+\]\([^()]+\)$/) { sub(/^\[[^][]+\]\(/,"",cell); sub(/\)$/,"",cell) }
      if (cell == file) found=1
    }
    END { exit !found }
  ' <<< "$rows" || err "$label: $index not updated with a row for $path"
}

troubleshooting_fields() {
  awk -v prefix="$WAIVER — " '
    /^ {0,3}(```|~~~)/ {
      line=$0; sub(/^ +/,"",line)
      match(line,/^`+|^~+/); mark=substr(line,1,RLENGTH)
      if (!fence) fence=mark
      else if (index(mark,fence)==1 && substr(line,length(mark)+1) ~ /^[[:space:]]*$/) fence=""
      next
    }
    !fence && index($0,prefix)==1 {
      reason=tolower(substr($0,length(prefix)+1))
      gsub(/^[[:space:]]+|[[:space:]]+$/, "", reason)
      typo_or_format = reason ~ /(^|[^a-z])(typos?|typographical|spelling|misspellings?|formatting|format|whitespace|spacing|indentation|punctuation|capitalization|line breaks?)([^a-z]|$)/
      # Free-form descriptions can also name the edit and explicitly rule out investigation.
      explained = reason ~ /[[:alpha:]].+[;,.:-][[:space:]]*no (debugging|investigation)/
      if (reason !~ /^<.*>$/ && (typo_or_format || explained)) print "waived"
      next
    }
    !fence && index($0,"**Troubleshooting:** [")==1 { print }
  '
}

# check_set <label> <content-ref-prefix> ; reads "STATUS<TAB>PATH" lines on stdin.
# <content-ref-prefix> is ":" for the index or "<sha>:" for a commit.
check_set() {
  local label="$1" ref="$2"
  local status path
  local outside=0 cl_touched=0 ts_added=0 content
  local fixed_added=()
  local ts_paths=() linked=() target t fields
  local link_re='^\*\*Troubleshooting:\*\* \[[^][]+\]\(\.\./\.\./(troubleshooting/[^/]+/[^/]+\.md)\)[[:space:]]*$'

  while IFS=$'\t' read -r status path; do
    [ -n "$path" ] || continue
    case "$path" in
      "$META"/*) ;;
      .DS_Store|*/.DS_Store) continue ;;
      *) outside=1 ;;
    esac
    [[ "$status" == A || "$status" == M ]] || continue
    if [[ "$path" =~ ^$META/changelog/($CL_TYPES)/[^/]+\.md$ ]]; then
      cl_touched=1
      if [ "${status:0:1}" = "A" ]; then
        check_row "$label" "$ref" "$path"
        [[ "$path" == "$META"/changelog/fixed/* ]] && fixed_added+=("$path")
      fi
    fi
    if [[ "$path" =~ ^$META/troubleshooting/[^/]+/[^/]+\.md$ ]] && [ "${status:0:1}" = "A" ]; then
      check_row "$label" "$ref" "$path"
      ts_added=$((ts_added + 1))
      ts_paths+=("$path")
    fi
  done

  if [ "$outside" -eq 1 ] && [ "$cl_touched" -eq 0 ]; then
    err "$label: changes outside $META/ but no $META/changelog/<type>/ entry was added or updated"
  fi
  local f
  for f in ${fixed_added[@]+"${fixed_added[@]}"}; do
    content=$(git -C "$ROOT_DIR" show "$ref$f")
    fields=$(troubleshooting_fields <<< "$content")
    if [ "$fields" = waived ]; then continue; fi
    # Multiple write-ups of one incident can explicitly cite the same new record.
    if [[ "$fields" =~ $link_re ]]; then
      target="$META/${BASH_REMATCH[1]}"
      for t in ${linked[@]+"${linked[@]}"}; do
        if [ "$target" = "$t" ]; then continue 2; fi
      done
      for t in ${ts_paths[@]+"${ts_paths[@]}"}; do
        if [ "$target" = "$t" ]; then linked+=("$target"); break; fi
      done
    fi
    if [ "$ts_added" -gt 0 ]; then
      ts_added=$((ts_added - 1))
    else
      err "$label: $f has no troubleshooting entry; add one under $META/troubleshooting/<category>/ or record '$WAIVER — <reason>' in the entry"
    fi
  done
}

case "${1:-}" in
  --staged)
    # A conflicted merge commit carries other commits' logs; skip it.
    if git -C "$ROOT_DIR" rev-parse -q --verify MERGE_HEAD >/dev/null; then exit 0; else
      [ "$?" -eq 1 ] || exit 2
    fi
    # Check the producer's exit status and keep check_set in this shell.
    changes="$(git -C "$ROOT_DIR" -c core.quotePath=false diff --cached --name-status --no-renames)"
    check_set "staged changes" ":" <<< "$changes"
    ;;
  --range)
    range="${2:?--range needs A..B}"
    [[ $# == 2 && "$range" != -* && "$range" == ?*..?* && "$range" != *...* ]] || exit 2
    # Process substitution hides Git failures from set -e, even with pipefail.
    commits="$(git -C "$ROOT_DIR" rev-list --no-merges --reverse --end-of-options "$range" --)"
    while read -r sha; do
      [ -n "$sha" ] || continue
      changes="$(git -C "$ROOT_DIR" -c core.quotePath=false diff-tree --root --no-commit-id --name-status -r --no-renames "$sha")"
      check_set "commit ${sha:0:7}" "$sha:" <<< "$changes"
    done <<< "$commits"
    ;;
  *)
    echo "usage: $0 --staged | --range A..B" >&2
    exit 2
    ;;
esac

if [ "$errors" -gt 0 ]; then
  echo "check-meta-logs: $errors problem(s). Rules: AGENTS.md and $META/docs/agents/changelog-and-troubleshooting.md" >&2
  exit 1
fi
echo "meta log checks OK"
