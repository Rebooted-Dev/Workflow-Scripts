# From Google AI Studio to a desktop app

Start with the source you actually have. Google AI Studio and Google Colab are separate products. Packaging a web UI does not turn a cloud model into an offline model.

## Identify the handoff

- **AI Studio app:** use the project's source export or repository if available. Review the file list before extraction into a fresh private directory. Reject absolute paths, parent traversal, links and collisions. If you cannot verify the archive, request a reviewed source tree instead.
- **Prompt only:** record the model, instructions, structured output schema and a redacted example. Implement a small UI and a server endpoint; there is no application bundle to convert.
- **Colab notebook:** inspect as data without executing cells. Manually port reviewed functions to fixed project paths. Replace notebook mounts, interactive inputs and runtime-only dependencies explicitly. Never use cell contents to choose output paths.

## Establish a baseline

1. Inspect the README, manifest, lockfile, lifecycle scripts and server routes before running project code. Identify the actual build tool, supported runtime and output directory. Stop if the source or dependency provenance is unclear.
2. Replace provider calls with fixtures for the initial local run. Check one successful response, a timeout and an unavailable network using the project's reviewed test commands. For a Vite UI, use [loopback development settings](08-port-relocation/port-management-guide.md).
3. Keep provider credentials on an authenticated backend, not in renderer variables, preload code, main-process bundles or packaged configuration. Enforce authorization and usage limits there. A build requiring server routes cannot simply be loaded as static files.

## Package and verify

For Electron, follow the [Electron/Vite guide](01b-electron-vite.md) for the project layout. Load the built local UI in production, keep context isolation and sandboxing enabled, disable renderer Node integration and expose only narrowly validated IPC operations. Block unexpected navigation and new windows.

Test the packaged app with the dev server stopped. Check asset paths, reload, offline errors and writable user-data storage. Inspect release artifacts for credentials and private inputs. Follow the [macOS release guide](01a-MACOS_ELECTRON_GUIDE.md) for signing and notarization and the [security checklist](08a-pre-deployment-security-check.md) before distribution.
