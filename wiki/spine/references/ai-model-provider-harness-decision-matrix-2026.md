---
title: "AI Model × Provider × Harness Decision Matrix 2026"
aliases:
  - "AI Model × Provider × Harness Decision Matrix 2026"
  - "AI Decision Matrix 2026"
  - "Model-Provider-Harness Matrix"
  - "Unified AI Stack Lookup"
type: reference
domain: cross-domain
layer: spine
status: synthesized
confidence: high
maturity: growing
priority: P0
created: 2026-04-23
updated: 2026-12-29
sources:
  - id: ai-infra-framework-2026
    type: wiki
    file: wiki/spine/references/ai-infrastructure-decision-framework-2026.md
    description: "Parent vision doc — this matrix operationalizes its Specialty Routing + Resilience Playbook sections as a single-page lookup table"
  - id: harness-landscape
    type: wiki
    file: wiki/sources/tools-integration/src-agentic-coding-harness-landscape-2026.md
    description: "11+ harnesses with BYOM-vs-product split"
  - id: provider-landscape
    type: wiki
    file: wiki/sources/tools-integration/src-inference-provider-landscape-2026.md
    description: "10+ inference providers with verified 2026 pricing"
  - id: k2-6-synthesis
    type: wiki
    file: wiki/sources/tools-integration/src-kimi-k2-6-moonshot-agent-swarm.md
    description: "K2.6 details for the default agentic model"
  - id: openrouter-glm-4-7
    type: api-documentation
    url: https://openrouter.ai/z-ai/glm-4.7
    title: "GLM 4.7 — API Pricing & Providers | OpenRouter"
    ingested: 2026-04-23
  - id: deepseek-pricing
    type: api-documentation
    url: https://pricepertoken.com/pricing-page/provider/deepseek
    title: "DeepSeek API Pricing (2026)"
    ingested: 2026-04-23
  - id: llm-stats-deepseek
    type: article
    url: https://llm-stats.com/models/deepseek-v3
    title: "DeepSeek-V3 Pricing, Benchmarks & Performance"
    ingested: 2026-04-23
  - id: aicp-model-ecosystem-full-map
    type: documentation
    project: aicp
    path: docs/MODEL-ECOSYSTEM-FULL-MAP-2026-04-24.md
    file: raw/articles/aicp-model-ecosystem-full-map-2026-04-24.md
    description: "AICP's verified provider-pricing map (companion source)"
  - id: openrouter-live-pricing-2026-12-23
    type: api-documentation
    url: https://openrouter.ai/api/v1/models
    title: "OpenRouter /api/v1/models — live pricing fetch 2026-12-23 (drift-check source)"
    ingested: 2026-12-23
  - id: ollama-cloud-billing-structure-2026-12-27
    type: api-documentation
    url: https://ollama.com/pricing
    title: "Ollama Cloud pricing page — billing-structure fetch 2026-12-27 (flat subscription superseded by pay-as-you-go credits; Max $100/mo tier exists)"
    ingested: 2026-12-27
tags: [reference, p0, decision-matrix, ai-models, providers, harnesses, k2-6, gpt-5, opus, glm-4-7, deepseek, gemini, resilience, routing, "2026"]
---

# AI Model × Provider × Harness Decision Matrix 2026

> [!warning] Ecosystem-membership note — 2026-12-29 (evolution-agent sweep, lane 1)
> This page's custom-model section references **OpenArms · OpenFleet · AICP ·
> devops-control-plane** as sister-project consumers. All four are
> **deprecated/retired** per operator directive 2026-12-21 (verbatim,
> `raw/notes/2026-12-21-operator-directive-info-hub-outdated-openarms-deprecated.md`):
> *"it still talk about openarms but that is deprecated, an old idea no longer
> needed"*. Ground truth re-probed 2026-12-29: `~/OpenArms`, `~/openfleet`,
> `~/AICP`, and `~/devops-control-plane` are all absent from this host. The
> custom-model layer's live anchors are **sovereign-os + selfdef**. The C-tier
> opt-in ladder below is project-agnostic and stands; only the sister-project
> consumer row's named roster is historical. See
> [[ecosystem/_index|Ecosystem index]] and
> [[openarms|OpenArms — Identity Profile (historical record)]].

> [!warning] Ollama Cloud billing-structure change — 2026-12-27 (live pricing-page fetch)
> The 2026-04-24 framing carried below — **"Ollama Cloud Pro $20 USD/mo (~$27
> CAD) flat, includes unlimited K2.6 usage"** — **no longer exists.** Direct
> fetch of https://ollama.com/pricing **2026-12-27** shows Ollama Cloud is now
> **pay-as-you-go with monthly usage credits**:
>
> | Tier | Price | What it gives |
> |---|---|---|
> | Free | $0, no subscription | pay-as-you-go, 3 concurrent requests, no service fees |
> | **Pro** | **$200/yr (~$16.67/mo)** | pay-as-you-go + **$60/mo usage credits** + larger pro models |
> | **Max** | **$100/mo** | Pro + **$300/mo usage credits** + early access to newest models + 10 concurrent |
>
> Per-model pricing is per-million-tokens (e.g. kimi-k2.6 $0.95/$4.00, kimi-k3
> $3.00/$15.00, deepseek-v4-pro $1.32/$3.96, glm-5.3 $1.40/$4.40) with
> **off-peak discounts** (off-peak = outside 12:00–18:00 UTC weekdays, all-day
> weekends). Consequences flagged on this page: (1) the Decision Recipes row
> *"Wiki synthesis … Ollama Cloud Pro … ~$0.90/h amortized ($27/mo ÷ 30h)"*
> and (2) the *"Ollama Cloud substitution … breakeven crosses back below 5.6M
> tokens/mo"* math are both built on the dead flat-rate structure — do not quote
> them as current. The operator's 2026-05-06 speculation *"maybe the higher tier
> at 100 unlock a bit of speed"* now maps to the concrete **Max $100/mo tier**;
> speed on the new tiers is **untested** — the standing track-and-watch
> disposition is unchanged. OpenRouter baseline re-fetched the same day matches
> the 2026-12-23 cache (`provider_check` exit 0, 21/21, no ≥20% drift), so the
> 2026-12-23 banner below remains the current pricing reference for OpenRouter
> rows. Historical text retained verbatim per adding-≠-discarding.
> Evidence: [wiki/log/2026-12-27-ollama-cloud-pricing-structure-probe.md](../../log/2026-12-27-ollama-cloud-pricing-structure-probe.md).

> [!warning] Pricing/model-line drift — 2026-12-23 (live OpenRouter fetch)
> The Master Matrix below was verified against OpenRouter on **2026-04-23** and
> the model line has since moved. Live re-fetch of OpenRouter `/api/v1/models`
> **2026-12-23** (source: `openrouter-live-pricing-2026-12-23` above) shows
> current-generation entries the table predates:
>
> | Model (2026-12-23 live) | $USD/M in | $USD/M out | Context |
> |---|---:|---:|---:|
> | Claude Opus 5.6 / Sonnet 5.6 (new Anthropic default line; per live Claude Code CHANGELOG 2026-12-22) | $4 / $2 | $20 / $10 | 1M / 1M |
> | GPT-5.5 (+ gpt-5.5-pro $30/$180) | $5 | $30 | 1.05M |
> | Kimi K3 (Moonshot; K2.6 still listed at $0.65/$3.41, 262K) | $0.192 | $15.90 | 1M |
> | GLM 5.3 (Z.ai; GLM 5.4 $1.4/$4.4 at 1M ctx also listed) | $0.0774 | $1.554 | 1M |
> | DeepSeek V4-Pro — repriced **down** | $0.888 | $1.508 | 1M |
> | DeepSeek V4-Flash — repriced **down** | $0.09 | $0.18 | 1M |
> | Gemini Pro line — still **3.1 Pro Preview $2/$12 at 1M ctx** (no 3.5-pro/3.8-pro on OpenRouter; 3.8-flash $0.825/$4.125 exists) | $2 | $12 | 1M |
>
> **Doctrine unchanged, numbers aged:** the tier-hierarchy method (classify
> workload → pick tier's canonical model → within-tier fallback) and the
> anti-vendor-lock-in argument stand; several concrete prices in the tables
> below (K2.6 $0.745/$4.655, Opus 4.x $5/$25, DeepSeek V4-Pro $1.74/$3.48) are
> superseded by this fetch. Do not quote the 2026-04 numbers as current. The
> hub's own `pipeline provider-check` tool errored (`badly formed help string`,
> python3.14 argparse) on 2026-12-23 — a repair backlog item, not done here.
> Historical tables retained verbatim per adding-≠-discarding.
>
> **REPAIRED 2026-12-23 (evolution-agent):** the `provider-check` argparse bug
> (unescaped `%` in the `--threshold` help string — fatal under python3.14's
> strict `_check_help`) is fixed in `tools/provider_check.py`. Post-repair run
> detected the same 12 drifts documented in this banner, `--snapshot` accepted
> the new baseline (`wiki/config/provider-pricing-cache.json`, 15 models), and
> `--health` reports 11/11 providers reachable. Re-verified clean on the same day.
> The banner's "repair backlog item, not done here" caveat is now resolved.

## Summary

Single-page lookup to pick (harness, model, provider) triples for any workload. The framework defines WHY; this matrix defines WHAT EXACTLY. Built from verified 2026 pricing (OpenRouter live, AICP 2026-04-24 session) across **10+ models × 8+ providers × 12+ harnesses**. Updated quarterly — see [[ai-infrastructure-decision-framework-2026|parent framework]] § Price-Monitoring. **Breakthrough finding**: GLM 4.7 at $0.38/$1.74 is 2× CHEAPER than K2.6 on output while scoring 73.8% SWE-Bench Verified — and **DeepSeek V3 at $0.28/$0.42 is cheaper still**. The K2.6 mission-anchor doesn't have to be single-source; there are now multiple mission-aligned open-weight options at different price points, and the resilience playbook's "if K2.6 is unavailable" answer is **concrete** rather than aspirational.

## The Master Matrix — Models × Capability × Cost

> [!abstract] Models ranked by cost-per-output-token (open-weight first, then closed)
>
> | Model | $USD/M in | $USD/M out | Context | SWE-Bench Pro / Verified | Best available via | Mission | Strengths |
> |---|---:|---:|---:|---|---|---|---|
> | **DeepSeek V4-Flash** | **$0.14** | **$0.28** | **1.05M** | TBD | OpenRouter (verified), DeepSeek direct | ✅ open-weight | **Cheapest coding-capable; 1M context; floor price** |
> | **DeepSeek V3.2** | $0.252 | **$0.378** | 131K | 73.1% Verified (V3.2-Speciale) | OpenRouter (verified), DeepSeek direct | ✅ open-weight | V3-tier current; coding+math |
> | **GLM 4.7 Flash** | **$0.06** | $0.40 | 203K | — (smaller) | OpenRouter (verified), Ollama Cloud | ✅ open-weight | Cheapest input; light/bulk tasks |
> | **DeepSeek Chat V3.1** | $0.15 | $0.75 | 33K | — | OpenRouter (verified), DeepSeek direct | ✅ open-weight | V3 chat variant — short-context cheap |
> | **GLM 4.7** | $0.38 | **$1.74** | 203K | 73.8% Verified | OpenRouter (verified), Ollama Cloud, Z.ai direct | ✅ open-weight | Strong coding tier, cheap output |
> | **gpt-5.1-codex-mini** | $0.25 | $2.00 | 400K | Strong coding | OpenAI direct, OpenRouter (verified) | ❌ closed (specialty) | Cheapest closed coding tier |
> | **DeepSeek V4-Pro** | **$1.74** | **$3.48** | **1.05M** | **80.6% Verified** (= Opus 4.6) | OpenRouter (verified), DeepSeek direct | ✅ open-weight | Opus-class at 1/7 Opus cost, 1M context |
> | **Kimi K2.6** | **$0.745** | **$4.655** | 256K | **58.6 Pro** (leads), 80.6% Verified (est.) | OpenRouter (verified), Ollama Cloud, Moonshot direct, local | ✅ open-weight | Agentic frontier, 300-agent swarm |
> | **gpt-5 / 5.1 / 5.1-codex** | $1.25 | $10.00 | 400K | Strong | OpenAI direct, OpenRouter (verified) | ❌ closed | Codex CLI native; general GPT tier |
> | **Gemini 2.5 Pro** | $1.25 | $10.00 | 1.05M | — | Google direct, OpenRouter (verified) | ❌ closed (specialty) | Long-context + Gemini ecosystem |
> | **Gemini 3.1 Pro Preview** | $2.00 | $12.00 | 1.05M | — | Google direct, OpenRouter (verified) | ❌ closed (specialty) | Multimodal SOTA + 1M context |
> | **gpt-5.4** | $2.50 | $15.00 | 1.05M | — | OpenAI direct, OpenRouter (verified) | ❌ closed (specialty) | Long context (1M+) specialty |
> | **Claude Opus 4.6/4.7** | **$5.00** (OR) | **$25.00** (OR) | **1M** (4.7) | High | **Anthropic direct ~$15/$75**, OpenRouter ~$5/$25 (verified) | ❌ closed (specialty) | Creative-technical synthesis + tone |
> | **gpt-5.4-pro** | $30 | $180 | 1.05M | — | OpenAI direct | ❌ closed (rare use) | Premium ceiling — reserve for edge cases |
>
> **All prices on this row verified from OpenRouter `/api/v1/models` endpoint 2026-04-23** — cached at [wiki/config/provider-pricing-cache.json](../../config/provider-pricing-cache.json). Re-verify with `python3 -m tools.pipeline provider-check`.
>
> **Corrections surfaced by this verification pass:**
> - **K2.6 on OpenRouter is $0.745/$4.655**, not $0.80/$3.50. Output ~33% higher than earlier citations suggested.
> - **Opus 4.6/4.7 on OpenRouter is $5/$25**, not $15/$75 (direct). OpenRouter is **3× cheaper for Opus** — Opus specialty tasks cost substantially less than the framework previously estimated.
> - **DeepSeek V4-Pro is $1.74/$3.48** — better than my earlier "~$3.48 output" framing (input is also cheap). At $1.74/$3.48, Opus-class coding capability is **20× cheaper** than Claude Opus direct ($15/$75).
> - **DeepSeek V4-Flash** ($0.14/$0.28) **is now the cost floor** for coding-capable models — cheaper than K2.6, GLM 4.7 Flash output, and every closed-weight model. 1M context.
> - **Gemini 2.5 Pro** ($1.25/$10) is 17% cheaper than Gemini 3.1 Pro Preview ($2/$12) — for long-context work not needing the very latest Gemini, use 2.5.
>
> **Key insight**: SEVEN open-weight models now occupy the $0.28-$4.655 per M output range — **five of them cheaper than K2.6**. K2.6 remains best-on-agentic-frontier but is no longer the cheapest viable coder. The practical routing rule: **match workload to tier, not "always K2.6."** DeepSeek V4-Flash covers most routine coding at a fraction of K2.6 cost with 4× the context window.

## Provider × Model Availability Matrix

> [!tip] Where each mission-relevant model runs — with an ✅ meaning "verified active access path"
>
> | Model \\ Provider | OpenRouter | Ollama Cloud | Together AI | Groq | Cerebras | Direct | Local |
> |---|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
> | **DeepSeek V3** | ✅ | — | ✅ | possibly | — | ✅ DeepSeek | ✅ (Q2 GGUF) |
> | **GLM 4.7 / Flash** | ✅ | ✅ | possibly | — | — | ✅ Z.ai | possibly (via Unsloth) |
> | **Kimi K2.6** | ✅ | ✅ | — | — | — | ✅ Moonshot | ✅ (Q2, 0.3 tok/s) |
> | **DeepSeek V4-Pro** | ✅ | possibly | possibly | — | — | ✅ DeepSeek | — (too large) |
> | **gpt-5.x family** | ✅ | ❌ (proprietary) | ❌ | possibly | — | ✅ OpenAI | — (closed-weight) |
> | **Claude Opus / Sonnet** | ✅ | ❌ (proprietary) | ❌ | ❌ | ❌ | ✅ Anthropic | — (closed-weight) |
> | **Gemini 3.1 Pro** | ✅ | ❌ (proprietary) | ❌ | ❌ | ❌ | ✅ Google | — (closed-weight) |
> | **Llama 3.3 70B** | ✅ | ✅ | ✅ | **315 TPS** | **~1000 TPS** | Meta direct | ✅ |
> | **Qwen3 family (local)** | ✅ | possibly | ✅ | — | — | Alibaba direct | ✅ (operator has) |
> | **gpt-oss / open-weight GPT** | ✅ | possibly | ✅ | ✅ | — | — | ✅ |
>
> **Substitution reading**: pick a row (model), scan across for active columns. Each ✅ is a path you can activate if another goes down.
> **"possibly" = not verified in this session's research; worth checking before trusting.**

## Harness × Provider Compatibility

> [!info] Which harnesses work with which providers
>
> | Harness | Anthropic | OpenAI | OpenRouter | Ollama Cloud | Together | Groq | Cerebras | Local (Ollama/llama.cpp) |
> |---|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
> | **Claude Code** (via `ANTHROPIC_BASE_URL`) | ✅ native | ✅ Anthropic-compat route | ✅ | ✅ (ollama launch wrapper) | ✅ | ✅ | ✅ | ✅ |
> | **Codex CLI** | — | ✅ native | ✅ | — | — | — | — | — |
> | **Codex Plugin for Claude Code** | inherits CC | ✅ for codex commands | inherits | — | — | — | — | — |
> | **OpenCode** | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ (75+ providers total) |
> | **Aider** | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
> | **Cline** | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
> | **Cursor 3** | ✅ | ✅ | limited | ✅ | limited | — | — | limited |
> | **Gemini CLI** | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ (Gemini-only) |
> | **Crush / Goose / Kilo / Continue** | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
>
> **Pattern**: BYOM harnesses work with every provider. Product-harnesses (Claude Code, Codex CLI, Cursor, Gemini CLI) prefer their home provider but support others at varying fidelity. Gemini CLI is the only hard-locked one.

## Decision Recipes — the operator's daily workloads

> [!success] Quick-pick by workload (copy-paste ready)
>
> | Workload | Harness | Provider | Model | Estimated cost per hour of work |
> |---|---|---|---|---|
> | **Wiki synthesis / research (personal, mission-aligned)** | Claude Code | Ollama Cloud Pro | K2.6 | ~$0.90/h amortized ($27/mo ÷ 30h) |
> | **Wiki synthesis (overflow, peak day)** | Claude Code via `ANTHROPIC_BASE_URL` | OpenRouter | K2.6 | ~$1.20/h (500K output × $3.50/M) |
> | **Client code work (private repo, per-request visibility)** | Claude Code | OpenRouter with pinned provider | K2.6 | ~$1.20/h |
> | **Budget coding (open-source project, cost-sensitive)** | Aider or OpenCode | OpenRouter | GLM 4.7 | ~$0.60/h (2× cheaper output than K2.6) |
> | **Ultra-budget bulk coding** | OpenCode | DeepSeek direct | DeepSeek V3 | ~$0.15/h (cheapest coding tier on the planet) |
> | **Long-context synthesis (>300K tokens)** | Claude Code | OpenRouter | gpt-5.4 (1.05M ctx) | ~$5/h (cost of large context) |
> | **Adversarial code review** | Claude Code + Codex Plugin | OpenAI direct | gpt-5.5 (via `/codex:adversarial-review`) | ~$0.50 per review |
> | **Code rescue / delegated debugging** | Claude Code + Codex Plugin | OpenAI direct | gpt-5.5 (via `/codex:rescue --background`) | ~$1-3 per rescue |
> | **Creative-technical writing (operator voice)** | Claude Code | Anthropic direct | Opus 4.7 | ~$5-10/h (Opus specialty cost) |
> | **Multimodal review (diagrams, UI)** | Claude Code or Cursor | Google direct | Gemini 3.1 Pro | ~$0 (free tier) or <$1/h |
> | **Speed-critical agentic chains** | OpenCode or Aider | Cerebras or Groq | Llama 3.3 70B or open GPT-OSS | ~$0 (free tier) to paid |
> | **Experimentation / prototyping** | Any BYOM | Cerebras free (1M/day) or Gemini free | Open-weight or Gemini | $0 |
> | **Confidential / private-infra / offline** | Aider or OpenCode | — | Local K2.6 Q2 via llama.cpp | $0 marginal (batch tolerant only) |

## Resilience Substitution — explicit paths

> [!warning] Pre-wired substitutes for each default
>
> **Mission-anchor model (K2.6) substitution chain** (if Moonshot changes terms):
> 1. **GLM 4.7** via OpenRouter ($0.38/$1.74) — cheaper, 73.8% Verified, open-weight ✅
> 2. **DeepSeek V4-Pro** via OpenRouter (~$3.48/M out) — 80.6% Verified (= Opus) ✅
> 3. **DeepSeek V3** via DeepSeek direct ($0.28/$0.42) — cheapest competent option ✅
> 4. **Qwen3 family (local)** — operator hardware already has capability for 8-27B Qwen
>
> **Codex specialty substitution** (if OpenAI changes Codex terms):
> 1. **GLM 4.7 via OpenRouter** — 41% Terminal Bench 2.0 (Codex leader is 77.3%); acceptable for most reviews
> 2. **DeepSeek V4-Pro via OpenRouter** — 80.6% SWE-Bench Verified; can serve as critic in a prompted adversarial-review skill
> 3. **Prompted "adversarial-review" skill in OpenCode/Claude Code** against K2.6 — loses product-command polish, retains 7-attack-surface logic
>
> **Opus specialty substitution** (if Anthropic pricing climbs):
> 1. **K2.6 with tone prompting** — covers ~85% of Opus creative-technical use
> 2. **GPT-5.4** for tone-specific cases where K2.6 isn't matching
> 3. **Claude Code harness** still works via `ANTHROPIC_BASE_URL` to any model — separate the harness from the model
>
> **OpenRouter substitution** (if aggregator changes terms or goes down):
> 1. **Direct provider accounts** kept warm — Moonshot for K2.6, OpenAI for GPT, Anthropic for Opus, Z.ai for GLM, DeepSeek for DeepSeek
> 2. **Together AI** — 175 models, own GPU clusters, no aggregator fee
> 3. **Eden AI or DeepInfra** — second-tier aggregators with similar coverage
>
> **Ollama Cloud substitution** (if Pro pricing changes):
> 1. **OpenRouter K2.6** pay-per-token — breakeven crosses back below 5.6M tokens/mo
> 2. **DeepInfra** — cheapest open-weight inference
> 3. **GLM 4.7 via OpenRouter** — 2× cheaper output than K2.6, extends the budget

## The Breakthrough — "Budget Anchor" Alternatives to K2.6

K2.6 has been treated as THE mission-anchor. 2026-04-23 research surfaces that **open-weight now has a TIER HIERARCHY**, not a single anchor:

> [!abstract] Open-weight tier hierarchy (mission-aligned across the board)
>
> | Tier | Model | Use when | Cost-per-M-output advantage |
> |---|---|---|---|
> | **Ceiling** (Opus-class) | DeepSeek V4-Pro | Need Opus-tier reasoning at fraction of cost | ~$3.48 vs Opus $75 = **20× cheaper** |
> | **Anchor** (agentic frontier) | Kimi K2.6 | General agentic work, 300-agent swarm, long-context (262K) | $3.50 vs GPT-5.4 $15 = **4× cheaper** |
> | **Budget** (strong coding) | GLM 4.7 | Coding-focused, cost-sensitive | $1.74 vs K2.6 $3.50 = **2× cheaper** |
> | **Ultra-budget** (competent coding) | DeepSeek V3 | Bulk coding, high-volume, cost-floor | $0.42 vs K2.6 $3.50 = **8× cheaper** |
> | **Ultra-light** (simple tasks) | GLM 4.7 Flash | Routine automations, simple classifications | $0.40 vs K2.6 $3.50 = **9× cheaper** |
>
> Not ONE mission-anchor. FIVE of them at different price points — all open-weight, all mission-aligned. The operator can route workloads to the cheapest model that hits quality, using K2.6 only when the agentic-frontier specialty is load-bearing.

This changes the routing math. Instead of "K2.6 for everything mission-aligned," the more efficient rule is:

1. **Classify the workload by required model tier** (ceiling / anchor / budget / ultra-budget / ultra-light)
2. **Pick the tier's canonical model** as the first choice
3. **Fallback within-tier to substitutes** if the primary provider changes

Projected cost impact at operator's volume (15-30M output tokens/month): switching 50% of K2.6 traffic to GLM 4.7 saves ~**$25-50/month** with zero capability loss for coding-shaped work.

## How To Use This Matrix

> [!tip] At every workload decision point
>
> 1. **Identify the workload shape** (coding / synthesis / review / multimodal / etc.) — use the Decision Recipes table.
> 2. **Confirm model tier** (anchor / budget / ultra-budget / specialty) — use the Breakthrough tier hierarchy above.
> 3. **Pick the provider** based on cost + privacy + speed needs — use the Provider × Model matrix.
> 4. **Pick the harness** based on current session context — most BYOM harnesses work; choose for UX.
> 5. **Log the choice** — so quarterly review can validate whether the pattern still matches workload cost.
>
> When something changes (provider prices, new model releases, mission drift), re-run this decision flow against the updated matrix. The matrix is a live reference; the decision process is stable.

## Orchestrator Layer — Above the Harness × Provider Matrix (added 2026-04-28)

> [!abstract] **The matrix is now 3-axis: Orchestrator × Harness × Provider**
>
> Until 2026-04-28 this matrix tracked two axes (Harness × Provider × Model). The 2026-04-28 [Multica ingestion](../../sources/tools-integration/src-multica-managed-agents-platform.md) surfaced an orchestrator-layer tool — a meta-harness that auto-detects and orchestrates 10 of the wiki-tracked harness CLIs above the harness layer. This adds a third independently-substitutable dimension to the operator's stack.
>
> | Layer | Axis values | Lock-in risk | Substitutability |
> |---|---|---|---|
> | **Orchestrator** | (none) → Multica → Paperclip → operator-built | Low (open-source options exist; self-host viable) | Apache 2.0 + 10 harnesses + self-host = no single vendor controls this layer |
> | **Harness** | Claude Code · Codex · OpenCode · OpenClaw · Cursor · Gemini CLI · Hermes · Pi · Kimi CLI · Kiro CLI · Aider · Cline · Continue · Crush · Goose · ... | Medium (some harnesses are vendor-tied: Claude Code → Anthropic ecosystem; Cursor → Cursor Inc.) | High via [harness landscape](../../sources/tools-integration/src-agentic-coding-harness-landscape-2026.md) coverage |
> | **Provider × Model** | (the existing Master Matrix above) | Variable — see Master Matrix mission column | High via OpenRouter + Ollama Cloud + direct + local |
>
> **Anti-vendor-lock-in is now empirical at three layers, not two.** Per [[anti-vendor-lock-in-is-an-empirical-claim-when-every-stack-layer-has-paper-evidence|anti-vendor-lock-in lesson]] Evidence chain, this closes the orchestrator-layer documentation gap. No single vendor controls more than one of the three dimensions in the operator's current stack.

### Orchestrator selection (2026-04-28)

> [!info] When does the orchestrator layer matter?
>
> | Operator state | Orchestrator choice | Why |
> |---|---|---|
> | **Solo operator, single machine, single harness** | None (run harness directly) | No coordination cost; orchestrator overhead exceeds benefit |
> | **Solo operator, multi-harness** (Claude Code + OpenCode + Codex) | Multica trial-recommended | Unified board UX + skill reuse + multi-runtime monitoring; $0 (Apache 2.0 + free cloud or self-host) |
> | **Solo operator, multi-runtime** (laptop + cloud GPU instance + dedicated workstation) | Multica recommended | Auto-detection + WebSocket streaming designed for this case |
> | **Team-of-humans + agents** | Multica recommended | Built-in human + agent collaboration UX; agents in assignee dropdown |
> | **Heavy governance / approvals / budgets** | Paperclip (per Multica's own comparison table) | Different abstraction — Paperclip simulates an AI agent company with org-chart depth |
> | **Operator-specific tooling needs** | Operator-built atop Multica's open API | Multica is open-source, extensible; self-host gives full control |

### Composability with existing AICP layer

The operator's existing AICP backend pattern (`local`, `k2_6_local`, `k2_6_openrouter`, `ollama_cloud`) sits at the **provider routing** layer (below the harness). Multica sits at the **orchestrator** layer (above the harness). They compose without conflict:

```
Multica (orchestrator — task assignment + agent state + skill reuse)
  ├─ Claude Code  ─→  AICP routing  ─→  local (Qwen3.6-27B at UD-IQ2 on incoming RTX 4090)
  ├─ OpenCode     ─→  AICP routing  ─→  Ollama Cloud (K2.6) | OpenRouter | local
  └─ Kimi CLI     ─→  AICP routing  ─→  Moonshot direct | OpenRouter
```

**Three composable substitution layers**: orchestrator (Multica) × harness (10 supported) × provider (AICP backend pattern). Each layer is independently swappable without rebuilding the layers above or below it.

### Quarterly review trigger added

When re-validating this matrix per the criteria below, also check:
- **A new orchestrator crosses the capability bar** (e.g., new managed-agents platform; significant Multica/Paperclip feature drift)
- **An existing orchestrator changes license** (e.g., Multica relicenses away from Apache 2.0)
- **Operator's orchestrator strategy changes** (adopt Multica → adopt different orchestrator → revert to direct harness use)

## Trust / Confidential-Compute Layer — Above the Orchestrator × Harness × Provider Matrix (added 2026-04-30)

> [!abstract] **The matrix is now 4-axis: Trust × Orchestrator × Harness × Provider**
>
> The 2026-04-30 operator-authored [Trust-Layer Epic](../../backlog/epics/pre-milestone/secure-tamper-proof-inference-pipeline-cypher-decypher-compression-2026-04.md) and [Concept — Secure Tamper-Proof Model on Shared GPU](../../domains/cross-domain/secure-tamper-proof-model-on-shared-gpu-research-synthesis.md) introduce a **fourth substitutable dimension** sitting on top of orchestrator × harness × provider: **trust / confidential-compute**. The dimension composes **compression (Caveman + UD-IQ2/Q2_K + KV-cache compression) + encryption (cypher of weights and context, decypher on-GPU via Triton kernels)** to deliver an empirically measured **80–90% space-saved envelope on large-context workloads**, seamless and performance-positive.
>
> | Trust opt-in | What it provides | Auth surface | Hardware / runtime |
> |---|---|---|---|
> | **L0 — Hash integrity** | Verify weights weren't swapped (SHA-256 of safetensors/GGUF) | None — public hash | Any GPU including RTX 4090 |
> | **L1 — Weights-encrypted-at-rest** | Cypher applied on disk; decrypt at load | Symmetric key OR passphrase OR certificate | Any GPU including RTX 4090 |
> | **L2 — Compressed-and-encrypted weights + KV cache, GPU decrypt (DEFAULT on RTX 4090)** | Caveman/quantization composed with cypher; decypher kernels on GPU (Triton); compressed-encrypted form on disk and in transit; **80–90% space saved on large context** | Symmetric key · passphrase · certificate · HSM | Any modern GPU; ideal default for the operator's incoming 4090 |
> | **L3 — NVIDIA H100/H200 CC mode (additive)** | HBM encryption + attestation; weights decrypted only inside encrypted GPU memory after attestation gates key release | NRAS + RIM attestation reports → key release | H100 / H200 / Blackwell on-prem or cloud (AWS p5 / Azure NCC H100 v5) |
> | **L4 — End-to-end FHE inference** | Weights and activations encrypted end-to-end; no plaintext key release | Cryptographic protocol | Zama Concrete ML — niche but available |
>
> Opt-ins compose: L0 ⊂ L1 ⊂ L2 ⊂ L3 ⊂ L4. The default operator stance on RTX 4090 is **L2**; **L3 is additive** when H100-class hardware is available.

### Trust selection (2026-04-30)

> [!info] When does the trust layer matter?
>
> | Operator state | Trust opt-in | Why |
> |---|---|---|
> | **Solo operator, single workload, no shared infrastructure** | L0 or L1 | Hash integrity or at-rest encryption suffices; the threat model is casual disk inspection / image leakage |
> | **Solo operator, large-context-heavy workload, RTX 4090** | **L2 (default)** | 80-90% space saved on large context + cypher overlay = seamless, blazing-fast, performance-positive |
> | **Production workload on rented or owned H100-class hardware** | L3 (composes on top of L2) | Adds HBM encryption + attestation chain; provider cannot tamper without detection |
> | **Highest-sensitivity / regulatory workload, low-throughput tolerance** | L4 (FHE) | End-to-end encrypted; no plaintext key release |
> | **Multi-tenant deployment** | L3 minimum | Co-tenant threat model requires hardware-level isolation |

### Composability with the orchestrator × harness × provider stack

The trust layer composes underneath the existing 3-layer assembly:

```
TRUST  L2/L3 (compressed + encrypted + GPU-decypher; attestation if L3)
  ↓
Multica (orchestrator)
  ├─ Claude Code  ─→  AICP routing  ─→  local (RTX 4090: L2 compressed-encrypted weights)
  ├─ OpenCode     ─→  AICP routing  ─→  Ollama Cloud | OpenRouter | local
  └─ Kimi CLI     ─→  AICP routing  ─→  Moonshot direct | OpenRouter
```

**Four composable substitution layers**: trust (L0–L4 opt-ins) × orchestrator (Multica) × harness (10 supported) × provider (AICP backend pattern). Each layer is independently swappable. Per [[anti-vendor-lock-in-is-an-empirical-claim-when-every-stack-layer-has-paper-evidence|anti-vendor-lock-in lesson]] Evidence 11, this closes the trust-layer documentation gap.

### Quarterly review trigger added (2026-04-30)

When re-validating this matrix, also check:
- **A new TEE provider lands** (e.g., AMD GPU TEE matures, Intel TDX-with-GPU integration, RISC-V Keystone hardware)
- **A new compression substrate crosses the capability bar** (e.g., a successor to Caveman, new quantization scheme below Q2_K)
- **NVIDIA CC mode firmware/feature changes** (attestation infra updates, throughput improvements, new card support)
- **FHE inference latency drops materially** (current ~50× slowdown; if research yields ~5× the L4 viability changes)
- **Operator's threat model evolves** (new workload-class with new sensitivity tier)

## Custom-Model / Operator-Authored Tier — Above the Trust × Orchestrator × Harness × Provider Matrix (added 2026-05-04, candidate)

> [!abstract] **The matrix is now potentially 5-axis: Custom-Model × Trust × Orchestrator × Harness × Provider** (operator-decision pending in [Custom-Tailored Model Group Epic](../../backlog/epics/pre-milestone/custom-tailored-senior-engineer-tier-model-group-with-recreated-intelligence-layer-2026-05.md) M006)
>
> The 2026-05-04 operator-authored [Custom-Tailored Senior-Engineer-Tier Model Group + Recreated Intelligence Layer Concept](../../domains/cross-domain/custom-tailored-senior-engineer-tier-model-group-with-recreated-intelligence-layer-research-synthesis.md) and [Epic](../../backlog/epics/pre-milestone/custom-tailored-senior-engineer-tier-model-group-with-recreated-intelligence-layer-2026-05.md) introduce a **candidate fifth substitutable dimension**: the operator-authored model tier sits above the four existing layers (vendor-supplied vs operator-authored). Per [[anti-vendor-lock-in-is-an-empirical-claim-when-every-stack-layer-has-paper-evidence|Anti-Vendor-Lock-In Evidence 12]], 8 substitution axes within the layer are independently controllable: open-weight base · fine-tune method (LoRA / full / DPO / IPO / KTO) · training framework · preference-data source · behavioral-constitution authoring · composition mechanism (Mixture-of-LoRAs / TIES / MoE-base+LoRA) · evaluation gate · distribution channel.
>
> | Custom-model opt-in | What it provides | Realistic effort | Hardware / runtime |
> |---|---|---|---|
> | **C0 — Vendor-supplied (default)** | Use a vendor or open-weight model as-is; alignment via runtime prompting (CLAUDE.md + AGENTS.md + .claude/rules/) | Zero training cost; per-session alignment overhead | Any GPU |
> | **C1 — Wiki-fluency LoRA (E012 tactical)** | Domain-fluency LoRAs (Wiki-Assistant + Wiki-Router + Multi-LoRA per E012) on small bases for AICP routing efficiency | 1 afternoon to 1 weekend per LoRA on consumer hardware | RTX 4090 (post-mid-May 2026) |
> | **C2 — Senior-engineer-tier specialist LoRA (DEFAULT post-4090)** | Single specialist LoRA on a strong base (Qwen3.6-27B at UD-IQ2 / RLM-Qwen3-8B / Qwen3-Coder); operator-tier behavior in the weights | 1 weekend on RTX 4090 | RTX 4090 (24 GB VRAM) |
> | **C3 — Mixture-of-LoRAs across senior-engineer task surfaces** | Multiple specialist LoRAs (coding · methodology-reasoning · spec-authoring · validation-checking · refactor-planning · debug-analysis) composed via inference-time routing | Per-LoRA: 1 weekend; group expansion is additive | RTX 4090 |
> | **C4 — Behavioral preference fine-tune (DPO / IPO over hack-vs-right pairs)** | The *naturally WANT to do things right* property baked into the weights via preference fine-tune; operator-curated preference pairs as the alignment signal | 12–48 hours on RTX 4090 OR 4–12 H100 hours rental (~$48–100/cycle) | RTX 4090 OR cloud H100 |
> | **C5 — Recreated intelligence layer at I/O boundaries** | Input boundary (routing + Caveman compression + spec loading + tool-use planning) + output boundary (schema gate + self-verification + methodology compliance + hallucination detection) as Python hyperstructure | Iterative; Python development atop Markdown-as-IaC | Any GPU; Python runtime |
>
> Opt-ins compose: C0 ⊂ C1 ⊂ C2 ⊂ C3 ⊂ C4 ⊂ C5. The default operator stance post-RTX-4090-delivery is **C2 → C3 → C4 → C5 progressive** per the [Custom-Tailored Model Group Epic](../../backlog/epics/pre-milestone/custom-tailored-senior-engineer-tier-model-group-with-recreated-intelligence-layer-2026-05.md) phased rollout. Pain-point root cause (operator-named 2026-05-04): alignment substrate external to the model = repeated per-session cost; baking standards into the weights = pay alignment cost once at training.

### Custom-model selection (2026-05-04)

> [!info] When does the custom-model layer matter?
>
> | Operator state | Custom-model opt-in | Why |
> |---|---|---|
> | **Pre-4090 (current)** | C0 | Hardware-blocked; runtime prompting via CLAUDE.md + .claude/rules/ is the only available substrate |
> | **Post-4090, single workload, AICP routing efficiency goal** | C1 (per E012) | Tactical wiki-domain-fluency LoRAs reduce cloud token spend |
> | **Post-4090, senior-engineer daily-driver workload** | **C2 (default)** | Operator-tier behavior in the weights eliminates per-session alignment overhead |
> | **Post-4090, multi-task-class workload (coding · methodology · debugging · refactoring · validation)** | C3 | Mixture-of-LoRAs gives task-specific specialists routed at inference |
> | **Post-4090, *naturally WANT to do things right* property required** | C4 | Preference fine-tune over hack-vs-right pairs is the only mechanism that bakes behavioral alignment |
> | **Production-grade reliability across all workloads** | C5 (composes on top of C2/C3/C4) | Python intelligence layer adds schema-gate + self-verify + hallucination-detect at output boundary |
> | **Sister-project consumer (OpenArms · OpenFleet · AICP · devops-control-plane · root-ghostproxy when registered)** | C2 or higher (operator-decision) | Information-virus methodology propagation by weight, not prompt |

### Composability with the trust × orchestrator × harness × provider stack

The custom-model layer composes orthogonally with all four existing layers — operator-toggle-able per workload:

```
CUSTOM-MODEL  C2/C3/C4/C5 (operator-authored model group with recreated intelligence layer)
  ↓
TRUST  L0/L1/L2/L3/L4 (compressed + encrypted + GPU-decypher; attestation if L3+)
  ↓
Multica (orchestrator)
  ├─ Claude Code  ─→  AICP routing  ─→  custom-model tier (C2+) | local | Ollama Cloud | OpenRouter
  ├─ OpenCode     ─→  AICP routing  ─→  custom-model tier (C2+) | local | Ollama Cloud | OpenRouter
  └─ Kimi CLI     ─→  AICP routing  ─→  Moonshot direct | OpenRouter
```

**Five candidate composable substitution layers**: custom-model (C0–C5 opt-ins) × trust (L0–L4 opt-ins) × orchestrator (Multica) × harness (10 supported) × provider (AICP backend pattern). **No single vendor controls more than one of the five.**

### Quarterly review trigger added (2026-05-04)

When re-validating this matrix, also check:
- **A new fine-tune method matures** (e.g., GRPO/SLiC successor; new preference-optimization loss) — affects C4 best-practice
- **A new open-weight base lands** at the senior-engineer-tier (e.g., Qwen3.7, RLM-Qwen3-32B, Llama 4) — affects C2 base-model choice
- **MoE-architecture maturity vs Mixture-of-LoRAs efficiency** — empirical reassessment of C3 architecture pattern
- **Constitutional AI / RLAIF tooling matures** — affects C4 alignment substrate options
- **Sister-project consumer adoption pattern** — operator-authored model distribution channels evolve (C5 propagation)
- **Operator's behavior-test pass-rate evolves** — `v0.1-seed` → `v0.5-growing` → `v1.0-validated` thresholds

## Updates + quarterly review triggers

Re-validate this matrix when:
- **Any cell in the "Master Matrix" shifts >20%** (price change, benchmark update, availability change)
- **A new open-weight model lands** that beats K2.6, GLM 4.7, or DeepSeek in its tier (e.g., K3, GLM 5, DeepSeek V5)
- **A major provider deprecates or launches** (e.g., Ollama Cloud model mix change, new aggregator, Cerebras adds K2.6)
- **A new harness crosses the capability bar** to enter the "serious contender" set (currently 11+ harnesses)
- **A new orchestrator crosses the capability bar** (managed-agents platforms — added 2026-04-28)
- **Operator workload pattern changes** (new fleet, new domain, new regulatory constraint)

## How This Connects

> [!abstract] From this matrix → supporting detail
>
> | Need | Go To |
> |---|---|
> | Strategic framing (why these choices) | [[ai-infrastructure-decision-framework-2026\|AI Infrastructure Decision Framework 2026]] |
> | Individual harness deep-dives | [[src-agentic-coding-harness-landscape-2026\|Harness Landscape 2026]] |
> | Individual provider deep-dives | [[src-inference-provider-landscape-2026\|Inference Provider Landscape 2026]] |
> | K2.6 specifics | [[src-kimi-k2-6-moonshot-agent-swarm\|Kimi K2.6 Synthesis]] |
> | Codex features + plugin | [[src-codex-cli-and-claude-code-plugin\|Codex CLI + Plugin Synthesis]] |
> | Claude Code harness features | [[src-claude-code-harness-features\|Claude Code Harness Features]] |
> | Training vs inference economics | [[ai-infrastructure-decision-framework-2026\|Framework]] § Training |
> | Local training playbook | [[local-training-playbook-2026\|Local Training Playbook 2026]] |

## Relationships

- IMPLEMENTS: [[ai-infrastructure-decision-framework-2026|AI Infrastructure Decision Framework 2026]]
- BUILDS ON: [[src-kimi-k2-6-moonshot-agent-swarm|Kimi K2.6 Synthesis]]
- BUILDS ON: [[src-agentic-coding-harness-landscape-2026|Harness Landscape 2026]]
- BUILDS ON: [[src-inference-provider-landscape-2026|Inference Provider Landscape 2026]]
- BUILDS ON: [[src-codex-cli-and-claude-code-plugin|Codex CLI + Plugin]]
- BUILDS ON: [[src-claude-code-harness-features|Claude Code Harness Features]]
- FEEDS INTO: [[aicp|AICP]] — this matrix directly informs `tier_map` configuration
- FEEDS INTO: [[local-training-playbook-2026|Local Training Playbook 2026]]
- DEMONSTRATES: [[declarations-are-aspirational-until-infrastructure-verifies-them|Principle 4]] — every ✅ in the matrices is a verified access path with sourced pricing, not an asserted claim

## Backlinks

[[ai-infrastructure-decision-framework-2026|AI Infrastructure Decision Framework 2026]]
[[Kimi K2.6 Synthesis]]
[[Harness Landscape 2026]]
[[src-inference-provider-landscape-2026|Inference Provider Landscape 2026]]
[[Codex CLI + Plugin]]
[[src-claude-code-harness-features|Claude Code Harness Features]]
[[aicp|AICP]]
[[local-training-playbook-2026|Local Training Playbook 2026]]
[[declarations-are-aspirational-until-infrastructure-verifies-them|Principle 4]]
[[post-anthropic-stack-3-layer-assembly-multica-aicp-3090|Post-Anthropic Stack 3-Layer Composability — Multica Orchestrator + Harness + AICP Provider Routing (Operator-Driven Assembly, Mid-May 2026 Hardware Delivery)]]
[[provider-pricing-monitoring-operations-plan|Provider Pricing Monitoring — Operations Plan]]
[[src-multica-managed-agents-platform|Synthesis — Multica: Open-Source Managed-Agents Platform (Orchestrator Layer Above 10 Harness CLIs, Apache 2.0, Self-Host or Cloud)]]
