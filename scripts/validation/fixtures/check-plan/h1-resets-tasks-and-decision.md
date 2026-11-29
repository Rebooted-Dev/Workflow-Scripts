# H1 resets sections
**Tier:** T2

## Goal
Ensure a top-level heading closes Decision and Tasks sections.

## Change Surface
- `src/example.ts`

## Decision
- **Option A (minimal):** Keep one option here so missing second option fails.

## Design & Interfaces
- Minimal interface.

## Failure Modes & Recovery
- Revert on failure.

## Test Strategy
- Run selftest.

## Rollout & Rollback
- Revert commit.

## Tasks
1. [✅] Implement change.
   - Files: `src/example.ts`
   - Verify: run selftest.

# Appendix
- **Option B:** This is under H1 Appendix, not Decision.
- [x] Example unchecked box under H1 Appendix, not Tasks.
