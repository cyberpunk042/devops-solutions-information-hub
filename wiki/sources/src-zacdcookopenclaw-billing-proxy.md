---
title: "Reference — OpenClaw Subscription Billing Proxy"
aliases:
  - "OpenClaw Billing Proxy"
  - "zacdcook/openclaw-billing-proxy"
type: reference
domain: integration
status: synthesized
confidence: high
maturity: seed
created: 2026-04-14
updated: 2026-12-06
sources:
  - id: zacdcookopenclaw-billing-proxy
    type: documentation
    url: https://github.com/zacdcook/openclaw-billing-proxy
    file: raw/articles/zacdcookopenclaw-billing-proxy.md
    description: "Transparent HTTP middleman that routes OpenClaw API requests through Claude Code's subscription billing channel, defeating Anthropic's multi-layer detection."
    ingested: 2026-04-14
    author: zacdcook
tags:
  - anthropic
  - billing
  - integration
  - openclaw
  - proxy
  - subscription
---

# Reference — OpenClaw Subscription Billing Proxy

## Summary

The OpenClaw Subscription Billing Proxy is a **transparent HTTP middleman** that routes OpenClaw API requests through Claude Code's subscription billing channel instead of Extra Usage billing. After Anthropic revoked subscription billing for third-party tools on April 4, 2026, OpenClaw requests were being billed to Extra Usage. This proxy injects Claude Code's billing identifier into requests, replacing OpenClaw's auth token with Claude Code OAuth credentials.

The proxy performs 7-layer bidirectional request/response processing:
- **Outbound**: Billing header injection, token swap, string sanitization, tool name bypass (29 tools to PascalCase), system template bypass (~28K config stripped), description stripping, property renaming
- **Inbound**: Full reverse mapping restores original tool names, property names, file paths, and identifiers

This ensures Anthropic sees a Claude Code session while OpenClaw sees its original tool ecosystem.

## Relationships

[[Anthropic tool-name fingerprinting]] - Layer 3 detection mechanism
[[Anthropic system prompt template matching]] - Layer 4 detection mechanism
[[Anthropic four-layer detection]] - Complete detection architecture

---

*Synthesized from raw source `zacdcookopenclaw-billing-proxy.md` on 2026-12-06 by the devops-solutions-information-hub pipeline.*
