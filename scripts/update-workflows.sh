#!/bin/bash
# Helper for maintainers: commit + push changes in the Workflow-Scripts repo.
#
# This script intentionally does NOT touch the parent project repo.
#
# Usage (from Workflow-Scripts repo):
#   ./scripts/update-workflows.sh "docs: clarify workflow instructions"

set -euo pipefail

SCRIPT_DIR="$(cd -P "$(dirname "${BASH_SOURCE[0]}")" && pwd -P)"
REPO_ROOT="$(cd -P "$SCRIPT_DIR/.." && pwd -P)"
COMMIT_MSG="${1:-}"

cd "$REPO_ROOT"

if ! GIT_TOP="$(git rev-parse --show-toplevel 2>/dev/null)" ||
   ! GIT_PREFIX="$(git rev-parse --show-prefix 2>/dev/null)" ||
   [ "$GIT_TOP" != "$REPO_ROOT" ] || [ -n "$GIT_PREFIX" ]; then
    echo "Error: '$REPO_ROOT' is not its own git repository root." >&2
    exit 1
fi

if [ -z "$COMMIT_MSG" ]; then
    echo "No commit message provided."
    echo "Review and commit manually:" 
    echo "  cd Workflow-Scripts"
    echo "  git status"
    echo "  git add ."
    echo "  git commit -m 'docs: ...'"
    echo "  git push"
    exit 1
fi

unstaged_or_untracked_paths="$(git status --porcelain | awk '
    substr($0, 1, 2) == "??" || substr($0, 2, 1) != " " {
        print substr($0, 4)
    }
')"

if [ -n "$unstaged_or_untracked_paths" ]; then
    echo "Error: you have unstaged or untracked changes. Stage or remove them first."
    echo "Unstaged or untracked paths:"
    printf '%s\n' "$unstaged_or_untracked_paths"
    exit 1
fi

if git diff --cached --quiet; then
    echo "Error: no staged changes to commit."
    exit 1
fi

if ! git symbolic-ref --quiet HEAD >/dev/null; then
    echo "Error: detached HEAD; switch to a branch before committing and pushing." >&2
    exit 1
fi

git commit -m "$COMMIT_MSG"
git push
echo "Workflow-Scripts changes pushed."
