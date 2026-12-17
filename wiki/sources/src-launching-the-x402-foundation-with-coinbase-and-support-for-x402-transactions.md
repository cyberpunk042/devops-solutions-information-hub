---
title: Launching the x402 Foundation with Coinbase, and support for x402 transactions
type: source-synthesis
domain: tools-integration
status: active
confidence: high
created: '2025-09-23'
updated: '2026-12-09'
sources:
  - id: cloudflare-x402-2025-09-23
    type: article
    url: https://blog.cloudflare.com/x402/
    title: Launching the x402 Foundation with Coinbase, and support for x402 transactions
    author: Will Allen, Cam Whiteside, Rohin Lohe, Steve James
    ingested: '2026-05-06'
tags:
  - cloudflare
  - coinbase
  - x402
  - payments
  - agents
  - mcp
  - http-402
  - deferred-payment
  - machine-to-machine
---

# Launching the x402 Foundation with Coinbase, and support for x402 transactions

**Source:** [Cloudflare Blog, 2025-09-23](https://blog.cloudflare.com/x402/)

This article announces Cloudflare's partnership with Coinbase to create the x402 Foundation and outlines the x402 protocol for machine-to-machine web payments.

## Summary

Cloudflare and Coinbase are establishing the x402 Foundation to advance adoption of the x402 protocol—an updated framework enabling clients and services to exchange value on the web using a common language. Simultaneously, Cloudflare is shipping features that let developers use x402 in the Agents SDK and MCP integrations, plus proposing a deferred payment scheme for agentic use cases.

## Key Insights

- **HTTP 402 standardization gap:** Every day, Cloudflare servers issue over a billion HTTP 402 responses to bots attempting gated content access, but these responses "too often go unheard" due to lack of standardization in how payment requests are formatted and handled.
- **Machine-to-machine payments:** The x402 protocol enables programmatic transactions between digital services without accounts, subscriptions, or API keys—critical for autonomous agents and crawlers.
- **Deferred settlement proposal:** Cloudflare proposes a deferred payment scheme that decouples cryptographic handshake from payment settlement, enabling batch or subscription-based billing for agentic use cases like pay-per-crawl.
- **Agents SDK and MCP integration:** Cloudflare provides live tooling in the Agents SDK and MCP servers to pay for tools via x402, demonstrated in the x402 playground.
- **Foundation establishment:** The x402 Foundation will be formed to encourage widespread adoption of the protocol; Cloudflare encourages community contributions to the protocol repository.

## Relationships

### Related protocols and standards
- [[x402 protocol]] — The core payment protocol specification authored by Coinbase

### Related tools and platforms
- [[agents sdk]] — Cloudflare's SDK for building agents that can execute x402 payments
- [[model context protocol]] — MCP servers can expose paid tools consumable via x402

### Related concepts
- [[machine-to-machine payments]] — The broader category of automated web payments that x402 enables
- [[deferred payment scheme]] — The Cloudflare proposal for settling agentic payments without per-request overhead

### Related pages in this wiki
- [[cloudflare]] — Overview of Cloudflare's developer platform and services

---

*Synthesized from Cloudflare blog post by research agent, 2026-12-09.*
