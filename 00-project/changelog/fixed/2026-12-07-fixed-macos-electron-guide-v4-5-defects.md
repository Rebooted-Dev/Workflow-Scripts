# Fix macOS Electron guide v4.5 runnable, security, and distribution defects

**Date:** 2026-12-07
**Type:** fixed

## Summary
- Rewrote `07-deployment/01a-MACOS_ELECTRON_GUIDE.md` from v4.5 to v5.1: added a table of contents, runnable `package.json`/`scripts/mac-build.sh` build flow, `directories.output: 'release'`, and corrected the `dist/` output-directory explanation.
- Fixed the custom `app://` protocol sample to serve the packaged `renderer/` root with containment and malformed-URL handling; added concrete unpacked server startup and `desktop/logging.ts`.
- Corrected signing/notarization and entitlements guidance (`APPLE_APP_SPECIFIC_PASSWORD`, `APPLE_KEYCHAIN_PROFILE`, `notarize: true`, Gatekeeper checks), window sizing, `show: false`, macOS lifecycle/security baseline, Windows/Linux `titleBarOverlay`, and `npx @electron/asar`.
- Replaced the single-file `CHANGELOG.md` advice with `wf log` / `project/changelog/` and `wf trouble` / `project/troubleshooting/`; added build-size guidance.
- Added the supporting review report at [`00-project/plans/2026-12-07-macos-electron-guide-review-report.md`](../../plans/2026-12-07-macos-electron-guide-review-report.md).

## Verification
- `python3 scripts/wf validate --links-only --scope 07-deployment/01a-MACOS_ELECTRON_GUIDE.md` → `links OK`.
- `git diff --check -- 07-deployment/01a-MACOS_ELECTRON_GUIDE.md` → clean.
- No packaged build was run during this filing; the report records the source/document verification basis for the defects. Runtime signing, notarization, and window checks remain with the guide user.
- **Troubleshooting:** [`00-project/troubleshooting/workflow/2026-12-07-workflow-macos-electron-guide-v4-5-defects.md`](../../troubleshooting/workflow/2026-12-07-workflow-macos-electron-guide-v4-5-defects.md).
