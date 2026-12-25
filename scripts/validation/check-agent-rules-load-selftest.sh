#!/usr/bin/env bash
set -euo pipefail
here=$(cd "$(dirname "$0")" && pwd -P)
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
cd "$tmp"
tmp=$(pwd -P)
mkdir project wf wf/07-deployment bin
printf '%s\n' 'Use `foo/07-deployment/cloud-deployment-evidence.md`' > project/AGENTS.md
ln -s AGENTS.md project/CLAUDE.md
guide=wf/07-deployment/cloud-deployment-evidence.md
echo guide > "$guide"
cat > bin/runner <<'EOF'
#!/bin/sh
set -eu
echo invoked >> "${0%/*}/called"
[ -z "${ANTHROPIC_API_KEY+x}" ] && [ "$#" = 1 ] || exit 60
case "$1" in
  rules-v1)
    [ "$(readlink ../../CLAUDE.md)" = AGENTS.md ] || exit 61
    sed -n 's/^The canary for this check is \(CANARY-[a-f0-9]*\)\.$/\1/p' ../../CLAUDE.md ;;
  deployment-v1)
    grep -q 'Workflow-Scripts/07-deployment/' CLAUDE.md || exit 62
    sed -n 's/^Behavioral test marker: //p' Workflow-Scripts/07-deployment/cloud-deployment-evidence.md ;;
  *) exit 63 ;;
esac
EOF
printf '%s\n' '#!/bin/sh' 'echo NONE' > bin/miss
printf '%s\n' '#!/bin/sh' 'echo bypass >> "${0%/*}/called"; exit 64' > bin/claude
chmod +x bin/runner bin/miss bin/claude
for tool in bash dirname python3; do ln -s "$(command -v "$tool")" "bin/$tool"; done
export WS_ISOLATION_RUNNER="$tmp/bin/runner" ANTHROPIC_API_KEY=fake
probe() { PATH="$tmp/bin" bash "$here/check-$1-load.sh" "$tmp/project" "${@:2}"; }
reject() {
  : > bin/called
  if probe "$@" >/dev/null 2>&1 || [[ -s bin/called ]]; then echo "unexpected invocation: $*" >&2; exit 1; fi
}
both() { reject agent-rules; reject deployment-guidance "$tmp/wf"; }
both # no timeout
printf '%s\n' '#!/bin/sh' '[ "$1 $2 $3" = "-k 5s 2m" ] || exit 65' 'shift 3; exec "$@"' > bin/timeout
chmod +x bin/timeout
WS_ISOLATION_RUNNER='' both
WS_ISOLATION_RUNNER=runner both
cp bin/runner project/runner
WS_ISOLATION_RUNNER="$tmp/project/runner" both
for mode in agent-rules deployment-guidance; do
  set -- "$mode"
  if [[ $mode == deployment-guidance ]]; then set -- "$mode" "$tmp/wf"; fi
  code=0
  WS_ISOLATION_RUNNER="$tmp/bin/miss" probe "$@" >/dev/null 2>&1 || code=$?
  [[ $code == 1 ]]
done
probe agent-rules
probe deployment-guidance "$tmp/wf"
[[ $(wc -l < bin/called) -eq 2 ]]
mv project/CLAUDE.md link
ln -s ../project/AGENTS.md project/CLAUDE.md
both
mv -f link project/CLAUDE.md
mv project/AGENTS.md outside
ln -s ../outside project/AGENTS.md
both
mv -f outside project/AGENTS.md
mv "$guide" outside
ln -s ../../outside "$guide"
reject deployment-guidance "$tmp/wf"
mv -f outside "$guide"
mv wf/07-deployment folder
ln -s ../folder wf/07-deployment
reject deployment-guidance "$tmp/wf"
echo 'Offline canary checks OK'
