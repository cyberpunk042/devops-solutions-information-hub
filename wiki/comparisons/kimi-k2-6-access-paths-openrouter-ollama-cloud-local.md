---
title: Kimi K2.6 Access Paths — OpenRouter vs Ollama Cloud vs Local KTransformers
aliases:
  - "Kimi K2.6 Access Paths — OpenRouter vs Ollama Cloud vs Local KTransformers"
  - "K2.6 Access Path Comparison"
  - "Which K2.6 path to pick"
type: comparison
domain: ai-models
layer: 5
status: synthesized
confidence: high
maturity: growing
created: 2026-04-23
updated: 2026-12-25
sources:
  - id: k2-6-synthesis
    type: wiki
    file: wiki/sources/tools-integration/src-kimi-k2-6-moonshot-agent-swarm.md
    description: "The parent synthesis — architecture, benchmarks, deep analysis including the Three Access Paths section this comparison operationalizes"
  - id: k2-6-openrouter-pricing
    type: api-documentation
    url: https://openrouter.ai/moonshotai/kimi-k2.6
    title: "Kimi K2.6 — API Pricing & Providers | OpenRouter"
  - id: k2-6-ollama-cloud-njenga
    type: article
    url: https://medium.com/@joe.njenga/i-tried-kimi-k2-6-on-claude-code-and-forgot-opus-4-6-exists-5d9ba4c01911
    file: raw/articles/kimi-k2-6-claude-code-ollama-cloud-joe-njenga-medium.md
    title: "I Tried Kimi k2.6 on Claude Code (And Forgot Opus 4.6 Exists) — Joe Njenga"
  - id: openrouter-live-fetch-2026-12-25
    type: api-documentation
    url: https://openrouter.ai/api/v1/models
    title: "OpenRouter /api/v1/models — live catalog fetch 2026-12-25 (K2.6 $0.65/$3.41 @262K unchanged; K3/K3.1-Pro/K2.7-code/GLM-5.4/Opus-5.6/GPT-5.5 verified)"
    ingested: 2026-12-25
  - id: provider-check-watchlist-rebaseline-2026-12-25
    type: wiki
    file: wiki/config/provider-pricing-cache.json
    title: "provider-pricing cache — 21-model watchlist snapshot accepted 2026-12-25 (evolution-agent)"
    ingested: 2026-12-25
tags: [comparison, kimi, k2-6, openrouter, ollama-cloud, ktransformers, routing, access-paths, cost-optimization, privacy, decision-support]
---

# Kimi K2.6 Access Paths — OpenRouter vs Ollama Cloud vs Local KTransformers

## Summary

Three ways to reach K2.6: **OpenRouter** (pay-per-token cloud), **Ollama Cloud** (flat-rate cloud), and **Local KTransformers / llama.cpp** (on-device). The parent [[src-kimi-k2-6-moonshot-agent-swarm|K2.6 synthesis]] describes each. This page operationalizes the choice — a decision flow the operator can consult per session, grounded in cost math, privacy posture, and throughput reality.

> [!warning] Superseded summary (2026-04-23) — read the 2026-04-24 update below
> Prior short version said "OpenRouter as the daily default." That framing was written before AICP's 2026-04-24 empirical analysis. The actual daily-default answer depends on whether the session is personal or client.

> [!success] Current short version (post-AICP 2026-04-24 framework)
> **Ollama Cloud Pro is the personal-daily default** (flat rate, mission-aligned open-weight, $27 CAD/mo). **OpenRouter is the client-daily default** (per-request visibility, pinnable provider). **Local is a sovereignty-insurance fallback**, not a primary path — measured 0.3 tok/s on operator's Tier-0 hardware is technically-working, not practically-usable. See [[ai-infrastructure-decision-framework-2026|AI Infrastructure Decision Framework 2026]] for the full four-phase framework this update feeds into. All three coexist in AICP's `tier_map` — the choice is per-invocation, not a one-time commitment.

> [!info] Pricing drift — 2026-12-23 (live OpenRouter fetch)
> K2.6 per-token pricing on OpenRouter has moved since this page's 2026-04 cost
> math: now **$0.65/M input · $3.41/M output at 262,144 ctx** (was $0.745/$4.655
> at 256K) — see the 2026-12-23 banner on
> [[ai-model-provider-harness-decision-matrix-2026|AI Model × Provider × Harness
> Decision Matrix 2026]]. K2.6's OpenRouter listing is older-generation now
> (K3/K3.1 and K2.7-code also listed). The decision *flow* here is unaffected;
> do not quote the 2026-04 dollar figures as current.
>
> [!success] Re-baseline — 2026-12-25 (evolution-agent, live OpenRouter fetch)
> The provider-check watchlist was expanded 16 → 21 models against the live
> `/api/v1/models` catalog (all 21 found, cache re-snapshotted, diff re-run
> clean): `google/gemini-2.5-pro` retired (delisted from OpenRouter — it had
> been the persistent `15/16 found`), and six current-generation listings
> added with verified prices: **Kimi K3 $0.192/$15.90 (1M ctx) · Kimi K3.1-Pro
> $0.30/$8.00 (1M) · Kimi K2.7-code $0.63/$3.50 (262K) · GLM 5.4 $1.40/$4.40
> (1M) · Claude Opus 5.6 $4/$20 (1M) · GPT-5.5 $5/$30 (1.05M)**. K2.6 itself
> is unchanged at $0.65/$3.41 (262K) — the 2026-12-23 drift banner above
> still holds. `--health`: 11/11 providers reachable (2026-12-25).

## Comparison Matrix

> [!abstract] Three K2.6 Access Paths
>
> | Dimension | OpenRouter | Ollama Cloud Pro | Local KTransformers |
> |---|---|---|---|
> | **Where inference runs** | Moonshot or provider-routed host | Ollama-managed cloud host | This machine (19 GB VRAM + 64 GB RAM + NVMe) |
> | **Cost model** | $0.80/M input + $3.50/M output | $20/month flat (all cloud models) | $0/token (electricity only) |
> | **Setup command** | `aicp --backend k2_6_openrouter "..."` (wired, E011 M002 done) | `ollama launch claude --model kimi-k2.6:cloud` | `python -m ktransformers.local_chat ...` (E008 M003 pending) |
> | **Claude Code integration** | `ANTHROPIC_BASE_URL` + OpenRouter API key → transparent | `ollama launch claude` wraps env vars; endpoint at `localhost:11434` | Via KTransformers OpenAI-compat server |
> | **Provider control** | Pin high-quality providers via OpenRouter's routing options | Opaque — which Ollama host, which quantization | Full — known Unsloth Q2 GGUF |
> | **Throughput** | Provider-dependent; generally fast | Managed pool, shared | ~3-10 tok/s on operator hardware |
> | **Per-request cost visibility** | Yes — OpenRouter itemizes | No — flat subscription | N/A — no per-request cost |
> | **Agent Swarm (300-agent) API** | Passes through from Moonshot — documented | Ollama layer behavior unknown — untested | Full model capability; configure directly |
> | **Privacy posture** | Medium — routed through OpenRouter + a provider | **Low** — explicit "prototyping only" from [[src-kimi-k2-6-ollama-cloud-njenga\|Njenga walkthrough]]; shared pool | **High** — never leaves the machine |
> | **Offline capability** | No (requires network) | No | Yes |
> | **Data retention risk** | Governed by OpenRouter + provider TOS | Governed by Ollama TOS; author frames as unsuitable for client work | None |
> | **Breakeven vs per-token** | baseline | ≥ ~5.7M output tokens/month | No per-token floor |

## Key Insights

> [!abstract] Cost curves cross at ~5-6M output tokens/month
>
> OpenRouter K2.6 at $3.50/M output means $20/month buys ~5.7M output tokens. A single heavy Claude-Code session produces ~200-500K output tokens; 20-30 sessions/month of heavy use = 4-15M output tokens.
>
> - **Light use** (occasional prototyping, <5M output tokens/month) → **OpenRouter cheaper**
> - **Heavy daily use** (constant iteration, >5M output tokens/month) → **Ollama Cloud cheaper**
> - **Privacy-critical work at any volume** → **Local** (cost per token doesn't apply)

> [!warning] The privacy asymmetry is NOT a cost question
>
> Ollama Cloud is priced to encourage volume but the author of the source walkthrough explicitly draws a line: **prototyping only, not client/monetizable work**. The flat-rate pricing makes it tempting to route everything through it, and `ollama launch` makes the flip trivially easy — which is exactly what creates the risk. A single misrouted session can send private-repo context through a shared pool.
>
> Operator rule of thumb (per conversation 2026-04-23): **Do not use Ollama Cloud for employer-adjacent work with private repos, regardless of cost math.**

> [!tip] The three paths are complementary, not substitutes
>
> Configure all three in AICP's `tier_map`. Route by session context, not by preference:
>
> - Wiki / open-source / research reading → any
> - AICP self-development (operator's own code) → OpenRouter (per-request cost visibility when running the harness against AICP itself)
> - Personal prototypes, experimental builds, volume-heavy iteration → Ollama Cloud
> - Employer work, private repos, client-connected sessions → Local (when E008 M003 lands) or OpenRouter with a vetted provider
> - Offline sessions (travel, outages, sovereignty needs) → Local only

> [!info] Agent Swarm is a real differentiator — and only some paths expose it
>
> K2.6's 300-sub-agent orchestration is model-native. The full swarm API is documented on Moonshot's direct API; OpenRouter passes it through; **Ollama Cloud's compatibility layer behavior for this specific capability is not tested in the source walkthrough**. Local KTransformers exposes the full model. If swarm-heavy orchestration matters for a workload, lean toward OpenRouter or Local, not Ollama Cloud.

## Deep Analysis

### OpenRouter — the per-request-visibility path

> [!tip] Read this when
> You want per-request cost tracking, provider-quality control, or you're doing client-adjacent work and need audit trails.

**Strengths:**
- Integrated into AICP already (E011 M002 shipped; `k2_6_openrouter` backend adapter)
- Circuit breakers wired per-backend (E011 M004), failover chain configured
- Cost visibility per request — operator can see exactly what each session costs
- Provider routing: OpenRouter lets you pin high-quality providers and avoid low-quality ones
- Works today end-to-end — smoke-verified 2026-04-22

**Weaknesses:**
- Per-token pricing means unpredictable monthly spend — can blow a budget with a single agent-swarm run
- Provider-routed inference introduces variance (latency, quantization depth, uptime)
- Requires network

**Ideal use:** daily driver. Anything except explicit prototyping volume and explicit offline/privacy needs.

### Ollama Cloud Pro — the flat-rate prototyping path

> [!tip] Read this when
> You're iterating heavily on a prototype, expect >5M output tokens/month, and the workload doesn't touch sensitive code.

**Strengths:**
- $20/month flat — predictable cost; unlimited iterations within the plan
- Single command (`ollama launch claude --model kimi-k2.6:cloud`) to flip a session to cloud
- All Ollama cloud models (GLM 4.7, others) included in the same plan — optionality
- Zero setup beyond the Ollama login

**Weaknesses:**
- Opaque provider / quantization — can't pin quality
- Privacy posture flagged as "prototyping only" by the source article itself
- Agent Swarm API compatibility untested
- Shared pool — possible throttling, latency variance
- Flat rate means no incentive to route short queries away → encourages over-use

**Ideal use:** personal prototypes, experimental builds, and volume-heavy iteration where per-request cost tracking would be noise and the code is not sensitive.

### Local KTransformers (K2.6 Q2) — the sovereignty path

> [!tip] Read this when
> The workload cannot leave the machine (client confidentiality, employer private repos, operator's own credentials in scope), OR you need offline capability, OR you're pushing toward the $0-target across the month.

**Strengths:**
- $0 per inference token (electricity only)
- Never leaves the machine — full data sovereignty
- Full model capability exposed (including Agent Swarm API)
- Offline-capable
- Known Unsloth Q2 GGUF (340 GB) — you control the exact quantization

**Weaknesses:**
- **Blocked on E008 M003** — dual-GPU optimization YAML not yet authored; handoff pitfall #3 warns naive run can OOM on 11+8 split
- ~3-10 tok/s realistic — not interactive feel for chat; viable for batch/long-horizon
- 340 GB GGUF storage footprint on `/mnt/models`
- Setup effort to reach first-light (CUDA + KTransformers + tensor mapping)

**Ideal use:** client work, employer-adjacent sessions touching private repos, credential-scoped work, offline sessions, $0-target background jobs.

## Recommendation

> [!success] Pick per session, not per project (updated 2026-04-23 after AICP 2026-04-24 postmortem)
>
> | Your session involves | Path | Why |
> |---|---|---|
> | Wiki work, open-source research, reading public code, AICP self-development | **Ollama Cloud Pro** (personal daily default) | Flat $27 CAD/mo; mission-aligned (open-weight); non-sensitive → shared pool acceptable |
> | Employer repo, client code, credential-adjacent, monetizable work | **OpenRouter with pinned vetted provider** | Per-request cost visibility; provider-level quality pin; never Ollama shared pool |
> | Short-horizon / light-volume one-off (<5M output tokens/mo) | **OpenRouter** (pay-per-token) | Below Ollama Pro breakeven; per-request billing cheapest |
> | Long-horizon batch job that can tolerate 0.3 tok/s | **Local** llama.cpp | Sovereignty fallback; $0 marginal; actually usable at that throughput floor only for batch |
> | Offline, travel, outage, regulatory data-residency | **Local** only | Sovereignty is the point; cost is secondary |
> | 300-agent swarm orchestration | **OpenRouter** or **Local** | Ollama Cloud's compatibility layer untested for swarm API |
> | Pure coding with cost-sensitivity and willing to accept closed-weight | **OpenRouter `gpt-5.1-codex-mini`** ($0.25/$2) | Cheaper than K2.6 for pure coding; mission-exception, log it |

> [!warning] Anti-patterns to avoid (extended post-postmortem)
>
> - **Don't route by preference** — the "which is cheapest right now" question is answered by session cost, not model vibe.
> - **Don't default Ollama Cloud to "always on" for everything** — the flat rate masks the privacy cost of misrouted sessions. Use it as the **personal-work** default, not the **all-work** default.
> - **Don't treat "local K2.6 is running" as "local K2.6 is usable."** 0.3 tok/s on Tier-0 hardware is a sovereignty-insurance proof, not a functioning inference tier. Batch-tolerant work only.
> - **Don't wait for Tier-1/2/3 hardware upgrade** to choose between 5a and 5b — they're independently usable today. Hardware is a separate Phase-3 decision per the [[ai-infrastructure-decision-framework-2026|framework]].

## Relationships

- COMPARES TO: [[src-kimi-k2-6-moonshot-agent-swarm|Synthesis — Kimi K2.6: Moonshot's 1T/32B-Active Open-Weight Agentic Frontier Model]]
- BUILDS ON: [[2026-consumer-hardware-ai-stack|2026 Consumer-Hardware AI Stack]]
- RELATES TO: [[cli-tools-beat-mcp-for-token-efficiency|CLI Tools Beat MCP for Token Efficiency]]
- RELATES TO: [[mcp-vs-cli-for-tool-integration|Decision — MCP vs CLI for Tool Integration]]
- RELATES TO: [[second-brain-custom-model-strategy|Second-Brain Custom Model Strategy]]
- FEEDS INTO: [[model-local-ai|Model — Local AI]]
- DEMONSTRATES: [[declarations-are-aspirational-until-infrastructure-verifies-them|Principle 4 — Declarations Aspirational Until Verified]] — privacy claims for each path distinguished by verified behavior, not brand promise

## Backlinks

[[src-kimi-k2-6-moonshot-agent-swarm|Synthesis — Kimi K2.6: Moonshot's 1T/32B-Active Open-Weight Agentic Frontier Model]]
[[2026 Consumer-Hardware AI Stack]]
[[cli-tools-beat-mcp-for-token-efficiency|CLI Tools Beat MCP for Token Efficiency]]
[[mcp-vs-cli-for-tool-integration|Decision — MCP vs CLI for Tool Integration]]
[[second-brain-custom-model-strategy|Second-Brain Custom Model Strategy]]
[[Model — Local AI]]
[[declarations-are-aspirational-until-infrastructure-verifies-them|Principle 4 — Declarations Aspirational Until Verified]]
[[src-aicp-perspective-ai-infrastructure-decision-2026-04-24|Synthesis — AICP AI Infrastructure Decision Framework (2026-04-24): Hardware as Capability Insurance, Not Cost Optimization]]
[[src-aicp-cloud-spend-scenarios-2026-04-24|Synthesis — AICP Cloud Spend Scenarios (2026-04-24): K2.6 Access-Path Economics, Smart-Routing Scenarios, 92% Reduction vs Prior Baseline]]
[[src-aicp-model-ecosystem-full-map-2026-04-24|Synthesis — AICP Model Ecosystem Full Map (2026-04-24): Verified Provider Pricing, Corrected Hallucinations, and the Real Cost of Every Access Tier]]
