# T2 plan without the legacy minimal vocabulary word
**Status:** APPROVED
**Tier:** T2

## Goal
Verify Decision accepts two Option lines and a Chosen line without requiring the word minimal.

## Change Surface
- `src/example.ts`

## Decision
- **Option A:** Reuse the existing helper.
- **Option B:** Build a standalone module.

**Chosen:** Option A.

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
