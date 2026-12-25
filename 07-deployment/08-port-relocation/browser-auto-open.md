# Browser auto-open for development

## Vite Configuration

In `vite.config.js` or `vite.config.ts`, merge `open` into the existing `server` settings. Keep existing plugins. For SvelteKit using Vite, this belongs in the Vite config too.

```js
export default {
  server: {
    host: '127.0.0.1',
    port: 5173,
    strictPort: true,
    open: '/dashboard',
  },
};
```

Use a local path that exists in your app, `true` for the default page or `false` to disable opening. For one launch with a direct Vite `dev` script, use `npm run dev -- --host 127.0.0.1 --open`. See [port management](port-management-guide.md) if startup fails.

## Other Build Tools

For Next.js, start the reviewed `next dev` script bound to loopback and open the printed local URL manually once ready. Browser launch is not a Next.js `devServer` option. For other tools, check the installed CLI's help before forwarding flags.

## Custom Browser Selection

Vite normally opens the system default browser. To compare browsers or profiles, copy the same verified local URL into each one. Don't put credentials in launch URLs.

## Troubleshooting

Disable auto-open for CI, remote shells and headless environments. If the browser doesn't launch, verify the server is listening and open the URL manually; no system security changes are needed. If it opens twice, choose just one launcher (IDE or dev server).
