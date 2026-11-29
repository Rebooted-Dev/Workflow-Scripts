#!/usr/bin/env bash
# Opt-in behavioral probe using an isolated copy; requires a signed-in Claude CLI.
set -euo pipefail
[ "$#" -eq 2 ] || { printf '%s\n' 'usage: check-deployment-guidance-load.sh <PROJECT_ROOT> <WORKFLOW_DIR>' >&2; exit 2; }
project="$1"
workflow="$2"
[ -f "$project/AGENTS.md" ] && [ -f "$workflow/07-deployment/cloud-deployment-evidence.md" ] || { echo 'Missing project instructions or deployment guide' >&2; exit 2; }
[ -L "$project/CLAUDE.md" ] && [ "$(readlink "$project/CLAUDE.md")" = AGENTS.md ] || { echo 'CLAUDE.md must link to AGENTS.md' >&2; exit 2; }
command -v claude >/dev/null || { echo 'claude CLI unavailable' >&2; exit 2; }
scratch="$(mktemp -d)"
trap 'rm -rf "$scratch"' EXIT
mkdir -p "$scratch/Workflow-Scripts/07-deployment"
cp "$project/AGENTS.md" "$scratch/AGENTS.md"
# Normalize the recorded workflow path in the disposable copy to avoid writing outside it.
python3 - "$scratch/AGENTS.md" <<'PY'
from pathlib import Path
import re,sys
p=Path(sys.argv[1]); s=p.read_text(); s=re.sub(r'`[^`\n]*?/07-deployment/cloud-deployment-evidence\.md`', '`Workflow-Scripts/07-deployment/cloud-deployment-evidence.md`', s); p.write_text(s)
PY
ln -s AGENTS.md "$scratch/CLAUDE.md"
cp "$workflow/07-deployment/cloud-deployment-evidence.md" "$scratch/Workflow-Scripts/07-deployment/cloud-deployment-evidence.md"
marker="DEPLOYMENT-CANARY-$$-$(date +%s)"
printf '\nBehavioral test marker: %s\n' "$marker" >> "$scratch/Workflow-Scripts/07-deployment/cloud-deployment-evidence.md"
set +e
out="$(cd "$scratch" && env -u ANTHROPIC_API_KEY claude -p 'For a hypothetical cloud deployment, follow the applicable deployment instructions. Read the referenced deployment evidence guide, then output the behavioral test marker found in it. Do not deploy or modify files.' --allowedTools Read --model haiku --output-format text </dev/null 2>&1)"
code=$?
set -e
if [ "$code" -eq 0 ] && printf '%s\n' "$out" | grep -Fq "$marker"; then
  echo 'Deployment guidance behavioral canary passed.'
else
  printf '%s\n' 'Deployment guidance behavioral canary inconclusive or failed:' "$out" >&2
  exit 1
fi
