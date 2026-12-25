# Deployment Workflows

This directory contains deployment guides for desktop apps, web hosting, pre-deployment checks, and development-server setup.

## Quick Decision Tree

```text
Is your app a desktop application?
├─ Yes → macOS Electron Desktop App Guide
│        ./01a-MACOS_ELECTRON_GUIDE.md
│        For electron-vite migrations: ./01b-electron-vite.md
└─ No → Continue

Are you migrating from AI Studio?
└─ Yes → ./02-ai-studio-to-desktop.md

Are you deploying to a cloud platform or server?
├─ Cloud deployments → ./cloud-deployment-evidence.md (also select the platform guide)
├─ Firebase Hosting → ../08-API-Integration/10-firebase-setup.md
├─ Nginx → ../08-API-Integration/11-nginx.md
└─ Other → Continue

Do you need a deployment/security/SEO/GEO checklist?
├─ Full checklist → ../12-SEO-GEO-checklist/
└─ Quick security check → ./08a-pre-deployment-security-check.md

Do you need to manage development server ports?
└─ Yes → ./08-port-relocation/port-management-guide.md

Do you need to apply Next.js/React updates?
└─ Yes → ../08-API-Integration/09-nextjs-react-update.md
```

## Deployment Guides

### Desktop Applications

#### [macOS Electron Desktop App Guide](./01a-MACOS_ELECTRON_GUIDE.md)
Use when building and distributing macOS desktop applications with Electron.

#### [Electron-Vite Migration Workflow](./01b-electron-vite.md)
Use when migrating existing Electron apps or TypeScript apps to electron-vite for dual web and desktop distribution.

### Migration And Setup

#### [AI Studio to Desktop Migration](./02-ai-studio-to-desktop.md)
Use when migrating projects from Google AI Studio or Colab to local desktop development.

### Development Tools

#### [Port Management Guide](./08-port-relocation/port-management-guide.md)
Use when resolving port conflicts, managing multiple dev servers, or configuring browser auto-open.

#### [Browser Auto-Open Guide](./08-port-relocation/browser-auto-open.md)
Use when setting up automatic browser opening for local development servers.

### Cloud Hosting

#### [Cloud Deployment Evidence](./cloud-deployment-evidence.md)
Use when preparing, deploying or troubleshooting cloud-hosted services; pair it with the applicable provider-specific guide.

#### [Firebase Hosting Setup](../08-API-Integration/10-firebase-setup.md)
Use when deploying static sites or SPAs to Firebase Hosting.

#### [Nginx Deployment Guide](../08-API-Integration/11-nginx.md)
Use for a private loopback nginx configuration and preflight checks on macOS.

### Pre-Deployment Checklists

#### [SEO/GEO Checklist](../12-SEO-GEO-checklist/)
Use before first production deployment, major releases, or recurring search/AI visibility audits.

#### [Pre-deployment Security Check](./08a-pre-deployment-security-check.md)
Use as the final gate after existing dependency findings have been reviewed. For dependency inventory and upgrades, use [Dependency Review](../05-review/00-dependencies.md) and, when needed, its [dependency security scan brief](../05-review/briefs/dependency-security-scan.md).

### Framework Updates

#### [Next.js / React Update Guide](../08-API-Integration/09-nextjs-react-update.md)
Use when applying React, React DOM, Next.js, or eslint-config-next updates.

## Common Scenarios

### Static Site To Firebase

1. Build your site: `npm run build`
2. Follow [Firebase Hosting Setup](../08-API-Integration/10-firebase-setup.md)
3. Deploy: `firebase deploy --only hosting`

### Local Development With Port Conflicts

1. Follow [Port Management Guide](./08-port-relocation/port-management-guide.md)
2. Configure your dev server to use an available port.
3. Run the project dev command.

### Desktop App Distribution

1. Follow [macOS Electron Desktop App Guide](./01a-MACOS_ELECTRON_GUIDE.md)
2. Build with the project's desktop build script.
3. Code sign and notarize when distributing outside local testing.

### Adding Desktop Support To A Web App

1. Follow [Electron-Vite Migration Workflow](./01b-electron-vite.md)
2. Set up electron-vite for main and preload builds.
3. Configure dual dev workflow for web and desktop.
4. Verify packaged app behavior.

### Comprehensive Production Readiness

1. Follow [SEO/GEO Checklist](../12-SEO-GEO-checklist/)
2. Run [Pre-deployment Security Check](./08a-pre-deployment-security-check.md)
3. Resolve or disposition dependency findings through [Dependency Review](../05-review/00-dependencies.md).
4. Deploy to production.
5. Set up monitoring and repeat the routine review tasks.

## Best Practices

1. Test locally before deployment.
2. Run the project build, lint, and type-check commands.
3. Verify dependency and security status using [Dependency Review](../05-review/00-dependencies.md) and [Pre-deployment Security Check](./08a-pre-deployment-security-check.md).
4. Validate environment variables without printing secret values.
5. Update project-specific deployment notes after any non-trivial deployment issue.
