#!/bin/bash
set -euo pipefail
here=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd -P)
exec python3 -IB "$here/../../scripts/validation/isolated_model.py" review-v1 "$@"
