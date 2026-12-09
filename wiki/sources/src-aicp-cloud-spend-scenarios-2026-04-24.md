---
title: "Synthesis — Cloud Spend Scenarios: OpenRouter vs Ollama Cloud vs Local (K2.6, 2026)"
aliases:
  - "Synthesis — Cloud Access Paths for K2.6"
  - "Cloud Spend Comparison — K2.6"
type: source-synthesis
domain: ai-infrastructure
status: synthesized
confidence: high
maturity: seed
layer: 1
created: 2026-12-04
updated: 2026-12-04
sources:
  - id: doc-aicp-cloud-spend-scenarios-2026-04-24
    type: documentation
    file: raw/articles/aicp-cloud-spend-scenarios-2026-04-24.md
    description: "Cost analysis comparing OpenRouter (pay-per-token), Ollama Cloud Pro (flat-rate), and local llama-server for accessing Kimi K2.6 and GLM 4.7. Covers breakeven math, volume-based scenarios, privacy considerations, and routing recommendations."
    authors:
      - Claude Opus 4.7 (author, under operator order)
    published: 2026-04-24
    ingested: 2026-04-23
    institutions:
      - AICP project
tags:
  - cloud-cost
  - kimi-k2-6
  - ollama-cloud
  - openrouter
  - llama-server
  - routing-strategy
  - privacy
  - aicp
  - 2026-04-24
  - source-synthesis
---

# Synthesis — Cloud Spend Scenarios: OpenRouter vs Ollama Cloud vs Local (K2.6, 2026)

## Summary

This synthesis documents a detailed cost analysis of three access paths for K2.6 and GLM 4.7 inference: **OpenRouter** (pay-per-token), **Ollama Cloud Pro** (flat-rate $27 CAD/mo), and **local llama-server** (electricity-only). The analysis identifies a 92% cost reduction opportunity (~$492 CAD/yr vs prior $6,480 CAD/yr baseline) through smart routing without hardware investment. Key findings: OpenRouter is cheapest at low volume (<1M tokens/mo), Ollama Cloud wins above ~5–6M output tokens/mo, and local serves sovereignty-critical work. The operator's prior $540/mo pattern implies ~112M tokens/mo, where Ollama Cloud would cost only ~$27/mo — a 20× savings. Critical guardrail: Ollama Cloud's shared pool makes it unsuitable for employer/ client work, even when cost-advantaged.

## Source Reference

> [!info] Source card
>
> | Field | Value |
> |-------|-------|
> | **Title** | Cloud Spend Scenarios — K2.6 via OpenRouter vs Ollama Cloud vs Local |
> | **Type** | Documentation (operator directive cost analysis) |
> | **Author** | Claude Opus 4.7 (under operator order) |
> | **Date** | 2026-04-24 |
> | **Institution** | AICP project |
> | **Models** | Kimi K2.6, GLM 4.7, Kimi K2.6-Coder |
> | **Scope** | Cost, throughput, privacy, routing decisions |

## Key Insights

### 1. Breakeven at ~5.6M Output Tokens/Month

Ollama Cloud Pro's $27 CAD/mo flat rate equals OpenRouter's blended cost (~$4.80 CAD per M output tokens) at approximately **5.6M output tokens per month** (or ~8M total tokens with 30%/70% input/output mix). Below this threshold, OpenRouter is cheaper; above it, Ollama Cloud wins decisively.

### 2. Volume-Based Cost Classification

| Monthly output tokens | Cheapest path | Cost (CAD) |
|-----------------------|---------------|-----------|
| 100k–1M | OpenRouter | $0.48–$4.80 |
| 3M–5M | Roughly tied | $14.40–$24 |
| >6M | Ollama Cloud | $27 flat |
| >50M | Ollama Cloud | 9–20× cheaper than OpenRouter |

The operator's prior $540/mo baseline (~112M tokens/mo) places them deep in Ollama Cloud's advantage zone.

### 3. Privacy-Sovereignty Routing Rules

**Strict separation**:
- **Personal/research/prototypes**: Ollama Cloud (best $/token, flat rate absorbs volume)
- **AICP dev (self-projects)**: OpenRouter preferred (per-request cost visibility)
- **Client/private/employer work**: OpenRouter with pinned provider OR Local (Ollama Cloud forbidden)
- **Offline/travel/resilience**: Local only
- **300-agent swarm**: OpenRouter (native swarm API) or Local (Ollama Cloud untested)

> **Prohibition**: Ollama Cloud is forbidden for employer/client/monetizable work regardless of cost, as its shared pool has opaque routing and the Njenga source article explicitly labels it "prototyping only."

### 4. Smart Routing Mix Achieves 92% Reduction

**Operator baseline**: $540 CAD/mo (Anthropic Opus + another subscription) → $6,480 CAD/yr  
**Smart routing mix (Scenario B)**: $41 CAD/mo → $492 CAD/yr  
**Savings**: ~$6,000 CAD/year with zero hardware risk.

### 5. Local Hardware Not Yet Economically Compelling

At realistic use profiles (A–C, up to ~50M tokens/mo), cloud-only smart routing is cheaper than hardware investment. Only at Scenario D (>300M tokens/mo) does local start to make economic sense — though it remains an option for sovereignty, not cost.

## Cost Scenarios (CAD/yr)

| Scenario | Description | Monthly tokens | Monthly cost | Annual cost |
|----------|-------------|----------------|--------------|-------------|
| A | Light personal (2M output) | 2M | ~$10 | $600 |
| B | Active developer (15M output) | 15M | ~$41 | $492 |
| C | Fleet-scaled (50M output) | 50M | ~$63 | $756 |
| D | Heavy swarm/enterprise (300M+) | 300M+ | ~$600+ | $7,200+ |
| Baseline | Prior Anthropic pattern | ~112M | $540 | $6,480 |

## Deep Analysis

### Access Path Profiles

| Path | Model coverage | Cost model | Throughput | Privacy | AICP backend |
|------|----------------|-----------|------------|---------|--------------|
| OpenRouter | 300+ models | Pay-per-token (~$4.80 CAD/M output) | Per-request, variable | Medium (provider pin possible) | `k2_6_openrouter` enabled |
| Ollama Cloud Pro | K2.6, GLM 4.7, Kimi K2.6-Coder | Flat $27 CAD/mo | Shared pool | Low (shared pool, opaque routing) | `ollama_cloud` not yet built |
| Local llama-server | K2.6 only | Electricity (~$300 CAD/yr) | ~0.3 tok/s (unoptimized), ~1-3 tok/s (tuned) | High (never leaves machine) | `k2_6_local` enabled |

### Routing Decision Tree

```
Starting a session. Does the workload involve:

├── Employer repos / client code / monetizable output?
│   ├── YES → OpenRouter K2.6 with vetted provider
│   │        OR Local K2.6 (offline / sovereignty)
│   └── NO → continue
│
├── Expected heavy volume (> 5M output tokens this session)?
│   ├── YES → Ollama Cloud Pro (best $/token above breakeven)
│   └── NO → continue
│
├── Need per-request cost tracking / audit trail?
│   ├── YES → OpenRouter (itemized visibility)
│   └── NO → continue
│
├── Working offline / no internet / sovereignty mandatory?
│   ├── YES → Local K2.6 only
│   └── NO → continue
│
└── Default for personal/research/AICP dev:
    → OpenRouter K2.6 for AICP dev (cost visibility)
    → Ollama Cloud Pro for research/prototype/volume
```

### AICP Implementation Tasks

1. **Immediate** — Stop cost bleed:
   - Don't renew Anthropic Opus (saves ~$240/mo)
   - Activate Ollama Cloud Pro ($27 CAD/mo)
   - Keep OpenRouter K2.6 for client/sovereignty work (with provider pin)
   - Keep local K2.6 as sovereignty fallback

2. **Medium** — Enable routing:
   - Build `ollama_cloud` backend adapter (mirrors `k2_6_openrouter`)
   - Add `ollama_cloud` to `config/default.yaml` backends + tier_map
   - Update tier_map to route by complexity + privacy context
   - Document per-session routing policy in AICP

3. **Long** — Monitor and adjust:
   - Track monthly token volume per tier (`aicp --routing-report`)
   - If Ollama Cloud volume exceeds flat-rate sustainability, add OpenRouter overflow
   - If local tier <5% utilization, reconsider keeping 53GB llama-server running

## Relationships

- **ENABLES** [[aicp-routing]] — Smart routing requires backend adapter and tier_map configuration
- **RELATES TO** [[aicp-postmortem-2026-04-24-k26-local-wrong-path]] — Local K2.6 context from postmortem
- **RELATES TO** [[aicp-hardware-build-scenarios-2026-04-24]] — Hardware feasibility vs cloud routing
- **RELATES TO** [[aicp-session-2026-04-24-handoff]] — Current state of local K2.6 and token balances
- **SOURCES** [[local-inference]] — Local llama-server requirements and tuning
- **SOURCES** [[ollama-cloud]] — Ollama Cloud Pro specifications and limitations
- **SOURCES** [[openrouter]] — OpenRouter pricing and provider routing modifiers
