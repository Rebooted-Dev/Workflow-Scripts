# Old plan location and setup section number

**Date:** 2026-12-25

**Category:** workflow

**Status:** fixed

## Symptom

Two links in the engineering quality proposal no longer opened the planning and build workflow plan. The placement note in the coding-discipline template opened the setup guide without jumping to the intended section.

## Root cause

The proposal still used the pre-filing location. The template retained the old section number in both its label and fragment.

## Fix

Point both citations to the filed copy under `plans-completed/implementation`. Match the setup link to the current section 1 heading.

## Verification

Run `python3 scripts/wf --root . validate --links-only --scope 00-project/plans/Drag-Free-v2/2026-07-06-engineering-quality-and-lifecycle-proposal.md --scope 00-project-setup/08-kaparthy-template.md`. Check that the setup fragment resolves to the heading “1. Agent File Architecture (Single Source of Truth)”.

## Notes

Check incoming references when filing a plan. Explicitly include historical source documents and check fragments separately from target files.
