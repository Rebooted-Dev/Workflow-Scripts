# Moved and Archived Residue (v1.83, D-6)

Per **D-6** (archive branch + one-release redirect stubs), non-workflow project residue and held `11-Skills/` shadow bundles were moved off `v1.83` to the git archive branch **`archive/v1.82-residue`** (at `dae7278`).

## Per-File Classification & Disposition

| Path | Classification | Action in `v1.83` | Archive / Redirect |
|---|---|---|---|
| `12-SEO-GEO-checklist/2026-03-18-SEO-Dashboard/2026-03-18-seo-tool-integration-strategy.md` | Pure app artifact (clinic plan) | Replaced with 1-release stub | `archive/v1.82-residue` |
| `12-SEO-GEO-checklist/2026-03-18-SEO-Dashboard/2026-03-18-stack-a-mvp-poc-implementation-plan.md` | Pure app artifact (clinic plan) | Replaced with 1-release stub | `archive/v1.82-residue` |
| `12-SEO-GEO-checklist/2026-03-18-SEO-Dashboard/2026-03-18-stack-a-seo-dashboard-implementation-plan.md` | Pure app artifact (clinic plan) | Replaced with 1-release stub | `archive/v1.82-residue` |
| `08-API-Integration/02-AI-SDK/src-core/@ai-sdk-image-generation/**` (31 files) | Pure app artifact (embedded npm pkg) | Removed | `archive/v1.82-residue` |
| `08-API-Integration/backups/2026-01-21/**` (4 files) | Pure app/historical backup | Removed | `archive/v1.82-residue` |
| `08-API-Integration/2026-06-03-higgsfield-mcp-connect-auth-reconnect-technical-note.md` | Pure app artifact (duplicate host note) | Removed | `archive/v1.82-residue`; canonical workflow in `08-API-Integration/03-higgsfield-mcp/` |
| `08-API-Integration/OPTIMIZATION_HISTORY.md` | Obsolete optimization log | Removed | `archive/v1.82-residue` |
| `07-deployment/07-seo-and-ai-search-phased-implementation-with-submission_1cca3e93.plan.md` | Pure app artifact (raw `.plan.md`) | Removed | `archive/v1.82-residue` |
| `07-deployment/08b-DEPLOYMENT_OPTIMIZATION_REPORT.md` | Obsolete Jan 2026 report | Removed | `archive/v1.82-residue` |
| `11-Skills/*` (14 skill bundles + candidate scan, 29 files) | Held shadow bundles (inactive per C-10) | Removed; `11-Skills/README.md` stubbed | `archive/v1.82-residue` |
| `07-deployment/{README,cloud-deployment-evidence,08a-pre-deployment-security-check,01a-MACOS_ELECTRON_GUIDE,01b-electron-vite,02-ai-studio-to-desktop,08-port-relocation/*}` | Generic guides / active gates | **Retained** | Active (`cloud-deployment-evidence.md` required by `H16`; `port-management-guide.md` cited by `prompt-formatter`) |
| `08-API-Integration/{README,01-genkit/*,02-AI-SDK/{README,ai-sdk-integration-v2,service-providers/*},03-higgsfield-mcp/*,09-*,10-*,11-*,gemini-token-caching-analysis.md}` | Generic guides with app examples | **Retained** | Active (`03-higgsfield-mcp/` linked by `Info-Visualizer`; `09-*`, `10-*`, `11-*` linked by `06-security`/`07-deployment`) |

## Inbound-Link Census (Workflow-Scripts + 4 Consumers)

| Source | Target Referenced | Resolution |
|---|---|---|
| `RadioMan-Podcaster/AGENTS.md:13` | `Workflow-Scripts/07-deployment/cloud-deployment-evidence.md` | Retained in place (0 broken) |
| `prompt-formatter/scripts/port-manager.js:181` | `Workflow-Scripts/07-deployment/08-port-relocation/port-management-guide.md` | Retained in place (0 broken) |
| `Info-Visualizer/project/plans-completed/implementation/2026-05-21-higgsfield-mcp-implementation-pattern.md` | `08-API-Integration/{README,03-higgsfield-mcp/*}.md` | Retained in place (0 broken) |
| `Info-Visualizer/project/changelog/plans/2026-02-01-code-review-workflow-scripts.md` | `08-API-Integration/02-AI-SDK/src-core/@ai-sdk-image-generation` | Historical archived review; code package archived on `archive/v1.82-residue` |
| `No-Hands-Writer` | None across `07-deployment`, `08-API-Integration`, `2026-03-18-SEO-Dashboard`, `11-Skills` | Clean (0 hits) |
| `Workflow-Scripts/12-SEO-GEO-checklist/01..04*.md` | `12-SEO-GEO-checklist/2026-03-18-SEO-Dashboard/*.md` | 1-release redirect stubs left at those 3 paths |
| `Workflow-Scripts/08-API-Integration/02-AI-SDK/README.md` & `08-API-Integration/README.md` | `src-core/` & `OPTIMIZATION_HISTORY.md` | Updated to reference `MOVED.md` & `archive/v1.82-residue` |
| `Workflow-Scripts/README.md`, `SHARING_AND_SYNC.md`, `06-skills-setup.md` | `11-Skills/` | Updated to reference `11-Skills/README.md` redirect stub + `archive/v1.82-residue` |
