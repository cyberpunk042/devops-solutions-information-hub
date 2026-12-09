---
title: "Synthesis — AICP Session Handoff: 2026-04-24 (Local K2.6 Inference Setup, Cloud Tiering Strategy)"
type: source-synthesis
domain: devops
status: synthesized
confidence: high
maturity: seed
layer: 1
created: 2026-12-04
updated: 2026-12-04
sources:
  - id: doc-aicp-session-2026-04-24-handoff
    type: documentation
    file: raw/articles/aicp-session-2026-04-24-handoff.md
    description: "Handoff document summarizing the 2026-04-24 session for building a self-autonomous AI stack (Kimi K2.6 Q2 inference). Documents local inference setup via llama.cpp, cloud spend analysis, hardware tier comparisons, and decision scenarios."
    authors:
      - AICP session log (autonomous planning under operator directive)
    ingested: 2026-04-23
    provenance: "Session handoff — internal developer notes"
authors:
  - AICP session log (autonomous planning under operator directive)
related:
  - wiki/backlog/milestones/sain-01-sovereign-node.md
  - wiki/sources/src-doc-2026-05-16-sovereign-os-macro-arc-plan.md
tags:
  - aicp
  - kimik2-6
  - local-inference
  - llama-cpp
  - cloud-tiering
  - hardware-procurement
  - openrouter
  - ollama-cloud
---

# Synthesis — AICP Session Handoff: 2026-04-24 (Local K2.6 Inference Setup, Cloud Tiering Strategy)

## Summary

The 2026-04-24 AICP session handoff documents a pivot from a dead-end sglang+kt-kernel path to a **working local Kimi K2.6 Q2 inference stack using llama.cpp**. Key outcomes:

- Local K2.6 (1.03T parameters) now running on operator hardware via llama.cpp with CUDA support
- AICP routing and failover proven end-to-end (local → k2_6_local → k2_6_openrouter)
- Comprehensive cloud-tier comparison: OpenRouter vs Ollama Cloud Pro break-even at ~5.7M output tokens/month
- Hardware tier analysis with 5-year TCO projections showing smart cloud routing alone reduces spend from $540 → $90 CAD/month
- Hard constraints established: no >100 MB downloads without explicit authorization, no model data on WSL root

**Mission milestone reached**: "K2.6 inference on this machine, no cloud dependency" — technically achieved, though tuning required for interactive use.

## Session Context

### Starting Point (2026-04-22 → 2026-04-24 morning)

- Brain milestone: Post-Anthropic self-autonomous AI stack, deadline 2026-04-27
- Initial plan: Kimi K2.6 Q2 via KTransformers on operator hardware
- Disaster on 2026-04-23: Wrong weights downloaded (555 GB Moonshot instead of 318 GB Unsloth), WSL disk space crisis
- Memory rule established: any disk write > 100 MB requires explicit per-action authorization

### What Was Accomplished (2026-04-24)

- Deleted wrong 555 GB Moonshot weights, re-downloaded correct 318 GB Unsloth Q2 GGUF
- Built llama.cpp from source with CUDA (version b8920, compute 7.5 for Turing GPUs)
- Launched `llama-server` on port 8091 with `-ngl 0` (CPU/mmap config)
- AICP backend `k2_6_local` enabled and healthy
- End-to-end smoke test: generates tokens (~0.3 tok/s warm), fails first-call timeout (cold mmap ~617 s)

### Current State

| Axis | Status |
|------|--------|
| Loads on hardware | ✅ Yes (mmap'd, 53 GB RSS) |
| Accepts HTTP requests | ✅ Yes (port 8091 OpenAI-compat) |
| Generates tokens | ✅ Yes |
| AICP sees it healthy | ✅ Yes |
| First-call latency | ❌ ~10 min cold (exceeds 600 s timeout) |
| Warm throughput | ❌ ~0.3 tok/s (CPU-only) |
| Output coherence | ❌ Garbled (chat template override mismatch) |
| Mission milestone | ✅ Reached technically |
| Interactive use | ❌ Not yet — tuning required |

### Tuning Pending (deferred — requires explicit authorization)

- Drop `--chat-template deepseek` override → use embedded template from GGUF metadata
- Raise `backends.k2_6_local.timeout` from 600 s to 1800 s
- Consider small `-ngl` value (2-3 layers on GPU) for 2-3× speedup
- Raise circuit breaker failure threshold (currently 1 — too aggressive)

## Cloud Tier Comparison

### Pricing Analysis

**OpenRouter K2.6** (pay-per-token):
- Input: ~$1.10 CAD per 1M tokens
- Output: ~$4.80 CAD per 1M tokens
- Blended: ~$5 CAD per 1M output

**Ollama Cloud Pro** (flat-rate):
- $27 CAD/month flat
- Unlimited K2.6 usage, plus GLM 4.7 and other models
- Shared inference pool

**Break-even point**: ~5.7M output tokens/month

| Output tokens/mo | OpenRouter (CAD) | Ollama Cloud Pro (CAD) | Cheaper |
|------------------|------------------|------------------------|---------|
| 1M               | $4.80            | $27                    | OpenRouter |
| 3M               | $14.40           | $27                    | OpenRouter |
| 5M               | $24              | $27                    | OpenRouter |
| **5.7M**         | **$27**          | **$27**                | **tie** |
| 10M              | $48              | $27                    | Ollama Cloud |
| 30M              | $144             | $27                    | Ollama Cloud |
| 50M              | $240             | $27                    | Ollama Cloud (9× cheaper) |
| 100M             | $480             | $27                    | Ollama Cloud (18× cheaper) |

### Privacy/Provenance Considerations

Ollama Cloud has a **hard policy boundary**:
> "Do not use Ollama Cloud for employer-adjacent work with private repos, regardless of cost math."

Reason: shared pool, opaque provider routing, "prototyping only" framing.

**Recommendation by workload**:
- Personal prototypes, volume iteration, research → Ollama Cloud
- AICP self-development, open-source, wiki → Ollama Cloud or OpenRouter
- Employer work, private repos, client code → OpenRouter (with vetted provider) or Local
- Offline / sovereignty / credential-scoped → Local only
- 300-agent swarm orchestration → OpenRouter or Local

### Projected Monthly Tier Breakdown (smart routing)

If 10 fleet agents + personal dev + client work:
- ~70% volume (personal/prototype) → Ollama Cloud ($27/mo flat)
- ~25% volume (client/private) → OpenRouter ($40-80/mo)
- ~5% volume (sovereignty/offline) → Local K2.6 (electricity only)
- **Combined: ~$70-110 CAD/mo** (vs prior $540 CAD baseline — **80% cost reduction**)

## Hardware Tier Comparison (CAD, 2026 realistic pricing)

### Tier 0 — Current ($0 additional)
- X299 + i7-7800X + 64 GB DDR4 + RTX 2080 Ti + RTX 2080 + WD_BLACK NVMe
- Local K2.6: 0.3-1 tok/s (technically runs, not interactive)
- Best for: sovereignty fallback only

### Tier 1 — "local K2.6 viable" (~$12-15k CAD)
- Z790 DDR5 + i9-14900K/Xeon W-2495X + 192 GB DDR5 + 2× RTX 5090 + NVMe RAID
- **~$15-19k CAD all-in with tax**
- Local K2.6: ~5-8 tok/s
- Use case: sovereignty fallback + occasional primary

### Tier 2 — "the sweet spot" (~$32k CAD all-in)
- ASUS Pro WS TRX50-SAGE + Threadripper Pro 7965WX (24-core) + 256 GB DDR5 ECC + 2× RTX 5090 + 4× NVMe
- Pre-tax: ~$28,350 CAD; with 13% HST: **~$32,000 CAD**
- Local K2.6: ~15-25 tok/s, 2-3 concurrent
- Memory bandwidth: ~330 GB/s (4× current)

**Savings variants**:
- 1× RTX 5090: −$4,000 → $28k all-in
- 192 GB RAM: −$2,500 → $29.5k all-in
- Both: ~$25.5k all-in

### Tier 3 — "datacenter-at-home" (~$65-75k CAD)
- TRX50-SAGE + Threadripper Pro 7985WX/7995WX + 512 GB-1 TB DDR5 + H100 + 8× NVMe
- **~$66k-98k CAD with tax**
- Local K2.6: ~40-60 tok/s, 5-8 concurrent

### Tier 4 — "full Moonshot spec" (~$200k+ CAD)
- 2-8× H100/H200, 1-2 TB RAM, dual-socket server
- Local K2.6: 300+ tok/s, 48-way concurrency

## 5-Year TCO Analysis

### Assumptions
- Electricity: $0.13 CAD/kWh (Ontario avg)
- Running 14h/day at ~450W avg = ~2,300 kWh/yr = **$300 CAD/yr**
- Maintenance: ~$500-1,000/yr
- Residual value at year 5: ~35%

### Net 5-Year Cost by Tier

| Tier | Build cost | Electricity 5yr | Maintenance 5yr | Residual | **Net 5yr TCO** | **Effective $/yr** |
|------|------------|-----------------|-----------------|----------|-----------------|--------------------|
| Tier 0 (current) | $0 | already sunk | — | — | ~$1,500 | $300 |
| Tier 1 (~$17k) | $17,000 | $1,500 | $2,500 | −$5,950 | **~$15,050** | **$3,010** |
| Tier 2 (~$32k) | $32,000 | $1,500 | $3,500 | −$11,200 | **~$25,800** | **$5,160** |
| Tier 3 (~$70k) | $70,000 | $2,500 | $5,000 | −$24,500 | **~$53,000** | **$10,600** |

### Break-Even Cloud Spend

| Tier | Break-even cloud $/mo |
|------|-----------------------|
| Tier 1 | ~$250 CAD/mo |
| Tier 2 | ~$430 CAD/mo |
| Tier 3 | ~$885 CAD/mo |

## Decision Scenarios (CAD, 5-Year)

| Scenario | Description | 5-Year Spend |
|----------|-------------|--------------|
| **A — Smart cloud routing** | Ollama Cloud ($27/mo) + OpenRouter ($60/mo) | **$5,400** |
| **B — Tier 1 + backup** | Tier 1 5yr TCO $15,050 + $1,620 cloud | **$16,700** |
| **C — Tier 2 + backup** | Tier 2 5yr TCO $25,800 + $1,620 cloud | **$27,400** |
| **D — Old baseline** | Hardware $1,500 + $540/mo × 60 = $32,400 | **$33,900** |
| **E — Anthropic-heavy** | Hardware $1,500 + $800/mo × 60 = $48,000 | **$49,500** |

**Ranked by 5-year total cost**:
1. **Scenario A (smart cloud routing)**: $5,400 — cheapest
2. **Scenario B (Tier 1 + backup)**: $16,700
3. **Scenario C (Tier 2 + backup)**: $27,400
4. **Scenario D (old pattern)**: $33,900
5. **Scenario E (Anthropic-heavy)**: $49,500 — most expensive

## Key Insights

- **Local inference is technically viable but not yet interactive.** The 2026-04-24 session confirmed Kimi K2.6 (1.03T parameters) runs on operator hardware via llama.cpp with CUDA support. AICP routing and failover proven end-to-end. However, cold-start latency (~10 min mmap page faults) exceeds AICP's 600 s timeout, and warm throughput (~0.3 tok/s CPU-only) is too slow for interactive use. Tuning (embedded chat template, timeout increase, small `-ngl` value) is deferred pending operator authorization.

- **Smart cloud tiering alone delivers 80% cost reduction.** At the operator's prior $540 CAD/mo cloud spend, the post-2026-04-24 analysis shows that routing workloads to the optimal tier (Ollama Cloud Pro for prototypes, OpenRouter for private/client work, Local for sovereignty) drops monthly spend to $70-110 CAD — a **$430 CAD/mo (80%) reduction** without any hardware investment.

- **Break-even cloud spend is ~5.7M output tokens/month.** OpenRouter's per-token pricing (≈$5 CAD/mo per 1M output) and Ollama Cloud Pro's flat rate ($27 CAD/mo) intersect at ~5.7M output tokens. Below this, OpenRouter wins; above it, Ollama Cloud wins dramatically (18× cheaper at 100M tokens/mo).

- **Tier 2 hardware is the current sweet spot for self-hosted K2.6.** The ASUS Pro WS TRX50-SAGE + Threadripper Pro 7965WX + 2× RTX 5090 build (~$32k CAD all-in) delivers ~15-25 tok/s K2.6 inference, supports 2-3 concurrent users, and has 330 GB/s memory bandwidth (4× the current workstation). At the operator's prior $540/mo cloud baseline, Tier 2 is cost-neutral-to-positive over 5 years (break-even at ~$430 CAD/mo cloud spend).

- **Hard constraints prevent recurring mistakes.** The session established three non-negotiable rules: (1) no >100 MB downloads without explicit per-path authorization, (2) never write model data to WSL root (always `/mnt/models` or `/mnt/h/models-cold`), (3) never edit second-brain directly — always use `tools.gateway contribute`. These were reinforced after operator caught and reverted unauthorized brain edits on 2026-04-24.

- **Privacy/provenance matters more than raw cost.** Ollama Cloud has a hard policy boundary: "Do not use Ollama Cloud for employer-adjacent work with private repos." The shared pool, opaque routing, and "prototyping only" framing make it unsuitable for client or employer work. OpenRouter (with provider pinning) or Local are the only options for that class of work.

## Relationships

- [[aicp-session-2026-04-23-handoff]] — yesterday's handoff (starting point for this session)
- [[src-doc-2026-05-16-sovereign-os-macro-arc-plan]] — related plan-agent macro-arc for sovereign-os foundation phase
- [[wiki/backlog/milestones/sain-01-sovereign-node]] — sovereign node milestone (operator hardware target)
- [[wiki/comparisons/kimi-k2-6-access-paths-openrouter-ollama-cloud-local]] — K2.6 access path comparison (Ollama Cloud privacy boundary documented here)
- [[wiki/sources/src-oolong-evaluating-long-context-reasoning-and-aggregation-capabilities]] — related long-context reasoning benchmark paper
- [[wiki/sources/src-longbench-v2-towards-deeper-understanding-and-reasoning-on-realistic-long-contex]] — related long-context evaluation benchmark

## Key Files and References

- **Storage**: `docs/STORAGE.md`
- **Postmortem on two-day wrong-path execution**: `docs/POSTMORTEM-2026-04-24-k26-local-wrong-path.md`
- **Yesterday's handoff**: `docs/SESSION-2026-04-23-HANDOFF.md`
- **Brain — K2.6 access paths comparison**: `~/devops-solutions-research-wiki/wiki/comparisons/kimi-k2-6-access-paths-openrouter-ollama-cloud-local.md`
- **AICP K2.6 local backend**: `aicp/backends/k2_6_local.py`
- **AICP config**: `config/default.yaml` → `backends.k2_6_local` (enabled: true as of 2026-04-24)
- **K2.6 Q2 weights**: `/mnt/models/kimi-k2-6-q2/UD-Q2_K_XL/` (8 shards, 318 GB total)
- **llama.cpp build**: `/mnt/dev-envs/llama.cpp/build/bin/` (b8920 tag)

## Hard Constraints (for future sessions)

- **Never download > 100 MB without explicit operator authorization on specific path**
- **Never write model data to WSL root** — always `/mnt/models` (T0) or `/mnt/h/models-cold/` (T1)
- **Never edit the second-brain directly** — use `python3 -m tools.gateway contribute` instead
- **Sovereignty/client work never routes to Ollama Cloud** — per brain's comparison doc

## Next Steps (Operator-Decision Items)

### Immediate
- Decide cloud routing strategy: activate Ollama Cloud ($27/mo) + keep OpenRouter?
- Decide whether to tune local K2.6 now or leave until Tier 1/2 hardware
- Confirm whether to keep local llama-server running as sovereignty fallback

### Short-term (days/weeks)
- Add `ollama_cloud` backend adapter to AICP
- Update tier_map: sovereignty/client → k2_6_local, prototype/research → ollama_cloud
- Update `wiki/comparisons/kimi-k2-6-access-paths-openrouter-ollama-cloud-local.md` with llama.cpp substitution

### Medium-term (weeks/months)
- Monitor actual usage: does volume stay below 5.7M tokens/mo?
- 6-month checkpoint: is local K2.6 actually being used enough to justify Tier 1/2 hardware?
- Revisit Tier 2 hardware calculation if fleet scales past 5 persistent agents

### Long-term
- Wait for Blackwell consumer GPUs (RTX 60xx) — price/perf assessment before Tier 2+
- Monitor Kimi K3, Moonshot's next release
- Revisit Tier 3 if real workload justifies it

---

*End of synthesis — derived from `raw/articles/aicp-session-2026-04-24-handoff.md`*
