---
title: "Synthesis — Hardware Build Scenarios: Local K2.6 Inference Platforms (2026)"
aliases:
  - "Synthesis — Hardware Upgrade Paths for K2.6"
  - "Hardware Cost Analysis — K2.6 Inference"
type: source-synthesis
domain: infrastructure
status: synthesized
confidence: high
maturity: seed
layer: 1
created: 2026-12-04
updated: 2026-12-04
sources:
  - id: doc-aicp-hardware-build-scenarios-2026-04-24
    type: documentation
    file: raw/articles/aicp-hardware-build-scenarios-2026-04-24.md
    description: "Comprehensive hardware upgrade path analysis for running Kimi K2.6 Q2 locally. Covers five tiers (Tier 0–4), CAD pricing with 2026 retail reality, 5-year TCO, break-even vs cloud spend, and decision matrix by operator profile."
    authors:
      - Claude Opus 4.7 (author, under operator order)
    published: 2026-04-24
    ingested: 2026-04-23
    institutions:
      - AICP project
tags:
  - hardware
  - kimi-k2-6
  - tier-analysis
  - cost-benefit
  - local-inference
  - aicp
  - 2026-04-24
  - source-synthesis
---

# Synthesis — Hardware Build Scenarios: Local K2.6 Inference Platforms (2026)

## Summary

This synthesis documents a five-tier hardware upgrade path analysis for running Kimi K2.6 Q2 locally. Starting from the operator's baseline workstation (Tier 0: ~0.3 tok/s, not usable interactively), the analysis builds up to datacenter-class capability (Tier 4: 100+ tok/s). Key findings: smart cloud routing alone drops monthly spend from $540 CAD to $41 CAD; hardware only pays back at sustained cloud spend > $250 CAD/mo (Tier 1) or > $450 CAD/mo (Tier 2). For the operator's current usage profile, staying on Tier 0 + smart cloud routing is economically optimal. Hardware investment makes sense only if fleet work scales to 5+ concurrent users or the operator values sovereignty more than pure cost.

## Source Reference

> [!info] Source card
>
> | Field | Value |
> |-------|-------|
> | **Title** | Hardware Build Scenarios — Local K2.6 Inference Platforms |
> | **Type** | Documentation (operator directive cost analysis) |
> | **Author** | Claude Opus 4.7 (under operator order) |
> | **Date** | 2026-04-24 |
> | **Institution** | AICP project |
> | **Models** | Kimi K2.6 Q2 (Unsloth GGUF, 318 GB) |
> | **Scope** | Hardware tiers, CAD pricing (2026), 5-year TCO, break-even analysis |

## Key Insights

### 1. Tiered Upgrade Path (0–4)

| Tier | Cost (CAD) | K2.6 Throughput | Best For | Stop If… |
|------|-----------|-----------------|----------|----------|
| 0 (current) | $0 | 0.3–1 tok/s | Sovereignty fallback | Cloud usage < $250 CAD/mo |
| 1 | $15–19k | 5–8 tok/s | Mixed cloud+local, occasional primary | Cloud usage ~$250–500 CAD/mo |
| 2 | $26–32k | 15–25 tok/s | Primary local tier, small fleet host | Cloud usage $450–1000 CAD/mo |
| 3 | $65–78k | 30–50 tok/s | Multi-user, small-swarm, revenue-attributable | Sustained > $1000 CAD/mo cloud |
| 4 | $200k+ | 100+ tok/s | Full Moonshot spec, not personal | Never for personal use |

**Throughput assumes K2.6 Q2 inference via llama.cpp or similar.**

### 2. Smart Cloud Routing Alone Achieves 92% Cost Reduction

**Operator baseline**: $540 CAD/mo (prior Anthropic pattern)  
**Smart routing mix**: $41 CAD/mo (Ollama Cloud Pro + OpenRouter for private work)  
**Savings**: ~$6,000 CAD/year, **92% reduction** without hardware investment.

### 3. Break-Even Cloud Spend per Tier

| Tier | Build Cost | Break-even cloud $/mo | Net 5-yr TCO |
|------|-----------|------------------------|--------------|
| 0 | $0 | — | ~$1,500 (electricity only) |
| 1 | $15–19k | ~$250 CAD/mo | ~$15,350 ($3,070/yr) |
| 2 | $26–32k | ~$430–450 CAD/mo | ~$26,400 ($5,280/yr) |
| 3 | $65–78k | ~$885–995 CAD/mo | ~$59,700 ($11,940/yr) |

### 4. Tier 2 is the "Sweet Spot" for Operators Valuing Sovereignty

- **5-year TCO**: ~$26,400 CAD
- **Throughput**: 15–25 tok/s single user, 2–3 concurrent
- **Memory bandwidth**: ~330 GB/s (3.4× Tier 1)
- **Upgrade path**: Drop in H100 later, add more RAM/GPUs
- **Best choice if**: You consistently run 2–3 concurrent users or value independence from cloud providers more than pure cost.

### 5. ASUS Pro WS TRX50-SAGE + Threadripper Pro 7965WX Recommended

- **Strengths**: 8-channel DDR5, 128 PCIe 5.0 lanes, ECC, multi-GPU (7 slots), 10 Gb LAN
- **Trade-off vs Intel Xeon W-3400**: No AMX (10× INT8 matmul speedup on Intel), but better for multi-GPU/workstation use
- **For pure K2.6 inference with AMX-aware llama.cpp**: Xeon W-3400 edges out by ~20%
- **For mixed workstation + K2.6 + future-proofing**: Threadripper Pro wins

### 6. When Tier 3 Makes Sense

- Sustained 5+ concurrent users/agents
- Revenue-attributable work (client billing, SaaS)
- Agent swarm economics (300+ agents pay per-token at cloud, cheaper locally)
- The $45k+ premium over Tier 2 only pays if you use it.

## Cost Scenarios (CAD/5yr)

| Scenario | Description | 5-year spend |
|----------|-------------|--------------|
| A — smart cloud only | Ollama Cloud ($27/mo) + OpenRouter for private | ~$5,400 |
| B — Tier 1 + minimal cloud | Tier 1 hardware ($17k) + overflow cloud | ~$16,700 |
| C — Tier 2 + minimal cloud | Tier 2 hardware ($32k) + overflow cloud | ~$27,400 |
| D — old pattern | Current hardware + $540/mo cloud | ~$33,900 |
| E — Anthropic-heavy | Current hardware + $800/mo cloud | ~$49,500 |

**Ranked cheapest to most expensive: A < B < C < D < E**

## Deep Analysis

### Tier 0 — Current Workstation (Baseline)

| Component | Spec | Performance |
|-----------|------|-------------|
| CPU | Intel i7-7800X (Skylake-X) | 0.3 tok/s CPU-only |
| GPU | RTX 2080 Ti + RTX 2080 (19 GB VRAM) | Cold load ~10 min |
| RAM | 64 GB DDR4-2666 | ~85 GB/s bandwidth |
| Storage | WD_BLACK SN770 1TB NVMe (PCIe 3.0) | ~3 GB/s practical |
| Platform | X299 (PCIe 3.0 only) | Major bottleneck |

**Verdict**: Technically runs, mission minimum reached, NOT usable interactively.

### Tier 1 — "Local K2.6 Viable" (~$17k CAD)

**Target**: 5–8 tok/s single user, ~20× speedup over Tier 0

Build (consumer CPU):
- Motherboard: Z790 DDR5 or W680 DDR5 ($450)
- CPU: i9-14900K ($850)
- RAM: 192 GB DDR5-6000 ($1,800)
- GPU: 2× RTX 5090 32 GB ($8,000)
- Storage: 2× 2TB PCIe 5.0 NVMe RAID 0 ($1,500)
- PSU/Cooling/Case: $1,650
- **Pre-tax subtotal**: ~$13–17k CAD
- **Total with tax (13% HST)**: ~$15–19k CAD

**What you gain**:
- PCIe 5.0 (4× NVMe bandwidth, 2× GPU bandwidth)
- VRAM: 19 GB → 64 GB
- Memory bandwidth: ~96 GB/s
- Expected K2.6: 5–8 tok/s

**Limitations**:
- Consumer boards: dual-channel only, max 192 GB RAM, no third GPU
- No ECC RAM (consumer build)

### Tier 2 — "The Sweet Spot" (~$32k CAD)

**Target**: 15–25 tok/s, 2–3 concurrent users

Build:
- Motherboard: ASUS Pro WS TRX50-SAGE WIFI ($2,200)
- CPU: AMD Threadripper Pro 7965WX ($4,000)
- RAM: 256 GB DDR5-5200 ECC RDIMM ($10,000)
- GPU: 2× RTX 5090 32 GB ($8,000)
- Storage: 4× 2TB PCIe 5.0 NVMe ($2,000)
- PSU/Cooling/Case: $1,650
- Assembly/shipping: $500
- **Pre-tax subtotal**: ~$28,500 CAD
- **Total with tax (13% HST)**: ~$32,200 CAD

**Savings variants**:
- 1× RTX 5090: −$4,000 → ~$28k
- 192 GB RAM: −$2,500 → ~$29.5k
- Both: ~$25.5k all-in

### Tier 3 — "Datacenter-at-Home" (~$65–78k CAD)

**Target**: 30–50 tok/s, 5–8 concurrent, small swarm

Build:
- Motherboard: ASUS Pro WS TRX50-SAGE WIFI ($2,200)
- CPU: Threadripper Pro 7985WX (64c) ($5,500)
- RAM: 512 GB DDR5-5200 ECC RDIMM ($20,000)
- GPU: 1× H100 80 GB (used ~$30k, new ~$40k) + 1× RTX 5090 ($4,000)
- Storage: 8× 2TB PCIe 5.0 NVMe ($4,000)
- Enterprise PSU/Cooling/Case: $3,000
- Assembly: $800
- **Total all-in**: ~$65–78k CAD

**When Tier 3 makes sense**:
- 5+ concurrent users/agents
- Revenue-attributable work
- Agent swarm scale (10–30+ concurrent workflows)

### Tier 4 — "Full Moonshot Spec" (~$200k+ CAD)

- 2–8× H100/H200 GPUs
- 1–2 TB RAM
- Dual-socket server (Xeon Platinum/EPYC)
- 100 Gb networking
- Not realistic for personal use.

## Decision Matrix by Operator Profile

### If your cloud spend (smart routing) is:

| Monthly cloud spend | Recommended action |
|---------------------|--------------------|
| < $100 CAD/mo | Stay on Tier 0 + cloud |
| $100–$250 CAD/mo | Tier 1 if sovereignty matters |
| $250–$450 CAD/mo | Tier 1 economically justified |
| $450–$1,000 CAD/mo | Tier 2 pays back over 5 years |
| > $1,000 CAD/mo | Tier 3 if volume sustained |

### Operator's baseline: $540 CAD/mo (prior), ~$41 CAD/mo (smart routing)

- **If cloud usage stays < $250 CAD/mo**: Tier 0 stays cheapest (no hardware payback)
- **If fleet scales past $450 CAD/mo**: Tier 2 becomes cost-neutral over 5 years

### Immediate recommendation if no decision required:

**Stay on Tier 0 + smart cloud routing.** Drop from $540 → $41 CAD/mo. Revisit in 6 months if usage volume hits Tier 1/2 break-even or fleet scales.

### If sovereignty/mission outweighs cost:

**Go Tier 2 at ~$28k all-in** (1× RTX 5090 + 192 GB RAM variant). 15–25 tok/s local K2.6, upgradeable GPU/RAM later. Locks in ~$5,280/yr cost for 5 years.

## Relationships

- **RELATES TO** [[aicp-cloud-spend-scenarios-2026-04-24]] — Cloud economics analysis (OpenRouter vs Ollama Cloud vs Local)
- **RELATES TO** [[aicp-postmortem-2026-04-24-k26-local-wrong-path]] — Why prior local K2.6 path failed
- **RELATES TO** [[aicp-session-2026-04-24-handoff]] — Current local K2.6 state and tuning pending
- **RELATES TO** [[local-inference]] — llama-server requirements and tuning
- **RELATES TO** [[ollama-cloud]] — Ollama Cloud Pro specifications
- **RELATES TO** [[openrouter]] — OpenRouter pricing and provider routing

## What This Doesn't Cover

- **Smart cloud routing strategy** — `CLOUD-SPEND-SCENARIOS-2026-04-24.md`
- **Local K2.6 tuning needs** — `SESSION-2026-04-24-HANDOFF.md`
- **AICP backend implementation tasks** — Future epic (E013?)

---

*Synthesis completed 2026-12-04 per research-agent protocol.*
