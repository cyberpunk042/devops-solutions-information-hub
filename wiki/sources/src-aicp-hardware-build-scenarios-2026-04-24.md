---
title: "Synthesis — AICP Hardware Build Scenarios — Local K2.6 Inference Platforms"
aliases:
  - "Synthesis — AICP Hardware Build Scenarios — Local K2.6 Inference Platforms"
  - "AICP Hardware Build Scenarios — K2.6 Local Inference"
type: source-synthesis
domain: ai-infrastructure
status: synthesized
confidence: high
maturity: seed
created: 2026-12-17
updated: 2026-12-25
sources:
  - id: aicp-hardware-build-scenarios-2026-04-24
    type: documentation
    file: raw/articles/aicp-hardware-build-scenarios-2026-04-24.md
    ingested: 2026-04-23
    url: "devops-expert-local-ai:docs/HARDWARE-BUILD-SCENARIOS-2026-04-24.md"
tags:
  - hardware
  - infrastructure
  - inference
  - tiered-platforms
  - k26
  - cost-analysis
---

# AICP Hardware Build Scenarios — Local K2.6 Inference Platforms

## Summary

Comprehensive four-tier analysis of local K2.6 Q2 inference hardware build paths (CAD pricing, 2026 retail reality), with performance benchmarks, 5-year TCO calculations, and decision frameworks for operator profile alignment. Companion to `CLOUD-SPEND-SCENARIOS-2026-04-24.md`.

---

## The Four Tiers

### Tier 0 — Baseline (Current Workstation)

| Component | Spec |
|-----------|------|
| CPU | Intel i7-7800X (Skylake-X, 6c/12t) |
| Platform | X299 (PCIe 3.0 only) |
| RAM | 64 GB DDR4-2666 (~85 GB/s bandwidth) |
| GPU | RTX 2080 Ti (11 GB) + RTX 2080 (8 GB) = 19 GB VRAM |
| Storage | WD_BLACK SN770 1TB NVMe (~3 GB/s) |
| Value if sold | ~$1,500-2,000 CAD |

**Performance**: ~0.3 tok/s CPU-only (mmap streaming); cold load ~10 min; warm inference 38s/10 tokens.

**Verdict**: technically runs, NOT usable interactively.

---

### Tier 1 — "Local K2.6 viable" (~$16-19k CAD)

**Target**: 5–8 tok/s single user (20× speedup over Tier 0)

**Key specs**:
- CPU: Intel i9-14900K or Xeon W-2495X
- RAM: 192 GB DDR5-6000 (dual-channel consumer, 4-ch workstation)
- GPU: 2× RTX 5090 32 GB
- Platform: PCIe 5.0 (4× NVMe bandwidth, 2× GPU bandwidth)

**Trade-offs**:
- No ECC RAM on consumer build
- Single-user only; concurrent serving degrades
- Cannot evolve to Tier 2 (different socket/platform)

**Upgrade path**: Add more RAM (up to 192 GB cap); cannot add more GPUs on consumer boards.

---

### Tier 2 — "The sweet spot" (~$32k CAD all-in)

**Target**: 15–25 tok/s single user, 2–3 concurrent (80× speedup over Tier 0)

**Key specs**:
- CPU: AMD Threadripper Pro 7965WX (24c, 8-ch DDR5, PCIe 5.0)
- RAM: 256 GB DDR5-5200 ECC RDIMM (~330 GB/s bandwidth)
- GPU: 2× RTX 5090 32 GB
- Storage: 4× 2 TB PCIe 5.0 NVMe

**What you gain**:
- 3.4× memory bandwidth over Tier 1 (330 vs 96 GB/s)
- 128 PCIe 5.0 lanes vs ~20 on consumer Z790
- ECC memory (critical for 24/7 operation)
- 1 TB RAM ceiling (full expert cache support)

**Trade-offs**:
- No AMX (AMD ecosystem). Intel Xeon W-3400 Sapphire Rapids would edge out Threadripper on AMX-accelerated inference by ~20–40%.
- 7965WX is entry-tier Threadripper Pro; more cores available at higher cost
- Single GPU inference primarily — multi-GPU tensor-parallel with mixed VRAM isn't great for llama.cpp

**Savings variants** (down to ~$25.7k CAD):
- 1× RTX 5090 instead of 2: −$4,000
- 192 GB RAM (6× 32GB) instead of 256 GB: −$2,500
- Both: −$6,500

**Alternative**: Intel Xeon W-3400 Sapphire Rapids
- +10–20% K2.6 throughput (AMX instructions)
- Older platform (launched 2023)
- Fewer cores at same price tier

---

### Tier 3 — "Datacenter-at-home" (~$65-80k CAD)

**Target**: 30–50 tok/s single user, 5–8 concurrent (150× speedup over Tier 0)

**Key specs**:
- CPU: Threadripper Pro 7985WX (64c) or 7995WX (96c)
- RAM: 512 GB DDR5-5200 ECC RDIMM
- Primary GPU: 1× H100 80 GB HBM3 (~2 TB/s bandwidth)
- Secondary GPU: 1× RTX 5090 32 GB
- Storage: 8× 2 TB PCIe 5.0 NVMe

**What you gain**:
- H100 80 GB HBM3 = ~2 TB/s on-GPU memory bandwidth
- Enough VRAM for full 64K context + hot experts + KV cache
- 1 TB RAM ceiling (comfortable for full expert cache)
- Small agent swarm feasible (10–30 concurrent workflows)

**Trade-offs**:
- Still can't match Moonshot's 300-agent swarm (Tier 4)
- H100 consumer market thin; depreciation risk 40-60%
- Power draw: 700-900W sustained; serious cooling + UPS needed
- Noise: H100 fans are loud
- Depreciation: H100 resale in 2-3 years may drop 40-60% as H200/B200 saturate market

**When Tier 3 makes sense**:
- You consistently serve 5+ concurrent users/agents
- Your work has a direct revenue attribution (client billable, SaaS)
- You're building a small AI service for a team
- The $45k+ premium over Tier 2 buys capability you will measurably use

---

## 5-Year Total Cost of Ownership

| Tier | Build cost | Electricity 5yr | Maintenance 5yr | Residual @ 5yr (35%) | **Net 5yr TCO** | **$/yr amortized** |
|------|------------|-----------------|-----------------|----------------------|-----------------|--------------------|
| Tier 0 (current) | $0 | $1,500 | $0 | $0 | **~$1,500** | $300 |
| Tier 1 (~$17k) | $17,000 | $1,800 | $2,500 | −$5,950 | **~$15,350** | **$3,070** |
| Tier 2 (~$32k) | $32,000 | $2,100 | $3,500 | −$11,200 | **~$26,400** | **$5,280** |
| Tier 3 (~$78k) | $78,000 | $3,500 | $5,500 | −$27,300 | **~$59,700** | **$11,940** |

### Break-even cloud spend (CAD/month)

| Tier | Break-even monthly cloud spend |
|------|-------------------------------|
| Tier 1 | ~$256 CAD/mo |
| Tier 2 | ~$440 CAD/mo |
| Tier 3 | ~$995 CAD/mo |

---

## Decision Matrix — Operator Profile

| Monthly cloud spend | Recommended action |
|---------------------|-------------------|
| **< $100 CAD/mo** | Stay on Tier 0 + cloud. Hardware cannot pay back. |
| **$100 – $250 CAD/mo** | Consider Tier 1 if you want sovereignty/offline capability. Economically marginal. |
| **$250 – $450 CAD/mo** | Tier 1 economically justified. Consider Tier 2 if growth expected. |
| **$450 – $1,000 CAD/mo** | Tier 2 pays back over 5 years. Hardware becomes net-cheaper. |
| **> $1,000 CAD/mo** | Tier 3 economically justified if volume sustained. |

### Operator's baseline context (from source doc)

- Prior spend: $540 CAD/mo (unsmart routing, Anthropic-heavy)
- With smart routing (Scenario B): ~$41 CAD/mo → Tier 0 stays cheapest
- With fleet scaling (Scenario C): ~$63 CAD/mo → still Tier 0 cheapest
- Only toward Scenario D (300-agent swarm) does hardware make economic sense

---

## Recommendations by Profile

### If you want to stop this conversation with a decision NOW

**Stay on Tier 0 + switch to smart cloud routing.** That drops your bill from $540 → $41 CAD/mo. The $32k Tier 2 spend saved goes further in investment than in hardware depreciation at your current usage level.

Check back in 6 months: has actual usage volume hit Tier 1/2 break-even? Is fleet work scaling? Has sovereignty-critical work grown to 30%+? If yes to any, revisit Tier 2. If no, Tier 0 continues to be the cheapest answer.

### If hardware investment is justified regardless of cost

**Go Tier 2 at ~$28k all-in (savings variant: 1× RTX 5090 + 192 GB RAM).** Gives you 15-25 tok/s local K2.6, room to upgrade GPU/RAM later, locks in ~$5,280/yr cost for 5 years.

Avoid jumping straight to Tier 3 unless you have concrete evidence you'll hit 5+ concurrent-user throughput or agent-swarm scale.

### If fleet work is actively scaling (10+ agents 24/7)

**Tier 2 at full $32k, or Tier 3 if you've proven the volume for 6 months.** The economic math flips in favor of hardware above $450/mo cloud spend.

---

## Summary Table

| Tier | Cost (CAD all-in) | K2.6 tok/s | Best for | Stop here if... |
|------|-------------------|------------|----------|-----------------|
| Tier 0 (current) | $0 | 0.3–1 | Sovereignty fallback only | Cloud usage < $250/mo |
| Tier 1 | $15–19k | 5–8 | Mixed cloud+local, occasional primary | Cloud usage ~$250-500/mo |
| Tier 2 | $26–32k | 15–25 | Primary local tier, small fleet host | Cloud usage $450-1000/mo or fleet scaling |
| Tier 3 | $65–78k | 30–50 | Multi-user, small-swarm, revenue-attributable | Sustained > $1000/mo cloud |
| Tier 4 | $200k+ | 100+ | Full Moonshot spec, not realistic for personal | Never for personal use |

---

## What This Doesn't Cover

Out of scope (covered elsewhere):

- **Smart cloud routing strategy and OpenRouter/Ollama Cloud economics** → `CLOUD-SPEND-SCENARIOS-2026-04-24.md`
- **Current local K2.6 state and tuning needs** → `SESSION-2026-04-24-HANDOFF.md`
- **Why Tier 0's current state is what it is** → `POSTMORTEM-2026-04-24-k26-local-wrong-path.md`
- **Specific AICP code changes needed to wire up `ollama_cloud` backend** → Future epic (E013?)

---

## Relationships

- **SOURCE_OF**: [[CLOUD-SPEND-SCENARIOS-2026-04-24.md]]
- **SOURCE_OF**: [[SESSION-2026-04-24-HANDOFF.md]]
- **SOURCE_OF**: [[POSTMORTEM-2026-04-24-k26-local-wrong-path.md]]
- **EVIDENCE_FOR**: operator directives around hardware investment decisions
- **EVIDENCE_FOR**: [[E013 Track A tasks A2-A8]] (if hardware procurement is required)
- **RELATES_TO**: [[concept-zfs-tiered-storage-llm-inference|ZFS Tiered Storage for LLM Inference]] (the dataset-stratification pattern these tier economics price out — weights on big-recordsize sequential storage, state on sync-tuned datasets)
- **RELATES_TO**: [[operator-workstation-storage-tiering|Operator Workstation — Storage Tiering (authoritative disk map)]] (the physical disk map behind the Tier 0 baseline; superseded for ai-workstation by the page's 2026-12-21/24 ground-truth banners)

---

## Key Insights

1. **Tier 0 is economically optimal below ~$250/mo cloud spend** — hardware cannot pay back at current usage levels.

2. **Tier 2 is the sweet spot for serious local inference** — 15-25 tok/s, ECC RAM, 8-channel DDR5, room to grow GPU/RAM.

3. **Tier 3 only justified for multi-user revenue workloads** — the $30-45k premium over Tier 2 buys 30-50 tok/s and small-agent-swarm capability.

4. **Time-weighted factors matter more than raw performance** — next-gen hardware (Blackwell consumer, Granite Rapids Xeon, Zen 5 Threadripper) likely 2× performance at similar price; buying today pays 2× effective cost per unit of 2027-perf.

5. **Cloud prices drop 30-50% per year** — model commoditization means today's $500/mo may be $250/mo next year; capital lock-in may not pay off.

---

## Action Items (if hardware procurement required)

- Re-evaluate in 6 months if usage volume hits Tier 1/2 break-even thresholds
- If proceeding to Tier 2: order ASUS Pro WS TRX50-SAGE WIFI + Threadripper Pro 7965WX + 2× RTX 5090 + 256 GB DDR5-5200 ECC RDIMM
- Budget for 2000W+ PSU, server-grade cooling, and proper UPS
- Plan for H100 80GB upgrade path if moving to Tier 3

---

## Backlinks

- [[CLOUD-SPEND-SCENARIOS-2026-04-24.md]]
- [[SESSION-2026-04-24-HANDOFF.md]]
- [[POSTMORTEM-2026-04-24-k26-local-wrong-path.md]]
- [[E013]] (epic)
