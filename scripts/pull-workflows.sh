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

if ! git -C "$REPO_ROOT" rev-parse --is-inside-work-tree >/dev/null 2>&1; then
    echo "Error: '$REPO_ROOT' is not a git repository."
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
    echo "Note: Workflow-Scripts repo is in detached HEAD; fetching without switching branches."
    git -C "$REPO_ROOT" fetch --all --prune
    echo "To get updates, switch to a branch first (e.g., 'git switch main')."
    exit 1
fi

git -C "$REPO_ROOT" pull --ff-only
echo "Workflow-Scripts updated (branch: $CURRENT_BRANCH)."
