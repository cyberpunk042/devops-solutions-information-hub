---
title: "Synthesis — gpt-oss-20b & gpt-oss-120b Hugging Face model cards: adoption data, per-provider serving economics, and reasoning-effort benchmarks"
aliases:
  - "Synthesis — gpt-oss HF model cards"
  - "gpt-oss Hugging Face Model Card Synthesis"
type: source-synthesis
layer: 1
maturity: growing
domain: ai-models
status: synthesized
confidence: high
created: 2026-12-19
updated: 2026-12-19
sources:
  - id: src-gpt-oss-20b-hf
    type: article
    url: https://huggingface.co/openai/gpt-oss-20b
    file: raw/articles/openaigpt-oss-20b-hugging-face.md
    title: "openai/gpt-oss-20b · Hugging Face model page (captured 2026-04-17)"
    ingested: 2026-04-17
  - id: src-gpt-oss-120b-hf
    type: article
    url: https://huggingface.co/openai/gpt-oss-120b
    file: raw/articles/openaigpt-oss-120b-hugging-face.md
    title: "openai/gpt-oss-120b · Hugging Face model page (captured 2026-04-17)"
    ingested: 2026-04-17
tags: [gpt-oss, openai, open-weight, moe, mxfp4, hugging-face, inference-providers, pricing, throughput, reasoning-effort, benchmarks, swe-bench, gpqa, hle, local-inference, aicp]
relationships:
  - verb: RELATES TO
    targets:
      - "[[src-gpt-oss-openai-open-weight-moe|Synthesis — gpt-oss: OpenAI's Apache-2.0 Open-Weight MoE Models]]"
      - "[[src-inference-provider-landscape-2026|Synthesis — Inference Provider Landscape 2026]]"
      - "[[local-llm-quantization|Local LLM Quantization]]"
      - "[[reference-local-model-routing-catalog|Local Model Routing Catalog]]"
  - verb: FEEDS INTO
    targets:
      - "[[model-local-ai|Model — Local AI ($0 Target)]]"
  - verb: COMPARES TO
    targets:
      - "[[src-gpt-oss-openai-open-weight-moe|Synthesis — gpt-oss GitHub/README source]]"
---

# Synthesis — gpt-oss HF model cards: adoption data, provider economics, reasoning-effort benchmarks

## Summary

These two captures are the **Hugging Face model pages** for `openai/gpt-oss-20b` and `openai/gpt-oss-120b` (ingested 2026-04-17) — the same Apache-2.0 MoE models whose architecture and deployment story the existing [[src-gpt-oss-openai-open-weight-moe|gpt-oss synthesis]] (built from the GitHub README + arXiv model card 2508.10925) already covers. Their distinct value is that HF pages carry three things the README does not: **(1) hard adoption evidence** — 59.0M all-time downloads for the 20b (6.27M/month at capture) vs 32.0M for the 120b (3.50M/month), 4.5k/4.7k likes, ~250/~200 discussions — proving open-weight reasoning models reached production scale within months of release; **(2) a live per-provider serving table** with measured throughput and $/Mtok output pricing — Groq fastest (787 tok/s @ $0.50 on the 20b; 445 tok/s @ $0.75 on the 120b), Novita cheapest ($0.15/$0.25), with the 20b priced roughly 2-3× cheaper than the 120b across every shared provider; **(3) per-reasoning-effort benchmark rows** (low/medium/high × with/without tools) on SWE-bench Verified, GPQA Diamond, and HLE, showing the reasoning dial buys real accuracy (20b GPQA 56.8→74.2, SWE-bench 37.4→60.7) and that the 120b beats the 20b at every effort level (GPQA-high 80.1/80.9 with tools, SWE-bench-high 62.4). The pages also expose the mandatory **harmony chat template** verbatim (channel-based analysis/commentary/final routing, browser+python builtin tool schemas, `<\|return\|>` stop semantics) and exact safetensors byte counts (21.5 GB for the 20b, 120.4 GB for the 120b, overwhelmingly U8/MXFP4 with a thin BF16 slice), confirming the MXFP4-native weight story at the file level.

> [!info] Reference Card
>
> | Attribute | gpt-oss-20b | gpt-oss-120b |
> |---|---|---|
> | HF repo | `openai/gpt-oss-20b` | `openai/gpt-oss-120b` |
> | Created on HF | 2025-08-04 | 2025-08-04 |
> | Downloads (month / all-time, at capture) | 6,271,043 / 59,041,939 | 3,498,960 / 31,997,868 |
> | Likes | 4,549 | 4,708 |
> | Discussions (open/closed/total) | 204 / 43 / 247 | 156 / 43 / 199 |
> | Safetensors total bytes | 21,511,953,984 (~21.5 GB) | 120,412,337,472 (~120.4 GB) |
> | Precision mix (BF16 / U8) | 1.80B BF16 / 19.7B U8 | 2.17B BF16 / 118.2B U8 |
> | License / tags | Apache-2.0, `mxfp4`, `8-bit`, `vllm`, `eval-results`, `endpoints_compatible` | same |
> | Model card | arXiv 2508.10925 | arXiv 2508.10925 |
> | Live serving providers at capture | groq, together, nscale, ovhcloud, novita, fireworks-ai (+ nebius staging/error) | scaleway, groq, fireworks-ai, nscale, ovhcloud, novita (+ together/nebius/clarifai in error) |

## Key Insights

> [!tip] The reasoning-effort dial is benchmark-verifiable, not marketing
> The HF eval-results blocks quantify what low/medium/high actually buys. On the 20b: GPQA Diamond 56.8 (low) → 66.0 (medium) → 71.5 (high), reaching 74.2 at high **with tools**; SWE-bench Verified 37.4 → 53.2 → 60.7. On the 120b: GPQA 67.1 → 73.1 → 80.1 (80.9 with tools at high); SWE-bench 47.9 → 52.6 → 62.4; HLE 5.2 → 8.6 → 14.9 (19.0 with tools at high). The spread between low and high effort is 15-23 points on GPQA and ~23 points on SWE-bench — so effort tiering is a first-class routing knob, exactly as the [[src-gpt-oss-openai-open-weight-moe|gpt-oss synthesis]] argued from the README, now with measured numbers rather than claims.

- **The 20b is adopted ~1.85× harder than the 120b by download count** (59.0M vs 32.0M all-time). The smaller model — the one that fits 16 GB of memory — is where the mass deployment is. This is direct evidence for the operator-hardware conclusion in the gpt-oss synthesis: the 19 GB-VRAM sweet spot model is also the ecosystem's volume model, not a compromise tier. Meanwhile the 120b has slightly more likes (4.7k vs 4.5k), i.e. more aspirational interest, fewer actual downloads — the classic interest-vs-deployment split.

- **Per-provider economics at capture (2026-04-17) put cloud serving of open-weight gpt-oss between $0.15 and $0.75 per Mtok output.** 20b: novita $0.15 (55.8 tok/s), ovhcloud $0.18 (73.9), together $0.20 (96.3), nscale $0.20 (154.4), fireworks $0.20 (64.6), groq $0.50 (787.1 — the throughput leader, 5-14× the field). 120b: novita $0.25 (37.0), nscale $0.40 (108.1), ovhcloud $0.47 (94.5), scaleway $0.59 (596.7), together $0.60 (110.1), nebius $0.60 (183.6), fireworks $0.60 (122.2), groq $0.75 (444.8), clarifai $0.69 (839.6 but in error state). Two structural facts: **(a)** every shared provider prices the 120b at roughly 2-3× the 20b, so cloud routing decisions inherit the local routing tradeoff; **(b)** Groq's custom MXFP4 kernels deliver an order-of-magnitude throughput lead at a ~2.5-3× price premium — latency-sensitive agent loops pay for it, batch work does not.

- **Provider instability is visible in the same snapshot**: nebius shows `modelStatus: error` on both models (staging on the 20b), together and clarifai are in error on the 120b. Even day-and-old open-weight flagships have churning serving fleets — which is the empirical argument for the multi-provider routing/failover posture in [[src-inference-provider-landscape-2026|the provider-landscape synthesis]] and for AI-Gateway-style failover rather than single-provider pinning.

- **Tools measurably help at high effort and hurt slightly at low effort.** 120b GPQA: high-with-tools 80.9 vs high 80.1 (+0.8), medium-with-tools 73.5 vs medium 73.1 (+0.4), but low-with-tools 68.1 vs low 67.1 (+1.0) — small consistent gains. HLE shows the biggest tool deltas (120b: 5.2→9.1 low, 8.6→11.3 medium, 14.9→19.0 high). The 20b shows the same pattern (GPQA high 71.5→74.2 with tools; HLE high 10.9→17.3). For agent workloads the practical rule: **enable the builtin browser/python tools and raise effort together** — the gains compound at high effort.

- **The harmony chat template, captured verbatim, is the integration contract.** The template encodes: channel-based message routing (`analysis` / `commentary` / `final`, tool calls forced to `functions` namespace on commentary), `<\|start\|>`/`<\|message\|>`/`<\|end\|>`/`<\|call\|>`/`<\|return\|>` special tokens, CoT-drop policy (analysis messages are dropped from all but the final turn at inference), a hard `raise_exception` if channel tags leak into `content`/`thinking` fields, builtin-tool schemas for `browser` (search/open/find with `【cursor†Lx-Ly】` citation format) and `python` (stateful Jupyter, 120 s timeout), a `model_identity` kwarg defaulting to "You are ChatGPT", and a fixed knowledge-cutoff line (2024-06). Anyone building a direct backend (vLLM-agnostic, custom AICP worker) must reproduce this exactly — or route through a template-aware stack. This corroborates the existing synthesis's warning that harmony is "load-bearing," at source level.

- **File-level precision mix confirms MXFP4-native + BF16-remainder.** 20b: 19.71B of 21.51B params stored as U8 (MXFP4-packed 4-bit with scale metadata) and 1.80B as BF16 (embeddings/norms/router). 120b: 118.24B U8 + 2.17B BF16 of 120.41B total. The ~9% BF16 slice is why the "60 GB" 120b estimate and the ~11 GB 20b estimate in the prior synthesis are close to (slightly above) the raw 4-bit math — the BF16 remainder adds real bytes. Also notable: HF tags both repos `8-bit` and `mxfp4` and `hasQuantizations: true`, i.e. community quants (GGUF etc.) already existed at capture time.

- **The 120b card carries one benchmark the 20b card lacks**: ScaleAI/SWE-bench_Pro at 16.2 (medium reasoning). Combined with SWE-bench Verified 62.4 (high), the 120b's coding-agent profile is "strong on Verified, realistic-hard on Pro" — SWE-bench Pro's much lower score is the expected difficulty gap, not a regression, and it is the number to quote when setting agent-expectations for local/cloud gpt-oss deployments.

## Deep Analysis

### What these HF captures add beyond the existing gpt-oss synthesis

The prior synthesis ([[src-gpt-oss-openai-open-weight-moe]]) was built from `raw/articles/openaigpt-oss.md` (the GitHub repo) plus the arXiv model card. It owns the architecture story (MoE sparsity, MXFP4, AirLLM offload math, AICP routing tiers). The HF captures own the **market + serving + evaluation** story:

| Dimension | GitHub/README synthesis | HF card captures (this page) |
|---|---|---|
| Architecture, params, license | Authoritative | Corroborating (safetensors byte counts) |
| Adoption | Asserted ("day-0 broad ecosystem") | Measured (59M/32M downloads, likes, discussions) |
| Serving options | Named providers | Named providers **+ throughput + $/Mtok + status** |
| Reasoning effort | Mechanism described | Per-effort benchmark rows (low/med/high × tools) |
| Harmony format | "Mandatory, load-bearing" warning | Full template source — the integration contract |
| Fine-tuning | Claimed possible | `endpoints_compatible`, consumer-HW claim repeated; no new data |

No duplicate synthesis page was created for these two raw files (the hub's quality gate: >70% concept overlap → update, not new page). The incremental facts are consolidated here and cross-linked, so a reader arriving from either direction finds one coherent picture.

### Reasoning-effort benchmark matrix (as captured 2026-04-17)

> [!abstract] GPQA Diamond / SWE-bench Verified / HLE by model and effort
>
> **gpt-oss-20b** (no tools → with tools where reported):
>
> | Effort | GPQA Diamond | SWE-bench Verified | HLE | HLE +tools |
> |---|---|---|---|---|
> | low | 56.8 | 37.4 | 4.2 | 6.3 |
> | medium | 66.0 | 53.2 | 7.0 | 8.8 |
> | high | 71.5 | 60.7 | 10.9 | 17.3 |
>
> **gpt-oss-120b**:
>
> | Effort | GPQA Diamond | GPQA +tools | SWE-bench Verified | HLE | HLE +tools |
> |---|---|---|---|---|---|
> | low | 67.1 | 68.1 | 47.9 | 5.2 | 9.1 |
> | medium | 73.1 | 73.5 | 52.6 | 8.6 | 11.3 |
> | high | 80.1 | 80.9 | 62.4 | 14.9 | 19.0 |
>
> 120b additionally reports SWE-bench_Pro 16.2 (medium). All evals performed with the same MXFP4 quantization (per model card).

Reading across: the 20b-at-high roughly matches the 120b-at-low/medium on GPQA (71.5 vs 67.1-73.1) — i.e. **on a 19 GB card, cranking effort to high recovers much of what the 80 GB model buys on knowledge benchmarks**, while the 120b keeps a clear lead on SWE-bench Verified at matched effort (62.4 vs 60.7 high, but 47.9 vs 37.4 low — the gap is largest at low effort). For the routing table this says: 20b/high is a legitimate substitute for 120b/low on QA-class tasks; for agentic coding at low latency budget the 120b's low-effort floor is still materially better.

### Provider table (capture snapshot)

> [!info] Live serving landscape at capture — tokens/sec and output $/Mtok
>
> | Provider | 20b tok/s | 20b $/Mtok out | 120b tok/s | 120b $/Mtok out | Status at capture |
> |---|---|---|---|---|---|
> | groq | 787.1 | 0.50 | 444.8 | 0.75 | live (both) |
> | scaleway | — | — | 596.7 | 0.59 | live (120b) |
> | clarifai | — | — | 839.6 | 0.69 | **error** |
> | nebius | 171.2 | 0.20 | 183.6 | 0.60 | error/staging |
> | nscale | 154.4 | 0.20 | 108.1 | 0.40 | live |
> | fireworks-ai | 64.6 | 0.20 | 122.2 | 0.60 | live |
> | together | 96.3 | 0.20 | 110.1 | 0.60 | live 20b / **error** 120b |
> | ovhcloud | 73.9 | 0.18 | 94.5 | 0.47 | live |
> | novita | 55.8 | **0.15** | 37.0 | **0.25** | live (cheapest, no tool-calling on 20b per feature flags) |
>
> Caveat: these are point-in-time marketplace numbers from the captured page, not a current quote — [[src-inference-provider-landscape-2026|the provider-landscape synthesis]] carries the standing monitoring/refresh plan for exactly this kind of decay.

### The harmony template as evidence

The captured `chat_template_jinja` confirms, at source level, every load-bearing claim of the prior synthesis: (1) reasoning effort is injected into the system message (`Reasoning: {low|medium|high}`, default medium); (2) CoT lives in a dedicated `analysis` channel and is **stripped from all non-final turns at inference** — you cannot reconstruct prior-turn reasoning from a rendered prompt; (3) tool calls render as `<\|start\|>assistant to=functions.{name}<\|channel\|>commentary` with JSON arguments and a `<\|call\|>` terminator — a protocol no OpenAI-API-compatible shim should hand-roll; (4) builtin tools are first-class template kwargs (`builtin_tools: ["browser","python"]`), meaning the reference agentic behaviors ship inside the chat template, not just in the reference repo.

> [!warning] Do not hand-roll harmony
> The template contains explicit `raise_exception` guards (channel tags in `content`, both `content` and `thinking` set on a tool-call turn, tool-role message without a preceding assistant tool call). Any custom backend that mis-handles these fails loudly or, worse, silently degrades generation quality. Route through vLLM/Ollama/transformers chat templates or the `openai-harmony` package unless you have a tested reason not to.

## Open Questions

> [!question] How do the capture-time provider prices/throughputs compare to today's market? (Requires: a fresh provider-price scan — the [[src-inference-provider-landscape-2026]] monitoring plan.)
> The snapshot is 2026-04-17. Groq's 787 tok/s and novita's $0.15 are capture-time values; serving fleets churn (nebius/clarifai/together already show error states in the same snapshot).

> [!question] Does 20b-at-reasoning-high actually substitute for 120b-at-low in AICP's substantive tier? (Requires: matched-prompt A/B on the operator's 19 GB card.)
> The GPQA numbers say the gap is small on QA-class tasks; SWE-bench Verified says the 120b keeps a low-effort floor advantage (47.9 vs 37.4). Agent-work quality at equal latency budget is unmeasured locally.

> [!question] What do the ~250 open HF discussions on each repo contain? (Requires: fetching discussion listings — out of scope for this capture-only run.)
> Open discussions (204 on 20b, 156 on 120b) likely carry real-world quantization/fine-tuning/serving reports; the captures include only stats, not content.

## Relationships

- RELATES TO: [[src-gpt-oss-openai-open-weight-moe|Synthesis — gpt-oss: OpenAI's Apache-2.0 Open-Weight MoE Models (20b + 120b)]] — the architecture/deployment synthesis these captures corroborate and extend with market data
- RELATES TO: [[src-inference-provider-landscape-2026|Synthesis — Inference Provider Landscape 2026]] — the per-provider throughput/pricing table is one more datapoint for the multi-provider routing posture
- RELATES TO: [[local-llm-quantization|Local LLM Quantization]] — MXFP4-native weights confirmed at the safetensors byte level
- RELATES TO: [[reference-local-model-routing-catalog|Local Model Routing Catalog]] — reasoning-effort benchmark deltas feed the task × hardware-tier matrix
- FEEDS INTO: [[model-local-ai|Model — Local AI ($0 Target)]] — the 20b's 1.85× adoption lead and $0.15/Mtok cloud floor sharpen the $0-target routing case
- COMPARES TO: [[src-gpt-oss-openai-open-weight-moe|gpt-oss GitHub/README synthesis]] — same models, complementary source tier (market/serving/evals vs architecture/deployment)

## Backlinks

[[src-gpt-oss-openai-open-weight-moe|Synthesis — gpt-oss: OpenAI's Apache-2.0 Open-Weight MoE Models (20b + 120b)]]
[[Synthesis — Inference Provider Landscape 2026]]
[[local-llm-quantization|Local LLM Quantization]]
[[reference-local-model-routing-catalog|Local Model Routing Catalog]]
[[model-local-ai|Model — Local AI ($0 Target)]]
[[gpt-oss GitHub/README synthesis]]
