# VERSION identifies the parent branch

**Date:** 2026-12-22
**Category:** git
**Status:** RESOLVED

## Symptom
At commit `64d3cb1`, the declared version did not match the checked-out branch.

## Root Cause
Creating the branch copied the parent tree, and the first commit left `VERSION` unchanged.

## Fix
Set the `version` field in the root `VERSION` file to the new branch name.

## Verification
Run this comparison from the repository root. It should exit zero:

```sh
test "$(grep '^version=' VERSION)" = "version=$(git branch --show-current)"
```

## Notes/Lessons
Check the declaration when creating a version branch, before publishing it.
