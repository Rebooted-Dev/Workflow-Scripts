# Development port management

## Simple Solution: Vite Configuration

Merge these options into the existing `vite.config.js` or `vite.config.ts`, retaining plugins (including SvelteKit's) and other settings:

```js
export default {
  server: {
    host: '127.0.0.1',
    port: 5173,
    strictPort: true,
    open: false,
  },
};
```

`strictPort: true` fails if the requested port is occupied. Set it to `false` to allow Vite to try another port, then read the actual URL from its startup output. Prefer a fixed port for registered OAuth redirects and origin allowlists.

For a one-off change, check that `package.json` runs Vite directly via `dev`, then use `npm run dev -- --host 127.0.0.1 --port 5174 --strictPort`. Vite does not automatically map `PORT` to `server.port`. For a direct `next dev` script instead use `npm run dev -- --hostname 127.0.0.1 --port 3001`.

## Advanced Solution: Process Management

On macOS or Linux with `lsof`, inspect listeners without modifying them:

```bash
lsof -nP -iTCP:5173 -sTCP:LISTEN
```

Check the user, PID and listening address against your server session. Missing output is not proof the port is free. Stop your own server with Ctrl+C in its original terminal or the owning supervisor's stop action. If ownership is uncertain, leave it running and choose another port.

For automated cleanup, start the reviewed server executable directly with a fixed argument array and no shell. Keep its child handle, forward shutdown only to that live child and await exit. Discard the handle on exit; don't select processes by package name, stale PID or port alone.

## Troubleshooting

Check the printed origin against proxy targets, callback URLs and the browser address (`localhost` may resolve to IPv6). Update only the intended development origins. If two tabs open, check the launcher and [browser auto-open settings](browser-auto-open.md) before assuming two servers started.
