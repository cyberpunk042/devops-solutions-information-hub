---
title: "jontsai/openclaw-command-center — OpenClaw Command Center Dashboard"
type: source-synthesis
domain: tools-and-platforms
subdomain: monitoring
status: synthesized
confidence: high
maturity: seed
priority: P3
created: 2026-05-15
updated: 2026-12-14
last_reviewed: 2026-12-14
sources:
  - id: jontsai-openclaw-command-center
    type: repository
    url: "https://github.com/jontsai/openclaw-command-center"
    author: Jonathan Tsai
    published: 2026
    ingested: 2026-05-15
    file: raw/articles/jontsaiopenclaw-command-center.md
    description: "AI assistant command and control dashboard — Spawn more Overlords!"
tags:
  - openclaw
  - command-center
  - dashboard
  - ai-assistant
  - monitoring
  - infrastructure
  - cli
  - websocket
  - sse
---

# Synthesis: jontsai/openclaw-command-center — OpenClaw Command Center Dashboard

## Summary

The `jontsai/openclaw-command-center` repository is a web-based command and control dashboard for monitoring OpenClaw deployments. It provides real-time visibility into agent sessions, costs, system health, scheduled tasks, conversation topics, and user activity — all in a single secure dashboard that runs 100% locally with zero external calls or telemetry. The dashboard integrates with OpenClaw's native state endpoint and optional Spacesuit extensions for per-agent flavors and domain panels.

> [!info] Source Reference
> | Attribute | Value |
> |-----------|-------|
> | Source | jontsai/openclaw-command-center |
> | Type | repository (web dashboard) |
> | URL | https://github.com/jontsai/openclaw-command-center |
> | Author | Jonathan Tsai |
> | Ingested | 2026-05-15 |
> | Key claim | Real-time OpenClaw monitoring dashboard with cost tracking, system vitals, and conversation organization |

## Key Insights

### 1. Dashboard Purpose and Positioning

Command Center is **not** an agent runtime or CLI orchestrator — it is a monitoring dashboard that consumes OpenClaw's read-only CLI API. It provides:
- Real-time session monitoring (active sessions, token usage, costs, status)
- System vitals (CPU, memory, disk, temperature)
- Cron job listing (via OpenClaw's read-only CLI API)
- Cerebro topic tracking (automatic conversation tagging)
- Operator tracking (who's talking to agents)
- Memory browser (view agent memory files)

**Command Center works out of the box without Spacesuit.** For minimal core-only view, run `COMMAND_CENTER_MODE=core npm start`. **Spacesuit is the highly recommended companion** for per-agent flavors, domain panels, and workflows.

### 2. Quick Start and Zero-Config Experience

```bash
npx clawhub@latest install command-center
cd skills/command-center
node lib/server.js
```

Dashboard runs at `http://localhost:3333` 🎉

Command Center **auto-detects** your OpenClaw workspace:
1. `$OPENCLAW_WORKSPACE` environment variable
2. `~/.openclaw-workspace` or `~/openclaw-workspace`
3. Common names: `~/molty`, `~/clawd`, `~/moltbot`

### 3. Zero External Dependencies for Users

- **Zero dependencies** for users — just Node.js
- **~200KB total** — dashboard + server
- **No webpack/vite/bundler** — runs directly
- **No React/Vue/Angular** — vanilla JS, works everywhere

### 4. Security by Default (Most Important)

| Feature | Description |
|---------|-------------|
| **Auth Modes** | Token, Tailscale, Cloudflare Access, IP allowlist |
| **No external calls** | Dashboard runs 100% locally — no telemetry, no CDNs |
| **Localhost default** | Binds to `127.0.0.1` by default |
| **Read-only by default** | View agents without exposing control |
| **No secrets in UI** | API keys, tokens never displayed |
| **Audit logging** | Know who accessed what, when |

```bash
# Secure deployment example (Tailscale)
DASHBOARD_AUTH_MODE=tailscale node lib/server.js
# Only users on your Tailscale network can access
```

### 5. Fast Updates with SSE Streaming

- **Single API call** — unified state endpoint, not 16+ separate requests
- **2-second updates** — real-time SSE push, not polling
- **5-second cache** — backend stays responsive under load
- **Instant startup** — no build step, no compilation

### 6. Optional System Dependencies for System Vitals

Command Center requires **only Node.js** to run. Optional packages provide additional metrics:

| OS | Package | Purpose | Without It |
|----|---------|---------|------------|
| Linux | `sysstat` | Disk I/O vitals (IOPS, throughput) | Disk stats show zeros |
| Linux | `lm-sensors` | Additional temperature sensors | Uses thermal_zone (usually works) |
| macOS (Intel) | `osx-cpu-temp` | CPU temperature | Battery temp fallback |
| macOS (Apple Silicon) | passwordless `sudo` | CPU temp via `powermetrics` | Shows note in UI |

Command Center logs hints for missing optional dependencies once at startup.

### 7. Configuration via Environment Variables

| Variable | Description | Default |
|----------|-------------|---------|
| `PORT` | Server port | `3333` |
| `OPENCLAW_WORKSPACE` | Workspace root | Auto-detect |
| `OPENCLAW_PROFILE` | Profile name | (none) |
| `DASHBOARD_AUTH_MODE` | Auth mode: none/token/tailscale/cloudflare/allowlist | (none) |

### 8. OpenClaw Gateway Configuration Recommendations

For best Command Center experience, configure OpenClaw gateway:

**Slack Threading (Critical):**
```yaml
slack:
  capabilities:
    threading: all # Options: all, dm, group, none
```
Without threading, dashboard can't track conversation topics properly.

**Session Labels:**
```yaml
sessions:
  labelFormat: "{channel}:{topic}"
```

**Cerebro (Topic Tracking):**
```bash
mkdir -p ~/your-workspace/cerebro/topics
mkdir -p ~/your-workspace/cerebro/orphans
```

### 9. Multi-Profile Support

Running multiple OpenClaw instances?

```bash
# Production dashboard
node lib/server.js --profile production --port 3333

# Development dashboard
node lib/server.js --profile dev --port 3334
```

### 10. API Endpoints

| Endpoint | Description |
|----------|-------------|
| `GET /api/state` | **Unified state** — all dashboard data in one call |
| `GET /api/health` | Health check |
| `GET /api/vitals` | System metrics |
| `GET /api/sessions` | Active sessions |
| `GET /api/events` | SSE stream for real-time updates |

## Deep Analysis

### Architecture

```
command-center/
├── lib/
│   ├── server.js           # HTTP server + API
│   ├── config.js           # Configuration
│   └── jobs.js             # Cron integration
├── public/
│   ├── index.html          # Dashboard UI
│   └── js/                 # Components (ES modules)
└── scripts/
    ├── setup.sh            # First-time setup
    └── verify.sh           # Health check
```

### Dashboard Panels

| Panel | Description |
|-------|-------------|
| **Sessions Panel** | Real-time view of active AI sessions with model, channel, token usage, cost, activity status. Filter by status, channel, or session type. |
| **Cron Jobs Panel** | View and manage scheduled tasks. Shows run history, next scheduled time, enable/disable jobs. |
| **Cerebro Topics Panel** | Automatic conversation organization. Topics auto-detected from Slack threads with status tracking, thread counts, quick navigation. |
| **Operators Panel** | See who's interacting with AI agents. Track active sessions per operator, permission levels, last activity timestamps. |
| **Memory Browser Panel** | Browse agent memory files — daily logs, long-term memory, workspace files. Quick navigation with file sizes and modification times. |
| **Cost Breakdown Modal** | Click any cost stat for detailed breakdown: token usage by type, pricing rates, calculation methodology, estimated savings. |
| **Privacy Settings Modal** | Control what's visible for demos and screenshots. Hide sensitive topics, sessions, or cron jobs. |

### Authentication Modes

| Mode | Use Case | Config |
|------|----------|--------|
| `none` | Local dev | `DASHBOARD_AUTH_MODE=none` |
| `token` | API access | `DASHBOARD_AUTH_MODE=token DASHBOARD_TOKEN=secret` |
| `tailscale` | Team access | `DASHBOARD_AUTH_MODE=tailscale` |
| `cloudflare` | Public deploy | `DASHBOARD_AUTH_MODE=cloudflare` |
| `allowlist` | IP whitelist | `DASHBOARD_AUTH_MODE=allowlist DASHBOARD_ALLOWED_IPS=...` |

### Privacy Controls

Hide sensitive topics, sessions, or cron jobs for demos and screenshots. Settings sync to the server automatically.

## Open Questions

- How does Command Center handle concurrent session requests from multiple channels? Does it queue or fail fast?
- What is the exact contract between Command Center and the OpenClaw read-only CLI API? Is it JSON-RPC, SSE, or another protocol?
- Are there plans for Command Center to support real-time alerting or notifications for job failures?
- How does Command Center integrate with the sovereign-os health monitor and fence system?

## Relationships

- RELATES TO: [[openclaw|OpenClaw CLI — Orchestrator and Gateway]] — Command Center consumes OpenClaw's read-only CLI API for session and state data
- RELATES TO: [[spacesuit|Spacesuit]] — Spacesuit supplies per-agent flavors, domain panels, and workflows; Command Center provides the dashboard and supported controls
- RELATES TO: [[cerebro|Cerebro — Automatic Conversation Tagging]] — Command Center displays Cerebro topics with status tracking and thread counts
- RELATES TO: [[openfleet|OpenFleet]] — Command Center can monitor OpenFleet deployments via OpenClaw API integration

## Backlinks

[[OpenClaw CLI — Orchestrator and Gateway]]
[[Spacesuit]]
[[Cerebro — Automatic Conversation Tagging]]
[[openfleet|OpenFleet]]
