# Agent Spawning Policy

Use this policy for review, audit, planning, debugging, and build workflows that delegate work to parallel agents. See also [`workflow-applicability.md`](./workflow-applicability.md) for task sizing and stop conditions.

## No nested agent trees

Child workflow agent examples describe **roles in a combined run**, not permission to spawn agents from agents. The primary executor verifies findings directly before mutation.

## Default Rule
- Use [`workflow-applicability.md`](./workflow-applicability.md) as the single sizing table: start with 2–3 core roles that match the workflow purpose and add triggered specialist roles only when repository evidence justifies them.
- Keep total parallel agents at or below the host cap declared in the host `AGENTS.md` (default 6 agents per session when no host cap is declared).
- If more roles are justified than the host cap allows, split the work into multiple review sessions and reconcile the findings afterward.

## Core Roles
- General code review: correctness, security/safety, and maintainability.
- Optimization review: performance, resource use, and scalability.
- Refactoring review: maintainability, architecture, and testability.
- Security review: authentication/authorization, input handling, and sensitive data exposure.

## Triggered Roles
Add specialist roles for concrete evidence such as:
- UI accessibility or rendering code.
- Database, API, queue, or network-heavy paths.
- Dependency or supply-chain risk.
- Compliance or regulated data handling.
- Complex domain-specific subsystems.

Agents may batch-read files for speed, but the primary reviewer must verify findings directly before including them in the final report.
