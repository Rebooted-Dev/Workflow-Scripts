#!/usr/bin/env bash
# Structural check for an agent learnings log (scheme: 00-project-setup/11-agent-learnings.md).
#
# Checks: README.md and index.md exist; the index has one header row; rows are
# newest first; each row's category is valid and matches its folder; each row's
# file exists; each entry has exactly one row and matching Status and Category
# fields; required sections exist (## Notes is optional for entries dated
# before the legacy cutoff); file names follow the pattern; ACTIVE rows carry
# rule text; each entry names a non-empty Source (free text; the old
# developer-message/command/file/unverified prefix requirement is gone); each
# ACTIVE entry has a Source that is not 'unverified' and an Approved date.
# Categories and the cutoff come from <metadata-root>/wf.conf when present
# (keys: learnings_categories, legacy_notes_cutoff), else the shared defaults.
#
# Usage:
#   check-learnings.sh [DIR]     # DIR defaults to 00-project/learnings
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
DIR="${1:-$ROOT_DIR/00-project/learnings}"
CATEGORIES='workflow code tooling facts communication'
LEGACY_NOTES_BEFORE='2026-11-29'
valid_date() {
  [[ "$1" =~ ^20[0-9]{2}-[0-9]{2}-[0-9]{2}$ ]] || return 1
  local year=${1:0:4} month=${1:5:2} day=${1:8:2} last=31
  case "$month" in
    02) last=28; if ((year % 4 == 0)); then last=29; fi ;;
    04|06|09|11) last=30 ;;
    01|03|05|07|08|10|12) ;;
    *) return 1 ;;
  esac
  ((10#$day >= 1 && 10#$day <= last))
}
if [ -f "$(dirname "$DIR")/wf.conf" ]; then
  conf_cats="$(sed -n 's/^learnings_categories=//p' "$(dirname "$DIR")/wf.conf" | head -1)"
  conf_cutoff="$(sed -n 's/^legacy_notes_cutoff=//p' "$(dirname "$DIR")/wf.conf" | head -1)"
  [ -n "$conf_cats" ] && CATEGORIES="$conf_cats"
  [ -n "$conf_cutoff" ] && LEGACY_NOTES_BEFORE="$conf_cutoff"
fi

errors=0
fail() { errors=$((errors + 1)); echo "check-learnings: $DIR: $*" >&2; }
trim() { local s="$*"; s="${s#"${s%%[![:space:]]*}"}"; printf '%s' "${s%"${s##*[![:space:]]}"}"; }
unwrap_file() {
  local s="$1"
  if [[ "$s" =~ ^\[[^][]+\]\(([^()]+)\)$ ]]; then
    printf '%s' "${BASH_REMATCH[1]}"
  else
    printf '%s' "$s"
  fi
}

DIR=${DIR%/}
if [ -L "$DIR" ] || [ -L "$DIR/index.md" ]; then fail "symlink in learnings path"; exit 1; fi
[ -f "$DIR/README.md" ] || fail "README.md missing"
if [ ! -f "$DIR/index.md" ]; then fail "index.md missing"; exit 1; fi
set -f
for c in $CATEGORIES; do
  [[ "$c" =~ ^[a-z0-9_-]+$ ]] || { fail "unsafe category '$c'"; exit 1; }
  [ -d "$DIR/$c" ] && [ ! -L "$DIR/$c" ] || fail "category folder $c/ missing or symlink"
done

header_rows=$(grep -c -E '^\| Date +\| Category +\| Title +\| File +\| Status +\|$' "$DIR/index.md" || true)
[ "$header_rows" -eq 1 ] || fail "index.md has $header_rows header rows (expected 1)"

rows_file=$(mktemp)
trap 'rm -f "$rows_file" "$rows_file.files"' EXIT
awk -F'|' '
  /^[[:space:]]*\|/ {
    if (/^\| Date +\| Category +\| Title +\| File +\| Status +\|$/ || /^[[:space:]]*\|[-: |]+\|[[:space:]]*$/) next
    if (NF != 7 || $7 !~ /^[[:space:]]*$/) { print "check-learnings: malformed row " NR > "/dev/stderr"; exit 1 }
    print
  }
' "$DIR/index.md" > "$rows_file"
prev=""; n=0; legacy_rows=0
while IFS='|' read -r _ date cat title file status _; do
  n=$((n + 1))
  date=$(trim "$date"); cat=$(trim "$cat"); file=$(unwrap_file "$(trim "$file")"); status=$(trim "$status")
  valid_date "$date" || { fail "row $n: bad date '$date'"; continue; }
  [[ "$date" < "$LEGACY_NOTES_BEFORE" ]] && legacy_rows=$((legacy_rows + 1))
  if [ -n "$prev" ] && [[ "$date" > "$prev" ]]; then
    fail "row $n: $date is newer than the row above ($prev); newest must be first"
  fi
  prev="$date"
  case " $CATEGORIES " in *" $cat "*) ;; *) fail "row $n: category '$cat' is not one of: $CATEGORIES"; continue ;; esac
  [ "${file%%/*}" = "$cat" ] || fail "row $n: category '$cat' but file is in '${file%%/*}/'"
  if ! [[ "$cat" =~ ^[a-z0-9_-]+$ && "$file" =~ ^$cat/$date-$cat-[a-z0-9-]+\.md$ ]]; then
    fail "$file: name must be $cat/$date-$cat-<short-title>.md"; continue
  fi
  if [ -L "$DIR/$cat" ] || [ -L "$DIR/$file" ]; then fail "row $n: symlink in '$file'"; continue; fi
  if [ ! -f "$DIR/$file" ]; then fail "row $n: file '$file' does not exist"; continue; fi
  st=$(trim "${status%%;*}")
  case "$st" in
    ACTIVE|NOTED|PROMOTED|SUPERSEDED) ;;
    *) fail "row $n: status '$st' is not ACTIVE, NOTED, PROMOTED, or SUPERSEDED" ;;
  esac
  if [ "$st" = ACTIVE ] && { [[ "$status" != *";"* ]] || [ -z "$(trim "${status#*;}")" ]; }; then
    fail "row $n: ACTIVE row has no rule text after 'ACTIVE;'"
  fi
  entry_status=$(sed -n 's/^\*\*Status:\*\* //p' "$DIR/$file" | head -1)
  [ "$entry_status" = "$st" ] || fail "$file: index says '$st', entry says '$entry_status'"
  entry_cat=$(sed -n 's/^\*\*Category:\*\* //p' "$DIR/$file" | head -1)
  [ "$entry_cat" = "$cat" ] || fail "$file: index says '$cat', entry says '$entry_cat'"
  entry_source=$(trim "$(sed -n 's/^\*\*Source:\*\* //p' "$DIR/$file" | head -1)")
  [[ -n "$entry_source" ]] \
    || fail "$file: Source must be non-empty: cite a developer message, a command, a file, or 'unverified'"
  if [ "$st" = ACTIVE ]; then
    entry_source_lc="$(printf '%s' "$entry_source" | tr '[:upper:]' '[:lower:]')"
    [[ "$entry_source_lc" == unverified* ]] && fail "$file: ACTIVE needs a verified Source, not unverified"
    approved=$(sed -n '/^---$/q; s/^\*\*Approved:\*\* //p' "$DIR/$file")
    valid_date "$approved" || fail "$file: ACTIVE needs an **Approved:** <yyyy-mm-dd> line"
  fi
  for h in Situation "Pattern to avoid" "Better approach" Verification; do
    grep -q "^## $h\$" "$DIR/$file" || fail "$file: missing section '## $h'"
  done
  entry_date="$(sed -n '/^---$/q; s/^\*\*Date:\*\* //p' "$DIR/$file")"
  [ "$entry_date" = "$date" ] || fail "$file: entry date '$entry_date' differs from '$date'"
  if [[ "$date" < "$LEGACY_NOTES_BEFORE" ]]; then
    : # D-2 legacy leniency: ## Notes is optional for entries dated before the cutoff.
  else
    grep -q "^## Notes\$" "$DIR/$file" || fail "$file: missing section '## Notes' (optional only for entries dated before $LEGACY_NOTES_BEFORE)"
  fi
done < "$rows_file"

entries=0
find "$DIR" \( -type l -o -name '*.md' \) -print0 > "$rows_file.files"
while IFS= read -r -d '' f; do
  if [ -L "$f" ]; then fail "symlink: $f"; continue; fi
  case "$f" in "$DIR/index.md"|"$DIR/README.md") continue ;; esac
  entries=$((entries + 1)); rel=${f#"$DIR"/}
  awk -F'|' -v rel="$rel" '
    function trim(s) { sub(/^[[:space:]]+/, "", s); sub(/[[:space:]]+$/, "", s); return s }
    function unwrap(s) {
      if (s ~ /^\[[^][]+\]\([^()]+\)$/) { sub(/^\[[^][]+\]\(/, "", s); sub(/\)$/, "", s) }
      return s
    }
    /^\|/ && unwrap(trim($5)) == rel { found=1; exit }
    END { exit (found ? 0 : 1) }
  ' "$DIR/index.md" || fail "orphan entry: $rel has no index row"
done < "$rows_file.files"
[ "$n" -eq "$entries" ] || fail "index has $n rows but $entries entries exist"

echo "check-learnings: $legacy_rows legacy entries dated before $LEGACY_NOTES_BEFORE (lenient rules)"
if [ "$errors" -gt 0 ]; then echo "check-learnings: $errors problem(s)" >&2; exit 1; fi
echo "check-learnings: OK ($n rows, $entries entries)"
