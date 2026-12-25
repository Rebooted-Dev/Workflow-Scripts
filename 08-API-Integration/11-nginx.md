# Nginx Deployment Guide

This guide covers deploying applications using nginx on macOS for local demos and network access.

## Overview

Nginx is a lightweight, high-performance web server ideal for local demos and small-scale deployments. This guide covers:
- Installing and configuring nginx on macOS
- Serving static sites
- Setting up reverse proxy for Node.js apps
- Local network and remote access options
- Security best practices

## When to Use This Guide

Use this guide when you need to:
- Demo a website privately on your Mac
- Serve a static site built with npm (React, Vue, vanilla JS)
- Proxy requests to a Node.js/Express app
- Set up temporary remote access for demos

## Prerequisites

- **npm project**: Site builds and runs locally without errors
- **Homebrew**: use an approved installation; run nginx unprivileged.
- **Port availability**: Default port 8080 (configurable)

### Supported Project Types

- **Static sites**: HTML/CSS/JS built via `npm run build` (React, Vue, vanilla)
- **Dynamic apps**: Node.js/Express apps running on localhost
- **SPAs**: Single-page apps with client-side routing

---

## Quick Start

```bash
# Install nginx
brew install nginx

# For static sites: Build your project first
npm run build

# Configure nginx (see Step 3 below)
# Complete Steps 3–4 before sharing; never start the stock configuration.
```

---

## Step 1: Install Nginx

1. Update Homebrew and install nginx:
   ```bash
   brew update
   brew install nginx
   ```

2. Verify installation:
   ```bash
   nginx -v
   # Output: nginx/1.25.x
   ```

3. Leave nginx stopped until the private listener is configured.

**Installation paths:**
- Apple Silicon: `/opt/homebrew/opt/nginx`
- Intel Macs: `/usr/local/opt/nginx`

---

## Step 2: Build Your Project

### Static Sites

Build your project to create static files:

```bash
cd /path/to/your/project
npm run build
```

This creates a `dist`, `build`, or similar folder with optimized files.

### Dynamic Node.js Apps

Configure your production app to bind only to `127.0.0.1:3000` before starting:

```bash
npm start
```

Verify the actual listener; stop if it binds any other interface.

---

## Step 3: Configure Nginx

### 3.1 Backup Original Config

```bash
cp /opt/homebrew/etc/nginx/nginx.conf /opt/homebrew/etc/nginx/nginx.conf.backup
```

### 3.2 Edit Configuration

Open the nginx config:

```bash
nano /opt/homebrew/etc/nginx/nginx.conf
# Or use your editor:
# code /opt/homebrew/etc/nginx/nginx.conf
```

### 3.3 Choose Your Configuration

Replace the stock servers in `http {}` with this block. Review all includes;
remove any other listeners in this dedicated configuration. Keep the common
controls for both options. The example CSP assumes same-origin assets only;
review required origins and use hashes or nonces for inline scripts.

```nginx
map $http_upgrade $connection_upgrade {
    default upgrade;
    ''      close;
}

server {
    listen       127.0.0.1:8080 default_server;
    server_name  localhost;
    if ($host !~ ^(localhost|127\.0\.0\.1)$) { return 403; }
    server_tokens off;
    add_header Content-Security-Policy "default-src 'self'; object-src 'none'; base-uri 'self'; frame-ancestors 'none'" always;
    add_header X-Content-Type-Options nosniff always;
    add_header X-Frame-Options DENY always;
    add_header Referrer-Policy no-referrer always;
    location ~ /\. { deny all; }

    # Option A: static site
    location / {
        root   /path/to/your/project/dist;  # Change to your build folder
        index  index.html index.htm;
        try_files $uri $uri/ /index.html;   # SPA routing support
    }

    error_page   500 502 503 504  /50x.html;
    location = /50x.html {
        root   html;
    }
}
```

**Option B: Dynamic App (Reverse Proxy)**

Replace only `location /` above. This single edge overwrites untrusted
forwarding headers; configure the app to trust only this proxy and these
fields. Require app authentication and Origin validation for WebSockets.

```nginx
    location / {
        proxy_pass http://127.0.0.1:3000;
        proxy_http_version 1.1;
        proxy_set_header Upgrade $http_upgrade;
        proxy_set_header Connection $connection_upgrade;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $remote_addr;
        proxy_set_header X-Forwarded-Proto $scheme;
        proxy_set_header X-Forwarded-Host $host;
        proxy_set_header Forwarded "";
        proxy_cache_bypass $http_upgrade;
    }
```

### 3.4 Test and Reload

```bash
# First start only; for changes use nginx -t && nginx -s reload instead
nginx -t && nginx
```

---

## Step 4: Local Access

### Access on Your Mac

```bash
lsof -nP -iTCP -sTCP:LISTEN
curl --noproxy '*' -i http://127.0.0.1:8080/
curl --noproxy '*' -i http://127.0.0.1:8080/.demo-deny-test
```

**Required before use:** confirm only loopback listeners for nginx and the
app, expected root response, dotfile 403 and all four headers on both
responses without nginx version disclosure. For proxy mode verify with a
local test fixture that supplied forwarding values are replaced, ordinary
requests do not upgrade and authorized WebSocket handshakes work if used.
Stop on failure or missing evidence. Use verified HTTPS URLs instead for TLS.

## Step 5: Private remote demos

No LAN firewall exceptions, public tunnels or router forwarding. Use only
an approved private encrypted tunnel with per-viewer authentication,
explicit allowlist and expiry to the loopback listener. Agent login alone
does not authenticate viewers. Verify anonymous and non-member access fails
and a permitted test user succeeds before sharing; otherwise stay local.
Close the tunnel and revoke access immediately after the demo.

---

## Advanced Configuration

### HTTPS with a trusted local certificate

Provision a trusted development certificate covering localhost and 127.0.0.1
in a private directory outside the web root. Create the key with umask 077
as the nginx owner. From that directory:

```bash
chmod 600 server.key
ls -le server.key
```

Confirm owner-only access including ACLs. Replace the listen directive
in Step 3 with these lines, substituting the private paths:

```nginx
listen 127.0.0.1:8443 ssl default_server;
ssl_protocols TLSv1.2 TLSv1.3;
ssl_certificate /private/path/server.crt;
ssl_certificate_key /private/path/server.key;
```

Repeat Steps 3.4–4 on HTTPS port 8443; require successful certificate and
hostname verification and confirm older TLS versions are rejected.

### Enable Gzip Compression

Add to nginx config for better performance:

```nginx
gzip on;
gzip_types text/plain text/css application/json application/javascript;
```

### WebSocket Support

The reverse proxy config in Step 3 already supports WebSockets for real-time features.

### Large File Uploads

Adjust body size limit:

```nginx
client_max_body_size 10M;  # Or larger as needed
```

---

## Troubleshooting

### Port Conflicts

```bash
# Check what's using port 8080
lsof -i :8080

```

### Permission Errors

Prefer owner-only read/traversal for the nginx user. Only for a verified
non-sensitive, symlink-free static build intended for all local users,
with no keys, secrets or source maps, grant read and directory traversal:

```bash
chmod -R a+rX /path/to/your/dist
```

### App Not Loading

Check nginx error logs:

```bash
tail -f /opt/homebrew/var/log/nginx/error.log
```

### macOS PATH Issues (M1/M2)

Ensure Homebrew is in your PATH:

```bash
echo 'export PATH="/opt/homebrew/bin:$PATH"' >> ~/.zshrc
source ~/.zshrc
```

### Bind Permission Denied

Use an unprivileged loopback port (8080 or 8443); never elevate nginx.

---

## Best Practices

### Security
- **Never expose sensitive data** in demos
- **Use HTTPS** for demos involving logins
- **Stop nginx after demos:** `nginx -s stop`
- **Keep listeners private** and follow the [pre-deployment gate](../07-deployment/08a-pre-deployment-security-check.md).

### Performance
- Always build for production (`npm run build`)
- Enable gzip compression for larger sites
- Use nginx caching for static assets

### Maintenance
- Keep nginx updated: `brew upgrade nginx`
- Monitor logs for errors
- Back up your config before changes

### Cleanup

```bash
# Stop nginx
nginx -s stop

# Disable auto-start
brew services stop nginx

# Uninstall if needed
brew uninstall nginx
```

---

## Related Documentation

- [Port Management Guide](../07-deployment/08-port-relocation/port-management-guide.md) - For port conflicts
- [Firebase Hosting](./10-firebase-setup.md) - For cloud deployment alternative
- [Deployment Index](../07-deployment/README.md) - Other deployment options

---

## Quick Reference

| Command | Purpose |
|---------|---------|
| `nginx` | Start nginx |
| `nginx -s stop` | Stop nginx |
| `nginx -s reload` | Reload config |
| `nginx -t` | Test configuration |
| `nginx -v` | Show version |

---

*Last updated: 2026-12-23*
