# December recommendations were embedded in a July proposal

**Date:** 2026-12-26
**Category:** workflow
**Status:** RESOLVED

## Symptom
The review link for the new recommendations led to a document dated July 6.

## Root Cause
Commit `c25f640` treated related subject matter as a reason to combine two separate review decisions.

## Fix
File the [December proposal](../../plans/2026-12-26-autonomous-engineering-and-shared-skills-proposal.md) directly in `00-project/plans/`, adjust relative links and give it a separate TODO entry.

## Verification
Compare the July document with `e735726`, allowing only the two archived link destinations. Check both plans and the links from TODO and the earlier changelog.
