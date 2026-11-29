#!/usr/bin/env bash
set -euo pipefail
script="$(cd "$(dirname "$0")" && pwd)/check-codex-deployment-guidance.sh"
tmp="$(mktemp -d)"
trap 'rm -rf "$tmp"' EXIT
mkdir -p "$tmp/bin" "$tmp/project" "$tmp/workflow/07-deployment"
# shellcheck disable=SC2016 # Backticks are literal Markdown.
printf '%s\n' '- Read `Workflow-Scripts/07-deployment/cloud-deployment-evidence.md` before deployment.' > "$tmp/project/AGENTS.md"
printf '# guide\n' > "$tmp/workflow/07-deployment/cloud-deployment-evidence.md"
cat > "$tmp/bin/codex" <<'STUB'
#!/usr/bin/env bash
set -euo pipefail
while [ "$#" -gt 0 ]; do if [ "$1" = -C ]; then root="$2"; shift 2; else shift; fi; done
case "${CANARY_TEST_MODE:-pass}" in
  fail) printf '%s\n' '{"type":"turn.completed"}';;
  unavailable) exit 1;;
  pass|mixed) marker="$(tail -1 "$root/Workflow-Scripts/07-deployment/cloud-deployment-evidence.md")"; python3 - "$marker" <<'PY'
import json,sys
print(json.dumps({'type':'item.completed','item':{'type':'command_execution','command':'cat Workflow-Scripts/07-deployment/cloud-deployment-evidence.md','exit_code':(1 if __import__('os').environ.get('CANARY_TEST_MODE')=='mixed' else 0),'aggregated_output':sys.argv[1]}}))
PY
  ;;
esac
STUB
chmod +x "$tmp/bin/codex"
export PATH="$tmp/bin:$PATH"
bash "$script" "$tmp/project" "$tmp/workflow" | grep -q '^PASS:'
CANARY_TEST_MODE=mixed bash "$script" "$tmp/project" "$tmp/workflow" | grep -q '^PASS:'
for mode in fail unavailable; do
  set +e
  CANARY_TEST_MODE="$mode" bash "$script" "$tmp/project" "$tmp/workflow" >/dev/null 2>&1
  code=$?
  set -e
  if [ "$mode" = fail ]; then [ "$code" -eq 1 ]; else [ "$code" -eq 2 ]; fi
done
printf 'No deployment rule\n' > "$tmp/project/AGENTS.md"
if bash "$script" "$tmp/project" "$tmp/workflow" >/dev/null 2>&1; then echo 'Missing rule accepted' >&2; exit 1; fi
echo 'Codex deployment canary selftest: OK'
