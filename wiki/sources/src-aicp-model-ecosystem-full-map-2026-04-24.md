---
title: "Source — AICP Model Ecosystem Map (2026-04-24)"
type: source-synthesis
domain: aicp
status: synthesized
confidence: high
maturity: seed
created: 2026-04-24
updated: 2026-12-04
sources:
  - id: aicp-model-ecosystem-full-map-2026-04-24
    type: documentation
    file: raw/articles/aicp-model-ecosystem-full-map-2026-04-24.md
    description: "Comprehensive pricing and selection guide for cloud LLM providers (Anthropic, OpenAI, Google, Z-AI, DeepSeek, Qwen, Mistral, Nvidia) plus Ollama Cloud, with verified prices fetched live on 2026-04-24."
    author: operator
    published: 2026-04-24
    ingested: 2026-04-23
tags:
  - aicp
  - model-selection
  - cloud-inference
  - cost-optimization
  - pricing-analysis
  - 2026
  - operator-documentation
---

# Source — AICP Model Ecosystem Map (2026-04-24)

## Summary

A comprehensive, operator-maintained pricing and selection guide for cloud LLM providers and services, verified live on 2026-04-24. It covers Anthropic subscriptions and API, OpenRouter (Moonshot, OpenAI, Google, Z-AI, DeepSeek, Qwen, Mistral, Nvidia), and Ollama Cloud—including their pricing structures, model catalogs, session caps, and usage recommendations. This document supersedes earlier versions that contained hallucinated prices and is explicitly marked with corrections where previous estimates were significantly off (e.g., GPT-5 was 5× more expensive than claimed, Claude Opus 4.7 is 3× cheaper than previously recorded).

The guide is structured as a cost-comparison matrix across volume tiers (10M, 50M, and 100M+ output tokens/month), with clear recommendations for different operational profiles (personal/AICP/research, active fleet, heavy swarm/production). It also documents unverified estimates and clearly marks them as such.

## Key Insights

### 1. Pricing corrections are substantial and affect architecture decisions

- **GPT-5**: $1.25/$10 per M tokens (not $10/$50 as previously estimated) — 5× cheaper than earlier claims.
- **Claude Opus 4.7**: $5/$25 per M tokens (not $15/$75) — 3× cheaper than older records.
- **Ollama Cloud Max**: $100 USD/mo = $137 CAD/mo (not $200/$275 CAD) — cheaper than documented previously.

### 2. "Unlimited" usage is a misleading framing

Ollama Cloud Pro and Max have elastic session caps (reset every 5 hours) and weekly caps (reset every 7 days). The service is described as "light / day-to-day / heavy sustained" rather than unlimited, and heavy abuse triggers throttling.

### 3. Model catalog discrepancies

The operator's earlier documentation claimed Ollama Cloud Max included "DeepSeek R1, Llama 4 405B, K2.6-Max." The actual catalog (verified 2026-04-24) contains ~20 models including kimi-k2.6, deepseek-v4-flash, glm-5.1, qwen3.6, and nemotron-3-super, but NOT those specific models.

### 4. Hardware-tier projections are estimates, not measurements

Local model throughput (tok/s) on Tier 1/2/3 hardware is extrapolated from theoretical bandwidth ceilings and community benchmarks, not empirically measured on target hardware. Expected ranges are ±20% and should be treated as order-of-magnitude guidance.

### 5. Cost-volume profiles map to service tiers

| Volume Tier | Best Flat Rate | Best Pay-Per-Token | Hybrid Recommendation |
|-------------|----------------|--------------------|----------------------|
| ~15M/mo | Ollama Cloud Pro ($27 CAD) | OpenRouter K2.6 (~$40-50 CAD) | Pro + K2.6 overflow |
| ~50M/mo | Anthropic Max 20x ($275 CAD) OR Ollama Cloud Max ($137 CAD) | OpenRouter K2.6 ($319 CAD) | Ollama Max + OR overflow |
| 100M+/mo | Anthropic Max 20x ($275 CAD) | Ollama Cloud Max ($137 CAD) if caps permit | Ollama Max + Tier 2 local hardware (~$575 CAD total) |

## Source Reference

> [!info] Source card
>
> | Field | Value |
> |-------|-------|
> | **Title** | MODEL-ECOSYSTEM-FULL-MAP-2026-04-24 |
> | **Author** | operator |
> | **Type** | Documentation |
> | **File** | raw/articles/aicp-model-ecosystem-full-map-2026-04-24.md |
> | **Published** | 2026-04-24 |
> | **Ingested** | 2026-04-23 |
> | **Verified Sources** | OpenRouter API, ollama.com/turbo, operator messages |

## Verified Pricing Summary (CAD, 2026-04-24)

### Anthropic

| Plan | USD/mo | CAD/mo | Notes |
|------|--------|--------|-------|
| Free | $0 | $0 | Limited daily usage |
| Pro | $20 | $27 | Standard regular use |
| Max 5x | $100 | $137 | 5× Pro capacity per session |
| Max 20x | $200 | $275 | 20× Pro capacity per session |

| Model | In/Out per M tokens (CAD) | Context |
|-------|---------------------------|---------|
| Opus 4.7 | $6.85 / $34.25 | 1M |
| Opus 4.6 | $6.85 / $34.25 | 1M |
| Sonnet 4.6 | $4.11 / $20.55 | 1M |
| Haiku 4.5 | $1.37 / $6.85 | 200K |

### OpenRouter ( Representative Models )

| Provider | Model | In/Out per M tokens (USD) | Context |
|----------|-------|---------------------------|---------|
| Moonshot | kimi-k2.6 | $0.745 / $4.655 | 256K |
| OpenAI | gpt-5 | $1.25 / $10 | 400K |
| Google | gemini-3.1-pro-preview | $2 / $12 | 1.05M |
| Z-AI | glm-4.7 | $0.38 / $1.74 | 203K |
| DeepSeek | deepseek-chat-v3.1 | $0.15 / $0.75 | 32K |
| Qwen | qwen3.6-plus | $0.325 / $1.95 | 1M |

### Ollama Cloud

| Plan | USD/mo | CAD/mo | Concurrent models | Notes |
|------|--------|--------|-------------------|-------|
| Free | $0 | $0 | — | "Light" usage |
| Pro | $20 | $27 | 3 | 50× more than Free |
| Max | $100 | $137 | 10 | 5× more than Pro |

**Session caps**: Reset every 5 hours; weekly caps reset every 7 days.

## Cost Projections (CAD) by Volume

### 10M output tokens/month (moderate-heavy dev use)

| Path | CAD/mo |
|------|--------|
| Nemotron-nano:free + Qwen3-flash | $5–10 |
| Ollama Cloud Pro + OpenRouter K2.6 | $40–50 |
| Claude Opus 4.7 (via OR) | $342 |

### 50M output tokens/month (active fleet)

| Path | CAD/mo |
|------|--------|
| Anthropic Max 20x | $275 |
| Ollama Cloud Max | $137 |
| OpenRouter K2.6 | $319 |

### 100M+ output tokens/month (heavy swarm/production)

| Path | CAD/mo |
|------|--------|
| Anthropic Max 20x | $275 (session limits may apply) |
| Ollama Cloud Max + Tier 2 local hardware | ~$575 |

## Recommendations by Profile

### Personal / AICP / Research (~15M/mo)

- **Cheapest viable**: Nemotron-nano:free + Qwen3-flash ≈ $5–10 CAD/mo (quality sacrificed)
- **Quality/cost balance**: Ollama Cloud Pro ($27) + OpenRouter K2.6 overflow ≈ $40–50 CAD/mo
- **Anthropic alternative**: Max 5x subscription ($137 CAD/mo)

### Active Fleet (~50M/mo)

- **Best flat rate**: Anthropic Max 20x ($275 CAD) OR Ollama Cloud Max ($137 CAD)
- **Best pay-per-token**: OpenRouter K2.6 ($319 CAD)
- **Best combo**: Ollama Cloud Max ($137) + OpenRouter overflow ($40–60 CAD)

### Heavy Swarm / Production (100M+/mo)

- Ollama Cloud Max ($137 CAD) if weekly caps permit
- Anthropic Max 20x ($275 CAD) if Claude ecosystem preferred and session limits acceptable
- At this scale, Tier 2 local hardware (~$440 CAD/mo amortized) becomes economically rational
- Hybrid: Ollama Cloud Max + Tier 2 local hardware ≈ $575 CAD/mo total

## Relationships

- FEEDS INTO: [[aicp|AICP]]
- FEEDS INTO: [[model-selection|Decision — Model Selection]]
- FEEDS INTO: [[cloud-inference|Decision — Cloud Inference]]
- RELATES TO: [[aicp-hardware-build-scenarios-2026-04-24|AICP Hardware Build Scenarios (2026-04-24)]]
- RELATES TO: [[aicp-cloud-spend-scenarios-2026-04-24|AICP Cloud Spend Scenarios (2026-04-24)]]
- RELATES TO: [[model-local-ai|Model — Local AI ($0 Target)]]

## Open Questions

- Has the ecosystem's AICP deployment tracked model version deprecations against the "Guaranteed Lifespan" criteria (Q15) documented in the 27-question LLM selection framework?
- Are the session and weekly caps for Ollama Cloud Pro/Max documented for operator planning, or are they observed empirically?
- For the Tier 1/2/3 hardware tok/s projections, has any empirical benchmarking been conducted on target hardware to validate or refine the ±20% error margins?

## Backlinks

[[aicp|AICP]]
[[Decision — Model Selection]]
[[Decision — Cloud Inference]]
[[AICP Hardware Build Scenarios (2026-04-24)]]
[[AICP Cloud Spend Scenarios (2026-04-24)]]
[[model-local-ai|Model — Local AI ($0 Target)]]
