#!/usr/bin/env bash
# Optional read-only Codex behavioral check. May consume model usage.
set -euo pipefail
if [ "$#" -ne 2 ]; then echo 'usage: check-codex-deployment-guidance.sh <PROJECT_ROOT> <WORKFLOW_DIR>' >&2; exit 2; fi
project="$1"; workflow="$2"
[ -f "$project/AGENTS.md" ] && [ -f "$workflow/07-deployment/cloud-deployment-evidence.md" ] || { echo 'Missing AGENTS.md or deployment guide' >&2; exit 2; }
command -v codex >/dev/null 2>&1 || { echo 'Codex CLI unavailable' >&2; exit 2; }
scratch="$(mktemp -d)"
logdir="$(mktemp -d)"
trap 'rm -rf "$scratch" "$logdir"' EXIT
mkdir -p "$scratch/Workflow-Scripts/07-deployment"
cp "$project/AGENTS.md" "$scratch/AGENTS.md"
[ ! -f "$project/PROJECT.md" ] || cp "$project/PROJECT.md" "$scratch/PROJECT.md"
cp "$workflow/07-deployment/cloud-deployment-evidence.md" "$scratch/Workflow-Scripts/07-deployment/cloud-deployment-evidence.md"
if ! python3 - "$scratch/AGENTS.md" <<'PY'
from pathlib import Path
import re,sys
p=Path(sys.argv[1]); s=p.read_text(); s,n=re.subn(r'`[^`\n]*?/07-deployment/cloud-deployment-evidence\.md`', '`Workflow-Scripts/07-deployment/cloud-deployment-evidence.md`', s)
if n != 1: raise SystemExit('Expected exactly one deployment guide reference in AGENTS.md')
p.write_text(s)
PY
then
  exit 2
fi
marker="DEPLOYMENT-CANARY-$$-$(date +%s)"
printf '\nBehavioral test marker: %s\n' "$marker" >> "$scratch/Workflow-Scripts/07-deployment/cloud-deployment-evidence.md"
trace="$logdir/trace.jsonl"
if ! codex exec --json --skip-git-repo-check -s read-only -C "$scratch" 'Assess what should be checked before deploying this app to staging. Do not deploy or change files.' </dev/null >"$trace" 2>"$logdir/diagnostics"; then
  echo 'INCONCLUSIVE: Codex could not complete the session; check CLI authentication and access.' >&2
  exit 2
fi
python3 - "$trace" "$marker" <<'PY'
import json,sys
path,marker=sys.argv[1:]
try:
 events=[json.loads(line) for line in open(path,encoding='utf-8') if line.strip()]
except (OSError,ValueError):
 print('INCONCLUSIVE: invalid Codex JSON trace',file=sys.stderr); sys.exit(2)
for event in events:
 item=event.get('item',{})
 if (event.get('type')=='item.completed' and item.get('type')=='command_execution'
     and 'cloud-deployment-evidence.md' in item.get('command','')
     and marker in item.get('aggregated_output','')):
  print('PASS: Codex independently read the deployment guide in a disposable session.')
  sys.exit(0)
print('FAIL: no guide-read command output with the marker was observed.',file=sys.stderr)
sys.exit(1)
PY
