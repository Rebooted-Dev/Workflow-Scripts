# Open in prose invalid
**Tier:** T1

## Goal
Reject an invalid trailing Open: reason even when Open: pending appears earlier.

## Change Surface
- `src/example.ts`

## Tasks
1. [ ] Check Open: pending case — Open: bogus
   - Files: `src/example.ts`
   - Verify: run the focused test.
