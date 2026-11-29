# Meta Workflow — Shared Contracts and Meta Documentation

The single-source layer every other workflow directory follows. Contracts live here once; stage workflows link to them instead of restating rules.

## Contracts (start here)

| Contract | Purpose |
|---|---|
| [`00-meta/plan-template.md`](./00-meta/plan-template.md) | Tier, Marking Contract, task `Files:`/`Verify:`, artifact lifecycle and terminal filing |
| [`00-meta/engineering-standards.md`](./00-meta/engineering-standards.md) | Reuse, boundaries, error handling, verification §1–§5 |
| [`00-meta/review-workflow-core.md`](./00-meta/review-workflow-core.md) | Single-writer reviews, evidence labels, Untrusted Content Rule |
| [`00-meta/severity-priority-rubric.md`](./00-meta/severity-priority-rubric.md) | S0–S3 × P0–P3 scoring |
| [`00-meta/naming-conventions.md`](./00-meta/naming-conventions.md) | Metadata roots, filenames, link routing |
| [`00-meta/workflow-applicability.md`](./00-meta/workflow-applicability.md) | Sizing and delegation tiers (Localized / Bounded / Broad) |
| [`00-meta/agent-spawning-policy.md`](./00-meta/agent-spawning-policy.md) | Parallel-agent roles and stop conditions |
| [`00-meta/glossary.md`](./00-meta/glossary.md) | Shared vocabulary |

## Directories

| Directory | Contents |
|---|---|
| [`00-meta/`](./00-meta/README.md) | The contracts above plus dated review material (historical, not normative) |
| [`00-docs/`](./00-docs/README.md) | Workflow documentation, prompting guidance, old reviews |
| [`00-orchestrator/`](./00-orchestrator/README.md) | OpenCode-only orchestration scripts; the v1.83 line replaces these with runtime-neutral adapters |
| [`00-plans/index.md`](./00-plans/index.md) | Retired plan index for this repository |
| [`00-plans-completed/index.md`](./00-plans-completed/index.md) | Archived Workflow-Scripts plans |
| `00-token-efficiency/` | Token and cost guidance |

## Rules

- One source of truth per rule; restating a contract inside a stage workflow is a defect, not redundancy.
- Prose never restates the version number — see the root [`VERSION`](../VERSION) file and `scripts/validation/check-version.sh`.
- Files marked historical or retired stay readable but are not normative.
