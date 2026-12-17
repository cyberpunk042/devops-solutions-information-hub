---
title: OpenArms — Personal AI Assistant Framework
type: source-synthesis
domain: ecosystem-projects
status: synthesized
confidence: authoritative
created: 2026-12-10
updated: 2026-12-10
sources:
  - id: openarms-readme
    type: documentation
    file: raw/articles/openarms-readme.md
tags:
  - personal-ai
  - assistant-framework
  - multi-channel
  - local-first
  - open-source
---

## Summary

OpenArms is a personal AI assistant framework designed to run entirely on user-owned devices. It provides a local-first Gateway that acts as a control plane for multi-channel communication, agent sessions, and device-local actions. The assistant can interact over numerous messaging platforms (WhatsApp, Telegram, Slack, Discord, Signal, iMessage, and more), support voice wake and talk modes on macOS/iOS/Android, and expose a Canvas for agent-driven visual interfaces. Everything is intended to be privacy-preserving by keeping data and computation on the host.

## Key Insights

- **Local-first architecture**: The Gateway is a single WebSocket control plane; clients (macOS app, CLI, WebChat) and device nodes (iOS, Android) connect to it. Device-local actions are invoked via `node.invoke` and executed on the device, while exec runs on the Gateway host.
- **Multi-agent routing**: Inbound messages can be routed to isolated agent instances (per-workspace sessions), enabling multiple assistants with distinct configurations and skills.
- **Security by default**: Untrusted DMs are blocked unless explicitly paired. Sandbox mode (Docker) can be enabled for non-main sessions to restrict tool execution.
- **Development flexibility**: Run via npm/pnpm/bun with live reload (`pnpm gateway:watch`) for rapid iteration; production installs use `openarms onboard` to set up a daemon service.
- **Cross-platform reach**: Supports 25+ messaging channels, macOS/iOS/Android nodes, and can be remote-accessed over Tailscale Serve/Funnel or SSH tunnels.

## Relationships

[[OpenArms]] - BUILDS ON [[OpenClaw]] - enables personal AI assistant workflows through local-first gateway and multi-channel support.

---

## Deep Analysis

### Architecture Overview

OpenArms centers on the **Gateway**, a single WebSocket control plane (`ws://127.0.0.1:18789` by default) that orchestrates:

- **Pi agent runtime**: Executes in RPC mode with tool streaming and block streaming.
- **CLI surface**: Commands like `gateway`, `agent`, `send`, `onboard`, and `doctor`.
- **Web surfaces**: WebChat and the Control UI served directly from the Gateway.
- **Device nodes**: macOS, iOS, and Android nodes that perform device-local actions (camera snap, screen record, location, notifications).

Clients (macOS app, CLI, WebChat) connect over the WebSocket. Device nodes pair over the same protocol and execute `node.invoke` payloads locally.

### Channel Integration

OpenArms connects to 25+ messaging services, each with its own adapter:

- **WhatsApp** (Baileys), **Telegram** (grammY), **Slack** (Bolt), **Discord** (discord.js), **Google Chat** (Chat API), **Signal** (signal-cli)
- **iMessage** (BlueBubbles recommended, legacy `imsg` on macOS), **IRC**, **Microsoft Teams**, **Matrix**, **Feishu**, **LINE**, **Mattermost**, **Nextcloud Talk**, **Nostr**, **Synology Chat**, **Tlon**, **Twitch**, **Zalo**, **WeChat** (Tencent plugin), **WebChat**

Public groups typically require an allowlist or opt-in policy (`dmPolicy="open"`), while DMs default to pairing mode to prevent spam.

### Device Node Capabilities

Nodes expose device-local capabilities via `node.invoke`:

- `system.run`: Execute local commands (needs screen-recording permission on macOS).
- `system.notify`: Post user notifications.
- `canvas.*`, `camera.*`, `screen.record`, `location.get`, `notifications`.

This enables a split where compute runs on the Gateway host (often a Linux server), while device actions run on the user's personal devices.

### Security Model

- **Main session**: Tools run on the host, so the agent has full access when it's just you.
- **Non-main sessions** (groups/channels): Can run in per-session Docker sandboxes; bash then runs in Docker.
- **Sandbox defaults**: Allowlist `bash`, `process`, `read`, `write`, `edit`, `sessions_*`; denylist `browser`, `canvas`, `nodes`, `cron`, `discord`, `gateway`.

### Operational Patterns

- **Setup**: `openarms onboard` guides gateway, workspace, channels, and skills setup. Add `--install-daemon` to register a systemd/launchd service.
- **Live dev**: `pnpm gateway:watch` auto-reloads on source/config changes (no process restart needed).
- **Health**: `openarms doctor` surfaces risky configurations and migrations.

### Training Pipeline (for related models)

The repository includes training scripts for the Qwopus fine-tuned models (Qwopus3.5-27B-v3), documenting a complete pipeline:
- Base: Qwen3.5-27B fine-tuned with Unsloth
- SFT + LoRA on curated reasoning data
- Targeted optimizations for tool-calling and structured reasoning
- Achieved 95.73% strict HumanEval score

This demonstrates the ecosystem's commitment to transparent, reproducible LLM fine-tuning workflows.

### Maturity Assessment

- **Codebase**: Actively developed (CI/CD on GitHub, regular releases)
- **Documentation**: Extensive and structured, with platform-specific runbooks
- **Adoption**: Personal assistant framework with a growing community; used as the foundation for the OpenClaw ecosystem

---

## Relationships

- [[OpenClaw]] - BUILDS ON - OpenArms implements the local-first gateway and multi-channel architecture that OpenClaw extends.
- [[OpenArms Agents]] - SYNTHESIZES - Core agent runtime and RPC communication patterns.
- [[OpenArms Methodology Evolution 2026-04-09]] - PARALLELS - Historical methodology changes in the assistant framework.
- [[OpenArms Vision]] - SUPERSEDES - Earlier vision statement refined in this README.
