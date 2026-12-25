# Repository Map (Workflow-Scripts)

## Tracked Repositories

| # | Name | Directory | Remote URL | Branch |
|---|------|-----------|------------|--------|
| 1 | Workflow-Scripts | `.` (repository root) | `https://github.com/Rebooted-Dev/Workflow-Scripts` | Match the attached branch to [VERSION](../../../VERSION); confirm the owner-approved upstream separately. |

## Purpose

- **Workflow-Scripts (root)** — Shared workflow instructions, templates, scripts, and `00-project/` meta for this repository.

`00-project/` is **not** a separate git repository. It is a tracked subdirectory within Workflow-Scripts.

## Branch matrix and disposition (historical — July 2026)

Observed on 2026-07-19 before remediation commits. Commit IDs are evidence of the observed state, not permanent branch pins.

| Branch | Observed state | Disposition |
|--------|----------------|-------------|
| `v1.8` / `origin/v1.8` | Local and remote at `3b42700` | Active remediation line and the only implementation target for this run. |
| `v1.7` / `origin/v1.7` | Local and remote at `3b42700` | Frozen prior-stable line; do not fold v1.8 remediation into it. |
| `main` / `origin/main` | Local `1e06571`, 27 commits behind remote `26e5a9b` | Stale locally. After v1.8 is fully remediated and verified, fast-forward the maintained v1.x result to `main`; do not rewrite history. |
| `v1.5` / `origin/v1.5` | Local `a6aa8f6`, one commit behind remote `1b7b7af` | Historical maintenance line; frozen and outside this remediation. |
| `v1.6` / `origin/v1.6` | Local `370560f`, four commits behind remote `cba598b` | Historical maintenance line; frozen and outside this remediation. |
| `beta` | Local `5f521e4`; configured upstream `origin/beta` is gone | Stale local historical branch. Retain for now; no deletion is authorized by this plan. |
| `origin/1.0-deprecated` | Remote-only at `6325bde` | Deprecated historical reference; retain, with no deletion in this plan. |
| `origin/v2-alpha` | Remote-only at `2d3f599` | Legacy v2 prerelease reference; outside the v1.8 remediation and retained. |
| `origin/v2.0a` | Remote-only at `1c1050b` | Legacy v2 prerelease reference; outside the v1.8 remediation and retained. |
| `origin/v2.0` | Remote-only at `b2a5ad6` | Out of scope and may be abandoned. No merge, deletion, or history rewrite is part of this plan. |

No branch was deleted and no history was rewritten while recording this matrix.

## Remediation outcome (July 2026)

On 2026-07-20, `v1.8` was published and `main` was fast-forwarded so both local and remote maintained branches share the same current head. `v1.7` and the historical/v2 branches above were left unchanged.

## Combined-line outcome (September 2026)

On 2026-09-10, `v1.81` was published as the active combined line merging `v1.8` (July remediation, CI, security, SDK) and `v1.72` (Aug–Sep active workflows, completion-chain gate, dependency workflows). `v1.8` and `v1.72` were not rewritten. Later the same day, `main` was fast-forwarded to `v1.81` (`a166a1e`).

## Sync instructions

Check `git status --short --branch` and `bash scripts/validation/check-version.sh` before changes. Only on a clean, attached branch with its intended upstream and approval, use `git pull --ff-only`. Stage explicit paths, inspect `git diff --cached` and run the [checks](../testing/README.md) before committing. Publication is a separate decision.

## Meta workspace paths

When working on Workflow-Scripts project records, use paths under `00-project/`:

| Area | Path |
|------|------|
| Changelog | `00-project/changelog/` |
| Troubleshooting | `00-project/troubleshooting/` |
| Active plans | `00-project/plans/` |
| Research reports | `00-project/research/` |
| Completed plans | `00-project/plans-completed/` |
| Documentation | `00-project/docs/` |
| KIV / build archive | `00-project/KIV/`, `00-project/build/archive/` |
