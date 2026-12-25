# Skills setup and discovery

Start at [project setup](01-setup-project.md). This catalog lists topics to investigate, not packages approved for installation. The [precedence rules](skills/precedence.md) override search results, bundled recommendations and marketplace rankings. The [multi-CLI table](skills/precedence.md#multi-cli-paths) is the single path reference. Verify discovery in the installed client; for an unlisted client, inspect its effective configuration rather than copying another tool’s path.

## Before changing a host

1. Inventory enabled skills and plugins read-only. Compare each name, trigger and source with the precedence rules. Keep disabled packs off. Use only the official shadcn source where applicable. Stop and report a collision rather than automatically uninstalling another tool.
2. Decide whether a workflow, project instruction, skill or tool is actually needed. Resolve duplicate triggers and pick one owner. A personal installation affects unrelated projects.
3. Review the exact revision, license, files, hooks and permissions. Record the intended client, target directory, backup and rollback. Obtain approval for that specific change before installing, updating or activating anything.
4. After approval, follow the [curated playbook](skills/README.md) only for applicable steps. Verify the selected client resolves one intended source and that unrelated triggers stay inactive. Never copy the playbook directory itself into a skill search path.

The former [bundles](../11-Skills/README.md) are not distributed. There is no bundled installer or automatic version tracker. Keep an owner-maintained inventory of the source, immutable revision, scope, approvals and last verification. For workflow updates use [sync previews](03-sync-workflow-scripts.md), not an assumed branch.

## Skills vs MCP, tools, rules, and system prompts

Skills, MCP servers, tools, rules, and system prompts each solve different aspects of agent configuration. They work together: skills can reference MCPs, build on system prompts, and incorporate rule-based logic.

| | **What** | **Best for** |
|---|----------|--------------|
| **Skills** | Package *complete workflows*: instructions, context, and decision-making. Tell the agent *when* to use what, how to sequence actions, and what success looks like. | Complex, multi-step processes; domain-specific tasks; repetitive workflows with contextual choices. |
| **MCP servers** | Standardized interfaces for agents to access external tools and services (APIs, DBs, file systems). | Tool integration, API access, reliable interfaces to external services. |
| **Tools** | Individual functions the agent can call (one API call, one web search, one file read). | Single-purpose operations, building blocks for larger workflows. |
| **Rules** | Constraints and logic applied consistently (security, data handling, operational boundaries). | Compliance, access controls, behavioral boundaries. |
| **System prompts** | Foundational behavior, tone, and baseline capabilities. | Core behavior and communication style across all interactions. |

**Quick distinction (Skills vs MCP):**

| | **Skills** | **MCP (Model Context Protocol)** |
|---|------------|-----------------------------------|
| **What** | Markdown instructions that teach the agent *how* to do something | Servers that expose *tools* (APIs, search, files, etc.) |
| **Format** | `SKILL.md` in a directory, with YAML frontmatter + markdown body | JSON config (`mcp.json`, etc.) pointing to stdio or remote servers |
| **Effect** | Agent gets extra context and steps; no new tools | Agent gets new callable tools (e.g. `search_documents`, `run_sql`) |

You typically set up **MCP** for capabilities (search, DB, deploy); you set up **Skills** for workflows, standards, and domain knowledge (commit style, code review, PDF handling). See [05-mcp-and-config-setup.md](05-mcp-and-config-setup.md) for MCP. Source: [Vercel – Agent skills explained (FAQ)](https://vercel.com/blog/agent-skills-explained-an-faq).

---

## Directory snapshot (discovery only)

This historical topic index is not a live ranking. Confirm current identity, maintenance and compatibility before use.

- **Agent & automation**
  - agent-browser — `vercel-labs/agent-browser` — Browser automation
  - agent-tools — `inference-sh-9/skills` — Agent tooling
  - agent-ui — `inference-sh-9/skills` — Agent UI
  - agentation — `benjitaylor/agentation` — Agentation
  - browser-use — `browser-use/browser-use` — Browser automation
  - chat-ui — `inference-sh-9/skills` — Chat UI
  - javascript-sdk — `inference-sh-9/skills` — JavaScript SDK
  - python-executor — `inference-sh-9/skills` — Python executor
  - python-sdk — `inference-sh-9/skills` — Python SDK
  - tools-ui — `inference-sh-9/skills` — Tools UI
  - twitter-automation — `inference-sh-9/skills` — Twitter/X automation
  - web-search — `inference-sh-9/skills` — Web search
  - widgets-ui — `inference-sh-9/skills` — Widgets UI

- **AI SDK**
  - ai-sdk — `vercel/ai` — Vercel AI SDK

- **Auth & security**
  - better-auth-best-practices — `better-auth/skills` — Auth best practices
  - create-auth-skill — `better-auth/skills` — Create auth skill
  - security-requirement-extraction — `wshobson/agents` — Security requirement extraction

- **Backend & API**
  - api-design-principles — `wshobson/agents` — API design principles
  - async-python-patterns — `wshobson/agents` — Async Python patterns
  - fastapi-templates — `wshobson/agents` — FastAPI templates
  - nestjs-best-practices — `kadajett/agent-nestjs-skills` — NestJS best practices
  - nodejs-backend-patterns — `wshobson/agents` — Node.js backend patterns

- **Code quality & review**
  - code-review-excellence — `wshobson/agents` — Code review excellence

- **Content & docs**
  - doc-coauthoring — `anthropics/skills` — Doc coauthoring
  - docx — `anthropics/skills` — Word docs
  - internal-comms — `anthropics/skills` — Internal comms
  - pdf — `anthropics/skills` — PDF operations
  - pptx — `anthropics/skills` — PowerPoint
  - web-artifacts-builder — `anthropics/skills` — Web artifacts builder
  - xlsx — `anthropics/skills` — Excel / spreadsheets

- **Data & database**
  - convex — `waynesutton/convexskills` — Convex
  - postgresql-table-design — `wshobson/agents` — PostgreSQL table design
  - sql-optimization-patterns — `wshobson/agents` — SQL optimization patterns
  - supabase-postgres-best-practices — `supabase/agent-skills` — Supabase / Postgres

- **Design & UI**
  - brand-guidelines — `anthropics/skills` — Brand guidelines
  - canvas-design — `anthropics/skills` — Canvas design
  - design-md — `google-labs-code/stitch-skills` — Design MD
  - frontend-design — `anthropics/skills` — Production-grade UI
  - frontend-design — `anthropics/claude-code` — Frontend design (Claude Code)
  - interface-design — `dammyjay93/interface-design` — Interface design
  - responsive-design — `wshobson/agents` — Responsive design
  - tailwind-design-system — `wshobson/agents` — Tailwind design system
  - theme-factory — `anthropics/skills` — Theme factory
  - web-design-guidelines — `vercel-labs/agent-skills` — UI, accessibility, UX audit
  - web-design-guidelines — `antfu/skills` — Web design guidelines (antfu)

- **DevOps & tooling**
  - docker-expert — `sickn33/antigravity-awesome-skills` — Docker expert
  - firecrawl — `firecrawl/cli` — Firecrawl
  - git-commit — `github/awesome-copilot` — Git commit
  - github-actions-templates — `wshobson/agents` — GitHub Actions templates

- **Discovery & skills creation**
  - find-skills — `vercel-labs/skills` — Discover and add skills
  - mcp-builder — `anthropics/skills` — Build MCP servers
  - skill-creator — `anthropics/skills` — Write new skills
  - skill-creator — `vercel-labs/agent-browser` — Skill creator (agent-browser)
  - template-skill — `anthropics/skills` — Template skill

- **Image, video & media**
  - ai-image-generation — `inference-sh-9/skills` — Image generation
  - ai-video-generation — `inference-sh-9/skills` — Video generation
  - algorithmic-art — `anthropics/skills` — Algorithmic art
  - nano-banana — `inference-sh-9/skills` — Image gen (e.g. nanana.app)
  - nano-banana-2 — `inference-sh-9/skills` — Image gen variant
  - remotion — `google-labs-code/stitch-skills` — Remotion (Stitch)
  - remotion-best-practices — `remotion-dev/skills` — Remotion video
  - remotion-render — `inference-sh-9/skills` — Remotion rendering

- **Marketing & SEO**
  - ab-test-setup — `coreyhaines31/marketingskills` — A/B test setup
  - analytics-tracking — `coreyhaines31/marketingskills` — Analytics tracking
  - audit-website — `squirrelscan/skills` — Website audit
  - backlink-analyzer — `aaron-he-zhu/seo-geo-claude-skills` — Backlink analyzer
  - competitor-alternatives — `coreyhaines31/marketingskills` — Competitor alternatives
  - content-strategy — `coreyhaines31/marketingskills` — Content strategy
  - copy-editing — `coreyhaines31/marketingskills` — Copy editing
  - copywriting — `coreyhaines31/marketingskills` — Copywriting
  - email-sequence — `coreyhaines31/marketingskills` — Email sequence
  - form-cro — `coreyhaines31/marketingskills` — Form CRO
  - free-tool-strategy — `coreyhaines31/marketingskills` — Free tool strategy
  - launch-strategy — `coreyhaines31/marketingskills` — Launch strategy
  - marketing-ideas — `coreyhaines31/marketingskills` — Marketing ideas
  - marketing-psychology — `coreyhaines31/marketingskills` — Marketing psychology
  - onboarding-cro — `coreyhaines31/marketingskills` — Onboarding CRO
  - paid-ads — `coreyhaines31/marketingskills` — Paid ads
  - page-cro — `coreyhaines31/marketingskills` — Page CRO
  - paywall-upgrade-cro — `coreyhaines31/marketingskills` — Paywall upgrade CRO
  - popup-cro — `coreyhaines31/marketingskills` — Popup CRO
  - pricing-strategy — `coreyhaines31/marketingskills` — Pricing strategy
  - product-marketing-context — `coreyhaines31/marketingskills` — Product marketing
  - programmatic-seo — `coreyhaines31/marketingskills` — Programmatic SEO
  - referral-program — `coreyhaines31/marketingskills` — Referral program
  - schema-markup — `coreyhaines31/marketingskills` — Schema markup
  - seo-audit — `coreyhaines31/marketingskills` — SEO audit
  - seo-geo — `resciencelab/opc-skills` — SEO / GEO
  - signup-flow-cro — `coreyhaines31/marketingskills` — Signup flow CRO
  - social-content — `coreyhaines31/marketingskills` — Social content

- **Mobile & Expo**
  - building-native-ui — `expo/skills` — Native UI (Expo)
  - expo-api-routes — `expo/skills` — Expo API routes
  - expo-cicd-workflows — `expo/skills` — Expo CI/CD workflows
  - expo-dev-client — `expo/skills` — Expo dev client
  - expo-deployment — `expo/skills` — Expo deployment
  - expo-tailwind-setup — `expo/skills` — Expo Tailwind setup
  - flutter-animations — `madteacher/mad-agents-skills` — Flutter animations
  - mobile-android-design — `wshobson/agents` — Mobile Android design
  - mobile-ios-design — `wshobson/agents` — Mobile iOS design
  - native-data-fetching — `expo/skills` — Native data fetching (Expo)
  - react-native-best-practices — `callstackincubator/agent-skills` — React Native best practices
  - upgrading-expo — `expo/skills` — Upgrading Expo
  - use-dom — `expo/skills` — Use DOM (Expo)
  - vercel-react-native-skills — `vercel-labs/agent-skills` — React Native / Expo

- **Planning & workflow**
  - planning-with-files — `othmanadi/planning-with-files` — Planning with files

- **Platform / Baoyu / other**
  - baoyu-article-illustrator — `jimliu/baoyu-skills` — Baoyu article illustrator
  - baoyu-compress-image — `jimliu/baoyu-skills` — Baoyu compress image
  - baoyu-cover-image — `jimliu/baoyu-skills` — Baoyu cover image
  - baoyu-danger-gemini-web — `jimliu/baoyu-skills` — Baoyu Gemini web
  - baoyu-danger-x-to-markdown — `jimliu/baoyu-skills` — Baoyu X to Markdown
  - baoyu-image-gen — `jimliu/baoyu-skills` — Baoyu image gen
  - baoyu-infographic — `jimliu/baoyu-skills` — Baoyu infographic
  - baoyu-comic — `jimliu/baoyu-skills` — Baoyu comic
  - baoyu-post-to-wechat — `jimliu/baoyu-skills` — Baoyu post to WeChat
  - baoyu-post-to-x — `jimliu/baoyu-skills` — Baoyu post to X
  - baoyu-slide-deck — `jimliu/baoyu-skills` — Baoyu slide deck
  - baoyu-url-to-markdown — `jimliu/baoyu-skills` — Baoyu URL to Markdown
  - baoyu-xhs-images — `jimliu/baoyu-skills` — Baoyu XHS images
  - clawdirect — `napoleond/clawdirect` — Clawdirect
  - clawdirect-dev — `napoleond/clawdirect` — Clawdirect dev
  - enhance-prompt — `google-labs-code/stitch-skills` — Enhance prompt
  - humanizer-zh — `op7418/humanizer-zh` — Humanizer ZH
  - instaclaw — `napoleond/instaclaw` — Instaclaw
  - mastra — `mastra-ai/skills` — Mastra
  - nblm — `magicseek/nblm` — NotebookLM (magicseek)
  - release-skills — `jimliu/baoyu-skills` — Release skills
  - remembering-conversations — `obra/episodic-memory` — Remembering conversations
  - seedance2-api — `hexiaochun/seedance2-api` — Seedance2 API
  - slack-gif-creator — `anthropics/skills` — Slack GIF creator
  - stitch-loop — `google-labs-code/stitch-skills` — Stitch loop

- **Python & Go**
  - golang-pro — `jeffallan/claude-skills` — Golang pro
  - python-performance-optimization — `wshobson/agents` — Python performance

- **React / Next**
  - next-best-practices — `vercel-labs/next-skills` — Next.js
  - next-cache-components — `vercel-labs/next-skills` — Next.js cache components
  - next-upgrade — `vercel-labs/next-skills` — Next.js upgrade
  - nextjs-app-router-patterns — `wshobson/agents` — Next.js App Router patterns
  - react:components — `google-labs-code/stitch-skills` — React components
  - react-doctor — `millionco/react-doctor` — React Doctor
  - vercel-composition-patterns — `vercel-labs/agent-skills` — React composition
  - vercel-react-best-practices — `vercel-labs/agent-skills` — React/Next.js patterns

- **Swift / native**
  - swiftui-expert-skill — `avdlee/swiftui-agent-skill` — SwiftUI expert

- **Testing & QA**
  - e2e-testing-patterns — `wshobson/agents` — E2E testing patterns
  - python-testing-patterns — `wshobson/agents` — Python testing patterns
  - webapp-testing — `anthropics/skills` — Web app testing

- **TypeScript & patterns**
  - architecture-patterns — `wshobson/agents` — Architecture patterns
  - error-handling-patterns — `wshobson/agents` — Error handling patterns
  - prompt-engineering-patterns — `wshobson/agents` — Prompt engineering patterns
  - typescript-advanced-types — `wshobson/agents` — TypeScript advanced types

- **Vue / Vite / build**
  - antfu — `antfu/skills` — Antfu
  - nuxt — `antfu/skills` — Nuxt
  - pnpm — `antfu/skills` — pnpm
  - pinia — `antfu/skills` — Pinia
  - turborepo — `vercel/turborepo` — Turborepo
  - vue — `antfu/skills` — Vue
  - vue-best-practices — `hyf0/vue-skills` — Vue best practices
  - vue-best-practices — `antfu/skills` — Vue best practices (antfu)
  - vue-debug-guides — `hyf0/vue-skills` — Vue debug guides
  - vueuse-functions — `antfu/skills` — VueUse functions
  - vite — `antfu/skills` — Vite
  - vitepress — `antfu/skills` — VitePress
  - vitest — `antfu/skills` — Vitest

---

## Skills by topic (curated)

Quick reference for **UI/visual design, image generation, cybersecurity/code review, and deployment**. Use this when you want skills (and related MCPs) for a specific kind of work.

### UI design, visual design, image generation, Nano Banana

| Item | Type | Purpose | Source / config |
|------|------|---------|-----------------|
| **frontend-design** | Skill | Production-grade UI: spacing, color, responsive layout; avoids generic AI aesthetics. | Cursor/plugin; Codex curated; Killer-Skills; agentskill.sh |
| **web-design-guidelines** | Skill | Review UI for Web Interface Guidelines, accessibility, UX audit. | Cursor/Codex; use when asked to “review my UI”, “check accessibility”, “audit design”. |
| **vercel-react-best-practices** | Skill | React/Next.js performance, data-fetching, component patterns. | Cursor built-in |
| **vercel-composition-patterns** | Skill | React composition (compound components, render props, flexible APIs). | Cursor built-in |
| **figma** | Skill | Figma design context, variables, design-to-code. | Codex curated; Figma plugin |
| **imagegen** | Skill | Generate/edit images via OpenAI Image API (DALL·E); workflow and usage. | Codex curated |
| **Nano Banana (Pro)** | MCP | Image generation via [nanana.app](https://nanana.app): `text_to_image`, `image_to_image`. | MCP: [05-mcp-and-config-setup.md §3](05-mcp-and-config-setup.md). NPM: `@nanana-ai/mcp-server-nano-banana`; needs `NANANA_API_TOKEN`. |

**Note:** Nano Banana is an **MCP** (tool), not a skill. Pair it with **imagegen** (skill) if you want the agent to know when and how to use image generation in prompts. For “Nano Banana Pro” or nanana.app plans, use the same MCP; config is in the MCP setup doc.

### Cybersecurity, secure code, code reviews

| Item | Type | Purpose | Source / config |
|------|------|---------|-----------------|
| **security-best-practices** | Skill | Language/framework security review; secure-by-default guidance. | Codex curated |
| **security-threat-model** | Skill | Repository threat model: trust boundaries, assets, abuse paths, mitigations. | Codex curated |
| **security-ownership-map** | Skill | Git-based ownership and bus factor; CODEOWNERS; sensitive-code hotspots. | Codex curated |
| **create-rule** | Skill | Add Cursor rules (conventions, RULE.md). Use for project-specific “code review” or security rules. | Cursor built-in |

Use **security-best-practices** for day-to-day secure coding; **security-threat-model** when designing or reviewing architecture; **security-ownership-map** when auditing who owns what. For formal code-review workflows, add a **custom skill** (create-skill) that describes your review checklist and when to apply it.

### Deployment

| Item | Type | Purpose | Source / config |
|------|------|---------|-----------------|
| **vercel-deploy** | Skill | Deploy to Vercel (preview, production, logs). | Codex curated; Vercel plugin |
| **netlify-deploy** | Skill | Deploy and manage sites on Netlify via CLI. | Codex curated |
| **cloudflare-deploy** | Skill | Deploy to Cloudflare (Workers, Pages, infra). | Codex curated |
| **render-deploy** | Skill | Deploy to Render (render.yaml, dashboard). | Codex curated |

MCPs for deployment (e.g. Vercel MCP for logs/projects) are in [05-mcp-and-config-setup.md](05-mcp-and-config-setup.md). Skills cover the *workflow* (how to deploy, when to use which platform); MCPs add *tools* (list deployments, fetch logs).

### Skills by technology / platform

Match these topics to the approved stack before considering any new provider.

| Topic | Skill(s) | Repo(s) | MCP / notes |
|-------|----------|---------|-------------|
| **AI SDK (Vercel)** | ai-sdk | vercel/ai | Use **Context7** MCP for current sdk.vercel.ai docs. |
| **Code review** | code-review-excellence | wshobson/agents | Check overlap with the host review procedure. |
| **Codex (agent)** | codex | ubie-inc/agent-skills | JetBrains AI / Codex integration; parallel tasks, refactoring. Search skills.sh for “codex”. |
| **Dart** | — | — | **Dart MCP** (official `dart mcp-server`) for format, test, pub, docs; see [05 §3](05-mcp-and-config-setup.md). |
| **FastAPI** | fastapi-templates | wshobson/agents | Python async patterns; wshobson/agents also has async-python-patterns. |
| **Flutter** | flutter-animations | madteacher/mad-agents-skills | Check skills.sh for other Flutter/Dart skills. |
| **Gemini / Gemini API** | — | — | **Google Developer Knowledge** MCP for Gemini/ai.google.dev docs; see [05 §2](05-mcp-and-config-setup.md). |
| **Go / Golang** | golang-pro | jeffallan/claude-skills | Check skills.sh for more. |
| **Google Veo** | — | — | Search [skills.sh](https://skills.sh/) for “veo”; use API/docs for video generation. |
| **Langchain** | — | — | Search [skills.sh](https://skills.sh/) for “langchain” or “langchainjs”. |
| **Meme** | — | — | Search [skills.sh](https://skills.sh/) for “meme”; image-gen skills (e.g. ai-image-generation) can be repurposed. |
| **NotebookLM** | notebooklm, nblm | alfredang/skills, pleaseprompto/notebooklm-skill, magicseek/nblm | Google NotebookLM: research, slides, infographics, source-grounded Q&A; nblm for podcasts, briefings, debates. May require Google OAuth. |
| **npm** | — | — | No dedicated skill; use **Context7** MCP for Node/npm docs. |
| **Obsidian** | — | — | Search [skills.sh](https://skills.sh/) for “obsidian”; none in top list. |
| **OpenClaw** | clawdirect, instaclaw | napoleond/clawdirect, napoleond/instaclaw | Claw-related; search skills.sh for “claw” or “openclaw”. |
| **Podcast** | transcribe, speech | anthropics/skills; Codex curated | **transcribe** for audio→text, **speech** for TTS; search skills.sh for “podcast” for show-specific skills. |
| **QA and testing** | webapp-testing, vitest | anthropics/skills, antfu/skills | Follow the testing precedence rules. |
| **RAG implementation** | — | — | Search [skills.sh](https://skills.sh/) for “RAG” or “retrieval”; Context7 for vector/embedding docs. |
| **React Native** | vercel-react-native-skills, building-native-ui, react-native-best-practices | vercel-labs/agent-skills, expo/skills, callstackincubator/agent-skills | In Top 50; pair with Apple Doc + XcodeBuild MCPs for iOS. |
| **Rust** | — | — | Search [skills.sh](https://skills.sh/) for “rust”; none in top list. |
| **Seedance** | seedance2-api | hexiaochun/seedance2-api | In Top 50 table above. |
| **SEO / GEO** | seo-audit, seo-geo, seo-geo-skills, programmatic-seo, schema-markup | coreyhaines31/marketingskills, resciencelab/opc-skills, founderjourney/claude-skills, wshobson/agents | GEO = AI search (e.g. ChatGPT, Perplexity); SEO + GEO content and audits. |
| **shadcn/ui** | shadcn | shadcn-ui/ui | Official only; see [precedence](skills/precedence.md#official-shadcn-precedence). |
| **Stripe** | stripe-best-practices, upgrade-stripe, stripe-integration | stripe/ai, wshobson/agents | Payments, checkout, webhooks; stripe/ai has multiple skills. |
| **Swift / SwiftUI** | swiftui-expert-skill | avdlee/swiftui-agent-skill | **Apple Doc MCP**, **XcodeBuild MCP** for docs/build; see [05 §3](05-mcp-and-config-setup.md). |
| **Tailwind** | tailwind-design-system | wshobson/agents | Tailwind v4 + shadcn: search “tailwind” on skills.sh. |
| **Tauri** | tauri-v2 | nodnarbnitram/claude-code-extensions | Tauri v2 desktop/mobile (Rust + webview): commands, frontend–backend IPC, permissions. |
| **Text to speech** | speech | Codex curated; anthropics/skills | Narration, accessibility, batch TTS; in Top 20. |
| **Theme / themes** | theme-factory | anthropics/skills | Theming and design tokens. |
| **Three.js** | — | — | Search [skills.sh](https://skills.sh/) for “three” or “threejs”; none in top list. |
| **Twitter thread creation** | twitter-automation | inference-sh-9/skills | In Top 50; thread and X/Twitter automation. |
| **Vite** | vite, vitest | antfu/skills | Build and test; antfu/skills has vue, pnpm, nuxt too. |
| **YouTube thumbnail design** | youtube-thumbnail, youtube-thumbnail-design | kenneth-liao/ai-launchpad-marketplace, 1nf-sh/skills | High-CTR thumbnails; specs (e.g. 1920×1080, 16:9). Search skills.sh for “youtube”. |
| **YouTube / YouTube API** | — | — | **YouTube MCP** for video/channel/transcripts; see [05 §3](05-mcp-and-config-setup.md). |

## Apple / iOS development: skills vs MCPs

For **Swift, SwiftUI, UIKit, Objective-C, and React Native on iOS**, some capabilities are best set up as **skills** (workflow and when to use what) and others as **MCPs** (tools the agent can call). Use both together.

### Best as skills (workflow and context)

| Item | Purpose | Where / how |
|------|---------|-------------|
| **vercel-react-native-skills** | React Native and Expo best practices: lists, animations, native modules, performance. | Cursor built-in skill. Use when working on React Native (including iOS). |
| **frontend-design** | UI/layout guidance (spacing, color, responsive). | Codex/plugins. Helps with SwiftUI/UIKit UI decisions. |
| **Custom “Apple dev” skill (optional)** | Instructs the agent to use Apple Doc MCP for API/symbol lookups and XcodeBuild (or xcode-tools) for builds/simulators when the user is working in Swift, SwiftUI, UIKit, or Objective-C. | Create via create-skill; store in `~/.cursor/skills/apple-dev/` or project `.cursor/skills/`. Include trigger terms: Swift, SwiftUI, UIKit, Objective-C, Xcode, iOS. |

Skills don’t add new tools; they tell the agent *when* and *how* to use the MCPs and frameworks above.

### Best as MCPs (tools)

| MCP | Purpose | Config |
|-----|---------|--------|
| **Apple Doc MCP** | Search Apple Developer docs and fetch symbol/documentation. | See [05-mcp-and-config-setup.md §3](05-mcp-and-config-setup.md). Pin a reviewed `apple-doc-mcp-server` version in persistent MCP config. |
| **XcodeBuild MCP** | Build, run, simulators, devices, SPM, project discovery, logs. | See §3 above. Confirm the CLI arguments against the approved release. |
| **Xcode 26.3+ native** | Apple’s built-in Xcode MCP tools via `xcrun mcpbridge`. | Optional; see 05 doc. Use if you prefer Apple’s official tools. |

MCP config (command, args, env) is in [05-mcp-and-config-setup.md](05-mcp-and-config-setup.md); this section only describes which Apple/iOS capabilities are best as skills vs MCPs.

### Summary

- **“How does this Apple API work?” / “What’s the docs for …?”** → Use **Apple Doc MCP** (and a skill that reminds the agent to use it for Swift/UIKit/SwiftUI/Obj-C).
- **“Build, run, simulators, device”** → Use **XcodeBuild MCP** or **Xcode 26.3 mcpbridge**.
- **React Native on iOS** → Use **vercel-react-native-skills** (skill) plus the MCPs above for native/Xcode tasks.

---

## Creating a new skill (Cursor / general)

Use the **create-skill** skill in Cursor for step-by-step guidance, or follow this structure:

### Directory layout

The only required component is `SKILL.md`. Everything else is optional and supports progressive disclosure (agent loads full content only when needed).

```
skill-name/
├── SKILL.md              # Required – main instructions + frontmatter
├── reference.md          # Optional – detailed reference (or use references/ for multiple files)
├── examples.md           # Optional – usage examples
├── scripts/              # Optional – executable helpers (deterministic, auditable steps)
├── references/           # Optional – supporting docs loaded on demand; avoid duplicating SKILL.md here
└── assets/               # Optional – templates, examples, or other artifacts
```

**Best practices:** Put long reference material in `reference.md` or `references/`; do not duplicate the same information in both `SKILL.md` and references. For long reference files, include grep search patterns in `SKILL.md` so the agent can locate the right section quickly. Use `scripts/` for steps that must run the same way every time (more token-efficient and auditable than prose). ([Vercel FAQ](https://vercel.com/blog/agent-skills-explained-an-faq))

### SKILL.md requirements

- **Frontmatter (required):** `name` (1–64 chars, lowercase letters and numbers, single hyphens; must match directory name; regex `^[a-z0-9]+(-[a-z0-9]+)*$`), `description` (1–1024 chars, non-empty).
- **Frontmatter (optional):** `license`, `compatibility` (max 500 chars), `metadata` (key-value), `allowed-tools`. Unknown fields are ignored (forward compatible).
- **Description:** Write in **third person**; include both **what** the skill does and **when** to use it (trigger terms) so the agent can discover it.
- **Body:** Clear steps, checklists, or templates. Keep under ~500 lines; put long reference material in `reference.md`, `examples.md`, or `references/`.

### Quality checklist

- [ ] Description is specific and includes trigger terms.
- [ ] Description is in third person (e.g. “Processes Excel files…” not “I can help you…”).
- [ ] File references from SKILL.md are at most one level deep (e.g. link to `reference.md`, not nested folders).
- [ ] No Windows-style paths (use `/` not `\`).
- [ ] Consistent terminology throughout.
- [ ] No duplicate content between `SKILL.md` and `references/` or `reference.md`.

See Cursor’s **create-skill** skill for the full workflow (discovery → design → implementation → verification).

---

## Further reading

| Resource | Purpose |
|----------|---------|
| [Vercel: Agent skills explained (FAQ)](https://vercel.com/blog/agent-skills-explained-an-faq) | What skills are, how they compare to MCP/tools/rules, how to install and create them, best practices. |
| [Agent Skills (agentskills.io)](https://agentskills.io/) | Open standard for skills; adopted by many agent platforms. |
| [skills.sh](https://skills.sh/) | Discover and browse agent skills; leaderboard and install commands. |
