# Cloud deployment evidence

Use this guide when preparing, deploying, or troubleshooting a cloud-hosted application. Adapt it to the authorized scope and risk; use the host project’s deployment procedure and the platform-specific and security workflows alongside it. It does not itself authorize a deployment, production change, or paid test.

1. Identify the owner-authorized account, environment, scope, exact source and artifact, feature configuration, dependencies and secret handling. Preserve unrelated work and distinguish a working snapshot from a reproducible release.
2. Establish routing, identity, data persistence, spending boundaries, rollback and migration constraints before changing the target. Test negative as well as authorized paths; do not assume one provider's controls cover another provider's charges.
3. Build in a sanitized context; validate required runtime assets, linked dependencies and platform resources in the final artifact. Keep test-only or remote-runtime dependencies separate and record the limits of any overlay.
4. Verify deployment and actual serving artifact using provider evidence and requests through the intended route. Allocation, upload, liveness and route existence are distinct observations. Diagnose failures before attributing a cause.
5. Test relevant features, long-running work, persistence and recovery at the appropriate boundaries, with disposable data and an agreed budget where needed. Distinguish local fixtures, synthetic probes, hosted operations, paid end-to-end tests and human acceptance.
6. Record evidence, exact identities, remaining risks, cost visibility and rollback status in the host project. Recheck current provider behavior and documentation; do not turn a single success into a platform guarantee.
7. Account for mixed-version rollout and migration compatibility. Preserve unresolved paid work and its state across rollback, and verify temporary-resource cleanup after interruptions. Confirm dry-run side effects and wait for interrupted processes to exit before reusing their working directory.


For security, see [Pre-deployment Security Check](08a-pre-deployment-security-check.md). Record project-specific evidence in the host project.
