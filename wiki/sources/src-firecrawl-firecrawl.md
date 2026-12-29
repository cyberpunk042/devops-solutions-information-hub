---
title: "Synthesis — Firecrawl (firecrawl/firecrawl): Web Data API for AI Agents"
aliases:
  - "Synthesis — Firecrawl web scraping API"
  - "Firecrawl self-hosting architecture"
type: source-synthesis
domain: tools-and-platforms
status: synthesized
confidence: high
maturity: seed
created: 2026-12-29
updated: 2026-12-29
sources:
  - id: github-firecrawl-firecrawl
    type: documentation
    title: "firecrawl/firecrawl — GitHub repository (README + 30 key files: CLAUDE.md, CONTRIBUTING, SELF_HOST, blog posts, docker-compose, Helm charts)"
    author: firecrawl (Mendable)
    url: https://github.com/firecrawl/firecrawl
    file: raw/articles/firecrawlfirecrawl.md
    ingested: 2026-04-24
tags:
  - firecrawl
  - web-scraping
  - llm-data-pipeline
  - agent-tools
  - self-hosting
  - web-search
relationships:
  - verb: RELATES TO
    targets:
      - "[[src-effective-harnesses-for-long-running-agents-anthropic|Synthesis — Effective harnesses for long-running agents — Anthropic Engineering]]"
---
# Synthesis — Firecrawl: Power AI Agents with Clean Web Data

## Summary

Firecrawl (by Mendable) is an open-source (AGPL-3.0, SDKs MIT) API that turns the web into LLM-ready data: it searches, scrapes, crawls, and interacts with websites at scale, and is also offered as a hosted service at firecrawl.dev. The v2 platform exposes core endpoints — **Search** (web search returning full page content per result), **Scrape** (any URL → clean markdown, HTML, screenshots, or structured JSON), and **Interact** (scrape then drive the page via AI prompts or code) — plus higher-level endpoints: **Agent** (describe what you need in natural language; no URLs required; evolved from /extract; supports JSON-schema structured output and spark-1-mini / spark-1-pro model tiers), **Crawl** (whole-site scrape as an async job), **Map** (instant URL discovery, optionally relevance-searched), and **Batch Scrape** (thousands of URLs asynchronously). SDKs exist for Python, Node.js, Java, Elixir, Rust, and a community Go SDK; SDKs auto-poll async jobs. Agent connectivity is first-class: a one-command Skill install (`npx -y firecrawl-cli@latest init --all --browser`) for Claude Code / OpenCode-style agents, and an MCP server (`firecrawl-mcp`). Marketing claims: 96% web coverage including JS-heavy pages, P95 latency 3.4s, and LLM-ready output that reduces token spend. The repo also documents a full self-host path (Docker Compose / Kubernetes Helm) with a Redis + RabbitMQ + PostgreSQL (nuq-postgres) + Playwright-service architecture.

## Key Insights

- **Product architecture — three core verbs plus automation layers.** The v2 surface is deliberately small: search / scrape / interact are the primitives; agent, crawl, map, and batch-scrape are convenience layers over them. The `/agent` endpoint (evolution of `/extract`) removes the need to know URLs upfront — the agent searches, navigates, and returns data or schema-conformant JSON, with `spark-1-pro` recommended for cross-site comparison, auth-walled sites, or accuracy-critical research and `spark-1-mini` (default, ~60% cheaper) for most tasks.
- **Agent-native distribution.** Firecrawl meets agents where they run: an MCP server, a CLI Skill installable into coding agents with one command, and even an "agent onboarding" SKILL.md fetched by an AI agent to sign up the user and obtain an API key. This is a pattern worth noting for any tool wanting to be agent-distributed rather than human-installed.
- **Self-hosting is real but has a capability gap.** Self-hosted Firecrawl (docker compose: API server, Redis, RabbitMQ, nuq-postgres queue DB, and a resource-capped Playwright service; Helm charts for Kubernetes) does NOT get **Fire-engine** — the proprietary engine handling IP blocks, bot detection, stealth TLS clients, and rotating proxies. Self-hosters fall back to fetch / Playwright engines and manual configuration. Security guidance: strong Postgres credentials, DB port kept internal, strong `BULL_AUTH_KEY` for the queue admin UI. Resource guardrails exist (MAX_CPU/MAX_RAM thresholds cause workers to reject new jobs).
- **Engine-forcing mechanism.** For operators who need it, `FORCED_ENGINE_DOMAINS` maps domain patterns (exact, wildcard, fallback lists) to specific engines (`fire-engine;chrome-cdp`, `fire-engine;tlsclient;stealth`, `playwright`, `fetch`, `pdf`, `document`), bypassing the default engine waterfall. Useful precedent for per-domain tool selection in scraping fleets.
- **Scrape pipeline design (scrapeURL README).** A fallback-engine waterfall: build a fallback list → try each engine → on failure try the next → NoEnginesLeftError at exhaustion. PDFs go straight to markdown via LlamaParse; DOCX to HTML via mammoth; LLM-extract uses OpenAI JSON Schema (making schema failures rare). The mock test fixtures show the fire-engine job lifecycle (prioritized → active → completed with CDP job polling).
- **Feature history worth keeping.** Launch Week III (Apr 2025) shipped: **Change Tracking** (per-scrape changeStatus new/same/changed/removed, git-diff mode free, JSON-schema comparison mode at 5 credits/page, whitespace- and order-resilient, iframe URLs ignored to avoid captcha false-positives), **FIRE-1** (the web action agent that clicks/fills/navigates inside a scrape — the precursor to today's Interact endpoint), **/extract v2** (FIRE-1-driven multi-page extraction with schema), llmstxt.new (URL → clean llms.txt), MCP SSE support, and 20+ integrations (Discord bot, Make, n8n, Langflow, LlamaIndex, Dify). The /search endpoint (Jun 2025) merged discovery + scraping in one call; /llmstxt and /deep-research alpha endpoints were sunset.
- **Open Researcher — orchestration-lite result.** Firecrawl's own research agent (open source, github.com/firecrawl/open-researcher) uses Anthropic's interleaved thinking instead of a predefined workflow/state machine: the model reasons between tool calls, self-corrects ("results are from 2023, add the year"), and needs no orchestration layer. Their conclusion: thinking-based agents handle unpredictable research tasks; traditional orchestration still wins for predictable high-volume jobs. This mirrors the sovereign-host agentic-loop design (reason → [[tool:…]] → observation → reason).
- **Business/positioning facts.** $14.5M Series A (Aug 2025, Nexus Venture Partners; YC expanding; Zapier and Shopify's CEO among investors); 350k+ developers, 48k+ GitHub stars at that time; 15x growth year-over-year. Stated roadmap: global Fire-engine scaling for sub-second responses, smarter extraction/change monitoring, and a publisher-compensation model for AI content use. They claim Fire-engine delivers 33% faster speeds and 40% higher success rates than alternatives.
- **Operator relevance (sovereign/local tier).** Firecrawl is a candidate self-hostable web-data layer for local agents, but note the trade-off: without Fire-engine, anti-bot-heavy sites will fail. For a sovereign stack, pair it with a local model for the LLM-extract path (the self-host .env supports `OPENAI_BASE_URL` + `OLLAMA_BASE_URL`, so extraction can run against local inference). Also note the AGPL license — fine for internal use, relevant for any redistribution.

## Relationships

- RELATES TO: [[src-effective-harnesses-for-long-running-agents-anthropic|Synthesis — Effective harnesses for long-running agents — Anthropic Engineering]] — Firecrawl's Open Researcher is a concrete case of harness-side design (interleaved thinking + tool loop) replacing hand-built orchestration, the same principle long-running-agent harnesses follow.
- SITS_WITH: web-data / agent-tooling material in tools-and-platforms; self-hosting and engine-forcing detail also relevant to infrastructure and ai-agents domains.

## Backlinks

[[src-effective-harnesses-for-long-running-agents-anthropic|Synthesis — Effective harnesses for long-running agents — Anthropic Engineering]]
