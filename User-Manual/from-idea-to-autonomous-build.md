# From an Idea to an Autonomous Build

Guide for starting a project with an agent from an initial idea. Sustained execution begins only after an agreed plan; it does not grant automatic continuation if the runtime lacks persistent goals.

1. **Describe the idea:** share user, problem, and first-version vision; ask the agent to clarify assumptions step by step without building yet.
2. **Project intake & setup:** point the agent to [`../00-project-setup/13-guided-project-intake.md`](../00-project-setup/13-guided-project-intake.md) (which invokes [`../00-project-setup/01-setup-project.md`](../00-project-setup/01-setup-project.md) and `wf init` when needed) using your actual `Workflow-Scripts` checkout path.
3. **Research & plan:** run [`../01-planning-and-organizing/00-research-and-plan.md`](../01-planning-and-organizing/00-research-and-plan.md) (`wf plan init --tier T2 ...`) to produce research findings and a tiered plan, plus an authorized POC spike if a critical unknown exists.
4. **Review & finalise:** run [`../01-planning-and-organizing/03-plan-review-and-finalise.md`](../01-planning-and-organizing/03-plan-review-and-finalise.md), then confirm scope, costs, and acceptance criteria; move the plan to `APPROVED` via `wf plan set-status`.
5. **Run sustained build:** invoke [`../02-code-build/05-sustained-autonomous-execution.md`](../02-code-build/05-sustained-autonomous-execution.md) (or `$sustained-build [plan path]` where installed), optionally requesting a persistent goal, budget, and review checkpoints.
6. **Steer & verify:** at milestones compare progress against the primary journey (`wf plan tasks <plan>`), pause explicitly if stopping, and verify the real candidate (separating automated checks from live-service, device, and human acceptance) before `wf archive` closes the plan.
