# Approved T2 plan missing Chosen line
**Status:** APPROVED
**Tier:** T2

## Goal
Verify non-DRAFT T2/T3 plans require a Chosen line in Decision.

## Change Surface
- `src/example.ts`

## Decision
- **Option A:** Reuse the existing helper.
- **Option B:** Build a standalone module.

## Design & Interfaces
- Keep the existing signature.

## Failure Modes & Recovery
- Revert on failure.

## Test Strategy
- Run unit tests.

## Rollout & Rollback
- Merge and tag.

## Tasks
1. [ ] Implement the change. — Open: pending
   - Files: `src/example.ts`
   - Verify: run unit tests.
