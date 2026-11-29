# Fix fenced and Open prose
**Tier:** T1

## Goal
Ensure --fix ignores fenced code blocks and adds Open: pending when Open: is prose.

## Change Surface
- `src/example.ts`

## Tasks
```markdown
- [x] Example fenced task inside Tasks
```
~~~markdown
1. [✓] Example tilde-fenced task inside Tasks
~~~
1. [x] Fix Open: parser
   - Files: `src/example.ts`
   - Verify: run the focused test.
2. [✓] Keep explicit reason — Open: blocked
   - Files: `src/example.ts`
   - Verify: run the focused test.
