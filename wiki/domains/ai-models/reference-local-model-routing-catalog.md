---
title: Local Model Routing Catalog (task × hardware tier)
aliases:
  - "Local Model Routing Catalog"
  - "Complexity-Routed Model Selection Matrix"
type: reference
layer: 2
maturity: seed
domain: ai-models
status: processing
confidence: medium
created: 2026-07-02
updated: 2026-12-30
sources:
  - id: note-hub-evolve-registry-sync-2026-12-30
    type: note
    file: wiki/config/model-catalog/VERIFICATION-LOG.md
    title: Hub-evolve 2026-12-30 lane-1 — narrative page counts re-synced to verified registry (106 models / 68 real / 11 unverified / 27 aspirational / 12 profiles)
    ingested: 2026-12-30
  - id: note-hub-evolve-gemma4-litert-real-2026-12-28
    type: note
    file: wiki/config/model-catalog/VERIFICATION-LOG.md
    title: Hub-evolve 2026-12-28 lane-5 — gemma-4-litert-2b moved unverified→real (HF-API verified)
    ingested: 2026-12-28
  - id: note-hub-evolve-glm47-minimaxm3-2026-12-26
    type: note
    file: wiki/config/model-catalog/VERIFICATION-LOG.md
    title: Hub-evolve 2026-12-26 fourth-pass GLM-4.7 + MiniMax-M3 HF-API verification
    ingested: 2026-12-26
sources:
  - id: note-hub-evolve-sovereign-os-catalog-diff-2026-12-25
    type: note
    file: wiki/config/model-catalog/VERIFICATION-LOG.md
    title: Hub-evolve 2026-12-25 third-pass sovereign-os catalog diff (HF-API verified)
    ingested: 2026-12-25
sources:
  - id: note-operator-model-routing-catalog-2026-07-02
    type: note
    file: raw/notes/2026-07-02-operator-model-routing-catalog-handwritten-verbatim.md
    title: Operator handwritten model-routing catalog (verbatim)
    ingested: 2026-07-02
tags: [ai-models, model-routing, complexity-routing, ternary, bitnet, 1bit, local-inference, moe-group, intelligence-layer, custom-model, senior-engineer-tier, hardware-tier, model-selection, cpu-inference, rtx-4090, rtx-pro, evolving]
---

# Local Model Routing Catalog (task × hardware tier)

> [!warning] Live-routing supersession — 2026-12-21
> The *doctrine* here (task × hardware-tier selection, ternary-heavy) stands, but
> the concrete live routing on SAIN-01 has moved on: see
> [[reference-sovereign-os-current-model-profile-2026-12|Sovereign-OS current
> models & active profile (2026-12)]] for the qwen4/qwen38/qwythos profile
> families and the active `qwen4-nvfp4-dual-candidate` profile. This page remains
> the operator's handwritten selection-matrix baseline (2026-07-02).

> [!warning] Evolving catalog — not canonical
> This is an **operator-authored, tentative** routing catalog captured
> 2026-07-02 (*"new stuff are being added and we need to adapt and stay
> flexible on this side too"*). Entries carry alternatives (`ou` = "or"),
> hardware-tier splits, and uncertain readings (`[?]`). It is a **living
> selection matrix**, not a fixed spec — models are added/swapped as the
> local-inference landscape moves. Verbatim source:
> `raw/notes/2026-07-02-operator-model-routing-catalog-handwritten-verbatim.md`.

> [!note] Machine-readable source of truth
> This page is the human narrative. The **structured, extensible registry** that
> holds the fleet — **models**, **group models** (MoE / merged / replicated),
> and **routing profiles** — lives as config in
> [`wiki/config/model-catalog/`](../../config/model-catalog/README.md). Adding a
> model is a one-line data edit there; `tools/validate_model_catalog.py` checks
> every group member and profile selection resolves. Current fleet: **106 models
> (32 ternary/BitNet-marked), 3 group models, 12 profiles** (2026-12-30: narrative
> counts re-synced to the verified registry after six subsequent lane-5 passes
> 2026-12-28→30 — DeepSeek-V3 FP8 + R1-Distill-70B FP16 + Mistral-Large-2411
> registered (sixth pass), BitNet-b1.58-3B + Qwen-32B-ternary-AWQ substitute
> registered (seventh pass), unverified-ternary sweep + phi-3.5-mini-nvd-security-gguf
> registered (eighth pass), Muse-Glimmer-1.5-30B-NVFP4 registered as the now-live
> logic tier (lane-1 2026-12-28); the bold figures further down this banner
> ("93 models…", "51 real…") are the 2026-12-26 snapshot retained verbatim —
> superseded by this line, adding ≠ discarding. 2026-12-26: the
> dspark Bonsai 1 registered — `prism-ml/Ternary-Bonsai-27B-gguf` HF-API
> verified against the live 59 GB vault dir, deletion-candidate status recorded,
> no routing binding; see VERIFICATION-LOG 2026-12-26 fifth pass. 2026-12-26: the
> deferred sovereign-os catalog-diff pair closed — GLM-4.7 + MiniMax-M3 added
> as HF-API-verified `real` entries, both oracle-tier operator-must-confirm
> candidates with three recorded adoption blockers for M3; see
> VERIFICATION-LOG 2026-12-26 fourth pass. 2026-12-25: two
> HF-API-verified `real` entries added — SmolLM2-1.7B-Instruct, the model the
> sovereign-os catalog calls "THE MODEL THIS BOX IS ACTUALLY SERVING", and
> Nemotron-3-Nano-Omni-30B NVFP4, carried with its 2026-12-21 operator-BAD
> verdict noted in the entry. 2026-12-25 third pass: the 92-entry sovereign-os
> catalog was diffed against this registry and **14 more HF-API-verified `real`
> entries added** — Gemma-4 31B BF16 + 26B-A4B QAT Q4_0 (operator directive
> 2026-12-25 "Gemma4 profile"), FLUX.2-dev + Qwen-Image-2.1-Uncensored-BF16
> (SDD-150 image companions; the Qwen-Image entry also records upstream drift —
> the catalog's GGUF fork now redirects to a Turbo-Quantized repo, base
> Qwen/Qwen-Image-2.1 re-anchored instead), Qwen3-1.7B, Phi-4-mini GGUF Q5_K_M,
> Ling-2.6-flash, Nemotron BF16 + FP8 siblings, nomic-embed-text-v2-moe,
> Qwen2-VL-7B-Instruct, Qwen2.5-0.5B-Instruct speculative draft, Ternary-Bonsai-
> 8B-unpacked, and the RLM code-reasoner substrate repo). Reality-check status
> (HF-verified 2026-07-02, 7 passes — every entry reasoned about; counts
> re-synced to the registry 2026-12-24 after the 2026-12-21→24 refresh passes —
> the 2026-12-24 thirteenth/fourteenth verification passes added six `real`
> frontier-adjacent entries: the Qwen3.6/3.8/Qwen3-Coder(-Next) line,
> DeepSeek-R1-Distill-Llama-70B-GGUF, and Qwythos-9B-Claude-Mythos-5-1M-GGUF
> (HF-API verified, sha- and license-level evidence in
> [`VERIFICATION-LOG.md`](../../config/model-catalog/VERIFICATION-LOG.md))):
> **51 real · 27 aspirational · 12 unverified**, of which **32 are base-backed**
> (real upstream confirmed, quantization is the only open step — the 12
> base-backed ternary/BitNet targets plus source-backed entries whose quant is
> a target). The 12 "unverified" are the remaining base-backed ternary targets
> (plus source-backed gemma-4-litert-2b); the four former research tools not on HF
> (RoseTTAFold/AlphaFold3/OpenFold/Warp) are `real` per the VERIFICATION-LOG
> 2026-12-21 passes. Real finds: `prism-ml/Ternary-Bonsai`
> (1.7B/4B/8B, the **Bonsai 2 27B** — HF-verified real 2026-12-23, replacing
> the never-real "70B" aspirational entry — plus the 2026-11-24 agentic
> **Bonsai 2.5 27B** — operator-verified GOOD; plus the Bonsai 2 small sizes
> 2B/4B/9B, HF-verified real 2026-12-23, and community Feather-3B-Ternary
> (Nanbeige4.3-3B base)), microsoft BitNet 2B,
> Spectra TriLM, OpenThinker, HyenaDNA/Evo/ESMFold.
> See `wiki/config/model-catalog/VERIFICATION-LOG.md`.
>
> **2026-12-26 (sixth same-day pass): Gemma-4 upstream family re-verified live.**
> The July-2026 "'Gemma 4' does not exist — name misremembered" verdict is now
> definitively stale: HF-API probes 2026-12-26 show the full `google/` Gemma-4
> family live — gemma-4-E2B-it (sha 4adf1574, ~2.25M dl), gemma-4-E4B-it
> (sha 4ecc2ba6, ~3.12M dl), gemma-4-12B-it (sha 43c9d014, ~1.37M dl),
> gemma-4-31B-it (sha 842da379, ~4.39M dl) — and the `gemma-4-litert-2b` source
> repo (litert-community/gemma-4-E2B-it-litert-lm) remains live (sha c6a1202a,
> ~2.22M dl, base google/gemma-4-E2B-it, quantized). The registry entry keeps
> `unverified` (orchestration-target promotion guard — promotion stays with human
> review); evidence card:
> `wiki/log/2026-12-26-gemma4-family-upstream-and-candidate-staging-probe.md`.
>
> **2026-12-28 (registry-hygiene update, supersedes the "keeps unverified"
> above): `gemma-4-litert-2b` status unverified → real.** HF-API re-verification
> confirmed the LiteRT artifact is live (litert-community/gemma-4-E2B-it-litert-lm,
> sha c6a1202a, apache-2.0, ungated, ~2.27M downloads). Per the VERIFICATION-LOG
> standing rule ("only ever move a model to `real` with a confirmed `source`"),
> the entry now carries a confirmed source pointing at the published artifact
> itself — registry hygiene, not maturity promotion (tier untouched; routing
> stays with human review). Registry counts now **100 models · 62 real ·
> 11 unverified · 27 aspirational** (was 12 unverified). Evidence + full
> rationale: `wiki/config/model-catalog/VERIFICATION-LOG.md` (2026-12-28
> lane-5 entry).

## Summary

A **model selection matrix** for local inference: which local model to run for a
given **task type** (coding, chat, analysis, agents, orchestration, plus
scientific and specialist workloads) on a given **hardware tier** (CPU · RTX 4090
· RTX Pro). The catalog is weighted heavily toward **ternary / BitNet-1.58-bit**
quantized weights, which is what makes 70B–120B models tractable on
consumer/prosumer GPUs and even CPU. It is the concrete **"Group of MoE models of
various sizes and needs" + routing profiles** that instantiate the operator's
[Custom-Tailored Senior-Engineer-Tier Model Group + Recreated Intelligence Layer]
mission (2026-05-04): the group of models this catalog names, and the profiles
that route them, are the model-group and input-boundary intelligence-layer of
that mission. The wiki holds it as evolving knowledge so the structure flexes as
models change.

## Routing by task × hardware tier (Image 1)

| Task | CPU | RTX 4090 | RTX Pro |
|---|---|---|---|
| **Default / coding** | — | Qwen-Coder Ternary — 1.5B inline completion + 14B chat & refactoring; RLM-Code-Reasoner-8B; Thinking-Machines-Interaction-1B | BitNet-70B (1.58b) [Instruct / 120B]; Llama3-8B-Ternary; Mistral-2B-Ternary [?]; Prism-ML-Ternary-Bonsai-70B; Deepseek-V3-Ternary (PT²-LLM) |
| **General CPU** | TernLM-3-8B-Instruct-1.58b; BGE-M3 (embedding); Phi-3-Mini-Ternary | — | — |
| **Orchestrator** | Gemma-4-LiteRt-2B; Spectra-TriLM-3.9B; TernaLM3-15B-Instruct | — | — |
| **Analysis** | — | — | BitNet-70B-132k-context |
| **Agents** | TernaryLM-132M *ou* TRM-Recursive-Reasoner | Llama-3-Tiny-3B + Mistral-Tiny-3B; Nexus-Spec-1.1B; Deepseek-R1-Ternary-8B | Mistral-Ternary-3×70B |

## Scientific workloads (Image 2)

| Domain | RTX 4090 | RTX Pro |
|---|---|---|
| **DNA / genomics** | Evo (Arc Institute) *ou* HyenaDNA | RoseTTAFold All-Atom (RFAA) |
| **Protein folding** | AlphaFold3 (*ou* ESMFold *ou* OpenFold) | AlphaFold3 |
| **Particle / physics sim** | Warp-Lang (NVIDIA) | Warp-Lang (NVIDIA) |

## Reasoning / validation cluster (boxed group, Image 2)

- Document-Ternary-3B
- Recursive-Ref-Validator-2B
- Llama-3-thought-8B
- OpenThinking-7B

## Mergekit — mass model-merging pool (Image 2)

Candidate bases for `mergekit`-style ternary/1.58-bit merges:

- Ent/it[?] Qwen2.5-32B-trit-uniform
- PrismML: Ternary Bonsai
- 1bitLLM/bitnet-b1.58-large
- Xinyuan/T-MoE-8×7B
- tiiuae/Falcon3-10B-1.58bit-prequantized-6f16 (*ou* Falcon-E-3B)
- Zihan Wang 314/coe [?]
- Qwen2.5-Coder-72B (1.58b)
- Bash-Tiny-Coder-1B · Flex-Prompt-Tiny-1B · Security-Phi-3-Mini · StarCoder2-3B

## Specialist models (right column, Image 2)

| Specialty | Model |
|---|---|
| Kernel / low-level | Linux-Kernel-Tiny-1.5B |
| Math | BitNet-Math-Expert-30B |
| UI | Tiny-Ternary-UI-3B |
| Coordination | Hive-Gate-7B |
| Logic validation | TRM-Logic-Validator-2B; Logic-Loop-8B |
| Security | OWASP-Ternary-3B; HackerLM-tiny-3B |
| Long context | LLaMA-Ternary-Context-1B |
| Code | CodeLlama-Ternary-34B |
| Large general | Mistral-Large-Ternary-80B |

## Key Insights

- **Two routing axes, not one.** Selection is `task_type × hardware_tier` — the
  same task maps to a different model on CPU vs 4090 vs RTX Pro. This is the
  local-inference analogue of complexity-routing: match the smallest sufficient
  model for the task to the tier that can hold it.
- **Ternary / 1.58-bit is the enabler.** Nearly every large entry (70B, 80B,
  120B, 132k-context) is ternary/BitNet-quantized — that is what puts 70B+ on a
  single prosumer GPU and 8B on CPU. Ties directly to
  [[concept-1bit-ternary-weights]] and [[local-llm-quantization]].
- **Tiny models for hot paths.** Inline completion (1.5B), agents (3B tiny),
  embedding (BGE-M3), and 132M/recursive-reasoner fallbacks keep latency-
  sensitive and CPU-only paths cheap.
- **The catalog is a moving target.** `ou`-alternatives and scribbled sizes are
  intentional — treat it as a live selection surface to re-baseline, not a fixed
  registry. Staying flexible on the structure IS the requirement.

## Relationships

- BUILDS ON [[concept-1bit-ternary-weights]] — ternary/BitNet weights are what make the 70B–120B tiers here runnable locally.
- RELATES TO [[local-llm-quantization]] — the quantization techniques (MLX, GGUF, prequantized 1.58-bit) behind these model entries.
- FEEDS INTO [[custom-tailored-senior-engineer-tier-model-group-with-recreated-intelligence-layer-research-synthesis|Custom-Tailored Senior-Engineer-Tier Model Group + Recreated Intelligence Layer]] — this catalog is the concrete "Group of MoE models of various sizes and needs" + the input-boundary routing profiles of that mission.
- RELATES TO [[custom-tailored-senior-engineer-tier-model-group-2026-05-04|Custom-Tailored Model Group — Learning Path]] — the model group + intelligence-layer arc this catalog serves.

## Backlinks

[[local-llm-quantization|Local LLM Quantization]]
[[src-2026-07-02-operator-model-routing-catalog-handwritten-verbatim|Synthesis — Operator Handwritten Model-Routing Catalog (2026-07-02): Verbatim Source Behind the Local Model Fleet Registry]]
[[src-openaigpt-oss|Synthesis — openai/gpt-oss (OpenAI open-weight models): Apache-2.0 reasoning MoEs, native MXFP4, harmony format, trained-in browser/python tools]]
