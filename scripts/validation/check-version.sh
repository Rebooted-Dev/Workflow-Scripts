#!/usr/bin/env bash
# Verify the VERSION declaration (single source of truth) for this checkout.
#
#   check-version.sh                    compare VERSION against the checked-out branch
#   check-version.sh --expect v1.83     compare VERSION against a caller-given version (CI)
#
# A detached HEAD or a non-git directory has no branch to compare against: the
# declared version is reported and the check exits 0. CI passes
# --expect "$GITHUB_REF_NAME" on branch pushes for a strict comparison.
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
VERSION_FILE="$ROOT_DIR/VERSION"

expect=""
while [ "$#" -gt 0 ]; do
  case "$1" in
    --expect)
      if [ "$#" -lt 2 ] || [ -z "${2:-}" ]; then
        printf 'check-version: --expect requires a version argument\n' >&2
        exit 2
      fi
      expect="$2"
      shift 2
      ;;
    *) printf 'check-version: unknown argument %s\n' "$1" >&2; exit 2 ;;
  esac
done

[ -f "$VERSION_FILE" ] || { echo "check-version: VERSION file missing at the repository root" >&2; exit 1; }
declared="$(sed -n 's/^version=//p' "$VERSION_FILE" | head -1)"
[[ "$declared" =~ ^v[0-9]+\.[0-9]+$ ]] || {
  echo "check-version: VERSION must contain a 'version=vX.Y' line (found '${declared:-empty}')" >&2
  exit 1
}

if [ -n "$expect" ]; then
  if [ "$declared" != "$expect" ]; then
    echo "check-version: VERSION declares $declared but the caller expects '$expect'" >&2
    exit 1
  fi
  echo "check-version: OK ($declared, as expected)"
  exit 0
fi

branch="$(git -C "$ROOT_DIR" rev-parse --abbrev-ref HEAD 2>/dev/null || true)"
if [ -z "$branch" ] || [ "$branch" = "HEAD" ]; then
  echo "check-version: declared $declared (detached HEAD or no git; branch comparison skipped)"
  exit 0
fi
if [ "$declared" != "$branch" ]; then
  echo "check-version: VERSION declares $declared but this checkout is on branch '$branch'" >&2
  exit 1
fi
echo "check-version: OK ($declared on branch $branch)"
