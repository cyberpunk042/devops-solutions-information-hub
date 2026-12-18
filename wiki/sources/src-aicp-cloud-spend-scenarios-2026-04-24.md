---
title: "Synthesis — AICP Cloud Spend Scenarios (2026-04-24): K2.6 Access-Path Economics, Smart-Routing Scenarios, 92% Reduction vs Prior Baseline"
type: source-synthesis
domain: ai-infrastructure
status: synthesized
confidence: high
maturity: seed
created: 2026-12-18
updated: 2026-12-18
sources:
  - id: aicp-cloud-spend-scenarios-2026-04-24
    type: documentation
    file: raw/articles/aicp-cloud-spend-scenarios-2026-04-24.md
    ingested: 2026-04-23
    url: "devops-expert-local-ai:docs/CLOUD-SPEND-SCENARIOS-2026-04-24.md"
    description: "Clean cost analysis of the three cloud/local access paths for K2.6 (and GLM 4.7, other cloud models) from the AICP (AI Cloud Platform) operator analysis of 2026-04-24: OpenRouter pay-per-token vs Ollama Cloud flat-rate vs local llama-server, with breakeven math, workload-to-path routing rules, four projected spend scenarios, and a 5-year cloud-only projection. Standalone economics reference — no mission/hardware bias."
tags:
  - aicp
  - cost-analysis
  - kimi-k2-6
  - openrouter
  - ollama-cloud
  - cloud-routing
  - token-economics
  - sovereignty
  - ai-infrastructure
  - budget-planning
relationships:
  - verb: COMPARES TO
    targets:
      - Kimi K2.6 Access Paths — OpenRouter vs Ollama Cloud vs Local KTransformers
  - verb: RELATES TO
    targets:
      - Synthesis — AICP Hardware Build Scenarios — Local K2.6 Inference Platforms
  - verb: BUILDS ON
    targets:
      - Synthesis — AICP Hardware Build Scenarios — Local K2.6 Inference Platforms
---

# Synthesis — AICP Cloud Spend Scenarios (2026-04-24): K2.6 Access-Path Economics, Smart-Routing Scenarios, 92% Reduction vs Prior Baseline

> [!info] Source Reference
>
> | Attribute | Value |
> |-----------|-------|
> | Title | CLOUD-SPEND-SCENARIOS-2026-04-24 |
> | Project | AICP (AI Cloud Platform), operator stack `devops-expert-local-ai` |
> | Date | 2026-04-24 |
> | Type | Strategic cost-analysis document (standalone economics reference) |
> | Scope | K2.6 + GLM 4.7 + other cloud models, three access paths |
> | Companions | `HARDWARE-BUILD-SCENARIOS-2026-04-24.md`, `SESSION-2026-04-24-HANDOFF.md`, `MODEL-ECOSYSTEM-FULL-MAP-2026-04-24.md`, `SCALING-PROJECTION-5YR-2026-04-24.md` |
> | Prior baseline | ~$540 CAD/mo (Anthropic Opus sub + one other AI sub/API), currently disabled |

## Summary

This AICP document is a clean, bias-free economic analysis of the three paths to reaching K2.6 (and other cloud models): **OpenRouter** (pay-per-token), **Ollama Cloud Pro** (flat-rate), and **local llama-server** (electricity only). It establishes the token-volume breakeven math (~5.6M output tokens/mo between flat-rate and per-token), maps workload types to allowed paths under an operator privacy rule (no employer/client work through Ollama Cloud's shared pool), projects four realistic spend scenarios ($10–600+ CAD/mo), and shows that **smart cloud routing cuts the operator's prior $540/mo baseline to ~$41/mo at the active-developer profile — a 92% reduction ($2,460 over 5 years vs $32,400)** — with the single highest-ROI action being the switch from single-provider habit to smart-routed tiering, zero hardware required.

---

## The Three Access Paths

### Path A — OpenRouter (pay-per-token)

- **K2.6 pricing**: $0.80 USD/M input + $3.50 USD/M output ≈ $1.10 / $4.80 CAD; typical 30/70 in/out mix → **~$4 CAD per 1M tokens**
- **Catalog**: 300+ models (GPT-5, Claude, Llama, Qwen, others) at varying prices
- **AICP integration**: already shipped as `k2_6_openrouter` backend (E011-m002 done)
- **Privacy posture**: medium — can pin specific providers via OpenRouter routing options
- **Swarm support**: passes through Moonshot's native swarm API

### Path B — Ollama Cloud Pro (flat-rate)

- **Price**: $20 USD/mo ≈ **$27 CAD/mo**, unlimited K2.6 + GLM 4.7 + Kimi K2.6-Coder + other Ollama cloud models
- **Throughput**: shared pool, datacenter-class
- **AICP integration**: not yet built — needs an `ollama_cloud` backend adapter (`OLLAMA_API_KEY` already in operator's `.env`)
- **Privacy posture**: LOW — shared pool, opaque provider routing; the brain's source article frames it as "prototyping only"
- **Swarm support**: untested — flagged as unknown

### Path C — Local llama-server (current deployment)

- **Cost**: electricity only (~$300 CAD/yr at 24/7 operation)
- **Throughput**: ~0.3 tok/s today on X299 + 64 GB hardware; expected ~1–3 tok/s after tuning
- **AICP integration**: `k2_6_local` backend enabled and operational (cold call needs >600 s timeout)
- **Privacy posture**: HIGH — never leaves the machine
- **Swarm support**: full model capability exposed

---

## Breakeven Math

The $27 CAD/mo flat rate buys the equivalent of ~5.6M output tokens/mo at OpenRouter's ~$4.80 CAD/M output pricing; at a typical 30/70 mix that's **~8M total tokens/month breakeven**.

> [!abstract] Volume-based cost comparison (CAD, output tokens)
>
> | Output tokens/mo | OpenRouter | Ollama Cloud | Cheaper | Delta |
> |---|---|---|---|---|
> | 1M | $4.80 | $27 | OpenRouter | −$22.20 |
> | 3M | $14.40 | $27 | OpenRouter | −$12.60 |
> | **5.6M (breakeven)** | **$27** | **$27** | tie | $0 |
> | 30M | $144 | $27 | Ollama Cloud | −$117 |
> | 50M | $240 | $27 | Ollama Cloud | −$213 |
> | 100M | $480 | $27 | Ollama Cloud | −$453 |

Calibration anchors from the doc: light chat ≈ 100k–500k output/mo; a heavy Claude-Code day (8×200k sessions) ≈ 48M/mo; one 24/7 fleet agent ≈ 3.6M/mo; ten fleet agents ≈ 36M/mo; a 300-agent one-shot swarm ≈ 12M tokens per task.

Takeaways: <1M/mo → OpenRouter cheaper; 1–5M/mo → roughly tie (slight OR edge); >6M/mo → Ollama Cloud wins by a lot; >50M/mo → Ollama Cloud is 9–20× cheaper. The operator's prior $540/mo baseline, if it had been all K2.6, implied ~112M tokens/mo — deep into Ollama-Cloud-advantage territory (would have been ~$27/mo, a 20× saving).

---

## Privacy / Sovereignty Routing Rules

The doc encodes an operator rule captured in the brain's comparison page:

> [!warning] "Do not use Ollama Cloud for employer-adjacent work with private repos, regardless of cost math."
>
> Ollama Cloud is a shared inference pool with opaque provider routing; a single misrouted session could send private-repo context through it. **Route by session context, not preference or cost alone.** The anti-pattern to avoid is "default Ollama Cloud to always on" — the flat rate makes it cheap and `ollama launch` makes it trivially easy, which is exactly what creates the risk.

Authoritative workload → path mapping:

| Workload | Allowed paths |
|---|---|
| Wiki research, open-source reading, general learning | Any (Ollama Cloud, OpenRouter, Local) |
| Personal prototypes, experimental builds | Ollama Cloud (best $/token at volume) |
| AICP development (operator's own stack) | OpenRouter preferred (per-request cost visibility helps self-measurement) |
| Employer work, private repos, client code | OpenRouter with pinned vetted provider, OR Local |
| Monetizable work, audit-requiring sessions | OpenRouter with pinned provider |
| Offline / travel / outage resilience | Local only |
| 300-agent swarm orchestration | OpenRouter (swarm passes through) or Local (Ollama Cloud untested) |
| Large batch experimentation, no sensitive data | Ollama Cloud (cheapest at volume) |

---

## Projected Spend Scenarios (smart routing)

| Scenario | Profile | Monthly tokens | Routing mix | Monthly cost |
|---|---|---|---|---|
| A — Light personal | ex-current habit, occasional dev | ~2M | 100% OpenRouter K2.6 | ~$10 |
| B — Active developer (likely real use) | daily AICP dev + fleet experiments + occasional client work | ~15M | 70% Ollama Cloud / 20% OR pinned (~$14) / 10% Local | ~$41 |
| C — Fleet-scaled (10 agents daily) | AICP + 10 fleet agents | ~50M | 80% Ollama Cloud / 15% OR (~$36) / 5% Local | ~$63 |
| D — Heavy swarm + enterprise (theoretical) | 300-agent runs + multi-user + enterprise | ~300M | 50% Ollama Cloud / 40% OR (~$576) / 10% Local | ~$600+ |

At Scenario D only, local hardware investment starts to make serious economic sense; at A, B, and C it does not.

### 5-year cloud-only projection

| Scenario | Monthly | 5-year cost (CAD) |
|---|---|---|
| A: Light personal | $10 | $600 |
| B: Active developer | $41 | $2,460 |
| C: Fleet-scaled | $63 | $3,780 |
| D: Heavy swarm/enterprise | $600+ | $36,000+ |
| Prior baseline (unchanged) | $540 | $32,400 |

> [!tip] Smart routing (Scenario B) delivers a **92% reduction** from the prior pattern — $2,460 over 5 years vs $32,400.

Annual comparison at realistic use: Anthropic-only $6,480/yr; OpenRouter-only ~$720; Ollama-Cloud-only $324; smart-routing mix **$492**. At heavy use (Scenario C): $6,480+ / ~$2,160 / $324 / **$756**.

---

## Action Plan and Decision Tree

**Immediate — stop the cost bleed**: (1) don't renew the Anthropic Opus subscription when it lapses (~$240/mo saved); (2) activate Ollama Cloud Pro ($27/mo) for personal/AICP/research; (3) keep OpenRouter K2.6 for client/sovereignty-required work with a specific provider pinned via the `:provider` routing modifier; (4) keep local K2.6 running as sovereignty fallback (no recurring cost).

**Medium — enable routing**: build AICP's `ollama_cloud` backend adapter (mirroring `k2_6_openrouter`, pointing at `https://api.ollama.com` or `localhost:11434` via `ollama launch`); add it to `config/default.yaml` backends + tier_map; route by complexity + privacy context (wiki/research/prototype → `ollama_cloud`; AICP dev → `k2_6_openrouter` for cost visibility; client/private → `k2_6_local` first, fallback `k2_6_openrouter` with provider pin); document per-session profile routing.

**Long — monitor and adjust**: track monthly token volume per tier (`aicp --routing-report`, E011-m005); add OpenRouter overflow if Ollama volume exceeds what the flat rate sustains (they may throttle at very high volume); if the local tier sits <5% of requests, reconsider keeping the 53 GB RSS llama-server running when Windows needs memory.

The doc's per-session decision tree: employer/client/monetizable → OpenRouter pinned or Local; heavy volume (>5M output this session) → Ollama Cloud Pro; need per-request audit trail → OpenRouter; offline/sovereignty-mandatory → Local only; otherwise AICP dev → OpenRouter (cost visibility), research/prototype/volume → Ollama Cloud Pro.

---

## Key Insights

1. **Cost and privacy are separate axes; route on both.** The flat-rate path is cheapest at volume but LOW privacy; the itemized path costs more but supports pinned providers and audit trails. The doc refuses to collapse them into one "best path" — workload class decides first, volume decides second.

> [!tip] The single highest-ROI action from the entire analysis: switch from single-provider habit to smart-routed cloud-only tiering. Saves ~$6,000 CAD/year with zero hardware risk, preserves the mission (K2.6 everywhere, no Anthropic dependency), and keeps options open for hardware later.

2. **Flat-rate beats per-token only above ~5.6M output tokens/mo** — below that, pay-per-token is strictly cheaper, and "flat rate is always cheaper" is false for light users.

3. **The prior $540/mo baseline was ~20× overpriced for the actual workload** if that spend was K2.6-class volume; the baseline measured habit, not tokens.

4. **The "always on" anti-pattern is a privacy incident waiting to happen** — convenience (flat rate + trivial launch command) is precisely what makes accidental misrouting likely.

5. **Local throughput reality gates sovereignty claims** — at 0.3–1 tok/s on current hardware, most work still goes to cloud anyway; local is a fallback tier, not a daily driver, until hardware improves (see the companion hardware analysis for when that happens).

6. **Scope boundary**: this doc answers only "which cloud path per session" — the hardware-buy question, local-state question, and the 2-day wrong-path postmortem are explicitly deferred to the three companion documents.

---

## Open Questions

> [!question] Untested assumptions carried by the doc (Requires: monitoring data)
>
> - Does Ollama Cloud throttle or degrade at sustained very-high volume (fleet scale)? The doc assumes overflow to OpenRouter may be needed but has no measurement.
> - Is Ollama Cloud's swarm support functional at all? Flagged "untested" — relevant to any 300-agent orchestration plan.
> - Will the `ollama_cloud` AICP backend adapter (medium-term action) actually get built, and does routing-by-context hold up in practice?

---

## Relationships

- COMPARES TO: [[kimi-k2-6-access-paths-openrouter-ollama-cloud-local|Kimi K2.6 Access Paths — OpenRouter vs Ollama Cloud vs Local KTransformers]] — this doc is the 2026-04-24 standalone economics that the comparison page operationalizes as a per-session decision flow
- RELATES TO: [[src-aicp-hardware-build-scenarios-2026-04-24|Synthesis — AICP Hardware Build Scenarios]] — companion document; hardware break-even cloud spend (~$256–995 CAD/mo by tier) is the other half of the build-vs-rent question
- BUILDS ON: [[src-aicp-hardware-build-scenarios-2026-04-24|Synthesis — AICP Hardware Build Scenarios]] — the cloud-economics baseline against which hardware TCO is judged

## Backlinks

[[kimi-k2-6-access-paths-openrouter-ollama-cloud-local|Kimi K2.6 Access Paths — OpenRouter vs Ollama Cloud vs Local KTransformers]]
[[Synthesis — AICP Hardware Build Scenarios]]
