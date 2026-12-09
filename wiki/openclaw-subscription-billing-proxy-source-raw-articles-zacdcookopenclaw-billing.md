---
title: "Synthesis: OpenClaw Subscription Billing Proxy"
type: source-synthesis
domain: cross-domain
status: synthesized
confidence: medium
maturity: seed
created: 2026-04-14
updated: 2026-12-05
sources:
  - id: zacdcookopenclaw-billing-proxy
    type: article
    url: "https://github.com/zacdcook/openclaw-billing-proxy"
tags:
  - openclaw
  - billing
  - anthropic
  - proxy
  - subscription
---

# Synthesis: OpenClaw Subscription Billing Proxy

## Summary

OpenClaw users faced a billing crisis on April 4, 2026, when Anthropic revoked subscription billing for third-party tools, forcing all requests through Extra Usage. The OpenClaw Billing Proxy (v2.2.4, MIT) solves this by acting as a transparent HTTP middleman that rewrites requests to appear as Claude Code sessions while restoring tool names and paths for OpenClaw. It defeats Anthropic's four-layer detection: billing header injection, string sanitization, tool-name fingerprinting, and system prompt template matching.

> [!info] Source Reference
> | Attribute | Value |
> |-----------|-------|
> | Source | OpenClaw Subscription Billing Proxy |
> | Type | documentation |
> | Author | zacdcook |
> | Date | 2026-04-14 |
> | Key claim | A 7-layer request/response rewriting proxy enables subscription billing for OpenClaw via Claude Code credentials |

## Key Insights

1. **Four-layer detection bypass required**: Anthropic upgraded from simple string triggers to a multi-layer classifier that scans the entire request body (system prompt + tools + messages). All four layers must be defeated simultaneously for large conversation bodies.

2. **Tool-name fingerprinting (Layer 3)**: The API identifies OpenClaw by the *set of tool names* in the request. Even with completely empty schemas (no descriptions, no properties), the original tool names alone trigger rejection. Testing proved identical empty schemas with original names = FAIL, same schemas with PascalCase names = PASS.

3. **System prompt template matching (Layer 4)**: The structured config sections (`## Tooling`, `## Workspace`, `## Messaging`, etc.) match a known OpenClaw template fingerprint (~26K characters). String replacements don't defeat this because the *structure* is preserved. The fix strips ~28K config and replaces with ~0.5K natural prose paraphrase.

4. **Bidirectional reverse mapping essential**: Without reverse mapping, the model sees sanitized paths (`.ocplatform/workspace/`) in its context and tries to use them for tool calls. The filesystem has `.openclaw/`. Reverse mapping translates API responses back so OpenClaw and the filesystem always see original terms.

5. **OAuth token expiry every ~24 hours**: The proxy reads the token fresh from disk on each request. Refresh can be triggered by opening Claude Code CLI briefly or running `claude -p "ping" --max-turns 1 --no-session-persistence`.

6. **v2.2.4 config merge semantics**: `config.json` patterns now MERGE with `proxy.js` defaults instead of replacing them. This prevents stale `config.json` snapshots from silently masking new default patterns added in updates.

7. **UTF-8 BOM handling**: Windows editors and PowerShell can add a UTF-8 BOM to the credentials file, causing `JSON.parse()` to fail. v1.4.1+ strips the BOM automatically.

8. **macOS Keychain support**: Some Claude Code versions store tokens in macOS Keychain instead of a file. The proxy auto-extracts Keychain tokens to `~/.claude/.credentials.json` on startup.

9. **Layer 1 billing header injection**: An 84-character Claude Code billing identifier must be injected into the system prompt or OAuth requests go to Extra Usage.

10. **Docker deployment with health check**: The proxy includes a `docker-compose.yml` with localhost-only port binding, credential volume mount (read-only), and health check endpoint at `/health`.

11. **Tail-buffer SSE reverse mapping (v2.1.3)**: SSE streaming keeps a 64-byte tail buffer between TCP chunks before applying `reverseMap()`. Prevents sanitized patterns split across chunk boundaries from leaking through un-reversed.

12. **Strip trailing assistant prefill (v2.1.1)**: Opus 4.6 disabled assistant message prefill. The proxy strips trailing assistant messages to prevent permanent 400 errors when the conversation history contains prefill.

## Deep Analysis

### Architecture

The proxy performs bidirectional 7-layer request/response processing:

**Outbound (request to API):**
1. **Billing Header** — Injects an 84-character Claude Code billing identifier into the system prompt
2. **Token Swap** — Replaces OpenClaw's auth token with your Claude Code OAuth token
3. **String Sanitization** — Replaces 30 trigger phrases (OpenClaw, sessions_*, HEARTBEAT, etc.)
4. **Tool Name Bypass** — Renames all 29 OpenClaw tool names to PascalCase Claude Code convention throughout the entire body
5. **System Template Bypass** — Strips ~28K of structured config sections and replaces with ~0.5K natural prose paraphrase
6. **Tool Description Stripping** — Removes tool descriptions to reduce fingerprint signal
7. **Property Renaming** — Renames OC-specific schema properties (e.g., `session_id` -> `thread_id`)

**Inbound (response to OpenClaw):**
8. **Full Reverse Mapping** — Restores ALL original tool names, property names, file paths, and identifiers in both SSE streaming chunks and JSON responses

### Configuration

The `config.json` file (generated by `setup.js`) defines:

```json
{
  "port": 18801,
  "credentialsPath": "~/.claude/.credentials.json",
  "replacements": [
    ["OpenClaw", "OCPlatform"],
    ["openclaw", "ocplatform"],
    ["sessions_spawn", "create_task"],
    ["sessions_list", "list_tasks"],
    ["sessions_history", "get_history"],
    ["sessions_send", "send_to_task"],
    ["sessions_yield", "yield_task"],
    ["running inside", "running on"]
  ],
  "reverseMap": [
    ["OCPlatform", "OpenClaw"],
    ["ocplatform", "openclaw"],
    ["create_task", "sessions_spawn"],
    ["list_tasks", "sessions_list"],
    ["get_history", "sessions_history"],
    ["send_to_task", "sessions_send"],
    ["yield_task", "sessions_yield"]
  ]
}
```

### Health Check

The `/health` endpoint returns token status, request count, uptime, subscription type, and pattern counts.

### Troubleshooting

The `troubleshoot.js` script tests 8 layers independently (credentials, token, API, billing header, trigger detection, proxy health, end-to-end) and tells you exactly what to fix.

### Common Issues

- **"Could not find credentials file"** — Run `claude auth login` to authenticate
- **Proxy returns 400 "out of extra usage" (v2)** — Ensure v2.0+ is running and check proxy console for `DETECTION!` log lines
- **"Third-party apps now draw from your extra usage"** — Same cause as above; restart the OpenClaw gateway to get a fresh conversation
- **429 Rate Limit** — Normal if you have active Claude Code sessions sharing the rate bucket
- **Token Expired** — Open Claude Code CLI briefly or run `claude -p "ping" --max-turns 1 --no-session-persistence`
- **Empty credentials file on Mac / Keychain credentials** — Run `node setup.js` to extract Keychain token

## Open Questions

- Has the proxy's multi-layer rewriting approach been empirically tested against future Anthropic detection upgrades?
- How does the cumulative detection scoring work across system prompt, tools array, and messages? (The proxy assumes each component can be individually under threshold but still trigger when combined.)
- Are there performance implications of the 7-layer processing on high-throughput workloads? (The proxy reads the credentials file fresh on each request — does this cause disk I/O bottlenecks?)

## Relationships

- RELATES TO: [[claude-code|claude-code]]

## Backlinks

[[claude-code|claude-code]]
