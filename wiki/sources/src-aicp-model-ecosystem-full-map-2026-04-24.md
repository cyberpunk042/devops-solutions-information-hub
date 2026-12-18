---
title: "Synthesis — AICP Model Ecosystem Full Map (2026-04-24): Verified Provider Pricing, Corrected Hallucinations, and the Real Cost of Every Access Tier"
aliases:
  - "Synthesis — AICP Model Ecosystem Full Map"
  - "AICP Model Ecosystem Full Map — 2026-04-24"
type: source-synthesis
domain: ai-infrastructure
status: synthesized
confidence: high
maturity: seed
created: 2026-12-18
updated: 2026-12-18
sources:
  - id: aicp-model-ecosystem-full-map-2026-04-24
    type: documentation
    file: raw/articles/aicp-model-ecosystem-full-map-2026-04-24.md
    ingested: 2026-04-23
    url: "devops-expert-local-ai:docs/MODEL-ECOSYSTEM-FULL-MAP-2026-04-24.md"
    description: "Verified-price full map of the model ecosystem from the AICP operator analysis of 2026-04-24: Anthropic subscription tiers and API pricing, OpenRouter's 350+ model catalog (Moonshot, OpenAI, Google, Z-AI, DeepSeek, Qwen, Mistral, Nvidia), Ollama Cloud plans/caps/catalog, a corrected per-output-token cost ranking, spend projections at 10M/50M/100M output tokens per month, and corrections to the earlier version of the doc that contained hallucinated prices. CAD = USD × 1.37 throughout."
tags:
  - aicp
  - model-pricing
  - openrouter
  - ollama-cloud
  - anthropic
  - kimi-k2-6
  - gpt-5
  - qwen
  - glm
  - cost-analysis
  - token-economics
  - ai-infrastructure
  - budget-planning
relationships:
  - verb: COMPARES TO
    targets:
      - Kimi K2.6 Access Paths — OpenRouter vs Ollama Cloud vs Local KTransformers
  - verb: RELATES TO
    targets:
      - Synthesis — AICP Cloud Spend Scenarios (2026-04-24): K2.6 Access-Path Economics, Smart-Routing Scenarios, 92% Reduction vs Prior Baseline
      - Synthesis — AICP Hardware Build Scenarios — Local K2.6 Inference Platforms
  - verb: BUILDS ON
    targets:
      - Synthesis — AICP Cloud Spend Scenarios (2026-04-24): K2.6 Access-Path Economics, Smart-Routing Scenarios, 92% Reduction vs Prior Baseline
---

# Synthesis — AICP Model Ecosystem Full Map (2026-04-24): Verified Provider Pricing, Corrected Hallucinations, and the Real Cost of Every Access Tier

> [!info] Source Reference
>
> | Attribute | Value |
> |-----------|-------|
> | Title | MODEL-ECOSYSTEM-FULL-MAP-2026-04-24 |
> | Project | AICP (AI Cloud Platform), operator stack `devops-expert-local-ai` |
> | Date | 2026-04-24 (prices fetched live that day) |
> | Type | Documentation — pricing reference, SUPERSEDES an earlier hallucinated-price version |
> | Currency rule | CAD = USD × 1.37; labeled CAD prices are post-conversion |
> | Verified from | Operator messages, OpenRouter `/api/v1/models`, `ollama.com/turbo`; anything unverified is explicitly marked estimate |
> | Companions | HARDWARE-BUILD-SCENARIOS, CLOUD-SPEND-SCENARIOS, SCALING-PROJECTION-5YR, SESSION-HANDOFF (all 2026-04-24) |

## Summary

This document is the AICP project's **verified pricing baseline for the entire model ecosystem** — every provider, model, and access path the operator actually uses — compiled on 2026-04-24 from live fetches and operator-confirmed messages, with all prior unverified numbers explicitly quarantined. Its defining feature is honesty about provenance: it **supersedes an earlier version whose prices were partly hallucinated**, and it catalogs the corrections (Anthropic Opus is $5/$25 per M, not $15/$75; GPT-5 is $1.25/$10, not $10/$50; Ollama Cloud Max is $100 USD/mo with elastic caps, not $200 "unlimited"). It then maps 350+ OpenRouter models across eight provider families, Ollama Cloud's ~20-model catalog and its 5-hour-session / 7-day-weekly caps, a corrected cheapest-to-deepest cost-per-1M-output ranking from free tiers up to $205 CAD, spend projections at 10M/50M/100M output tokens per month, and concrete recommendations per volume profile — including that at 100M+ tokens/mo local hardware becomes economically rational and that the operator's old ~$540 CAD/mo baseline maps to roughly half that under current pricing.

---

## What Makes This Doc Trustworthy: The Verification Discipline

Every price in the doc carries a provenance label. The verified sources are:

- **Anthropic subscriptions** — operator message, 2026-04-24
- **OpenRouter catalog/pricing** — live fetch of `https://openrouter.ai/api/v1/models`, 2026-04-24 (350+ models at fetch time; free tiers exist but are rate-limited)
- **Ollama Cloud pricing + catalog** — live fetch of `ollama.com/turbo` and `ollama.com/search?o=cloud`, 2026-04-24
- **Anthropic API pricing** — inferred from OpenRouter's listing (OpenRouter publishes provider original rates with a small markup)

Explicitly **not** verified by live fetch (marked as such in the doc):

- Moonshot direct platform pricing (treat OpenRouter K2.6 prices as an upper bound minus OpenRouter's ~5% fee)
- Exact quantitative session/weekly limits of Ollama Cloud Pro/Max (described qualitatively only)
- Local tok/s projections for Tier 1/2/3 hardware (memory-bandwidth extrapolations, "could be 20% off in either direction"); only K2.6 Q2 at 0.3 tok/s via llama.cpp `-ngl 0` was measured that day

> [!tip] The doc's core methodological insight
>
> A pricing reference is only as good as its provenance labels. The earlier version of this same document mixed hallucinated prices with real ones and produced wrong planning math; the fix was not better recall but **per-number source labeling with an explicit "unverified/estimate" tier**. That discipline — verified vs estimated vs superseded — is what makes the numbers usable for spend decisions.

---

## The Correction Ledger (earlier doc → verified reality)

| Claim (earlier, hallucinated) | Verified fact (2026-04-24) | Impact |
|---|---|---|
| Claude Opus 4.6 API = $15/$75 per M | **$5/$25** (Opus 4.6 and 4.7) — $15/$75 was old Opus 4.1 pricing | Anthropic API is **3× cheaper** than assumed; major error in earlier math |
| GPT-5 = $10/$50 per M | **$1.25/$10** | GPT-5 is **5× cheaper** than claimed |
| Ollama Cloud Max = $200 USD / $275 CAD, "unlimited" | **$100 USD / $137 CAD**, with 5-hour session and 7-day weekly elastic caps | Cheaper than claimed but NOT unlimited — "unlimited" framing was misleading |
| K2.6 = $0.80/$3.50 on OpenRouter | **$0.745/$4.655** | Close, slightly off — output side materially higher |
| Ollama Cloud Max includes DeepSeek R1, Llama 4 405B, "K2.6-Max" | **None verified on the current cloud catalog** | Ollama Cloud's catalog is narrower than claimed (~20 models) |

---

## Anthropic: Subscriptions and API

### Subscriptions (operator-verified)

| Plan | USD/mo | CAD/mo | USD annual | What's included |
|---|---|---|---|---|
| Free | $0 | $0 | — | Limited daily usage |
| Pro | $20 | $27 | $200/yr | Standard regular use |
| Max 5x | $100 | $137 | — | 5× Pro capacity per session |
| Max 20x | $200 | $275 | — | 20× Pro capacity per session |

### API pricing per 1M tokens (USD; CAD = ×1.37)

| Model | In | Out | Context |
|---|---|---|---|
| Claude Opus 4.7 / 4.6 | $5 | $25 | 1M |
| Claude Opus 4.6-fast (premium mode) | $30 | $150 | 1M |
| Claude Opus 4.5 | $5 | $25 | 200K |
| Claude Opus 4.1 (old) | $15 | $75 | 200K |
| Claude Sonnet 4.6 / 4.5 | $3 | $15 | 1M |
| Claude Haiku 4.5 | $1 | $5 | 200K |

---

## OpenRouter Catalog (representative, per 1M tokens USD)

Eight provider families captured at the 2026-04-24 fetch:

- **Moonshot (Kimi)**: kimi-k2.6 $0.745/$4.655 (256K); kimi-k2-thinking $0.60/$2.50; kimi-k2.5 $0.44/$2.00
- **OpenAI (GPT)**: gpt-5 and gpt-5.1 (incl. codex variants) $1.25/$10; gpt-5-mini $0.25/$2; gpt-5-nano $0.05/$0.40; gpt-5.2 $1.75/$14; gpt-5.4 $2.50/$15 with 1.05M context; gpt-5-pro $15/$120; gpt-5.4-pro $30/$180 — all 400K context except gpt-5.4/-pro at 1.05M
- **Google (Gemini)**: gemini-3.1-pro-preview $2/$12 (1.05M); gemini-3.1-flash-lite $0.25/$1.50; gemini-3-flash $0.50/$3; flash-image $0.50/$3 (65K)
- **Z-AI (GLM)**: glm-4.7 $0.38/$1.74 (203K); glm-4.7-flash $0.06/$0.40; glm-4.6/4.5/4.5v in the $0.30–0.60 range; glm-4.5-air:free
- **DeepSeek**: deepseek-chat-v3.1 $0.15/$0.75 (32K)
- **Qwen**: qwen3.6-plus $0.325/$1.95 (1M); qwen3.5 family from $0.065/$0.26 (flash) to $0.39/$2.34 (397b-a17b); qwen3-max-thinking $0.78/$3.90; qwen3-coder-next $0.14/$0.80
- **Mistral**: mistral-large-2512 $0.50/$1.50; mistral-small $0.15/$0.60; ministral-8b/14b $0.15–0.20; devstral-2512 $0.40/$2
- **Nvidia (Nemotron)**: nemotron-3-super-120b $0.09/$0.45; nemotron-3-nano-30b $0.05/$0.20 — both with `:free` tiers

---

## Ollama Cloud: Plans, Caps, and the Real Catalog

### Plans (verified from ollama.com/turbo)

| Plan | USD/mo | CAD/mo | USD annual | Concurrent models | Usage vs Free |
|---|---|---|---|---|---|
| Free | $0 | $0 | — | — | "Light" |
| Pro | $20 | $27 | $200 | 3 at a time | 50× Free |
| Max | $100 | $137 | — | 10 at a time | 5× Pro |

> [!warning] "Unlimited" is misleading
>
> Ollama Cloud session limits reset every **5 hours** and weekly limits every **7 days**; Ollama itself describes usage tiers as "light / day-to-day / heavy sustained" rather than unlimited. The flat-rate framing hides elastic caps that throttle heavy sustained use — directly relevant to fleet/swarm workloads.

### Catalog reality check

Available on Ollama Cloud (verified subset): kimi-k2.6, deepseek-v4-flash, glm-4.7-flash, glm-5.1, glm-ocr, qwen3-coder-next, qwen3-next, qwen3.5, qwen3.6, nemotron-3-super, nemotron-cascade-2, minimax-m2.7, ministral-3, lfm2/lfm2.5-thinking, gemma4, medgemma/1.5, devstral-small-2, translategemma.

**NOT available**: any Claude (Anthropic proprietary), any GPT (OpenAI proprietary), Gemini, Llama 4 405B, DeepSeek R1.

Quality note from Ollama's FAQ: Ollama Cloud serves **native provider weights** (potentially in accelerated formats like NVFP4 on Blackwell/Vera Rubin hardware), not custom quantizations — so quality matches provider-issued models.

---

## Corrected Cost Ranking and Spend Projections

### Cost per 1M output tokens (CAD, cheapest → deepest)

Free tiers ($0) → qwen3.5-9b ($0.21) → ministral-8b ($0.21) → nemotron-3-nano ($0.27) → qwen3.5-flash ($0.36, 1M ctx) → glm-4.7-flash ($0.55) → mistral-small ($0.82) → deepseek-chat-v3.1 ($1.03) → gemini-3.1-flash-lite ($2.06) → glm-4.7 ($2.38) → kimi-k2.5 ($2.74) → kimi-k2-thinking ($3.43) → **kimi-k2.6 ($6.38)** → claude-haiku-4.5 ($6.85) → gpt-5 ($13.70) → gemini-3.1-pro ($16.44) → gpt-5.4 / claude-sonnet-4.6 ($20.55) → **claude-opus-4.7 ($34.25)** → gpt-5-pro ($164.40) → claude-opus-4.6-fast ($205.50).

### Monthly spend scenarios (CAD)

| Volume | Cheapest sensible | Notable alternatives |
|---|---|---|
| **10M/mo** (moderate-heavy dev) | Nemotron-nano + Qwen3-flash ≈ $5–10 | K2.6 via OR $64; K2.6 via Ollama Pro $27; Opus 4.7 via OR $342; Anthropic Pro $27 flat (session-capped); Max 5x $137 flat |
| **50M/mo** (heavy fleet) | GLM-4.7 via OR $119 | K2.6 via OR $319; Ollama Max $137 (10 concurrent, 5× Pro); Sonnet 4.6 via OR $1,028; Opus 4.7 via OR $1,713; Max 20x $275 |
| **100M/mo** (swarm / production) | Ollama Max $137 if within weekly caps | K2.6 via OR $638; Opus 4.7 via OR $3,425; GPT-5 via OR $1,370; **local Tier 2 hardware ~$440/mo amortized becomes competitive** |

### Recommendations per profile

- **~15M/mo (AICP + light fleet)**: Ollama Cloud Pro ($27) for most volume + OpenRouter K2.6 for specific tasks ≈ $40–50 CAD; or Anthropic Max 5x ($137) for the Claude ecosystem.
- **50M/mo (active fleet)**: best flat rate = Anthropic Max 20x ($275) or Ollama Max ($137); best combo = Ollama Max + OpenRouter overflow ($40–60).
- **100M+/mo (heavy swarm)**: Ollama Max or Max 20x if caps allow; at this volume **local hardware starts being economically rational** — a Tier 2 + Ollama Max combo lands around $575/mo total.

### Mapping the old $540 CAD/mo baseline

The operator's prior ~$540 CAD/mo (~$395 USD) spend almost certainly reflects pre-2026 Anthropic pricing or a Max 20x + API mix. Under current pricing: Max 20x alone is ~$275 CAD (same capacity for about half), or Max 5x ($137) + OpenRouter overflow. Direct API at Opus 4.7 pricing would buy only ~15.8M output tokens for that money — light-moderate volume.

---

## Key Insights

1. **The hallucination ledger is the most valuable section.** Correcting Opus (3× cheaper), GPT-5 (5× cheaper), and Ollama Max ($100 not $200, capped not unlimited) invalidates any spend plan built on the earlier doc — the corrections, not the tables, are what protect future decisions.
2. **Ollama Cloud's caps are the hidden variable in flat-rate math.** 5-hour session and 7-day weekly resets mean fleet/swarm throughput claims ("unlimited") must be validated against measured usage before routing volume there.
3. **The verified cheapest frontier-adjacent option is K2.6-adjacent**: kimi-k2.6 at $6.38 CAD/1M output sits between the cheap Chinese tier and the Western frontier tier ($13.70–34.25), and Ollama Pro at $27 flat covers moderate K2.6 volume entirely.
4. **Sovereignty fallback is nearly free**: local K2.6 Q2 costs electricity only, but at a measured 0.3 tok/s it is a fallback tier, not a daily driver — consistent with the hardware build scenarios companion doc.
5. **Provenance labeling generalizes beyond pricing**: the verified/estimated/superseded taxonomy is a reusable pattern for any reference document that will drive budget decisions.

---

## Open Questions

> [!question] Carried-forward unknowns (Requires: measurement or live fetch)
>
> - What are Ollama Cloud Pro/Max's actual quantitative session and weekly token limits? The doc only has Ollama's qualitative "light / day-to-day / heavy sustained" framing. (Requires: sustained-use telemetry on a real account.)
> - Do Tier 1/2/3 hardware tok/s projections hold? They are bandwidth extrapolations, ±20%, unmeasured. (Requires: benchmarks on the actual hardware tiers.)
> - Does Moonshot direct pricing undercut OpenRouter's K2.6 pass-through by the ~5% markup? (Requires: platform.moonshot.ai fetch.)

---

## Relationships

- COMPARES TO: [[kimi-k2-6-access-paths-openrouter-ollama-cloud-local|Kimi K2.6 Access Paths — OpenRouter vs Ollama Cloud vs Local KTransformers]] — the comparison page's per-path economics are priced from this map's verified tables
- RELATES TO: [[src-aicp-cloud-spend-scenarios-2026-04-24|Synthesis — AICP Cloud Spend Scenarios]] — companion doc; the spend scenarios' breakeven math assumes this map's prices
- RELATES TO: [[src-aicp-hardware-build-scenarios-2026-04-24|Synthesis — AICP Hardware Build Scenarios]] — companion doc; the 100M+/mo "local becomes rational" conclusion points there for TCO
- BUILDS ON: [[src-aicp-cloud-spend-scenarios-2026-04-24|Synthesis — AICP Cloud Spend Scenarios]] — pricing ground truth for the routing/cost scenarios

## Backlinks

[[kimi-k2-6-access-paths-openrouter-ollama-cloud-local|Kimi K2.6 Access Paths — OpenRouter vs Ollama Cloud vs Local KTransformers]]
[[Synthesis — AICP Cloud Spend Scenarios]]
[[Synthesis — AICP Hardware Build Scenarios]]
