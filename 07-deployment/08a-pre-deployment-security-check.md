# Pre-deployment security check

A reusable, project-agnostic workflow to run before deploying an application. Adapt the steps and paths to your repo (monorepo packages, app directories, lockfiles).

---

## 1. Existing dependency findings

**Goal:** Confirm existing dependency findings are reviewed and no unresolved policy violation is released. Run the canonical [dependency review](../05-review/00-dependencies.md) before this gate; use its optional [dependency security scan brief](../05-review/briefs/dependency-security-scan.md) when applicable.

- Require a completed audit report for every deployable package, including build dependencies. Verify its timestamp and advisory data against the project's maximum age (if undefined, require a fresh audit for this release), revision and lockfile digests against the candidate. Missing, stale, incomplete or mismatched evidence blocks release: return to dependency review for refresh.
- Record findings and their disposition.
- Block release for unresolved findings that violate the project's security policy.
- Do not initiate a broad audit, dependency upgrade, lockfile change, or automatic remediation here.

**Notes:**

- Assess dev-only findings for build and artifact compromise as well as runtime reachability.
- Lockfiles (`package-lock.json`, `yarn.lock`, `pnpm-lock.yaml`) should be committed after dependency changes.

---

## 2. Bounded release-freshness check

**Goal:** Check release freshness only within the already identified dependency scope; this is not a new inventory or upgrade exercise.

- Compare the release's recorded dependency versions with the existing dependency findings or approved baseline.
- Record only release-blocking freshness issues and their disposition; defer broader outdated-package research to [Dependency Review](../05-review/00-dependencies.md).

**Notes:**

- No package updates or automatic remediation are performed by this check.

---

## 3. Environment and secrets

**Goal:** Avoid deploying with default secrets, placeholders, or local-only env in production.

- Confirm **no production secrets** are hardcoded in source (API keys, passwords, tokens). Use env vars or a secure secret store.
- If the app uses `.env` or similar:
  - Ensure `.env` (and any `.env.local`, `.env.*.local`) are in `.gitignore` and never committed.
  - Keep a **template** (e.g. `.env.example`) with variable names and dummy/placeholder values only; no real secrets.
- For the **deployment target**, confirm how production env/secrets are supplied (platform env, vault, build-time injection) and that defaults are safe (e.g. no `NODE_ENV=development` in production).

**Notes:**

- Every release, scan tracked source and build configuration with redacted output. Treat `NEXT_PUBLIC_*`, `VITE_*` and equivalent client substitutions as public; allow only documented non-secret values. Check tracked files too, since ignore rules do not untrack files. Never collect real credentials or paste values into evidence.

---

## 4. Build and lint

**Goal:** Ensure the artifact you deploy is built from a clean, linted codebase.

- From the **root or each deployable app**:
  - Run the **production build** (e.g. `npm run build`). Fix any build errors; deployment should use this same command.
  - Run **lint** (e.g. `npm run lint`). Fix or explicitly waive any new or blocking rules before deploy.
- If you have **type checking** as a separate step (e.g. `tsc --noEmit` or `npm run typecheck`), run it and fix errors.

**Notes:**

- Pre-deployment should use the same Node/npm and env as CI and production where possible to avoid “works on my machine” issues.

---

## 5. Mandatory static and runtime security

**Goal:** Catch common security issues before they reach production.

- **Static:** Run security lint/SAST and review release configuration, route guards, origin allowlists and deployed database/storage rules for default denial. Scan the exact production client bundle (including lazy chunks, HTML, serialized state and assets) for embedded secrets and unintended public substitutions with a redacting scanner. Confirm public artifacts exclude source maps, inline maps, debug endpoints and development tooling.
- **Runtime:** Exercise that artifact with production-equivalent routing and policy in an isolated private harness with synthetic data and test identities. No public deployment or live credentials. Verify success and error responses enforce the intended CSP (not report-only for HTML), framing restrictions, `nosniff` and referrer policy; verify HTTPS and HSTS where required. Check both CORS preflight and actual responses: untrusted origins receive no access grant, allowed origins work as specified, and credentials never use wildcard origins. Confirm map/debug paths return no sensitive content, including through SPA fallbacks, and errors reveal no stack traces.
- **Authorization:** Test protected routes and direct database/storage reads and writes against local rules emulators or equivalent fixtures. Require anonymous, wrong-role and cross-tenant denials without side effects and expected authorized success. CORS and UI hiding are not access controls.

**Notes:**

- Follow [Security Review](../06-security/01-security-review.md) for assessment and [Security Fix](../06-security/02-security-fix.md) for remediation. Block on leaked secrets (escalate for revocation/rotation), failed controls or unresolved policy violations. Rebuild after changes and repeat the gate on the final candidate.

---

## Checklist summary

Before each deployment, complete all five steps:

| Step | Action | Pass/Fail + evidence |
|------|--------|----------------------|
| 1 | Verify current audit coverage, age, revision, lockfiles and disposition | |
| 2 | Run the bounded release-freshness check; document release-blocking issues | |
| 3 | Confirm no hardcoded production secrets; .env in .gitignore; prod env source known | |
| 4 | Production build and lint (and typecheck if applicable) succeed | |
| 5 | Static and runtime checks pass: bundle, maps/debug, headers/CORS, authorization and data rules | |

**Sign-off:** Only deploy when steps 1–5 pass. Record revision, artifact digest, check dates, commands or CI references and redacted results in the release runbook. Document evidence for individual absent features (e.g. no database); neither static nor runtime coverage may be skipped. Missing tools, unavailable evidence or unverified controls block release. This gate does not perform automatic remediation.
