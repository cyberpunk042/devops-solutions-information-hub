---
title: "Synthesis — OpenArms — Personal AI Assistant Across 25+ Channels"
type: source-synthesis
domain: ai-agents
status: synthesized
confidence: high
maturity: seed
layer: 1
created: 2026-12-04
updated: 2026-12-04
sources:
  - id: openarms-readme
    type: documentation
    url: https://github.com/cyberpunk042/openarms
    file: raw/articles/openarms-readme.md
    description: "OpenArms is a personal AI assistant that runs locally on user devices and connects to 25+ messaging channels. It features a Gateway control plane, multi-agent routing, voice wake, live canvas, and comprehensive macOS/iOS/Android support."
    author: cyberpunk042
    published: 2026-04-08
    ingested: 2026-04-08
tags:
  - openarms
  - openclaw
  - personal-ai
  - multi-channel
  - local-first
  - gateway
  - voice-wake
  - canvas
  - ios
  - android
---

# Synthesis — OpenArms — Personal AI Assistant Across 25+ Channels

## Summary

**OpenArms** is a _personal AI assistant_ that runs locally on the user's devices and connects to **25+ messaging channels** including WhatsApp, Telegram, Slack, Discord, Google Chat, Signal, iMessage/BlueBubbles, IRC, Microsoft Teams, Matrix, Feishu, LINE, Mattermost, Nextcloud Talk, Nostr, Synology Chat, Tlon, Twitch, Zalo, WeChat, and WebChat. It supports voice interaction via wake words on macOS/iOS and continuous voice on Android, with a live Canvas workspace and first-class tools. The architecture centers on a local Gateway control plane that manages sessions, channels, tools, and events, with optional macOS, iOS, and Android companion apps that execute device-local actions.

## Key Insights

**1. Local-first Gateway control plane.**

OpenArms operates with a local Gateway daemon (`ws://127.0.0.1:18789`) that serves as the central control plane for all agent activity. The Gateway manages sessions, presence, configuration, cron, webhooks, and serves the Control UI and WebChat directly. Clients (CLI, WebChat, macOS app, device nodes) connect via WebSocket, eliminating the need for cloud infrastructure while enabling remote access through Tailscale Serve/Funnel or SSH tunnels.

**2. Multi-channel inbox with intelligent routing.**

OpenArms unifies 25+ messaging platforms into a single inbox, with per-channel configuration for allowlists, group routing, and DM policies. The default DM safety mode (`dmPolicy="pairing"`) requires unknown senders to approve via a short code before message processing begins. Channels can be routed to isolated agents (per-session workspaces) enabling multi-agent workloads with separate memory and tool access.

**3. Device-local actions via node protocol.**

Device actions (camera snap, screen recording, notifications, location, `system.run`) execute on the user's device (macOS/iOS/Android) even when the Gateway runs elsewhere. Nodes pair with the Gateway over WebSocket and advertise capabilities via `node.list`/`node.describe`; clients invoke device-local actions via `node.invoke`. This preserves privacy while enabling rich local capabilities.

**4. Voice wake and talk mode.**

macOS and iOS support Voice Wake (background listening for a wake phrase) plus push-to-talk; Android supports continuous voice. Voice inputs are transcribed and processed through the agent loop, with responses delivered via TTS (ElevenLabs primary, system TTS as fallback). Talk Mode is a persistent voice session overlay on macOS/iOS.

**5. Live Canvas workspace.**

The Canvas is an agent-driven visual workspace that surfaces agent-generated UI, progress indicators, and interactive elements. It operates via A2UI protocol with push/reset/snapshot methods. The Canvas is integrated into the macOS app, iOS/Android nodes, and WebChat, serving as a unified output surface across platforms.

**6. First-class tools ecosystem.**

OpenArms includes built-in tools beyond standard browser/canvas/nodes: `cron` for scheduled jobs, `sessions_list`/`sessions_history`/`sessions_send` for agent-to-agent communication, and platform-specific Discord/Slack actions (`discord.send`, `slack.reply`, etc.). Tools run on the host by default for the `main` session, with per-session Docker sandboxes for non-main sessions.

**7. Security by isolation.**

Security defaults: tools run with full host access for the `main` session (single-user context), but non-main sessions (groups/channels) run inside Docker sandboxes by default. The sandbox allowlist includes `bash`, `process`, `read`, `write`, `edit`, `sessions_list`, `sessions_history`, `sessions_send`, `sessions_spawn`; denylist includes `browser`, `canvas`, `nodes`, `cron`, `discord`, `gateway`. DM policies require explicit opt-in for unknown senders.

## Architecture

### Core Components

| Component | Technology | Purpose |
|-----------|-----------|---------|
| **Gateway** | Node.js (openarms CLI) | WebSocket control plane (port 18789), sessions, presence, cron, webhooks, UI serve |
| **Agent runtime** | Node.js (Pi mode) | RPC-based agent loop, tool streaming, block streaming |
| **CLI** | TypeScript/tsx | `openarms gateway`, `openarms agent`, `openarms onboard`, `openarms doctor` |
| **macOS app** | Swift/React Native | Menu bar control, Voice Wake, Talk Mode overlay, WebChat, remote gateway control |
| **iOS node** | Swift | Canvas, Voice Wake, Talk Mode, camera/screen recording, Bonjour pairing |
| **Android node** | Kotlin | Connect tab, chat sessions, voice tab, Canvas, camera/screen capture, device commands |

### Deployment Modes

**Docker (recommended for multi-user)**

```bash
docker run -p 18789:18789 openarms:latest
```

**Local (single-user)**

```bash
npm install -g openarms@latest
openarms onboard --install-daemon
```

**Development**

```bash
git clone https://github.com/cyberpunk042/openarms.git
cd openarms
pnpm install
pnpm gateway:watch  # auto-reload
```

### Configuration

Minimal config (`~/.openarms/openarms.json`):

```json5
{
  agent: {
    model: "anthropic/claude-opus-4-6",
  },
}
```

Full configuration reference: [Configuration](https://docs.openclaw.ai/gateway/configuration)

## Operational Capabilities

### Session Management

- **`main` session**: direct chats with full host access
- **Group sessions**: isolated agents with per-session Docker sandbox
- **Activation modes**: `mention` (require @mention) or `always` (always active)
- **Queue modes**: `fifo`, `lifo`, `priority`
- **Reply-back**: `REPLY_SKIP` / `ANNOUNCE_SKIP` flags for agent-to-agent coordination

### Gateway Control Plane

The Gateway serves:

- WebSocket API (`ws://127.0.0.1:18789`)
- Control UI (`/web`)
- WebChat (`/webchat`)
- Sessions endpoint (`/api/v1/sessions`)
- Cron (`/api/v1/cron`)
- Webhooks (`/api/v1/webhooks`)

### Channel Connectors

| Channel | Library | Auth Method |
|---------|---------|-------------|
| WhatsApp | Baileys | Device pairing via `openarms channels login` |
| Telegram | grammY | Bot token |
| Slack | Bolt | Bot + app tokens |
| Discord | discord.js | Bot token |
| Google Chat | Chat API | Service account |
| Signal | signal-cli | signal-cli daemon |
| BlueBubbles | HTTP | Server URL + password |
| iMessage (legacy) | imsg | Signed-in Messages app |
| IRC | IRC library | Nickname + password |
| Microsoft Teams | Bot Framework | Teams app registration |
| Matrix | matrix-js-sdk | Access token |
| Feishu / LINE / Mattermost / Nextcloud Talk / Nostr / Synology Chat / Tlon / Twitch / Zalo / Zalo Personal | Platform SDKs | Platform-specific OAuth/API key |
| WeChat | @tencent-weixin/openclaw-weixin | Tencent plugin |

## API Reference

### Gateway WebSocket Methods

| Method | Direction | Purpose |
|--------|-----------|---------|
| `session.create` | Client → Server | Create new session |
| `session.patch` | Client → Server | Update session config |
| `session.message` | Client → Server | Send message to session |
| `session.list` | Client → Server | List active sessions |
| `sessions_list` | Server → Client | Broadcast active sessions |
| `sessions_history` | Server → Client | Broadcast session transcript |
| `sessions_send` | Server → Client | Send message to another session |
| `sessions_spawn` | Server → Client | Spawn new session |
| `node.list` | Server → Client | Advertise node capabilities |
| `node.describe` | Server → Client | Describe node permissions |
| `node.invoke` | Client → Server | Execute node-local action |

### CLI Commands

| Command | Purpose |
|---------|---------|
| `openarms onboard` | Guided setup (gateway, workspace, channels, skills) |
| `openarms gateway` | Start Gateway daemon |
| `openarms agent` | Run agent with message input |
| `openarms message send` | Send message to channel |
| `openarms doctor` | Health check and diagnostics |
| `openarms update` | Switch channel (stable/beta/dev) |
| `openarms pairing approve` | Approve DM pairing |

## Security

### DM Safety

Default behavior on WhatsApp/Telegram/Signal/iMessage/Microsoft Teams/Discord/Google Chat/Slack:

- **Pairing mode** (`dmPolicy="pairing"`): unknown senders receive pairing code; agent does not process until approved
- **Approval**: `openarms pairing approve <channel> <code>`
- **Open mode**: set `dmPolicy="open"` and include `"*"` in allowlist

### Docker Sandbox Defaults

Sandbox mode for non-main sessions:

- **Allowlist**: `bash`, `process`, `read`, `write`, `edit`, `sessions_list`, `sessions_history`, `sessions_send`, `sessions_spawn`
- **Denylist**: `browser`, `canvas`, `nodes`, `cron`, `discord`, `gateway`

### Tailscale Access

Gateway can auto-configure Tailscale Serve/Funnel while bound to loopback:

```json5
{
  gateway: {
    bind: "loopback",
    tailscale: {
      mode: "serve"  // or "funnel"
    }
  }
}
```

Details: [Tailscale guide](https://docs.openclaw.ai/gateway/tailscale)

## Development

### Fast Local Loop

1. Start Gateway: `pnpm gateway:watch`
2. Run agent: `pnpm openarms agent --message "test"`
3. WebChat: `http://localhost:18789/webchat`

### CI

```bash
make check  # lint + typecheck + tests + build
```

### Testing

- Backend: `make backend-test`, `make backend-coverage`
- Frontend: `make frontend-test`, `make frontend-test-e2e`

## Project Status

Active development:

- Features and APIs may change between releases
- Validate configuration before production use
- Follow Conventional Commits (feat:, fix:, docs:, test:, etc.)

## Relationships

- **SOURCES** [[openclaw-platform|OpenClaw Platform]] — OpenArms is the personal assistant implementation of the OpenClaw platform
- **RELATES TO** [[ai-agents|AI Agents]] — Personal AI assistant with multi-agent routing
- **RELATES TO** [[gateway-management|Gateway Management]] — Local Gateway control plane with WebSocket API
- **RELATES TO** [[multi-channel-ai-agent-access|Multi-Channel AI Agent Access]] — 25+ messaging channels unified inbox
- **RELATES TO** [[voice-wake-and-talk-mode|Voice Wake and Talk Mode]] — Background voice listening and continuous voice sessions

## Key Takeaways

1. **Local-first Gateway** — Single control plane for sessions, channels, tools, events; no cloud required
2. **Multi-channel inbox** — 25+ platforms unified with intelligent routing and safety
3. **Device-local actions** — Node protocol enables camera/screen/location actions on user devices
4. **Voicewake + Talk Mode** — Wake words on macOS/iOS, continuous voice on Android
5. **Live Canvas workspace** — Agent-driven visual output across platforms
6. **First-class tools** — Built-in cron, sessions tools, platform-specific actions
7. **Security by isolation** — Docker sandbox for non-main sessions, pairing mode for DMs

## Backlinks

[[openclaw-platform|OpenClaw Platform]]
[[ai-agents|AI Agents]]
[[gateway-management|Gateway Management]]
[[multi-channel-ai-agent-access|Multi-Channel AI Agent Access]]
[[voice-wake-and-talk-mode|Voice Wake and Talk Mode]]
[[canvas-workspace|Canvas Workspace]]
