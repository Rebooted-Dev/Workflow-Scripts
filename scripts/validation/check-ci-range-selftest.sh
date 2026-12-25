#!/usr/bin/env bash
set -euo pipefail
src=$(cd "$(dirname "$0")" && pwd)
repo=$(mktemp -d)
trap 'rm -rf "$repo"' EXIT
git init -q "$repo"
cd "$repo"
git config user.email fixture@example.invalid
git config user.name fixture
unset WS_LOG_BASE_BRANCH
mkdir -p scripts/validation
cp "$src"/check-{ci-range,meta-logs}.sh scripts/validation/
mkdir -p 00-project/plans
printf 'common\n' >00-project/plans/base.md
printf '%s\n' 'echo "unexpected plan: $2" >&2; exit 1' >scripts/validation/check-plan.sh
git add scripts 00-project
git commit -qm initial
base=$(git rev-parse HEAD)
export GITHUB_REF_NAME=v1.99
check() { BASE_SHA="$1" bash scripts/validation/check-ci-range.sh; }
reject() {
  if check "$1" >probe 2>&1; then echo 'unexpected range success' >&2; exit 1; fi
  grep -F "$2" probe >/dev/null || { cat probe >&2; exit 1; }
}
reject 0000000000000000000000000000000000000000 'missing independent'
git update-ref refs/remotes/origin/main "$base"
git commit -qm empty --allow-empty
check ''
check "$base"
reject 1111111111111111111111111111111111111111 'event base'
tip=$(git rev-parse HEAD)
git checkout -q --detach "$base"
echo base-only >00-project/plans/base.md
git commit -qam base-only
other=$(git rev-parse HEAD)
git checkout -q --detach "$tip"
check "$other" # A base-only edit must not be submitted as a head change.
echo head-only >00-project/plans/head.md
git add 00-project
git commit -qm head-only
reject "$other" 'unexpected plan: 00-project/plans/head.md'
git update-ref refs/remotes/origin/v1.82 HEAD
echo change >workflow.md
git add workflow.md
git commit -qm unlogged
git commit -qm tail --allow-empty
reject '' 'no 00-project/changelog'
reject "$base" 'no 00-project/changelog'
# Exercise the production entry point, not just path selection.
cp "$src/check-plan.sh" scripts/validation/
cp -R "$src/../wflib" scripts/
before=$(git rev-parse HEAD)
mkdir -p 00-project/plans-completed
printf '# Plan\n\n## Tasks\n- [ ] open\n' >00-project/plans-completed/open.md
git add 00-project
git commit -qm 'tierless archived plan'
reject "$before" 'no **Tier:**'
echo 'CI range self-test OK'
