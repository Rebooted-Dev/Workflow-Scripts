#!/usr/bin/env bash
# BASE_SHA is the event's before/base commit. Only new branches may lack one.
set -euo pipefail
cd "$(dirname "$0")/../.."
fail() { echo "check-ci-range: $*" >&2; exit 1; }
[[ "$(git rev-parse --is-shallow-repository)" = false ]] || fail 'full history required'
base=${BASE_SHA:-}
if [[ -z "$base" || "$base" =~ ^0+$ ]]; then
  base=
  # Keep the historical log baseline independent of the current product version.
  historical=${WS_LOG_BASE_BRANCH:-v1.82}
  git check-ref-format "refs/heads/$historical" || fail 'invalid history branch'
  for ref in "refs/remotes/origin/$historical" refs/remotes/origin/main; do
    [[ "$ref" != "refs/remotes/origin/${GITHUB_REF_NAME:-}" ]] || continue
    if git rev-parse --verify -q "$ref^{commit}" >/dev/null; then
      base=$(git merge-base HEAD "$ref") || fail "no common ancestor with $ref"
      break
    fi
  done
  [[ -n "$base" && "$base" != "$(git rev-parse HEAD)" ]] || fail 'missing independent first-push base'
  # A wider historical log audit must not turn unchanged legacy notes into
  # newly submitted plans. Use the last published foundation if on this line.
  plan_base=$base
  # Pin the legacy boundary, not a moving remote head. Advance only after
  # reviewing the intervening plans; unrelated histories get the full scan.
  foundation=e73572679779b85589e65e415a403d8aaccd6d9b
  if git cat-file -e "$foundation^{commit}" 2>/dev/null &&
     git merge-base --is-ancestor "$base" "$foundation" 2>/dev/null &&
     git merge-base --is-ancestor "$foundation" HEAD 2>/dev/null; then
    plan_base=$foundation
  fi
else
  [[ "$base" =~ ^[0-9a-f]{40}$ ]] && git cat-file -e "$base^{commit}" ||
    fail 'event base is invalid or unavailable'
  plan_base=$(git merge-base "$base" HEAD) || fail 'no common ancestor with event base'
fi
echo "Metadata range: $base..HEAD; changed plans from $plan_base"
bash scripts/validation/check-meta-logs.sh --range "$base..HEAD"
files=$(mktemp)
trap 'rm -f "$files"' EXIT
git diff --no-renames --diff-filter=ACMT --name-only -z "$plan_base" HEAD -- \
  00-project/plans/ 00-project/plans-completed/ >"$files"
while IFS= read -r -d '' file; do
  bash scripts/validation/check-plan.sh --changed "$file"
done <"$files"
