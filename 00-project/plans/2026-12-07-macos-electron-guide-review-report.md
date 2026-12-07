# Review Report: macOS Electron Guide v4.5

**Date:** 2026-12-07
**Status:** Review complete; remediation not started
**Target:** [`07-deployment/01a-MACOS_ELECTRON_GUIDE.md`](../../07-deployment/01a-MACOS_ELECTRON_GUIDE.md), v4.5 (2026-05-23), 1,267 lines
**Scope:** Static document review plus verification against electron-builder 26.18.0 source, Electron 45.6.1 documentation, npm registry metadata, and this repository's setup conventions.
**Related:** [`07-deployment/01b-electron-vite.md`](../../07-deployment/01b-electron-vite.md), [`07-deployment/README.md`](../../07-deployment/README.md), [`00-project-setup/01-setup-project.md`](../../00-project-setup/01-setup-project.md), [`00-project/AGENTS.md`](../AGENTS.md)

## Executive summary

The guide contains useful architecture-first material and strong packaged-payload inspection advice, but it is not currently safe to follow end-to-end:

- **3 critical findings.** The example build configuration does not define the output directory used by every command; the Quick Start commands are never defined; and the custom-protocol sample contains a path-traversal vulnerability and serves the wrong directory.
- **4 high findings.** The `dist/` exclusion explanation is incorrect/overbroad; notarization guidance is incomplete, names an environment variable electron-builder does not read, and presents ad-hoc artifacts as distributable; the window-sizing guidance contradicts itself and can exceed the work area; entitlements/Gatekeeper verification is absent.
- **7 medium findings.** Architecture-specific output paths are hardcoded to arm64; the Windows/Linux title-bar configuration is invalid as written; `npx asar` uses a deprecated package; ESM claims are outdated; the server-backed architecture is principles-only; the logging requirement is unactionable; and the changelog guidance conflicts with Workflow-Scripts conventions.
- **2 low findings.** Scope drift/project-specific content and minor tooling/editorial issues.

**Top remediation priorities:** (1) make the guide executable (output directory, Quick Start scripts, `dist` explanation); (2) fix the custom-protocol security sample; (3) complete signing/notarization and its verification; (4) correct sizing/title-bar/architecture guidance; (5) reconcile facts and Workflow-Scripts conventions.

## Severity definitions

| Severity | Meaning |
|---|---|
| **Critical** | Following the guide as written fails, or introduces a security vulnerability. |
| **High** | Blocks production-quality distribution or materially misleads the reader. |
| **Medium** | Incorrect/outdated guidance, usability gap, or cross-document inconsistency; recoverable with review. |
| **Low** | Editorial or minor accuracy issue. |

## Method and evidence

1. Read all 1,267 lines of the target guide and cross-checked it against `01b-electron-vite.md`, the deployment README, and the setup workflow.
2. Verified electron-builder behavior against version **26.18.0** source (`app-builder-lib/out/fileMatcher.js`, `app-builder-lib/out/configuration.d.ts`, `app-builder-lib/out/options/macOptions.d.ts`, `app-builder-lib/out/mac/MacTargetHelper.js`, `builder-util/out/arch.js`) and current electron-builder documentation.
3. Verified Electron behavior against the Electron **45.6.1** documentation (ESM support, security checklist, custom title bar, `BrowserWindow` `ready-to-show`).
4. Checked npm registry state: `electron-builder@26.18.0`, `electron@45.6.1`, `asar@3.2.0` (deprecated), `@electron/asar@4.3.4`.
5. Exercised the custom-protocol path logic in Node to confirm traversal behavior.
6. No packaged sample application was built; runtime claims are therefore marked as source/document-verified rather than build-verified.

## Findings

### F-01 — Critical — Output directory is undefined, but every command assumes `release/`

**Location:** guide lines 126–137, 184, 379–405, 1137–1160, 1212–1223.

**Observation:** The example `electron-builder.config.cjs` has no `directories` block. electron-builder therefore uses its default output directory, `dist`. All Quick Start and verification commands, however, use `release/mac-arm64/...`; the build-script cleanup section removes `release/`; and the `.gitignore` guidance names `release/`.

**Evidence:**
- electron-builder's default is `directories.output: "dist"` (documented in `configuration.d.ts`; confirmed in the package source).
- The same source computes the app output path as `<directories.output>/<platform><arch-suffix>`.
- On Apple Silicon, arm64 builds produce `release/mac-arm64` or `dist/mac-arm64`; on Intel, x64 builds produce `.../mac` (no suffix); universal builds produce `.../mac-universal`.

**Impact:** A reader who copies the example config gets a different path from the one in every subsequent command. `open`, `ls`, `npx asar`, and the packaged-payload checks fail; cleanup and `.gitignore` target a directory that was never created.

**Recommended fix:** Add `directories: { output: 'release' }` to the example and keep the `release/...` paths, or change every path to `dist/...`. Keep the build script, verification commands, cleanup, and `.gitignore` aligned with the same choice.

**Fix verification:** Run `npm run mac:build:dir`; confirm exactly one of `release/mac*` or `dist/mac*` contains the `.app`; open it; list its `app.asar` contents.

---

### F-02 — High — “electron-builder excludes `dist/` by default” is an incorrect root-cause explanation

**Location:** guide lines 363–365, 383–392, 1079; repeated in `01b-electron-vite.md` line 755.

**Observation:** The guide states that electron-builder has a built-in `!dist{,/**/*}` pattern and that Vite's default `dist/` output is therefore never packaged. The actual rule excludes the **configured output directory**:

```text
!${directories.output}{,/**/*}
```

With the default output (`dist`), a Vite `dist/` is excluded because it is also the output directory. If `directories.output` is `release`, `dist/**` is not excluded and can be included normally. electron-builder's own contents documentation shows `dist/**` as a valid `files` entry.

**Impact:** The guide teaches the wrong mental model and an incomplete fix. Readers may change Vite's output directory unnecessarily, or—worse—assume any directory named `dist` can never be packaged, even when their output directory is elsewhere. It also creates a direct contradiction with `01b`, which says `dist` can be included explicitly.

**Recommended fix:** Explain the output-directory collision: electron-builder excludes its own output directory; when that is the default `dist` and Vite also writes there, the renderer is excluded. Then present both valid fixes: (a) set `directories.output: 'release'` and include `dist/**` or a dedicated renderer output; or (b) change Vite's `outDir` to `renderer/` and keep the output directory separate. Update `01b` to match.

**Fix verification:** With output `release`, include `dist/**` and confirm `npx @electron/asar list` shows the files. With output `dist` and Vite `dist`, confirm the renderer is absent, demonstrating the collision.

---

### F-03 — Critical — Quick Start commands are never defined

**Location:** guide lines 122–138, 174, 1138.

**Observation:** The guide's first operational section tells the reader to run:

```bash
npm run mac:build:dir
npm run mac:build
```

Neither script is defined anywhere in the guide. The later “What the build script is responsible for” section describes responsibilities but provides no script, and the guide only says “build with a wrapper script (e.g., `./scripts/mac-build.sh` or `npm run mac:build`).” The companion `01b` contains a full `mac-build.sh`, but `01a` neither includes nor links to it.

**Impact:** The Quick Start is not runnable from the document. A new user cannot produce the `.app` the rest of the guide inspects.

**Recommended fix:** Add the `package.json` scripts and a minimal build script (clean → Electron main/preload → renderer/server payload → electron-builder), or explicitly link to `01b`'s build script and state the required order. Define `mac:build:dir` and `mac:build` in the same place.

**Fix verification:** In a clean sample project, the documented commands exist and produce the documented output paths.

---

### F-04 — High — Distribution signing/notarization is incomplete and names the wrong environment variable

**Location:** guide lines 397–403, 1018–1043 (especially 1042).

**Observation:** The baseline config hardcodes ad-hoc signing and disabled notarization:

```js
identity: '-',
notarize: false
```

The Quick Start nevertheless labels `npm run mac:build` a “Distribution build (DMG + ZIP).” The distribution section only wires an `afterSign` hook to `build-resources/notarize.cjs`; the hook file and its implementation are never shown. It lists `APPLE_ID_PASSWORD`, but electron-builder 26.18 reads **`APPLE_APP_SPECIFIC_PASSWORD`** when using the Apple ID credential set. The package also supports `APPLE_API_KEY`/`APPLE_API_KEY_ID`/`APPLE_API_ISSUER` and `APPLE_KEYCHAIN_PROFILE`.

**Evidence:**
- `MacTargetHelper.getNotarizeOptions` reads `APPLE_APP_SPECIFIC_PASSWORD`, not `APPLE_ID_PASSWORD`.
- `notarizeIfProvided` returns early when `notarize === false`, so the built-in notarization path is skipped.
- `@electron/notarize` submits and staples the app; the built-in integration handles this when credentials are provided and `notarize` is not false.

**Impact:** A reader following the “Distribution” path can produce an ad-hoc signed, unnotarized DMG/ZIP; Gatekeeper blocks or warns on other machines. If they use the listed `APPLE_ID_PASSWORD`, notarization fails with a missing-password error. If they use the `afterSign` path but never create the hook, nothing notarizes.

**Recommended fix:** Choose and document one path:
- Built-in: remove `notarize: false` for release (use `mac.notarize: true`), provide one complete credential set, and rely on electron-builder/@electron/notarize; or
- Custom: provide the full `afterSign` hook contents, including credential resolution and `@electron/notarize` call.

Correct the credential names and mention `APPLE_KEYCHAIN_PROFILE` as the third supported method. Separate the local ad-hoc config from the release config in the example.

**Fix verification:** On a clean machine, `codesign --verify --deep --strict`, `spctl --assess --type execute`, and `xcrun stapler validate` pass; the app launches without a Gatekeeper bypass.

---

### F-05 — Critical — Custom-protocol sample is insecure and serves the wrong directory

**Location:** guide lines 251, 413–415, 967–1014 (especially 997–1005).

**Observation:** The sample protocol handler serves `public/`:

```ts
const publicDir = path.join(__dirname, '..', 'public');
...
const absolutePath = path.join(publicDir, pathname);
return net.fetch(pathToFileURL(absolutePath).href);
```

But the packaged static renderer in this guide is `renderer/`, and the example `files` array includes `renderer/**`, not `public/**`. The handler also decodes the URL path and joins it without a containment check.

**Evidence:** A Node test of the exact logic:

```text
app://localhost/index.html
  pathname /index.html -> /app/public/index.html

app://localhost/..%2f..%2fetc/passwd
  pathname /..%2f..%2fetc/passwd
  decodeURIComponent -> /../../etc/passwd
  path.join('/app/public', ...) -> /etc/passwd
```

`decodeURIComponent` can also throw on malformed percent sequences. Electron's security checklist (item 18) explicitly recommends avoiding `file://` and preferring custom protocols because `file://` pages have broad local-file access; the guide currently presents `loadFile()` as the recommended default and custom protocols as an error-prone special case, without discussing that tradeoff.

**Impact:** The custom-protocol path either 404s (wrong directory) or can expose files outside the renderer root (encoded traversal / symlink escape). The `loadFile` recommendation also understates the security tradeoff for XSS-exposed renderers.

**Recommended fix:**
- Serve `renderer/` (or a dedicated packaged web root), not `public/`.
- Resolve with `path.resolve`, verify the result stays under the root (`startsWith(root + path.sep)`), reject `..` components, and use `fs.realpath` if symlinks are possible.
- Handle malformed percent-encoding with a 400/404 response.
- Add a storage/asset allowlist if only certain extensions are needed.
- Explain the `file://` security tradeoff and the `grantFileProtocolExtraPrivileges` fuse; if `loadFile` remains the recommendation, state when that is acceptable (trusted local content, no untrusted HTML).

**Fix verification:** `app://localhost/index.html` loads the UI; `app://localhost/..%2f..%2fetc/passwd` returns 404; the packaged `app.asar` contains `renderer/index.html` and assets.

---

### F-06 — High — Window sizing guidance contradicts itself and can exceed the work area

**Location:** guide lines 744–780, 791–799, 1094.

**Observation:** The “recommended fallback” is 1400×1100 with `minWidth: 1200` / `minHeight: 800`, described as dimensions that “fit most displays.” A 13-inch MacBook work area is roughly 1440×875. The troubleshooting table then says:

> “Reduce default height (e.g., 1100 instead of 900)”

That is an increase, not a reduction, and contradicts the code comment on line 749 (“Increased from 900 to accommodate more displays”). The dynamic formula:

```ts
Math.min(Math.max(screenHeight * 0.85, 800), 1200)
```

forces at least 800px; on a 1280×800 display (work area ≈ 730px), it still exceeds the work area. The `ready-to-show` example calls `mainWindow.show()` without `show: false`, so the window may already be visible and visibly jump when maximized.

**Impact:** The guide can reproduce the exact cropping problem it is trying to solve, on common 13-inch and 1280×800 displays. The contradictory advice makes the correct behavior unclear.

**Recommended fix:**
- Lower the fallback/minimums or derive them from `workAreaSize` (for example, 1200×800 fallback with a min height that fits 1280×800 work areas).
- Clamp the final size to `workAreaSize` after applying minimums; never allow `height`/`minHeight` to exceed the available work area.
- Correct the troubleshooting row to say “reduce height” and use a value smaller than 900.
- Set `show: false` in the `BrowserWindow` options when using the `ready-to-show` maximize pattern.

**Fix verification:** Test at 1280×800 and 1440×900 work areas; log final bounds and presentation path; confirm no crop, no visible jump, and native maximize works.

---

### F-07 — Medium — Architecture-specific output paths are hardcoded to arm64

**Location:** guide lines 134, 1139–1160, 1223.

**Observation:** Every artifact path uses `release/mac-arm64`. This is correct only for Apple Silicon arm64 builds. electron-builder's CLI defaults to the current machine's architecture; x64 builds use `release/mac` (no suffix), and universal builds use `release/mac-universal`.

**Impact:** Intel and universal users cannot follow the verification steps. The guide claims to cover macOS generally but documents one architecture.

**Recommended fix:** Document the three output directories (`mac`, `mac-arm64`, `mac-universal`) and the corresponding `--x64` / `--arm64` / `--universal` flags, or compute the `.app` path rather than hardcoding it. Add Intel and universal cases to the verification checklist.

**Fix verification:** Build `--x64`, `--arm64`, and `--universal`; confirm the documented paths and launch each artifact on a compatible machine.

---

### F-08 — Medium — Windows/Linux title-bar configuration is invalid as written

**Location:** guide lines 163, 170, 510–547, 626–638.

**Observation:** The non-macOS branch uses:

```ts
frame: false,
titleBarOverlay: { ... }
```

Electron's custom title-bar documentation requires `titleBarStyle` to be something other than `default` for `titleBarOverlay` to take effect. `frame: false` alone does not satisfy that condition on Windows/Linux. The guide also hides `.window-controls` only on macOS, so if the overlay did activate, users would see duplicate native/custom controls.

The guide's “never `frame: false` + `hiddenInset`” rule is stated as a universal fact. Electron documents `frame: false` as a valid frameless mode and notes that combining it with `setWindowButtonVisibility(true)` can produce a layout equivalent to `titleBarStyle: 'hidden'`; the practical distinction is traffic lights vs. none, not a platform-wide prohibition.

**Impact:** The advertised native overlay likely does not appear on Windows/Linux; the custom controls and overlay configuration are inconsistent; the macOS rule is overgeneralized and may be wrong for the reader's Electron version.

**Recommended fix:** Use `titleBarStyle: 'hidden'` + `titleBarOverlay` on Windows/Linux, or drop the overlay and use the custom controls. Hide the custom controls when the native overlay is active. Reword the macOS rule to explain the layout choice and recommend testing on the target Electron version.

**Fix verification:** On Windows/Linux, confirm native window controls are present and draggable, custom controls are hidden (or intentionally used), and no duplicate controls appear.

---

### F-09 — High — Entitlements and Gatekeeper verification are missing

**Location:** guide lines 397–403, 1018–1043, 1164–1183.

**Observation:** The config sets `hardenedRuntime: true` and ad-hoc signing but never mentions `entitlements` or `entitlementsInherit`. electron-builder's default entitlements template happens to include `com.apple.security.cs.disable-library-validation` and `com.apple.security.cs.allow-jit`, which is why a simple ad-hoc build may launch. A project that adds a custom `entitlements.mac.plist` without those keys can get local launch failures; distribution notarization also requires the correct entitlements. The 18-item verification checklist never checks the signature, notarization ticket, or Gatekeeper assessment.

**Impact:** Local builds can fail in a way the guide does not explain, and “distribution” artifacts can be shipped without the signature/notarization checks that determine whether they run on other machines.

**Recommended fix:** Document `entitlements`/`entitlementsInherit`, the ad-hoc/hardened-runtime caveat, and a minimal entitlements file. Add to the checklist:

```bash
codesign --verify --deep --strict --verbose=2 "<App>.app"
spctl --assess --type execute --verbose "<App>.app"
xcrun stapler validate "<App>.app"
```

**Fix verification:** A release build passes all three checks and launches on a clean Mac without a Gatekeeper bypass.

---

### F-10 — Medium — `npx asar` uses a deprecated package

**Location:** guide lines 1115, 1140–1143, 1187.

**Observation:** The guide uses `npx asar list ...` in the packaging and verification commands. The npm package `asar@3.2.0` is deprecated; the maintained package is `@electron/asar` (4.3.4), whose CLI exposes the same `asar` binary.

**Impact:** Deprecated toolchain; future incompatibility and maintenance warnings.

**Recommended fix:** Replace all instances with `npx @electron/asar list ...`.

**Fix verification:** Run `npx @electron/asar list "<app>.app/Contents/Resources/app.asar"` and confirm the renderer entries.

---

### F-11 — Medium — ESM/CJS claims are outdated and incorrect

**Location:** guide lines 832–863 (especially 847).

**Observation:** The guide says Electron main “must” use CommonJS and that “an ES module entry point (`index.js` with `import`) cannot import CommonJS files.” Electron has supported ESM in the main process since 28.0.0, and ESM can import CommonJS. CommonJS is a valid choice, but not a platform requirement. The `target: 'node20'` example may also lag the target Electron's bundled Node version.

**Impact:** The guide presents a compatibility constraint that no longer exists and may push readers away from a supported architecture.

**Recommended fix:** Qualify the CJS approach as one supported option; add a short ESM option (`.mjs` or `"type": "module"`) with its caveats; update the Node target example to the targeted Electron release.

**Fix verification:** If an ESM example is added, run it in a packaged build; confirm preload/main behavior and the `__dirname`/`import.meta.url` handling.

---

### F-12 — Medium — The advertised server-backed architecture is principles-only

**Location:** guide lines 140–154, 259–299, 393–396, 483–500.

**Observation:** The guide says it covers local-server packaged apps, but the example `asarUnpack` is empty, and `startPackagedServerFromUnpackedPayload()` is pseudocode. There is no concrete server path, port selection, readiness check, child lifecycle, or packaged payload example. The packaging rules mention runtime dependency closure but do not show an `asarUnpack` pattern.

**Impact:** A reader of a server-backed app cannot implement the architecture from the guide and may ship a package missing the server bundle or runtime dependencies.

**Recommended fix:** Add a concrete `asarUnpack` example, a minimal server start/readiness/quit implementation, and a packaged smoke test. Or explicitly scope the guide to static renderers and link to a separate server-backed guide.

**Fix verification:** Build a sample server-backed app; confirm `app.asar.unpacked` contains the server and runtime dependencies, the server starts on `127.0.0.1`, the UI loads, and the child process exits with the app.

---

### F-13 — Medium — The logging requirement is over-prescriptive and unactionable

**Location:** guide lines 191–234, 383–392.

**Observation:** The guide makes a custom four-file logger (`main.log`, `renderer.log`, `server.log`, `crash.log`) a non-negotiable, but supplies only module names. There is no code for renderer console capture, crash handling, redaction, retention, or the disable/reduce switch. The example `files` array includes only `main.cjs` and `preload.cjs`; a separate `desktop/logging` module may not be packaged unless it is bundled or added to `files`.

**Impact:** Readers cannot implement the requirement from the guide, and the packaging example may omit the very module the guide requires.

**Recommended fix:** Provide a minimal logging module and its `files` entry, or downgrade the requirement to a recommendation. If it remains mandatory, include a verification fixture for redaction and the disable switch.

**Fix verification:** Launch the packaged app; confirm the four logs, renderer/system messages, redaction, retention, and the disable switch.

---

### F-14 — Medium — Changelog guidance conflicts with Workflow-Scripts conventions

**Location:** guide lines 1234–1247.

**Observation:** The guide says to use `CHANGELOG.md` or `docs/CHANGELOG.md`. This repository's setup workflow says folder changelog is standard and single-file `CHANGELOG.md` is legacy (`00-project-setup/01-setup-project.md`, lines 81–83); changes are logged with `wf log` in `project/changelog/`. The guide also says to update logs only for completed code changes, while Workflow-Scripts logs every change.

**Impact:** Consumers following the guide will create a legacy single-file log and miss the changelog/troubleshooting conventions their `AGENTS.md` points to.

**Recommended fix:** Point to `wf log <type> "<title>"` / `project/changelog/`, `wf trouble <category> "<title>"` / `project/troubleshooting/`, and `docs/agents/changelog-and-troubleshooting.md`. State that every change is logged; troubleshooting is only for investigation-worthy issues.

**Fix verification:** The guide's logging section references the folder layout and `wf` commands, with no single-file recommendation.

---

### F-15 — Low — Scope drift and editorial issues

**Location:** guide lines 156–165, 301–351, 1086–1129.

**Observation:** The guide claims to be for “any project,” but includes Gemini-specific provider troubleshooting and MCP bridge/OAuth details that are project-specific. “The Three Critical Decisions” heading has four rows. A 1,267-line document has no table of contents.

**Impact:** Readers must separate generic packaging advice from app-specific material; navigation is harder than necessary.

**Recommended fix:** Move app-specific provider/MCP content to a case study or link from the troubleshooting section; correct the heading; add a table of contents.

**Fix verification:** Editorial review confirms the generic guide no longer depends on project-specific sections, and the TOC matches the headings.

---

### F-16 — Low — Minor tooling and command issues

| Location | Issue | Recommended fix |
|---|---|---|
| 69–100 | Recommends overriding transitive `tar` to the latest major based on `npm audit`; can break electron-builder's dependency tree, and “0 vulnerabilities” is often unrealistic for dev-only findings. | Prefer upgrading electron-builder or pinning a compatible patched version; use `npm audit --omit=dev` for runtime focus. |
| 42 | Uses `npm install` for setup. | Use `npm ci` for reproducible builds/CI. |
| 400 | `gatekeeperAssess: false` is already the electron-builder 26.18 default. | Remove it or explain why it is explicit. |
| 1228 | `git rm --cached -r release/` fails when `release/` is untracked. | Use `rm -rf release/` for an untracked build, or `git rm --cached` only when the path is tracked. |

## Cross-document consistency

| Document | Observation | Relation to this review |
|---|---|---|
| `01b-electron-vite.md` line 755 | Repeats the incorrect `!dist` guarantee. | Fix both documents together; `01b` already offers the “include `dist/**`” alternative that `01a` omits. |
| `01b-electron-vite.md` config | Uses `notarize: hasNotarizeEnv ? {} : false`; `mac.notarize` is boolean in electron-builder 26.18. | Adjacent defect outside the target guide; verify when updating the family. |
| `07-deployment/README.md` line 99 | Says to code sign and notarize when distributing outside local testing. | Consistent with the recommended fix; the `01a` Quick Start label “Distribution build” conflicts with it. |
| `00-project-setup/01-setup-project.md` lines 81–83 | Folder changelog is standard; single-file is legacy. | `01a` lines 1234–1247 conflict; update to `wf log`/`project/changelog/`. |
| `01b-electron-vite.md` build script | Provides a concrete `mac-build.sh`. | `01a` should link to it or provide an equivalent. |

## Recommended remediation sequence

1. **Make it executable:** F-01 (output directory), F-03 (Quick Start scripts), F-02 (`dist` explanation). Align the config, build script, cleanup, `.gitignore`, and verification paths.
2. **Fix security:** F-05 (custom protocol path traversal and renderer root), including the `file://`/custom-protocol tradeoff.
3. **Complete distribution:** F-04 (notarization and credentials), F-09 (entitlements and Gatekeeper verification).
4. **Fix user experience and portability:** F-06 (window sizing), F-08 (title bar), F-07 (architecture paths).
5. **Correct facts and tooling:** F-10 (`@electron/asar`), F-11 (ESM), F-12 (server-backed example), F-13 (logging implementation).
6. **Reconcile conventions and editorials:** F-14 (Workflow-Scripts logs), F-15 (scope/TOC), F-16 (minor commands).
7. **Re-verify the guide end-to-end** with the matrix below.

## Definition of done for a future remediation

- [ ] A clean sample project can follow the guide from install to a launched `.app`.
- [ ] The config's output directory matches every command, cleanup step, and ignore rule.
- [ ] The Quick Start commands and build script are present and runnable.
- [ ] The packaged `app.asar` contains the renderer, main, preload, and any unbundled logging/helper files.
- [ ] The custom-protocol sample serves the packaged renderer; a traversal request returns 404; malformed URLs do not crash the handler.
- [ ] A release build passes `codesign --verify --deep --strict`, `spctl --assess --type execute`, and `xcrun stapler validate`, and launches on a clean Mac without a Gatekeeper bypass.
- [ ] The guide documents and verifies x64, arm64, and universal output paths.
- [ ] Window tests pass at 1280×800 and 1440×900 work areas with no crop or visible jump.
- [ ] The logging requirement has a minimal implementation or is downgraded to a recommendation; redaction and the disable switch are verified.
- [ ] The changelog section uses `wf log`/`project/changelog/` and `wf trouble`/`project/troubleshooting/`.
- [ ] The document has a table of contents and no project-specific sections in the generic path.
- [ ] Link validation passes for all changed Markdown.

## Sources and versions

- **electron-builder 26.18.0** package source: `app-builder-lib/out/fileMatcher.js` (output-directory exclusion), `app-builder-lib/out/configuration.d.ts` (default output), `app-builder-lib/out/options/macOptions.d.ts` (identity, hardened runtime, notarize), `app-builder-lib/out/mac/MacTargetHelper.js` (`APPLE_APP_SPECIFIC_PASSWORD`, notarize skip), `builder-util/out/arch.js` (architecture suffix).
- **electron-builder documentation:** contents/`files` behavior (including `dist/**`), code signing/notarization, hooks (`afterSign`).
- **Electron 45.6.1 documentation:**
  - ES Modules in Electron (added in Electron 28.0.0): <https://www.electronjs.org/docs/latest/tutorial/esm>
  - Security checklist, item 18 (avoid `file://`; prefer custom protocols): <https://www.electronjs.org/docs/latest/tutorial/security>
  - Custom title bar (`titleBarOverlay` requirements): <https://www.electronjs.org/docs/latest/tutorial/custom-title-bar>
  - `BrowserWindow` `ready-to-show` and `show: false`: <https://www.electronjs.org/docs/latest/api/browser-window>
- **npm registry (review date):** `electron-builder@26.18.0`, `electron@45.6.1`, `asar@3.2.0` (deprecated), `@electron/asar@4.3.4`.
- **Repository conventions:** [`00-project-setup/01-setup-project.md`](../../00-project-setup/01-setup-project.md), [`00-project/AGENTS.md`](../AGENTS.md), [`00-project/changelog/README.md`](../changelog/README.md).

## Limitations

- This was a static review plus source/document verification; no packaged sample application was built, signed, or notarized as part of the review. Runtime claims should be re-verified when the fixes are implemented.
- Line numbers refer to the reviewed v4.5 revision and will shift after edits.
- Electron and electron-builder behavior changes over time; re-check the versions at remediation time.
- The adjacent `01b` observations are recorded for consistency but were not the primary review target.
