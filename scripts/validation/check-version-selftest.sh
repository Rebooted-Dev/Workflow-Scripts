#!/usr/bin/env bash
# Self-test for check-version.sh: in-repo pass, --expect pass/fail, git fixtures.
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
CHECK="$ROOT_DIR/scripts/validation/check-version.sh"

run() { # run <expect-exit> <label> [args...]
  local want="$1" label="$2"; shift 2
  set +e; out="$(bash "$CHECK" "$@" 2>&1)"; code=$?; set -e
  if [ "$code" -ne "$want" ]; then echo "FAIL: $label expected exit $want, got $code: $out" >&2; exit 1; fi
}

run 0 "in-repo declaration matches the branch"
declared="$(sed -n 's/^version=//p' "$ROOT_DIR/VERSION" | head -1)"
run 0 "--expect with the declared value" --expect "$declared"
run 1 "--expect with a wrong value" --expect v0.0
run 2 "--expect with missing argument exits 2" --expect
run 2 "--expect with empty argument exits 2" --expect ""

tmp="$(mktemp -d)"
trap 'rm -rf "$tmp"' EXIT
mkdir -p "$tmp/scripts/validation"
cp "$ROOT_DIR/scripts/validation/check-version.sh" "$tmp/scripts/validation/check-version.sh"
CHECK="$tmp/scripts/validation/check-version.sh"
printf 'version=v9.9\n' > "$tmp/VERSION"
run 0 "non-git directory reports and skips"

git init -b v9.9 "$tmp" >/dev/null
( cd "$tmp" && git -c user.email=selftest@example.com -c user.name=selftest \
    add -A && git -c user.email=selftest@example.com -c user.name=selftest \
    commit -m "fixture" >/dev/null )
run 0 "git fixture branch matches declaration"

printf 'version=v0.1\n' > "$tmp/VERSION"
run 1 "git fixture mismatch fails"

echo "check-version selftest OK"
