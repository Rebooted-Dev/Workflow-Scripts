#!/bin/bash
# Pull the latest Workflow-Scripts updates into this project.
#
# This assumes `Workflow-Scripts/` is a nested git repository managed independently
# from the main project repo.
#
# Usage (from host project root):
#   ./Workflow-Scripts/scripts/pull-workflows.sh

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REPO_ROOT="$(cd "$SCRIPT_DIR/.." && pwd)"

echo "Pulling latest workflows..."

cd "$REPO_ROOT"

PHYSICAL_ROOT="$(cd "$REPO_ROOT" && pwd -P)"
GIT_TOP="$(git -C "$PHYSICAL_ROOT" rev-parse --show-toplevel 2>/dev/null || true)"
GIT_PREFIX="$(git -C "$PHYSICAL_ROOT" rev-parse --show-prefix 2>/dev/null || true)"
if [ -z "$GIT_TOP" ] || [ -n "$GIT_PREFIX" ] || [ "$GIT_TOP" != "$PHYSICAL_ROOT" ]; then
    echo "Error: '$REPO_ROOT' is not its own git repository root (refusing to operate on an ancestor repository)." >&2
    echo "Expected Workflow-Scripts to be cloned into ./Workflow-Scripts." >&2
    exit 1
fi

if [ -n "$(git status --porcelain)" ]; then
    echo "Error: Workflow-Scripts repo has uncommitted changes."
    echo "Commit/stash them before pulling updates."
    exit 1
fi

CURRENT_BRANCH="$(git symbolic-ref --quiet --short HEAD || true)"
if [ -z "$CURRENT_BRANCH" ]; then
    echo "Note: Workflow-Scripts repo is in detached HEAD; fetching without switching branches."
    git fetch --all --prune
    echo "To get updates, switch to a branch first (e.g., 'git switch main')."
    exit 1
fi

git pull --ff-only
echo "Workflow-Scripts updated (branch: $CURRENT_BRANCH)."
