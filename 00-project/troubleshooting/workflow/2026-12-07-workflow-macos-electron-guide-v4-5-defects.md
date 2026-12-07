# macOS Electron guide v4.5 had runnable, security, and distribution defects

**Date:** 2026-12-07
**Category:** workflow
**Status:** RESOLVED

## Symptom
- The Quick Start told readers to run `npm run mac:build:dir` / `mac:build`, but the guide defined neither script.
- The example config did not set `directories.output`, so electron-builder defaulted to `dist`, while every command and `.gitignore` rule used `release/mac-arm64`.
- The custom `app://` handler served `public/` instead of the packaged `renderer/` and resolved decoded URL paths without a containment check.
- The distribution section left `notarize: false` in place and listed `APPLE_ID_PASSWORD`, which electron-builder does not read for the Apple ID credential set.
- Window sizing could exceed common 13-inch/1280×800 work areas, and the Windows/Linux `titleBarOverlay` config did not set the required `titleBarStyle`.

## Root Cause
- The sample config and command paths were maintained separately, and the `dist/` exclusion was described as a name-based rule instead of electron-builder's configured output-directory rule.
- The protocol handler joined `path.join(root, decodeURIComponent(url.pathname))` without normalizing, prefix-checking, or handling malformed input.
- Local ad-hoc and release signing configurations were mixed; the `afterSign` hook was referenced but not implemented.
- Sizing constants and the `titleBarOverlay`/`titleBarStyle` relationship were not validated against Electron/electron-builder behavior.

## Fix
- Rewrote the guide to v5.1: runnable build scripts, `directories.output: 'release'`, corrected `dist/` explanation, safe `app://` handler with `renderer/`, concrete server startup/logging, fixed sizing/`show: false`, lifecycle/security baseline, title-bar configuration, entitlements/notarization/Gatekeeper verification, `@electron/asar`, and `wf log`/`wf trouble` conventions.
- Added the detailed review report: [`00-project/plans/2026-12-07-macos-electron-guide-review-report.md`](../../plans/2026-12-07-macos-electron-guide-review-report.md).
- Filed the change in [`00-project/changelog/fixed/2026-12-07-fixed-macos-electron-guide-v4-5-defects.md`](../../changelog/fixed/2026-12-07-fixed-macos-electron-guide-v4-5-defects.md).

## Verification
- `python3 scripts/wf validate --links-only --scope 07-deployment/01a-MACOS_ELECTRON_GUIDE.md` → `links OK`.
- `git diff --check -- 07-deployment/01a-MACOS_ELECTRON_GUIDE.md` → clean.
- The review report records source/document verification against electron-builder 26.18.0 and Electron 45.6.1; no packaged build, signing, or notarization was performed during this filing. Runtime window/signing checks remain with the guide user.

## Notes / Lessons
- electron-builder's exclusion is `!${directories.output}{,/**/*}`, not a hardcoded `!dist` rule; when `directories.output` is `release`, a Vite `dist/**` is packageable.
- Keep the sample config, build script, cleanup, `.gitignore`, and verification paths in one source of truth.
