#!/bin/bash
# Pull the latest Workflow-Scripts updates into this project.
#
# This assumes `Workflow-Scripts/` is a nested git repository managed independently
# from the main project repo.
#
# Usage (from host project root):
#   ./Workflow-Scripts/scripts/pull-workflows.sh

set -euo pipefail

SCRIPT_DIR="$(cd -P "$(dirname "${BASH_SOURCE[0]}")" && pwd -P)"
REPO_ROOT="$(cd -P "$SCRIPT_DIR/.." && pwd -P)"

echo "Pulling latest workflows..."

if ! GIT_TOP="$(git -C "$REPO_ROOT" rev-parse --show-toplevel 2>/dev/null)" ||
   ! GIT_PREFIX="$(git -C "$REPO_ROOT" rev-parse --show-prefix 2>/dev/null)" ||
   [ "$GIT_TOP" != "$REPO_ROOT" ] || [ -n "$GIT_PREFIX" ]; then
    echo "Error: '$REPO_ROOT' is not its own git repository root." >&2
    echo "Expected Workflow-Scripts to be cloned into ./Workflow-Scripts."
    exit 1
fi

if [ -n "$(git -C "$REPO_ROOT" status --porcelain)" ]; then
    echo "Error: Workflow-Scripts repo has uncommitted changes."
    echo "Commit/stash them before pulling updates."
    exit 1
fi

CURRENT_BRANCH="$(git -C "$REPO_ROOT" symbolic-ref --quiet --short HEAD || true)"
if [ -z "$CURRENT_BRANCH" ]; then
    echo "Error: Workflow-Scripts repo is in detached HEAD; refusing to fetch or pull." >&2
    echo "To get updates, switch to a branch first (e.g., 'git switch main')."
    exit 1
fi

git -C "$REPO_ROOT" pull --ff-only
echo "Workflow-Scripts updated (branch: $CURRENT_BRANCH)."
