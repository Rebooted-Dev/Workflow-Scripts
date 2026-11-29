#!/usr/bin/env bash
# Self-test for the wf CLI bookkeeping verbs (S1.2 of the revamp v2 plan).
# Runs the unittest suite in scripts/wf_tests against this checkout.
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"

python3 "$ROOT/scripts/wf" --help >/dev/null
PYTHONPATH="$ROOT/scripts${PYTHONPATH:+:$PYTHONPATH}" \
  python3 -W error -m unittest discover -s "$ROOT/scripts/wf_tests" -t "$ROOT/scripts" -p 'test_*.py'
