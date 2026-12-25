# Unsafe target selection and incomplete validation

**Date:** 2026-12-25

**Category:** workflow

**Status:** fixed

## Symptom

A subdirectory could inherit a parent repository's Git context. Validation could miss an earlier change in a multi-commit submission or mistake a missing input for an empty result. Some review and setup examples did not enforce the limits they described.

## Root cause

Git discovery alone does not prove the requested directory is a repository root. A last-commit diff does not describe a complete push. Shell pipelines, untracked empty directories and inconsistent instructions made failure handling differ between local runs and fresh clones.

## Fix

Resolve roots explicitly, group aliases, check producer status, preserve required directories and validate the event range. Separate previews from operations and require explicit isolation and approval at execution boundaries. Document the same restrictions in setup, review and deployment examples.

## Verification

From a clean checkout run `python3 scripts/wf validate` and the sync, plan, learning, metadata, CI range and health self-tests in `scripts/validation/`. The fixtures must refuse unintended targets, unpaired fixes and incomplete submissions, while accepting valid inputs. Use only the stub runner for isolation tests.

## Notes and lessons

Never assume that a status request is offline. Use an explicit dry run without status on disposable targets; preserve prior state before a real migration.
