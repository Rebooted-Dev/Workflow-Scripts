# Check where a marker write lands after a recursive copy

**Date:** 2026-12-18
**Category:** tooling
**Status:** NOTED
**Source:** file: 00-project/plans-completed/review/2026-12-18-pasta-skills-adversarial-review-261218-1618-gpt6astra.md, disposable macOS fixture J

---

## Situation
- On the tested macOS environment, `cp -R` preserved a source-directory link and a nested marker link. Subsequent shell redirection wrote through each link outside the mock destination.

## Pattern to avoid
- Treating a successful recursive copy as proof that its destination and the files beneath it are independent regular entries.

## Better approach
- Check source types and physical destination boundaries before copying. Verify both the destination and outside sentinels in an isolated fixture.

## Verification
- Fixture J observed a linked destination, a marker created in the linked directory and a modified outside note. All three paths were temporary.

## Notes
- [Review and fixture conditions](../../plans-completed/review/2026-12-18-pasta-skills-adversarial-review-261218-1618-gpt6astra.md). This observation is platform-specific.
