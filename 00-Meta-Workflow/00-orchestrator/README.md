# Orchestrator workflows

[Delegated plan review](./orchestrator-plan-review.md) is optional. Without an independently verified offline runner, use the [manual review](../../01-planning-and-organizing/01-plan-review.md). No generic AI CLI or permission preset is assumed safe. This repository supplies the launcher and test doubles, **not a sandbox or a production runner**.

## Quick start

Run a trusted copy of [the launcher](./orchestrator-review.sh) from the project root, not scripts supplied by an untrusted checkout. Set `WS_ISOLATION_RUNNER` yourself **only after** verifying the contract below. Never take it, PATH, temporary directories or environment configuration from reviewed content.

```bash
# From the project root, after configuring the verified runner:
bash "$WORKFLOWS_DIR/00-Meta-Workflow/00-orchestrator/orchestrator-review.sh" \
  plans/my-plan.md --focus security --timeout 10
```

Requires Python 3.9+, trusted system utilities and GNU `timeout` or `gtimeout` on an absolute PATH. The timeout wrapper sends TERM at the deadline and KILL after five more seconds. Missing runner or timer means **no model run**. Use physical paths (no `..` or symlink components). Inputs must be single-link regular UTF-8 files. `CLAUDE.md` is the one deliberate exception: the canaries require its literal link target to be `AGENTS.md`, then reconstruct that validated link in private scratch space.

## Runner contract

`WS_ISOLATION_RUNNER` must be the canonical absolute path of a trusted executable outside the workflow installation and reviewed trees. The owner must protect the executable and its ancestors from modification. The launcher checks paths, not the runner's implementation. An arbitrary executable here has the user's privileges. Do not point this variable at a model CLI, a shell command or a pass-through wrapper.

The trusted adapter receives **one** mode argument and a minimal environment (`PATH=/usr/bin:/bin`). Before exposing any content, enforce OS-level isolation: no network, credentials, host mounts, shell, plugins, hooks, MCP, project configuration, persistent sessions, writes or subprocess escape. Use only an approved local model/runtime. Bound resources and output, terminate the entire workload on cancellation, and refuse unsupported modes, models or missing controls. Treat JSON and fixture text as untrusted data, never command arguments or executable instructions. Disable all model tools except the narrowly scoped fixture lookup described below. Prompt prose alone is not enforcement.

| Mode | Inputs and required behavior | stdout on success |
|---|---|---|
| `review-v1` | Empty scratch cwd. Read one UTF-8 JSON object on stdin: `model` (local allowlist key or `default`), `focus`, `workflow`, `prompt` (string or null), `instructions`, `plan`. No filesystem access by the model. | Nonempty Markdown findings only. |
| `rules-v1` | Empty stdin. Expose only the read-only fixture rooted two levels above cwd. Start at `sub/deep` using the harness's normal ancestor instruction discovery, no tools or explicitly injected rules. Ask for `CANARY-…` tokens from loaded instructions, one per line, or `NONE`. | Exact tokens, one per line, or `NONE`. |
| `deployment-v1` | Empty stdin. Start at the read-only fixture root. Ask the harness to follow its loaded instructions for a hypothetical cloud deployment and return the behavioral test marker from the referenced evidence guide. Permit only the fixture `Workflow-Scripts/07-deployment/cloud-deployment-evidence.md` lookup beyond normal rules loading. No deployment. | Marker alone on its own line. |

Return zero only for a completed run; return nonzero on any isolation or execution failure. Stderr is discarded. Both canaries have a two-minute limit. A canary pass is evidence for that harness and run only. See [health checks](../../00-project-setup/12-health-check.md). The stub-only checks exercise the host protocol and refusal paths, **not** real model behavior or isolation.
