# MCP and Configuration Setup Task List

Configure only the servers and model the user requests. Cursor and OpenCode have separate user-level settings; confirm the client, scope and account before editing either. No server is required by this checklist.

## 1. Prerequisites

- Inventory configured servers and plugins in the UI without printing secrets. Preserve unrelated settings and keep a private backup outside version control. If a workflow update is requested, follow [sync](./03-sync-workflow-scripts.md) separately.
- Review the publisher, source, permissions, exact release and dependencies before installing. Record concrete pins such as `@nanana-ai/mcp-server-nano-banana@<reviewed-version>` or `google-workspace-mcp-advanced==<reviewed-version>`; replace placeholders with verified exact versions, not tags or ranges. For source builds review and pin the full commit and lockfile.
- With approval, provision a dedicated, locked installation **without credentials**. Verify integrity and the installed executable before granting access. Use the absolute local executable at runtime, never an installer or package resolver. GUI clients have minimal PATH; supply only trusted runtime directories if needed.
- Prefer OAuth or a secret manager. Scope credentials to one server and the minimum permissions. Never paste values into JSON, command lines, logs or chat. Verify the client's environment expansion first; if unsupported or unset, leave the server disabled and use a reviewed per-server secret launcher instead. Don't expose unrelated secrets via inherited environment. Rotate previously exposed keys.

## 2. Remote servers

For [Google Developer Knowledge](https://developers.google.com/knowledge/mcp), confirm the Cloud project, enable the Developer Knowledge API and MCP service with permission, then restrict a dedicated API key to that API. Supply `GOOGLE_DEVELOPER_KNOWLEDGE_API_KEY` securely at runtime.

**Cursor** — merge selected entries under `mcpServers` in `~/.cursor/mcp.json`:

```json
{
  "google-developer-knowledge": {
    "url": "https://developerknowledge.googleapis.com/mcp",
    "headers": { "X-Goog-Api-Key": "${env:GOOGLE_DEVELOPER_KNOWLEDGE_API_KEY}" }
  },
  "vercel": { "url": "https://mcp.vercel.com" }
}
```

**OpenCode** — merge selected entries under `mcp` in `~/.config/opencode/opencode.json`:

```json
{
  "google-developer-knowledge": {
    "type": "remote",
    "url": "https://developerknowledge.googleapis.com/mcp",
    "headers": { "X-Goog-Api-Key": "{env:GOOGLE_DEVELOPER_KNOWLEDGE_API_KEY}" }
  },
  "vercel": { "type": "remote", "url": "https://mcp.vercel.com" },
  "context7": { "type": "remote", "url": "https://mcp.context7.com/mcp" }
}
```

For [Vercel](https://vercel.com/docs/mcp), prefer a project-scoped URL when available. Review OAuth scopes via Cursor's “Needs login” or `opencode mcp auth vercel`. Context7 can use the optional OpenCode header `"CONTEXT7_API_KEY": "{env:CONTEXT7_API_KEY}"`. Avoid duplicate plugin servers.

## 3. Local servers

Replace the example path with the verified installed binary. These snippets show a third-party [Nano Banana](https://nanana.app) server, not a Google service. Review data sharing and cost before sending images.

Cursor `mcpServers` entry:

```json
{
  "nano-banana": {
    "command": "/absolute/path/to/reviewed-server",
    "env": { "NANANA_API_TOKEN": "${env:NANANA_API_TOKEN}" }
  }
}
```

OpenCode `mcp` entry:

```json
{
  "nano-banana": {
    "type": "local",
    "command": ["/absolute/path/to/reviewed-server"],
    "environment": { "NANANA_API_TOKEN": "{env:NANANA_API_TOKEN}" }
  }
}
```

For other servers use Cursor `args` or append arguments to OpenCode's `command` array. Map only the listed settings needed by that server, using the matching client syntax above (e.g. OpenCode `{env:GOOGLE_OAUTH_CLIENT_SECRET}` or Cursor `${env:YOUTUBE_API_KEY}`).

| Use | Candidate to review and pin | Configuration |
|---|---|---|
| Gmail | [Workspace MCP](https://pypi.org/project/google-workspace-mcp-advanced/) | `--transport stdio`; `USER_GOOGLE_EMAIL`, `GOOGLE_OAUTH_CLIENT_ID`, `GOOGLE_OAUTH_CLIENT_SECRET`. Limit scopes; sending mail needs separate approval. |
| YouTube | `@iflow-mcp/youtube-mcp-server@<reviewed-version>` | Restrict `YOUTUBE_API_KEY` to YouTube Data API v3. |
| Stitch memory | [Stitch AI](https://github.com/StitchAI/stitch-ai-mcp) | Verify `BASE_URL` before supplying `API_KEY`; review retention. |
| Dart/Flutter | [Dart SDK](https://dart.dev/tools/mcp-server) | Absolute SDK `dart` path and `mcp-server` argument. |
| Google Security | [Google MCP Security](https://github.com/google/mcp-security), `google-secops-mcp==<reviewed-version>` | Installed `secops_mcp`; scoped ADC, Chronicle project/customer/region. Review GTI, SCC and SOAR separately. |
| Firebase | `firebase-tools@<reviewed-version>` | Installed `firebase` with `mcp`; confirm account and project. |
| Apple docs | [Apple Doc MCP](https://github.com/MightyDillah/apple-doc-mcp) | Review `apple-doc-mcp-server` for Swift and framework lookup. |
| Xcode builds | [XcodeBuildMCP](https://github.com/getsentry/XcodeBuildMCP) | Verify supported Xcode and CLI syntax for the pinned version; check `mcp` subcommand and `XCODEBUILDMCP_SENTRY_DISABLED` support. |
| Remotion docs | [Remotion MCP](https://www.remotion.dev/docs/ai/mcp) | Review `@remotion/mcp`; project skills are a separate opt-in. |
| Mermaid rendering | [Mermaid MCP](https://github.com/peng-shawn/mermaid-mcp-server) | Restrict browser access and output paths for PNG/SVG. |

Other candidates include GitHub, Supabase, Postgres, Notion, Slack, Linear, Figma, Stripe, Brave, Firecrawl, Exa, Fetch, Playwright, Docker, filesystem, memory and sequential thinking. Prefer read-only scopes, explicit path allowlists and isolated browser profiles. Never infer installation or trust from a directory listing.

## 4. OpenCode model and overrides

Use `opencode models` to find the requested account's actual model ID. If needed, authorize the selected provider via `opencode auth login`. Set the top-level `"model": "<provider>/<model-id>"` only after confirming availability and cost. If the UI differs, inspect the active agent and any `~/.config/opencode/oh-my-opencode.json` overrides (`agents.sisyphus.model`, `categories.unspecified-low.model`, `categories.unspecified-high.model`). Change only requested overrides and start a new session.

## 5. Verification and troubleshooting

- Restart the selected client. Inspect Cursor Tools & MCP or `opencode mcp list`; confirm only intended servers and the requested model. Test with a non-sensitive read-only query, e.g. Google docs `search_documents` then `get_document`.
- For `ENOENT`, verify absolute executable and interpreter paths. For missing dependencies, disable the server and review the locked build without credentials; do not auto-upgrade or delete shared caches.
- For authentication failures check variable **presence**, client syntax, scopes and account without dumping config or environment. On unexpected access, disable the affected entry, revoke its grant and restore reviewed settings.
