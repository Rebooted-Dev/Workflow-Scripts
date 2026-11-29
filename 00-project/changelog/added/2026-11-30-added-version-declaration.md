# Add the VERSION declaration file
**Date:** 2026-11-30
**Type:** added

## Summary
- Added a root `VERSION` file declaring `version=v1.82` — the single source of truth for this checkout's version line, replacing scattered prose mentions that drift (the 2026-11-29 revamp v2 audit recorded `00-project/AGENTS.md:54` still saying "active line `v1.81`" while the branch is `v1.82`).
- The file is inert on this line: nothing reads it yet, so consumer behavior is unchanged. The verifier (`scripts/validation/check-version.sh`), the `wf --version` flag and CI wiring arrive with the `v1.83` line; at the pre-promotion merge of `v1.82` into `v1.83`, the `VERSION` file conflicts by design and resolves to the `v1.83` value.

## Verification
- `cat VERSION` prints `version=v1.82`; `git branch --show-current` prints `v1.82` — declaration and branch agree. Committed on the `v1.82` branch of the master checkout; consumers on this line are untouched.
