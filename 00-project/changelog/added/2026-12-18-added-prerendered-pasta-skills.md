# Pre-rendered pasta-* workflow skills and current-harness setup update

**Date:** 2026-12-18
**Type:** added

---

## Summary
- Pre-rendered all 10 deterministic `pasta-*` workflow skill bundles under [`00-project-setup/skills/`](../../../00-project-setup/skills/README.md#pre-rendered-pasta--workflow-skills) (`pasta-setup`, `pasta-plan`, `pasta-build`, `pasta-debug`, `pasta-review`, `pasta-secure`, `pasta-docs`, `pasta-done`, `pasta-ship`, and user-invoked `pasta-help`), using portable `<workflow-scripts>/...` pointers and zero workflow-prose duplication.
- Updated [`00-project-setup/14-pasta-skills-setup.md`](../../../00-project-setup/14-pasta-skills-setup.md) so the workflow detects the **current host coding harness** (user-global and project-local paths) and installs directly from `<WORKFLOWS_DIR>/00-project-setup/skills/pasta-*` without regenerating skill files on each run.
- Updated [`00-project-setup/skills/README.md`](../../../00-project-setup/skills/README.md) and aligned [`00-project/plans/2026-12-18-workflow-skills-suite-proposal-and-plan.md`](../../plans/2026-12-18-workflow-skills-suite-proposal-and-plan.md) with `00-project-setup/skills/pasta-*` as the canonical source path.
