# macOS Electron Desktop App Guide v5.1

How to build, package, sign, optimize, and debug a macOS Electron desktop app for any project.

This guide covers two common packaged architectures:

- **Static renderer bundle**, such as Vite + React output loaded with `loadFile()` (or a custom `app://` protocol when `fetch()` / strict origin isolation is needed).
- **Local production web server**, such as a Next.js standalone server or Node API server spawned by Electron from `app.asar.unpacked` and loaded with `loadURL('http://127.0.0.1:<port>')`.

Document version: 5.1 (2026-12-07)

> **Note:** Throughout this guide, placeholders use `<YOUR_APP_NAME>` and `<YOUR_BUNDLE_ID>`. Replace them with your actual project values before running any commands. If you are migrating an existing Vite app with `electron-vite`, see [./01b-electron-vite.md](./01b-electron-vite.md).

## Table of Contents

- [When to use this](#when-to-use-this)
- [Project configuration](#project-configuration)
- [Initial setup and dependency hygiene](#initial-setup-and-dependency-hygiene)
- [Quick start (preflight)](#quick-start-preflight)
- [Choose the production architecture first](#choose-the-production-architecture-first)
- [The Four Critical Decisions](#the-four-critical-decisions)
- [Build pipeline and scripts](#build-pipeline-and-scripts)
- [Required modular runtime logging](#required-modular-runtime-logging)
- [Architecture (what ends up inside the .app)](#architecture-what-ends-up-inside-the-app)
- [electron-builder configuration (must-have)](#electron-builder-configuration-must-have)
- [Reducing Final Build Size (macOS)](#reducing-final-build-size-macos)
- [CRITICAL: Loading the Renderer in Production](#critical-loading-the-renderer-in-production)
- [CRITICAL: Window Dragging on macOS](#critical-window-dragging-on-macos)
- [Window Sizing Considerations](#window-sizing-considerations)
- [macOS App Lifecycle and Security Baseline](#macos-app-lifecycle-and-security-baseline)
- [CRITICAL: Build Script Configuration](#critical-build-script-configuration)
- [Code signing, entitlements, and notarization (macOS)](#code-signing-entitlements-and-notarization-macos)
- [Troubleshooting (high-signal)](#troubleshooting-high-signal)
- [Verification checklist](#verification-checklist)
- [Prevent committing binaries (required)](#prevent-committing-binaries-required)
- [Update logs (after code changes)](#update-logs-after-code-changes)
- [Document history](#document-history)

---

## When to use this

- Building, packaging, signing, or notarizing a macOS Electron app (`.app`, `.dmg`, `.zip`)
- Reducing final macOS app / DMG build size
- Debugging production-only renderer issues (blank window, missing assets, broken `fetch()`)
- Fixing frameless-window dragging and traffic-light spacing on macOS
- Understanding `electron-builder` `files`, `directories.output`, and `asarUnpack`
- Packaging server-backed desktop apps that spawn a local production server
- Debugging packaged-only runtime failures across Electron main, renderer, and child server layers

---

## Project configuration

Before using this guide, configure these values in `electron-builder.config.cjs` and update commands below with your app name.

| Key | Example Value | Your Value |
|---|---|---|
| App name (`productName`) | `My Desktop App` | `<YOUR_APP_NAME>` |
| Bundle ID (`appId`) | `com.yourcompany.yourapp` | `<YOUR_BUNDLE_ID>` |
| Build config | `electron-builder.config.cjs` | `electron-builder.config.cjs` |
| Output directory | `release` | `release` |

---

## Initial setup and dependency hygiene

Use reproducible installs and focus security checks on runtime dependencies:

```bash
# Reproducible install from lockfile (preferred for CI and release builds)
npm ci

# Verify Electron toolchain is installed
npm list electron electron-builder

# Audit runtime dependencies
npm audit --omit=dev
```

Before adding or bumping dependencies, verify versions exist with `npm view <package> version`.

If `npm audit --omit=dev` flags a transitive dependency:

1. Prefer upgrading the parent package (for example, `electron-builder` or `electron`) to a version that pulls a patched dependency.
2. Only use `package.json` `overrides` as a last resort, and pin to a compatible patched version within the same major range that actually exists on npm (`npm view <pkg> versions`). Blindly overriding a transitive package to a newer major version can break `electron-builder`'s dependency tree.
3. Re-run `npm install && npm run build` and verify the packaged app still builds and launches.

---

## Quick start (preflight)

Define the scripts in [Build pipeline and scripts](#build-pipeline-and-scripts) first, then run:

```bash
# 1. Fast local unsigned/ad-hoc .app build (current host architecture)
npm run mac:build:dir

# 2. Local unsigned/ad-hoc DMG + ZIP build (for local testing only)
npm run mac:build

# 3. Signed + notarized distribution build (requires Apple credentials in env)
npm run mac:build:release

# Launch the built app (path depends on target architecture)
#   Apple Silicon (arm64): release/mac-arm64/<YOUR_APP_NAME>.app
#   Intel (x64):           release/mac/<YOUR_APP_NAME>.app
#   Universal:             release/mac-universal/<YOUR_APP_NAME>.app
open "release/mac-arm64/<YOUR_APP_NAME>.app"

# Watch main process logs
tail -f "$HOME/Library/Logs/<YOUR_APP_NAME>/main.log"
```

---

## Choose the production architecture first

Do this before copying code from the guide. Most implementation mistakes come from applying a static-renderer checklist to a server-backed app, or the reverse.

| Architecture | Production loading | Packaging focus | Best fit |
|---|---|---|---|
| **Static renderer** | `BrowserWindow.loadFile()` (or `app://` protocol) | Include renderer files in `app.asar`; use relative asset paths for `file://` | Vite/React apps with no server routes at runtime |
| **Local server** | Spawn a local server from real files on disk, then `loadURL('http://127.0.0.1:<port>')` | Unpack the server bundle and all runtime assets/dependencies into `app.asar.unpacked` | Next.js standalone apps or apps that require API routes/SSR at runtime |

Architecture rules:

- For static renderers, `loadFile()` is simplest for trusted local UI. Switch to a custom `app://` protocol if your renderer needs `fetch()` against local packaged assets or stronger origin isolation (see [CRITICAL: Loading the Renderer in Production](#critical-loading-the-renderer-in-production)).
- For local server apps, do not force `loadFile()` if the app needs API routes or server components at runtime. Make the server startup path first-class and test it from the packaged `.app`.
- Child processes cannot use virtual `app.asar` paths as `cwd`. Any spawned server, CLI, worker, or helper binary must run from real files under `app.asar.unpacked`.
- Treat the packaged `.app` as a read-only, untrusted-location bundle (App Translocation may relocate unsigned/quarantined apps). Write mutable user data to `app.getPath('userData')` and logs to `app.getPath('logs')`, never next to the `.app`.

---

## The Four Critical Decisions

These four choices determine whether your app works reliably in production:

| Decision | Correct Choice | Why |
|---|---|---|
| **How to load the UI** | Static app: `loadFile()` (or `app://`). Server-backed app: spawn unpacked local server on `127.0.0.1` and `loadURL()`. | The loader depends on whether the app needs runtime server behavior or custom origin isolation. |
| **Window frame on macOS** | `titleBarStyle: 'hiddenInset'` (alone) | Keeps native traffic lights and drag behavior. Do not combine with `frame: false` on macOS. |
| **Where runtime files live** | Spawned runtimes and server bundles live outside `app.asar` in `app.asar.unpacked`. | `app.asar` is virtual; child processes need real filesystem paths for `cwd` and module resolution. |
| **How diagnostics are captured** | Add a modular packaged-runtime logger from the first pass. | Finder-launched `.app` failures leave no terminal output; layered logs make packaged-only bugs immediately visible. |

**Never:**

- Spawn a child process with an `app.asar` path as its working directory (`cwd`)
- Combine `frame: false` AND `titleBarStyle: 'hiddenInset'` on macOS
- Combine `frame: false` AND `titleBarOverlay` on Windows/Linux (`titleBarOverlay` requires `titleBarStyle: 'hidden'`)
- Label an ad-hoc (`identity: '-'`, `notarize: false`) build as a distributable release

---

## Build pipeline and scripts

A single wrapper script ensures stale artifacts are cleaned and every layer builds in the right order.

### `package.json` scripts

```json
{
  "scripts": {
    "build:electron": "esbuild desktop/main.ts desktop/preload.ts --platform=node --target=node22 --bundle --outdir=desktop --format=cjs --external:electron --out-extension:.js=.cjs",
    "build:renderer": "vite build",
    "mac:build:dir": "bash ./scripts/mac-build.sh --dir",
    "mac:build": "bash ./scripts/mac-build.sh",
    "mac:build:release": "MAC_RELEASE=1 bash ./scripts/mac-build.sh"
  }
}
```

> **Size tip:** Omit `--sourcemap` from `build:electron` and set `build.sourcemap: false` in `vite.config.ts` for release builds so source maps are never packaged into `app.asar`.

### Minimal `scripts/mac-build.sh`

```bash
#!/usr/bin/env bash
set -euo pipefail

# Optional target mode: --dir (unpacked .app only) or default (DMG + ZIP)
PACK_MODE="${1:-}"

echo "==> Cleaning stale build artifacts"
rm -rf release desktop/*.cjs desktop/*.cjs.map renderer

echo "==> Building Electron main & preload"
npm run build:electron

echo "==> Building renderer"
npm run build:renderer

# For server-backed apps, also build and stage your server payload here
# before invoking electron-builder.

echo "==> Packaging macOS app"
if [[ "${MAC_RELEASE:-0}" == "1" ]]; then
  npx electron-builder --config electron-builder.config.cjs --mac ${PACK_MODE}
else
  # Local ad-hoc build (no Apple Developer ID required)
  npx electron-builder --config electron-builder.config.cjs --mac ${PACK_MODE} -c.mac.identity=- -c.mac.notarize=false
fi
```

Make it executable: `chmod +x scripts/mac-build.sh`.

> **Note:** For `electron-vite` projects, use the dedicated workflow and build script in [./01b-electron-vite.md](./01b-electron-vite.md).

---

## Required modular runtime logging

Add packaged-runtime logging during the initial port, not after the first packaged failure. A Finder-launched `.app` has no attached terminal.

Design this as a single module (`desktop/logging.ts`) that `esbuild` bundles directly into `desktop/main.cjs` (so no extra `files` entry is required in `electron-builder.config.cjs`).

Minimum behavior:

- Write to `app.getPath('logs')` (`~/Library/Logs/<YOUR_APP_NAME>/` on macOS), falling back to `os.tmpdir()` if called before `app` paths are ready.
- Split logs by runtime layer:
  - `main.log` — main-process startup, window lifecycle, navigation, env check summary
  - `renderer.log` — renderer console messages, `did-fail-load`, `render-process-gone`
  - `server.log` — child server stdout/stderr (server-backed apps)
  - `crash.log` — `uncaughtException`, `unhandledRejection`, fatal startup errors
  - `session-context.json` — non-secret startup metadata (app/Electron/Node versions, arch, `isPackaged`, resource paths, port, URL)
- Redact likely secrets (`token`, `secret`, `password`, `apiKey`, `authorization`) and cap oversized values.
- Truncate/rotate log files when they exceed a size limit (e.g., 2 MB).
- Control via environment variables without code edits:
  - `APP_LOG_ENABLED=0` — disable file logging
  - `APP_LOG_LEVEL=error|warn|info|debug` — adjust verbosity (default `info`)
  - `APP_LOG_RENDERER=0` — disable renderer console capture

### Minimal `desktop/logging.ts`

```ts
// desktop/logging.ts (bundled into desktop/main.cjs by esbuild)
import { app, BrowserWindow } from 'electron';
import fs from 'fs';
import os from 'os';
import path from 'path';

export type LogLevel = 'error' | 'warn' | 'info' | 'debug';
const LEVEL_ORDER: Record<LogLevel, number> = { error: 0, warn: 1, info: 2, debug: 3 };
const MAX_BYTES = 2 * 1024 * 1024;
const SECRET_KEY_RE = /(token|secret|password|apikey|api_key|authorization|cookie)/i;

function resolveLogDir(): string {
  try {
    return app.getPath('logs');
  } catch {
    return path.join(os.tmpdir(), 'electron-app-logs');
  }
}

export function sanitizeLogValue(value: unknown, depth = 0): unknown {
  if (depth > 4) return '[MaxDepth]';
  if (typeof value === 'string') {
    return value.length > 2000 ? `${value.slice(0, 2000)}...[truncated]` : value;
  }
  if (Array.isArray(value)) {
    return value.slice(0, 50).map((item) => sanitizeLogValue(item, depth + 1));
  }
  if (value && typeof value === 'object') {
    const out: Record<string, unknown> = {};
    for (const [k, v] of Object.entries(value)) {
      out[k] = SECRET_KEY_RE.test(k) ? '[REDACTED]' : sanitizeLogValue(v, depth + 1);
    }
    return out;
  }
  return value;
}

export function createLogger() {
  const enabled = process.env.APP_LOG_ENABLED !== '0';
  const rawLevel = (process.env.APP_LOG_LEVEL || 'info').toLowerCase() as LogLevel;
  const minLevel = rawLevel in LEVEL_ORDER ? rawLevel : 'info';
  const captureRenderer = process.env.APP_LOG_RENDERER !== '0';
  const logDir = resolveLogDir();

  if (enabled) fs.mkdirSync(logDir, { recursive: true });

  const writeLine = (file: string, level: LogLevel, scope: string, msg: string, data?: unknown) => {
    if (!enabled || LEVEL_ORDER[level] > LEVEL_ORDER[minLevel]) return;
    const target = path.join(logDir, file);
    try {
      if (fs.existsSync(target) && fs.statSync(target).size > MAX_BYTES) {
        fs.renameSync(target, `${target}.1`);
      }
      const suffix = data !== undefined ? ` ${JSON.stringify(sanitizeLogValue(data))}` : '';
      fs.appendFileSync(target, `${new Date().toISOString()} [${level.toUpperCase()}] [${scope}] ${msg}${suffix}\n`);
    } catch {
      // Never crash the app due to logging I/O
    }
  };

  return {
    logDir,
    info: (scope: string, msg: string, data?: unknown) => writeLine('main.log', 'info', scope, msg, data),
    warn: (scope: string, msg: string, data?: unknown) => writeLine('main.log', 'warn', scope, msg, data),
    error: (scope: string, msg: string, data?: unknown) => writeLine('main.log', 'error', scope, msg, data),
    server: (msg: string, data?: unknown) => writeLine('server.log', 'info', 'server', msg, data),
    crash: (scope: string, err: unknown) => {
      const payload = err instanceof Error ? { name: err.name, message: err.message, stack: err.stack } : err;
      writeLine('crash.log', 'error', scope, 'Fatal error', payload);
    },
    writeSessionContext: (meta: Record<string, unknown>) => {
      if (!enabled) return;
      try {
        fs.writeFileSync(path.join(logDir, 'session-context.json'), JSON.stringify(sanitizeLogValue(meta), null, 2));
      } catch {
        // Ignore
      }
    },
    attachWindow: (win: BrowserWindow) => {
      if (captureRenderer) {
        win.webContents.on('console-message', (_e, level, message, line, sourceId) => {
          const mapped: LogLevel = level >= 3 ? 'error' : level === 2 ? 'warn' : 'info';
          writeLine('renderer.log', mapped, 'console', message, { line, sourceId });
        });
      }
      win.webContents.on('did-fail-load', (_e, code, desc, url) => {
        writeLine('renderer.log', 'error', 'did-fail-load', desc, { code, url });
      });
      win.webContents.on('render-process-gone', (_e, details) => {
        writeLine('crash.log', 'error', 'render-process-gone', details.reason, details);
      });
    },
  };
}
```

Register `process.on('uncaughtException', ...)` and `process.on('unhandledRejection', ...)` at the top of `desktop/main.ts` using `logger.crash(...)` before creating any `BrowserWindow`.

---

## Architecture (what ends up inside the .app)

Electron packages your app into `app.asar`. In production, `__dirname` inside `desktop/main.cjs` points to `<YOUR_APP_NAME>.app/Contents/Resources/app.asar/desktop/`.

### Static renderer structure

```text
<YOUR_APP_NAME>.app/
  Contents/
    Resources/
      app.asar/
        index.cjs
        desktop/
          main.cjs              # __dirname points here in production
          preload.cjs
        renderer/               # Vite output
          index.html
          assets/
        package.json
```

When resolving sibling paths from `desktop/main.cjs`, start with `path.join(__dirname, '..', ...)`.

### Server-backed packaged apps

If the desktop app starts a local production server, the Electron main bundle stays in `app.asar`, while the spawned server and its runtime files must be unpacked into `app.asar.unpacked`:

```text
<YOUR_APP_NAME>.app/
  Contents/
    Resources/
      app.asar/
        index.cjs
        desktop/
          main.cjs
          preload.cjs
        package.json
      app.asar.unpacked/
        server-dist/
          server.cjs            # Local server entrypoint
          public/
          node_modules/         # Full runtime dependency closure
```

#### Concrete server startup pattern (`desktop/server.ts`)

Do **not** spawn bare `node` in a Finder-launched macOS app—GUI apps do not inherit your shell `PATH`. Instead, spawn Electron's own binary (`process.execPath`) with `ELECTRON_RUN_AS_NODE: '1'` (note: only if you have **not** disabled the `RunAsNode` Electron fuse).

```ts
// desktop/server.ts
import { app } from 'electron';
import { ChildProcess, spawn } from 'child_process';
import net from 'net';
import path from 'path';

function getFreePort(): Promise<number> {
  return new Promise((resolve, reject) => {
    const srv = net.createServer();
    srv.listen(0, '127.0.0.1', () => {
      const addr = srv.address();
      const port = typeof addr === 'object' && addr ? addr.port : 0;
      srv.close(() => (port ? resolve(port) : reject(new Error('Failed to allocate port'))));
    });
    srv.on('error', reject);
  });
}

async function waitForHealth(url: string, child: ChildProcess, timeoutMs = 15000): Promise<void> {
  let failure: Error | undefined;
  child.once('error', error => { failure = error; });
  child.once('exit', () => { failure = Error('Server exited'); });
  const deadline = Date.now() + timeoutMs;
  while (Date.now() < deadline) {
    if (failure) throw failure;
    try {
      const res = await fetch(url, { redirect: 'error', signal: AbortSignal.timeout(1000) });
      if (!failure && res.ok) return;
    } catch {
      // Server still booting
    }
    await new Promise((r) => setTimeout(r, 200));
  }
  throw new Error(`Server health check timed out: ${url}`);
}

export async function startPackagedServer(logServer: (msg: string, data?: unknown) => void): Promise<{
  url: string;
  stop: () => void;
}> {
  const port = await getFreePort();
  const serverRoot = app.isPackaged
    ? path.join(process.resourcesPath, 'app.asar.unpacked', 'server-dist')
    : path.join(process.cwd(), 'server-dist');
  const entry = path.join(serverRoot, 'server.cjs');

  const child: ChildProcess = spawn(process.execPath, [entry], {
    cwd: serverRoot,
    env: {
      ...process.env,
      ELECTRON_RUN_AS_NODE: '1',
      NODE_ENV: 'production',
      HOST: '127.0.0.1',
      HOSTNAME: '127.0.0.1',
      PORT: String(port),
    },
    stdio: ['ignore', 'pipe', 'pipe'],
  });

  child.stdout?.on('data', (d) => logServer(d.toString().trimEnd()));
  child.stderr?.on('data', (d) => logServer(d.toString().trimEnd()));

  const baseUrl = `http://127.0.0.1:${port}`;

  const stop = () => {
    if (child.killed || child.exitCode !== null) return;
    child.kill('SIGTERM');
    setTimeout(() => {
      if (child.exitCode === null) child.kill('SIGKILL');
    }, 3000).unref();
  };

  try {
    await waitForHealth(`${baseUrl}/api/health`, child);
    return { url: baseUrl, stop };
  } catch (error) {
    stop();
    throw error;
  }
}
```

Wire `stop()` into `app.on('before-quit', stop)`. Use a server that actually binds the supplied address (`HOSTNAME` for Next.js, `HOST` for some custom servers). Verify the child's listening socket by PID: only `127.0.0.1:<port>`, never a wildcard. Port selection is not a reservation; fail startup on child error, early exit or health failure and stop the child on failure. A health response alone does not identify the listener.

### Runtime dependencies and environment variables

- **Standalone tracing:** Framework standalone builds can under-copy CLI, proxy, or dynamically required packages. Keep an explicit list of runtime escape-hatch packages, copy their full dependency closure from the lockfile, and smoke-test the copied `server-dist/` directly before packaging.
- **Finder-launched env vars:** GUI apps launched from Finder do not inherit shell variables from `~/.zshrc`. Load `.env` or credential stores in the **main process** before initializing any SDK client, initialize providers lazily when selected, and pass only required variables to child processes via `env`. Never log secret values—log key presence only (e.g., `env.load present=["API_KEY"] missing=[]`).
- **Optional external/MCP bridges:** If your app spawns an external CLI or MCP bridge, verify its entrypoint and transitive dependencies are present in `app.asar.unpacked`, launch it from the same `cwd` as production, allow sufficient browser OAuth callback timeout on first run, and distinguish packaging errors (`ENOENT`, `Cannot find module`) from auth/cache errors (`401`, expired token).

---

## electron-builder configuration (must-have)

### Why `dist/` collides with `electron-builder` defaults

`electron-builder` automatically excludes **its own configured output directory** (`!${directories.output}{,/**/*}`), which defaults to `dist`. If Vite also builds to `dist/`, `electron-builder` treats `dist/` as its own output directory and excludes your renderer!

You have two clean ways to avoid this collision:

1. **Set `directories.output: 'release'`** in `electron-builder.config.cjs` (recommended—matches every command and `.gitignore` rule in this guide). Once `directories.output` is `release`, `dist/**` is no longer excluded.
2. **Also set Vite `outDir: 'renderer'`** so renderer assets and `electron-builder` outputs remain unmistakably separate.

### Complete `electron-builder.config.cjs` (lean by default)

```js
// electron-builder.config.cjs
const isRelease = process.env.MAC_RELEASE === '1';

module.exports = {
  appId: '<YOUR_BUNDLE_ID>',
  productName: '<YOUR_APP_NAME>',
  asar: true,
  compression: 'maximum',
  electronLanguages: ['en'], // Add other locales only if your app localizes Electron dialogs
  npmRebuild: false, // Set true only if you ship native .node addons
  directories: {
    output: 'release', // CRITICAL: matches release/ paths and avoids dist/ collision
  },
  files: [
    'index.cjs',
    'desktop/main.cjs',
    'desktop/preload.cjs',
    'renderer/**', // Or 'dist/**' if Vite uses its default outDir
    'package.json',
    // Safe when esbuild bundles main/preload and Vite bundles the renderer;
    // for server-backed or native-addon apps, copy only the pruned runtime closure into server-dist/
    '!node_modules/**',
    '!desktop/**/*.ts',
    '!**/*.map',
    '!**/*.d.ts',
    '!**/*.md',
  ],
  // For server-backed apps, unpack real files needed by child processes:
  // asarUnpack: ['server-dist/**'],
  dmg: {
    format: 'ULFO', // LZFSE-compressed DMG (macOS 10.11+); noticeably smaller than UDZO
  },
  mac: {
    icon: 'build-resources/icon.icns',
    category: 'public.app-category.developer-tools',
    target: [
      { target: 'dmg', arch: ['arm64'] }, // Ship separate arm64/x64 builds instead of 'universal' (~50% smaller)
      // Uncomment 'zip' only if using auto-updates (electron-updater / Squirrel.Mac):
      // { target: 'zip', arch: ['arm64'] },
    ],
    hardenedRuntime: isRelease,
    entitlements: 'build-resources/entitlements.mac.plist',
    entitlementsInherit: 'build-resources/entitlements.mac.plist',
    // Local builds use ad-hoc signing; release builds use Developer ID + notarization
    ...(isRelease
      ? { notarize: true }
      : { identity: '-', notarize: false }),
  },
};
```

> **⚠️ Security note:** Ad-hoc signing (`identity: '-'`, `notarize: false`) is for **local development only**. External distribution requires Developer ID signing and notarization—see [Code signing, entitlements, and notarization (macOS)](#code-signing-entitlements-and-notarization-macos).

---

## Reducing Final Build Size (macOS)

Electron bundles Chromium and Node.js, so there is a fixed runtime floor on `arm64`: roughly **220–260 MB** for the unpacked `.app` and **95–120 MB** for a compressed `.dmg`. If your `app.asar` exceeds ~20–30 MB for a static app (or your `arm64` `.dmg` exceeds ~150 MB), the bloat is almost always from packaged `node_modules`, source maps, or uncompressed assets.

### Top 6 size-reduction levers (ranked by impact)

1. **Exclude already-bundled `node_modules` (`'!node_modules/**'` + `npmRebuild: false`) — saves 100–500+ MB.**
   By default, `electron-builder` packages every package listed under `package.json` `dependencies`, even when `esbuild` and Vite have already bundled them into `desktop/*.cjs` and `renderer/`. Keep bundled libraries in `devDependencies` or exclude `!node_modules/**` in `files`. For server-backed apps, copy only the pruned runtime closure into `server-dist/node_modules`.
2. **Ship per-architecture builds (`arm64` and `x64`) instead of `universal` — saves ~100–130 MB (~50%).**
   A `universal` binary embeds two full copies of Electron Framework and native binaries. Ship separate Apple Silicon (`arm64`) and Intel (`x64`) downloads unless a single-file universal DMG is explicitly required.
3. **Strip unused Electron/Chromium locales (`electronLanguages: ['en']`) — saves 15–30 MB unpacked.**
   Removes ~50 unused `.lproj` locale directories from `Electron Framework.framework`.
4. **Use `compression: 'maximum'` and `dmg: { format: 'ULFO' }` — saves 20–40% on distributables.**
   `ULFO` uses LZFSE compression for `.dmg` (supported on macOS 10.11+; `electron-builder` 26 supports `UDBZ | UDCO | UDRO | UDRW | UDZO | ULFO`). Omit the `zip` target unless you use `electron-updater` / Squirrel.Mac, which requires a `.zip` alongside `.dmg`.
5. **Exclude source maps, TypeScript/test/doc files, and optimize media — saves 5–50+ MB.**
   Set Vite `build.sourcemap: false` and omit `esbuild --sourcemap` in release builds; keep `!**/*.map`, `!**/*.d.ts`, `!**/*.md` in `files`; convert large PNGs to WebP/SVG and tree-shake icon libraries instead of bundling entire icon font packs.
6. **Keep `asar: true` and minimize `asarUnpack`.**
   Only unpack files that child processes or native loaders must access as real files on disk.

### Size audit commands

```bash
APP_PATH="release/mac-arm64/<YOUR_APP_NAME>.app"

# Total unpacked .app size and distributable sizes
du -sh "$APP_PATH"
ls -lh release/*.dmg release/*.zip 2>/dev/null || true

# Breakdown inside Resources/ (check app.asar vs app.asar.unpacked vs Electron locales)
du -sh "$APP_PATH/Contents/Resources/"*

# Confirm no accidental node_modules inside app.asar (should print 0 for bundled static apps)
npx @electron/asar list "$APP_PATH/Contents/Resources/app.asar" | grep -c "^/node_modules" || true
```

---

## CRITICAL: Loading the Renderer in Production

**This is the #1 cause of "blank window" bugs.**

### Shared renderer policy

Create `desktop/renderer-policy.ts` for all three options. Choose **one** mode per window before loading it. Use only trusted main-process configuration for the origin or paths. For `app:` serve only regular files under the immutable packaged renderer directory. Check the real path as well as the decoded request so a symlink cannot escape the root.

```ts
import type { BrowserWindow } from 'electron';
import { realpathSync, statSync } from 'node:fs';
import * as path from 'node:path';
import { pathToFileURL } from 'node:url';

type Renderer =
  | { mode: 'http'; origin: string }
  | { mode: 'file'; entry: string }
  | { mode: 'app'; root: string };

function parseTarget(raw: string): URL {
  if (typeof raw !== 'string' || /[\s\\\x00-\x1f\x7f]/.test(raw)) throw Error('Invalid URL');
  const url = new URL(raw);
  const authority = raw.match(/^[a-z]+:\/\/([^/?#]*)/i)?.[1];
  if (authority !== url.host || url.username || url.password) throw Error('Invalid authority');
  decodeURIComponent(raw); // reject broken escapes, including in query and fragment
  return url;
}

export function appAsset(raw: string, root: string): string {
  const url = parseTarget(raw);
  if (url.protocol !== 'app:' || url.hostname !== 'localhost' || url.port !== '') {
    throw Error('Wrong app authority');
  }
  const name = decodeURIComponent(url.pathname || '/');
  if (name.includes('\\') || name.includes('\0') || name.split('/').includes('..')) {
    throw Error('Invalid asset path');
  }
  const base = realpathSync(root);
  function contained(file: string) {
    const rel = path.relative(base, file);
    if (!rel || rel === '..' || rel.startsWith('..' + path.sep) || path.isAbsolute(rel)) {
      throw Error('Outside renderer');
    }
    return file;
  }
  const candidate = contained(path.resolve(base, name === '/' ? 'index.html' : name.slice(1)));
  const file = contained(realpathSync(candidate));
  if (!statSync(file).isFile()) throw Error('Not a file');
  return file;
}

export function allowsRenderer(raw: string, renderer: Renderer): boolean {
  try {
    const url = parseTarget(raw);
    switch (renderer.mode) {
      case 'http':
        return url.protocol === 'http:' && url.hostname === '127.0.0.1'
          && url.origin === renderer.origin;
      case 'file':
        url.hash = ''; // allow hash routing only
        return url.protocol === 'file:' && url.href === pathToFileURL(renderer.entry).href;
      case 'app':
        appAsset(raw, renderer.root);
        return true;
    }
  } catch { return false; }
}

export function guardRenderer(win: BrowserWindow, renderer: Renderer) {
  const contents = win.webContents;
  contents.setWindowOpenHandler(() => ({ action: 'deny' }));
  contents.on('will-navigate', event => {
    if (!allowsRenderer(event.url, renderer)) event.preventDefault();
  });
  contents.on('will-redirect', event => {
    if (!allowsRenderer(event.url, renderer)) event.preventDefault();
  });
}
```

Use current Electron navigation events (`event.url`). Explicit main-process loads must use the same trusted target; they need not trigger `will-navigate`. Never compare opaque `file:` or `app:` origins (`null`). Bind the development server to `127.0.0.1` too.

### Option 1: Static apps with `loadFile()` (Simplest for trusted local UI)

```ts
// desktop/main.ts
import { app, BrowserWindow } from 'electron';
import path from 'path';
import { guardRenderer } from './renderer-policy';

function createWindow() {
  const mainWindow = new BrowserWindow({
    // ... window options
  });

  if (app.isPackaged) {
    // __dirname is desktop/, so go up one level to find renderer/
    const entry = path.join(__dirname, '..', 'renderer', 'index.html');
    guardRenderer(mainWindow, { mode: 'file', entry });
    mainWindow.loadFile(entry);
  } else {
    const origin = 'http://127.0.0.1:5173';
    guardRenderer(mainWindow, { mode: 'http', origin });
    mainWindow.loadURL(origin);
  }
}
```

For `loadFile()` to work, Vite **must** output relative asset paths:

```ts
// vite.config.ts
import { defineConfig } from 'vite';

export default defineConfig(() => ({
  base: './', // CRITICAL: relative paths for file:// loading
  server: {
    host: '127.0.0.1',
    port: 5173,
    strictPort: true, // Fail rather than switch away from the guarded origin.
  },
  build: {
    outDir: 'renderer',
  },
}));
```

Verify `renderer/index.html` after building: `<script type="module" src="./assets/...">` (must start with `./`, not `/`).

### Option 2: Custom `app://` protocol (When using `fetch()` or stricter origin isolation)

Electron's Security Checklist (item 18) recommends avoiding `file://` when a renderer might load untrusted content or needs standard origin semantics, because `file://` pages have broader local-file access (which can be restricted via the `grantFileProtocolExtraPrivileges` fuse). If your app uses `fetch('./data.json')` or needs origin isolation, register a custom `app://` protocol **before** `app.whenReady()` and enforce strict path containment:

```ts
// desktop/main.ts
import { app, net, protocol } from 'electron';
import { appAsset, guardRenderer } from './renderer-policy';
import path from 'path';
import { pathToFileURL } from 'url';

// MUST be called before app.whenReady()
protocol.registerSchemesAsPrivileged([
  {
    scheme: 'app',
    privileges: {
      standard: true,
      secure: true,
      supportFetchAPI: true,
      corsEnabled: true,
    },
  },
]);

app.whenReady().then(() => {
  if (!app.isPackaged) return;

  const rendererDir = path.resolve(__dirname, '..', 'renderer');

  protocol.handle('app', (request) => {
    try {
      return net.fetch(pathToFileURL(appAsset(request.url, rendererDir)).href);
    } catch (error) {
      if (error instanceof URIError || error instanceof TypeError) {
        return new Response('Bad Request', { status: 400 });
      }
      return new Response('Not Found', { status: 404 });
    }
  });
});
```

In the same ready callback, after registration and window creation, call `guardRenderer(mainWindow, { mode: 'app', root: rendererDir })` before `await mainWindow.loadURL('app://localhost/index.html')` (make the callback async).

### Option 3: Server-backed apps with `loadURL('http://127.0.0.1:<port>')`

If the packaged app requires server routes at runtime, start the unpacked local server from [Architecture (what ends up inside the .app)](#architecture-what-ends-up-inside-the-app). After health succeeds, call `guardRenderer(mainWindow, { mode: 'http', origin: server.url })` before `await mainWindow.loadURL(server.url)` using the same `startPackagedServer` result.

---

## CRITICAL: Window Dragging on macOS

**This is the #2 cause of UI bugs.** Most post-build dragging bugs happen because (1) the renderer never adds `electron-macos`, (2) a `flex-1` wrapper inside the header has `.no-drag`, or (3) a full-height sidebar overlaps the traffic lights.

### Platform-specific `BrowserWindow` configuration

On macOS, use `titleBarStyle: 'hiddenInset'` with `trafficLightPosition` centered vertically inside your header:

$$\text{trafficLightPosition.y} = \text{round}\left(\frac{\text{headerHeight} - 12}{2}\right)$$

For a `38px` header, use `{ x: 16, y: 13 }`; for a `44px` header, use `{ x: 16, y: 16 }`. Do **not** combine `frame: false` with `titleBarStyle: 'hiddenInset'`.

On Windows/Linux, choose **one** of these two valid patterns (do **not** combine `frame: false` with `titleBarOverlay`—`titleBarOverlay` requires `titleBarStyle: 'hidden'`):

- **Option A (Recommended):** `titleBarStyle: 'hidden'` + `titleBarOverlay` (renders native min/max/close controls; no custom HTML buttons needed).
- **Option B:** `frame: false` + custom HTML `.window-controls` + `ipcMain` handlers.

See [Window Sizing Considerations](#window-sizing-considerations) for the unified `createMainWindow()` implementation that combines these window frame options with `workArea` sizing.

### Expose platform safely in preload

```ts
// desktop/preload.ts
import { contextBridge, ipcRenderer } from 'electron';

contextBridge.exposeInMainWorld('electronAPI', {
  platform: process.platform,
  minimize: () => ipcRenderer.send('minimize-window'),
  maximize: () => ipcRenderer.send('maximize-window'),
  close: () => ipcRenderer.send('close-window'),
});
```

Declare the type in your renderer (`src/env.d.ts`):

```ts
interface Window {
  electronAPI?: {
    platform: NodeJS.Platform;
    minimize: () => void;
    maximize: () => void;
    close: () => void;
  };
}
```

### Wire `electron-macos` class on renderer startup (REQUIRED)

Without this, `body.electron-macos .app-header { padding-left: 80px; }` never activates and your header content overlaps the macOS traffic lights:

```ts
// Call once in your renderer entrypoint (e.g., src/main.tsx) or root App useEffect:
export function initPlatformClass(): void {
  if (!window.electronAPI) {
    console.warn('window.electronAPI is undefined; check preload.cjs path and sandbox compatibility');
    return;
  }
  if (window.electronAPI.platform === 'darwin') {
    document.body.classList.add('electron-macos');
  }
}
```

### CSS for drag regions (header-only, no click-blocking overlay)

Apply `-webkit-app-region: drag` **only** to your title bar / header element, never to `.app-container`, and never use a full-width `z-index: 9999` overlay that intercepts clicks.

```css
.app-header {
  height: 38px;
  display: flex;
  align-items: center;
  flex-shrink: 0;
  user-select: none; /* Prevents accidental text selection while dragging */
  -webkit-app-region: drag;
}

/* Reserve space for native traffic lights on macOS */
body.electron-macos .app-header {
  padding-left: 80px;
}

/* Interactive elements inside the drag region must opt out.
   CRITICAL: Never put .no-drag on a flex-1 spacer/wrapper div, or dragging dies! */
.app-header button,
.app-header a,
.app-header input,
.app-header select,
.app-header [role="button"],
.no-drag {
  -webkit-app-region: no-drag;
}
```

> **Full-height left sidebar trap:** If your layout has a left sidebar that extends to `top: 0` (to the left of `.app-header`), the macOS traffic lights sit over the **sidebar**, not `.app-header`. Give the top of the sidebar `padding-top: 38px` (or `padding-left: 80px`) and `-webkit-app-region: drag` when `body.electron-macos` is set.

### Why dragging breaks after builds

| Post-build symptom | Root cause | Fix |
|---|---|---|
| Header cannot be dragged anywhere | `.no-drag` placed on a `flex-1` / full-width wrapper inside `.app-header`, or `frame: false` + `titleBarStyle` conflict | Put `no-drag` ONLY on actual buttons/inputs; use `titleBarStyle: 'hiddenInset'` alone on macOS |
| Header overlaps macOS traffic lights | `electron-macos` class never added, or `preload.cjs` failed to load (e.g., Node built-in imported with `sandbox: true`) | Call `initPlatformClass()` at startup; check `renderer.log` / DevTools for preload errors |
| Header buttons don't click | Full-screen `z-index: 9999` `.window-drag-bar` overlay or missing `no-drag` on custom buttons | Remove overlay divs; apply `-webkit-app-region: drag` only to `.app-header` and `no-drag` to buttons |
| Dragging highlights text in header | Missing `user-select: none` | Add `user-select: none` on `.app-header` |

---

## Window Sizing Considerations

Fixed heights (like `900` or `1100`) crop UI on 13-inch MacBooks (`1440×900`, work area ~`1440×875`) and `1280×800` displays (work area ~`1280×730`).

### Canonical `createMainWindow()` (sizing + bounds validation + title bar)

Always derive bounds from `display.workArea`, round to integers, clamp both `width`/`height` and `minWidth`/`minHeight` to the available work area, and validate any persisted window bounds against `screen.getDisplayMatching(savedBounds).workArea` so disconnecting an external monitor never opens the window off-screen or cropped:

```ts
// desktop/main.ts
import { app, BrowserWindow, ipcMain, screen, Rectangle } from 'electron';
import path from 'path';

function resolveSafeBounds(saved?: Partial<Rectangle>): {
  x?: number;
  y?: number;
  width: number;
  height: number;
  minWidth: number;
  minHeight: number;
  workArea: Rectangle;
} {
  const targetDisplay =
    saved && typeof saved.x === 'number' && typeof saved.y === 'number'
      ? screen.getDisplayMatching({
          x: saved.x,
          y: saved.y,
          width: saved.width ?? 1200,
          height: saved.height ?? 800,
        })
      : screen.getPrimaryDisplay();

  const workArea = targetDisplay.workArea;
  const minWidth = Math.min(960, workArea.width);
  const minHeight = Math.min(640, workArea.height);

  const rawWidth = saved?.width ?? Math.round(workArea.width * 0.8);
  const rawHeight = saved?.height ?? Math.round(workArea.height * 0.85);

  const width = Math.min(Math.max(rawWidth, minWidth), Math.min(1440, workArea.width));
  const height = Math.min(Math.max(rawHeight, minHeight), Math.min(960, workArea.height));

  if (typeof saved?.x === 'number' && typeof saved?.y === 'number') {
    const x = Math.min(Math.max(saved.x, workArea.x), workArea.x + workArea.width - width);
    const y = Math.min(Math.max(saved.y, workArea.y), workArea.y + workArea.height - height);
    return { x, y, width, height, minWidth, minHeight, workArea };
  }

  return { width, height, minWidth, minHeight, workArea };
}

export function createMainWindow(logger: { info: (s: string, m: string, d?: unknown) => void }, savedBounds?: Partial<Rectangle>) {
  const isMac = process.platform === 'darwin';
  const bounds = resolveSafeBounds(savedBounds);

  const mainWindow = new BrowserWindow({
    width: bounds.width,
    height: bounds.height,
    ...(bounds.x !== undefined && bounds.y !== undefined ? { x: bounds.x, y: bounds.y } : {}),
    minWidth: bounds.minWidth,
    minHeight: bounds.minHeight,
    show: false, // Prevents visible jump before center() or maximize()
    ...(isMac
      ? {
          titleBarStyle: 'hiddenInset',
          trafficLightPosition: { x: 16, y: 13 }, // Center in 38px header: round((38 - 12) / 2)
        }
      : {
          titleBarStyle: 'hidden',
          titleBarOverlay: {
            color: '#1a1a2e',
            symbolColor: '#ffffff',
            height: 38,
          },
        }),
    backgroundColor: '#1a1a2e',
    webPreferences: {
      nodeIntegration: false,
      contextIsolation: true,
      sandbox: true,
      preload: path.join(__dirname, 'preload.cjs'),
    },
  });

  // Only needed if using Option B (frame: false with custom HTML buttons) on Windows/Linux
  ipcMain.on('minimize-window', () => mainWindow.minimize());
  ipcMain.on('maximize-window', () => {
    if (mainWindow.isMaximized()) mainWindow.unmaximize();
    else mainWindow.maximize();
  });
  ipcMain.on('close-window', () => mainWindow.close());

  mainWindow.once('ready-to-show', () => {
    // Choose ONE presentation path per startup mode:
    // mainWindow.maximize(); // If maximized startup is desired
    if (bounds.x === undefined || bounds.y === undefined) {
      mainWindow.center();
    }
    mainWindow.show();
    logger.info('window', 'bounds', {
      bounds: mainWindow.getBounds(),
      workArea: bounds.workArea,
      maximized: mainWindow.isMaximized(),
    });
  });

  return mainWindow;
}
```

> **Note:** Always set `show: false` when using `ready-to-show` with `center()` or `maximize()`, and never call `center()` after `maximize()` in the same startup path.

### Renderer Viewport CSS Contract (prevents internal UI cropping)

Even when Electron's `BrowserWindow` fits `workArea`, the UI still appears vertically cut off if your root layout uses fixed heights or omits `min-height: 0` on flex children:

```css
html,
body,
#root {
  height: 100%;
  margin: 0;
  overflow: hidden;
}

.app-shell {
  display: flex;
  flex-direction: column;
  height: 100%;
}

.app-main {
  flex: 1;
  min-height: 0; /* CRITICAL: allows flex child to shrink below content height and scroll */
  overflow-y: auto;
}
```

---

## macOS App Lifecycle and Security Baseline

### Standard macOS lifecycle

```ts
// desktop/main.ts
import { app, BrowserWindow, Menu } from 'electron';

if (!app.requestSingleInstanceLock()) {
  app.quit();
}

app.on('window-all-closed', () => {
  if (process.platform !== 'darwin') app.quit();
});

app.on('activate', () => {
  if (BrowserWindow.getAllWindows().length === 0) {
    createWindow();
  }
});
```

### Native `Edit` menu (required for Copy/Paste in packaged macOS apps)

Without an application menu containing standard `Edit` roles, `Cmd+C`, `Cmd+V`, `Cmd+X`, `Cmd+A`, and `Cmd+Z` stop working in packaged macOS builds:

```ts
if (process.platform === 'darwin') {
  Menu.setApplicationMenu(
    Menu.buildFromTemplate([
      { role: 'appMenu' },
      { role: 'editMenu' },
      { role: 'windowMenu' },
    ])
  );
}
```

### Security baseline

- Keep `nodeIntegration: false`, `contextIsolation: true`, and `sandbox: true` on `BrowserWindow`. (With `sandbox: true`, the preload script only has access to Electron's sandboxed preload APIs, not arbitrary Node built-ins.)
- Set a strict Content Security Policy (`Content-Security-Policy` header or `<meta>` tag; avoid `unsafe-inline` scripts).
- Install the [shared renderer policy](#shared-renderer-policy) on every window, including recreated windows. Deny popups; if external browsing is required, expose only explicitly approved destinations via validated IPC (see `01b-electron-vite.md`), not arbitrary HTTPS URLs.
- Prefer `ipcMain.handle` / `ipcRenderer.invoke` over `send`/`on`, and validate `event.senderFrame` before executing privileged actions.

---

## CRITICAL: Build Script Configuration

**This is the #3 cause of launch crashes.**

### CommonJS vs. ESM in the main process

When `package.json` has `"type": "module"`, Node treats `.js` files as ES modules. While Electron 28+ supports ESM in the main process (and ESM can import CommonJS), bundling the Electron main and preload processes to **CommonJS (`.cjs`)** via `esbuild` remains a low-friction default that avoids `__dirname` boilerplate and native-addon interop quirks.

> **ESM option:** If you prefer ESM output (`format: 'esm'`, `.mjs` files), derive `__dirname` via `path.dirname(fileURLToPath(import.meta.url))` and ensure Electron is 28+.

### Entry point configuration

```javascript
// index.cjs
require('./desktop/main.cjs');
```

```json
{
  "type": "module",
  "main": "index.cjs"
}
```

### esbuild configuration

Check Electron's bundled Node.js version before setting `--target`:

```bash
ELECTRON_RUN_AS_NODE=1 npx electron -v
```

Programmatic or CLI `esbuild` config:

```json
{
  "scripts": {
    "build:electron": "esbuild desktop/main.ts desktop/preload.ts --platform=node --target=node22 --bundle --outdir=desktop --format=cjs --external:electron --out-extension:.js=.cjs"
  }
}
```

### WARNING: Do NOT use a `__dirname` banner with `format: 'cjs'`

```ts
// BAD — crashes with: SyntaxError: Identifier '__dirname' has already been declared
const badOptions = {
  format: 'cjs',
  banner: { js: 'const __dirname = require("path").dirname(__filename);' },
};
```

In CommonJS, `__dirname` and `__filename` are already provided by Node.js. Only use a `fileURLToPath(import.meta.url)` banner when intentionally building `format: 'esm'`.

---

## Code signing, entitlements, and notarization (macOS)

Local ad-hoc builds (`identity: '-'`, `notarize: false`) are for local testing only and will trigger Gatekeeper warnings on other Macs.

### Minimal `build-resources/entitlements.mac.plist`

`hardenedRuntime: true` requires explicit entitlements for V8 JIT and unsigned/third-party native libraries:

```xml
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
  <key>com.apple.security.cs.allow-jit</key>
  <true/>
  <key>com.apple.security.cs.allow-unsigned-executable-memory</key>
  <true/>
  <key>com.apple.security.cs.disable-library-validation</key>
  <true/>
</dict>
</plist>
```

### Notarization credentials

With `mac.notarize: true` in `electron-builder.config.cjs`, `electron-builder` delegates to `@electron/notarize` automatically when you provide **one** of these credential sets in your environment:

1. **App Store Connect API key (recommended for CI):**
   - `APPLE_API_KEY`, `APPLE_API_KEY_ID`, `APPLE_API_ISSUER`
2. **Apple ID + app-specific password:**
   - `APPLE_ID`, `APPLE_APP_SPECIFIC_PASSWORD`, `APPLE_TEAM_ID`
3. **Keychain profile (recommended for local release machines):**
   - `APPLE_KEYCHAIN_PROFILE` (created via `xcrun notarytool store-credentials`)

Plus your Developer ID Application certificate (`CSC_LINK` + `CSC_KEY_PASSWORD` in CI, or installed in your local login keychain).

### Verify signature, Gatekeeper, and notarization

```bash
APP_PATH="release/mac-arm64/<YOUR_APP_NAME>.app"

codesign --verify --deep --strict --verbose=2 "$APP_PATH"
spctl --assess --type execute --verbose "$APP_PATH"
xcrun stapler validate "$APP_PATH"
```

If testing a downloaded/quarantined local build that isn't notarized yet, `xattr -cr "$APP_PATH"` clears the quarantine attribute locally—never instruct end users to do this for a public release.

---

## Troubleshooting (high-signal)

Start by tailing the runtime logs:

```bash
tail -f "$HOME/Library/Logs/<YOUR_APP_NAME>/main.log"
tail -f "$HOME/Library/Logs/<YOUR_APP_NAME>/renderer.log"
tail -f "$HOME/Library/Logs/<YOUR_APP_NAME>/server.log"
tail -f "$HOME/Library/Logs/<YOUR_APP_NAME>/crash.log"
```

| Symptom | Usually means | Fix |
|---|---|---|
| No log files after packaged launch | Logging skipped or tied to renderer | Initialize `desktop/logging.ts` at the top of `desktop/main.ts` |
| Static app opens blank | `base: './'` missing, wrong `loadFile` path, or `dist/` collision | Verify `vite.config.ts` `base: './'`, `directories.output: 'release'`, and `npx @electron/asar list` |
| `fetch()` fails in packaged static app | `file://` origin restriction | Switch to custom `app://` protocol with path-traversal guard |
| Server-backed app quits before UI | Server path or `cwd` inside `app.asar`, or `node` missing from `PATH` | Unpack to `app.asar.unpacked` and spawn `process.execPath` with `ELECTRON_RUN_AS_NODE=1` |
| `ERR_MODULE_NOT_FOUND` in packaged server/bridge | Standalone tracing missed transitive or hoisted deps | Copy full lockfile dependency closure into `server-dist/node_modules` |
| `SyntaxError: Identifier '__dirname' has already been declared` | `esbuild` banner added to `format: 'cjs'` | Remove the `__dirname` banner when building CommonJS |
| API key / provider missing only when Finder-launched | GUI app did not inherit shell env | Load `.env` / keychain in main process before lazy provider initialization |
| Window not draggable on macOS | Conflicting `frame: false` + `titleBarStyle`, missing drag CSS, or `.no-drag` on a `flex-1` wrapper | Use `titleBarStyle: 'hiddenInset'` alone on macOS; apply `-webkit-app-region: drag` on `.app-header` and `no-drag` only on buttons |
| Header overlaps macOS traffic lights | `electron-macos` class not added or `preload.cjs` failed to load | Call `initPlatformClass()` on startup; verify `window.electronAPI` exists and check `renderer.log` |
| Header buttons unclickable | Missing `no-drag` or full-screen drag overlay | Remove `.window-drag-bar` overlay; add `-webkit-app-region: no-drag` to interactive children |
| UI vertically cropped on laptop display | Fixed height exceeds `workArea`, or missing `min-height: 0` in flex shell | Clamp bounds to `workArea` in `createMainWindow()` and set `flex: 1; min-height: 0; overflow-y: auto` on `.app-main` |
| Window opens off-screen after monitor disconnect | Unvalidated persisted window coordinates | Clamp saved bounds against `screen.getDisplayMatching(saved).workArea` |
| Final `.app` / `.dmg` unexpectedly huge (> 150 MB `arm64` DMG) | Bundled `node_modules`, `universal` arch, source maps, or unused locales | Add `'!node_modules/**'`, `electronLanguages: ['en']`, `compression: 'maximum'`, `dmg: { format: 'ULFO' }`, and ship per-arch |
| Gatekeeper blocks app on another Mac | Ad-hoc signed (`identity: '-'`) or unnotarized | Sign with Developer ID, set `notarize: true`, and verify with `spctl` + `stapler` |

---

## Verification checklist

### 1. Build and inspect payload

```bash
npm run mac:build:dir

# Check output directory for your architecture:
#   arm64:     release/mac-arm64/<YOUR_APP_NAME>.app
#   x64:       release/mac/<YOUR_APP_NAME>.app
#   universal: release/mac-universal/<YOUR_APP_NAME>.app
APP_PATH="release/mac-arm64/<YOUR_APP_NAME>.app"

ls -la "$APP_PATH/Contents/Resources/"
du -sh "$APP_PATH" "$APP_PATH/Contents/Resources/"*
npx @electron/asar list "$APP_PATH/Contents/Resources/app.asar" | grep renderer
# Should print 0 for bundled static apps:
npx @electron/asar list "$APP_PATH/Contents/Resources/app.asar" | grep -c "^/node_modules" || true
```

For server-backed apps, also inspect `app.asar.unpacked`:

```bash
find "$APP_PATH/Contents/Resources/app.asar.unpacked" -maxdepth 4 -type f | head -100
```

### 2. Post-Build Window & Dragging Smoke Test (run on the built `.app`)

1. **Drag empty header space** — Click and drag across the header; window moves smoothly without selecting text.
2. **Double-click empty header space** — Window zooms/unzooms natively on macOS.
3. **Click every header control** — Buttons, search inputs, and dropdowns inside `.app-header` respond on first click.
4. **Check traffic-light clearance** — Traffic lights sit vertically centered (`trafficLightPosition`) with zero overlap against header text, icons, or a full-height sidebar.
5. **Check viewport fit & resize** — Bottom controls are visible at `1280×800` and `1440×900` work areas, `.app-main` scrolls internally, and resizing down to `minWidth×minHeight` does not break layout.
6. **Confirm logged bounds** — Check `~/Library/Logs/<YOUR_APP_NAME>/main.log` for the `window bounds` entry matching `workArea`.

### 3. Critical checks (must pass)

1. **Architecture matches app type** — Static apps load `renderer/index.html`; server-backed apps spawn unpacked server on `127.0.0.1` and pass health check.
2. **UI renders & assets load** — No blank window, no console 404s.
3. **Custom protocol (if used) is traversal-safe** — `app://localhost/index.html` loads; `app://localhost/..%2f..%2fetc/passwd` returns 403/404; malformed `%` returns 400.
4. **Modular logging works** — `main.log`, `renderer.log`, `crash.log`, `session-context.json` (and `server.log` if applicable) are created in `~/Library/Logs/<YOUR_APP_NAME>/`; secrets are `[REDACTED]`; `APP_LOG_ENABLED=0` disables logging.
5. **Packaged env & providers work** — Finder-launched `.app` resolves credentials without shell `PATH`/env.
6. **Window sizing & presentation** — Tested at `1280×800` and `1440×900` work areas with no cropping or visible resize jump.
7. **Dragging & traffic lights** — Header drags window, traffic lights work, header buttons are clickable, no overlap.
8. **Copy/paste works** — `Cmd+C`/`Cmd+V` work inside inputs (macOS `editMenu` role present).
9. **Release signing & notarization (distribution builds)** — `codesign --verify --deep --strict`, `spctl --assess --type execute`, and `xcrun stapler validate` all pass.
10. **Artifacts ignored** — `git status` shows no `release/`, `.app`, `.dmg`, or compiled `.cjs` bundles staged.

---

## Prevent committing binaries (required)

Ensure `.gitignore` excludes built Electron artifacts:

```gitignore
# Electron builds
release/
*.app
*.dmg
*.asar
desktop/*.cjs
desktop/*.cjs.map
renderer/
```

After building, verify with `git status` that `release/` does not appear. If `release/` is untracked and you want to delete it, run `rm -rf release/`. Only run `git rm --cached -r release/` if it was previously tracked in Git.

---

## Update logs (after code changes)

Follow the Workflow-Scripts logging conventions:

1. **Changelog (required for every change):** Run `wf log <type> "<title>"` (for example, `wf log feat "Add macOS Electron packaging"`), which records the dated entry under `project/changelog/`.
2. **Troubleshooting (for investigation-worthy bugs):** Run `wf trouble <category> "<title>"` to record the symptom, root cause, fix, and verification under `project/troubleshooting/`.
3. **Reference:** See `docs/agents/changelog-and-troubleshooting.md` for full format and category details.

---

## Document history

| Version | Date | Notes |
|---|---|---|
| 5.1 | 2026-12-07 | **BUILD SIZE & BULLETPROOF WINDOWING:** Added [Reducing Final Build Size (macOS)](#reducing-final-build-size-macos) with ranked levers and size audit commands; updated `electron-builder.config.cjs` to be lean by default (`!node_modules/**`, `electronLanguages: ['en']`, `compression: 'maximum'`, `dmg: { format: 'ULFO' }`, `npmRebuild: false`); restored `initPlatformClass()` (`electron-macos` class wiring), traffic-light centering math, full-height sidebar trap, and "Why Dragging Breaks After Builds" table; unified `createMainWindow()` with `screen.getDisplayMatching` saved-bounds validation; added Renderer Viewport CSS Contract (`min-height: 0`) and a 6-step Post-Build Window & Dragging Smoke Test |
| 5.0 | 2026-12-07 | **FULL AUDIT & REMEDIATION:** Added Table of Contents; standardized placeholders (`<YOUR_APP_NAME>`, `<YOUR_BUNDLE_ID>`); added `directories.output: 'release'`, runnable `package.json` scripts, and `scripts/mac-build.sh`; corrected `dist/` output-directory collision explanation; fixed custom `app://` protocol path-traversal vulnerability and wrong `renderer/` root; added concrete unpacked server startup with `ELECTRON_RUN_AS_NODE=1` and `desktop/logging.ts` implementation; fixed Windows/Linux `titleBarOverlay` config and header-only drag CSS; fixed window sizing clamping and `show: false`; added macOS lifecycle, `editMenu`, and security baseline; completed `entitlements.mac.plist`, `APPLE_APP_SPECIFIC_PASSWORD`, `APPLE_KEYCHAIN_PROFILE`, and Gatekeeper verification; replaced `npx asar` with `npx @electron/asar`; updated changelog instructions to `wf log` / `wf trouble` |
| 4.5 | 2026-05-23 | **SERVER-BACKED PACKAGING & RUNTIME DEBUGGING:** Generalized beyond static Vite apps to include local-server packaged apps, `app.asar.unpacked`, modular runtime logging, env handling, and MCP/OAuth verification |
| 4.4 | 2026-01-24 | **WINDOW SIZING:** Added Window Sizing Considerations and `workAreaSize` guidance |
| 4.3 | 2026-01-23 | **CRITICAL BUILD CONFIG & PACKAGED ENV:** Rewrote Build Script Configuration, `__dirname` CJS banner trap, and main-process `.env` loading |
| 4.2 | 2026-01-23 | **SECURITY & SETUP:** Added dependency setup and `npm audit` guidance |
| 4.1 | 2026-01-22 | **IMPROVED CLARITY:** Added critical decisions table, verification checklist, `.gitignore`, and update logs |
| 4.0 | 2026-01 | **MAJOR REWRITE:** Added CRITICAL sections for renderer loading and macOS window dragging |
| 3.1 | 2026-01 | **GENERALIZED:** Replaced project-specific references with placeholders |
| 3.0 | 2026-01 | **CRITICAL FIX:** Documented `dist/` exclusion and `renderer/` Vite output |
