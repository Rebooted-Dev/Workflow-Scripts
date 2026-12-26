# Autonomy and agent learnings: evidence for the unified plan

**Date:** 261226 1227

**Model:** GPT-6.3 Astra

**Scope:** Two drafts in `00-project/plans/autonomy-improvements/` and the workflow contracts they would change

**Status:** Source comparison complete; no implementation or pilot

## Observed baseline

Both `Live-Feedback/Workflow-Scripts` and `Live-Feedback/Shared-Links/Workflow-Scripts` resolve to the same physical Git root, `Shared-Common-Library/Workflow-Scripts`, origin `Rebooted-Dev/Workflow-Scripts`. `git rev-parse HEAD` returned `a7acbee0531e913aa4efc1773b0ed0d2ad268d60`. The branch matched `VERSION`. The two-checkout observation in A:81 is historical. No checkout replacement, sync or version switch is needed.

Before writing, `git status --porcelain -uall` showed three modified files under `00-project/`: `changelog/index.md`, `learnings/index.md` and `plans/TODO.md`, one added row each. `git diff --binary HEAD | shasum -a 256` returned `c7e9451994272e83321fa3593de7ee0dbfce449a1ef9412eaf2f6211b02e5921`. The four untracked inputs below were not part of the commit. Recheck hashes, not just HEAD, before relying on them.

| Input relative to `00-project/` | SHA-256 of original bytes |
|---|---|
| A: `plans/autonomy-improvements/2026-12-26-autonomous-engineering-and-shared-skills-proposal.md` | `ef9b7da94a12401d874b897c2448b66e11dcc01279fea8716401d049f46aa46f` |
| L: `plans/autonomy-improvements/2026-12-26-bounded-agent-learnings-implementation-plan.md` | `bcfc366e017861eb05b5a83637f82f45c7bc9eb155ecce39cc7da0f824df48c5` |
| `changelog/docs/2026-12-26-docs-bounded-agent-learnings-plan.md` | `fd63429dac085a65da98716df74d0f3c5624bcde9503c8f6fe0a104240e61750` |
| `learnings/tooling/2026-12-26-tooling-learning-directory-scope.md` | `9957a5eaa5f3761627cf18e1c5d122bc12d20ecf056870b2ade0af233fec5c3a` |

## Trace from each proposal to one work queue

Task numbers refer to the [unified plan](../plans/autonomy-improvements/2026-12-26-unified-autonomy-and-agent-learnings-plan.md). The original drafts are independent inputs, not two more sets of tasks to tick.

| Source and intent | Disposition | Unified destination |
|---|---|---|
| A:19–59, task 1 — approval, role prompts and evidence | Keep as a reviewable agreement. Require a comparison with the final plan, not automatic approval. | 1–2 |
| A:61–96, task 2 — restart, limits, routing and sandbox | Keep; distinguish provider identity from host authority. Add task-wide delivery reservations. | 2, 4, 6 |
| A:98–108, tasks 3–4 — compare interruptions and decide | Test without changing learning first. Split component decisions from the external rollout decision. | 2, 6–7 and consumer gates |
| L:33–85, tasks 1–2 — evidence and baselines | Freeze labels and alternative explanations first. No generalization from the earlier two-ticket experiment. | 1 |
| L:87–158, tasks 3, 5 — legacy compatibility and trust | Keep a sibling store and owner review; no new meaning for historical ACTIVE. | 3–4 |
| L:159–178, task 4 — bounded selection | Keep caps; close the reset loophole with shared, durable task accounting. | 4 |
| L:180–203, tasks 6–7 — migration, availability and scale | Require separate migration, version-skew, staged-tree, archive and recovery checks. | 5–6 |
| L:193–203, tasks 8–9 — NuBible trial | Preserve all decision and outcome gates. Run only under separate consumer authority. Never infer permission from the workflow draft. | 7 and consumer gates |
| L:246–259, task 10 and debt — distribution | Prepare opt-in guidance only. Publication, application changes, additional search machinery and adoption are separate decisions. | 6–7 and Deferred & Debt |
| A task 5 and L task 11 — separate closures | One terminal pair for the unified work only. Do not sweep the folder. | 8 |

## Observed integration constraints

| Evidence at the baseline | Consequence for the design |
|---|---|
| `git diff e735726..HEAD -- 02-code-build/05-sustained-autonomous-execution.md` adds the trust/intake gate, default stop and no-reset rule. `User-Manual/from-idea-to-autonomous-build.md:3–10` still requires an agreed plan. | Use the existing loop. A standing profile describes defaults, not a grant. The current two-failure limit is consecutive, not “two retries per error.” |
| `00-project-setup/04-track-repos-and-agent-map.md:86`, `00-project-setup/12-health-check.md:19–22,54–65`, `00-Meta-Workflow/00-orchestrator/README.md:15–29` | Keep exactly one discovered provider row (H01–H03). Resolve aliases before routing. Isolated canaries need trusted physical paths and prove only the tested fixture, not the real host map. No automatic repairs. |
| `00-project-setup/skills/precedence.md:7–12`, `00-project-setup/06-skills-setup.md:3–12` | Retain existing alignment → execution handoff and design ownership. The role table is evidence guidance, not a competing installed stack. |
| `scripts/wf:151–169`, `scripts/wflib/common.py:95–117,127–149,156–190,195–235` | Plan lint can succeed without configuration; legacy learning commands resolve configuration first. None of `wf.conf`, `project/wf.conf`, `00-project/wf.conf` existed here. Detect absent/ambiguous roots before dispatch; test old clients ignoring unknown keys and guard forced recreation. |
| `scripts/validation/check-learnings.sh:125–141`, `scripts/wflib/learncmd.py:278–300,325–351`, `scripts/validation/health-check.sh:419–450,505–517` | A second tree under learnings introduces orphans. Keep H09/H11 and the legacy scaffold; a new health report must be separate. A suggested approval command or valid date does not prove owner consent. |
| `scripts/hooks/pre-commit:14–36`, `.github/workflows/validation.yml:33–34,75–99`, `scripts/validation/wf-selftest.sh:8–10` | Add knowledge paths before the metadata catch-all. Test staged content, not an unrelated working copy. A local policy pass is not CI; use the actual test wrapper and event range. |
| `scripts/wflib/archivecmd.py:75–93,198–205,329–343,437–443` | Test inbound repair and final scopes for knowledge separately. A pure locator rebase must resolve to the same evidence; a content change requires review. A read-only call to `_detect_bundle_mode` on the unified draft returned `True` by default and `False` with `force_flat=True`. No archive command was executed. |

## Source limitations

Both input files passed `python3 scripts/wf plan lint --require-tier --state` (exit 0). Before writing, the scoped active-link check exited 1: A had 16 stale links, L had six, and the original TODO and changelog pointers had one each. The two inventories (A:114, L:209) also omit the parent folder. These are source-location issues, not a reason to overwrite untracked source material. See the [location diagnostic](../troubleshooting/workflow/2026-12-26-workflow-autonomy-source-paths.md).

**Sourced:** A:69 and L:33–63 contain application findings, not measurements made in this review. **Not checked:** current NuBible files, real harness discovery, isolation, paid or hosted behavior, effectiveness of the proposed selector, and production performance. **Hypothesis:** independent interventions may interact; test the interaction after separate comparisons, not in their place.
