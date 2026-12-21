---
title: "Sovereign-OS current models & active profile (2026-12)"
aliases:
  - "Sovereign-OS current models & active profile (2026-12)"
type: reference
layer: 2
maturity: seed
domain: ai-models
status: synthesized
confidence: high
created: 2026-12-21
updated: 2026-12-21
sources:
  - id: sovereign-os-repo-live-2026-12-21
    type: observation
    project: sovereign-os
    path: profiles/orchestration/
    description: "Live read of ~/sovereign-os (main @ 9a0e64e8) + /etc/sovereign-os on ai-workstation, 2026-12-21: active-runtime-profile, inference env files, gateway /v1/models on :8081-:8085."
  - id: operator-directive-info-hub-outdated
    type: directive
    file: raw/notes/2026-12-21-operator-directive-info-hub-outdated-openarms-deprecated.md
    title: "Operator directive 2026-12-21 — refresh latest models / best profile for sovereign-os"
tags: [ai-models, sovereign-os, sain-01, model-routing, qwen4, gpt-oss, nemotron, bitnet, bge, runtime-profile, live-ground-truth]
---

# Sovereign-OS current models & active profile (2026-12)

## Summary

Ground-truth snapshot (2026-12-21) of the sovereign-os local inference plane:
the active runtime profile is **`qwen4-nvfp4-dual-candidate`** (Qwen4 NVFP4
Oracle at 512K on the RTX PRO 6000 + Qwen4-35B-A3B GGUF Logic at 128K,
readiness=candidate), while the actually-serving tiers run gpt-oss-120b
(oracle), Nemotron-3-Nano-Omni-30B (logic), BitNet b1.58 (pulse/CPU), and
BGE-M3 + reranker (embed/rerank on the 4090 eGPU). The profile catalog has
grown to 30 orchestration profiles across the qwen4/qwen38/qwythos/deepseek/GLM
families — all post-dating the hub's 2026-07-02 handwritten routing catalog,
whose doctrine (task × hardware tier) stands but whose concrete entries are
superseded for live routing. **Operator quality verdict (2026-12-21): the
currently-serving gpt-oss-120b and Nemotron-3-Nano-Omni-30B are bad; the good
models are qwen flash next, qwen4, and bonsai 2.5.**

> [!info] Why this page exists
> Operator directive 2026-12-21 (verbatim): *"the second-brain /
> devops-information-hub is outdated, it still talk about openarms but that is
> deprecated, an old idea no longer needed, and also there is a bunch of
> knowledge such as the latest models / best profile for sovereign-os"*.
> The hub's model knowledge was frozen at the 2026-07-02 handwritten routing
> catalog; the live sovereign-os inference plane has moved since. This page is
> the 2026-12-21 ground-truth snapshot. It ages fast — re-verify against
> `profiles/orchestration/` + `/etc/sovereign-os/active-runtime-profile` before
> relying on it.

## Operator quality verdict (2026-12-21, verbatim)

> "gpt-oss-120b (oracle :8083), Nemotron-3-Nano-Omni-30B are bad. its the
> qwen flash next and qwen4 and bonsai 2.5 that are good"

| Verdict | Models |
|---------|--------|
| **BAD** | gpt-oss-120b (currently serving as oracle :8083), Nemotron-3-Nano-Omni-30B (currently serving as logic :8082) |
| **GOOD** | **Qwen Flash-Next** (`Qwen3.8-Flash-Next-GSQ-RCO-IQ3_S`, oracle candidate), **Qwen4** (`Qwen4-35B-A3B` NVFP4/GGUF, active candidate profile), **Bonsai 2.5** — verified online 2026-12-21: `prism-ml/Ternary-Bonsai-2.5-27B-GGUF`
(released 2026-11-24, Apache 2.0; base Qwen3.8-27B hybrid-attention; ternary g128,
1.76 bpw / 5.93 GB PTQ1_0; 262K context; agentic + tool-calling focus — averages
77.2 across τ²/τ³-Bench, BFCL v3/v4, AppWorld ≈ FP16's 77.7; SWE-bench Verified
75.6; MTP draft head for 1.5–1.8× decode; Q2_0 runs on stock llama.cpp).
**Provisioning 2026-12-21:** sovereign-os catalog entry `Ternary-Bonsai-2.5-27B`
(verified-real, revision 28a7093c) added; the OLD Ternary-Bonsai-27B / -dspark /
-vision catalog entries REMOVED per operator "you can replace the old bonsai,
cleanup and all"; `bonsai-27b-test` orchestration profile repointed to Bonsai
2.5 Q2_0 on the 5090 logic tier; vault download via the allowlisted
`sovereign-osctl models download` job in progress; old 59 GB
Ternary-Bonsai-27B-dspark vault directory queued for retirement. Source: HF
model card (fetched 2026-12-21) |

**Standing rule: "what is serving" ≠ "what is good."** The tiers currently
serving on the box carry models the operator has judged bad; the good models
live in the profile catalog waiting to be qualified/activated. Do not present
the serving table below as an endorsement.

Repo-side corroboration (verified 2026-12-21): `qwen38-flash-next-256k` carries
`readiness: ready` (passed 128K/230K retrieval + OpenClaw tool checks
2026-10-06, with documented limits); `qwen4-nvfp4-dual-candidate` is
readiness=candidate; `bonsai-27b-test` is an explicit benchmark-only profile
("without substituting it for the requested Qwen coding profile").

## Active runtime profile (best current profile for sovereign-os)

**`qwen4-nvfp4-dual-candidate`** is what `/etc/sovereign-os/active-runtime-profile`
points to on ai-workstation as of 2026-12-21:

| Allocation | Tier | Hardware | Model | Context | Engine |
|------------|------|----------|-------|---------|--------|
| Qwen4 Oracle | oracle | cuda:1 (RTX PRO 6000 96GB) | Qwen4 NVFP4 mixed-precision (ModelOpt) | 512K | vLLM (isolated 0.36.0rc1 nightly) |
| Qwen4 Logic | logic | cuda:1→llama.cpp | Qwen4-35B-A3B-UD-Q4_K_XL (GGUF) | 128K | llama.cpp |

- Readiness: **candidate** — 495K-token distinct-archive retrieval passed; broader
  coding + vision qualification pending
  (`docs/evaluations/qwen4-nvfp4-qualification-2026-12-18.md`).
- Prereqs verified 2026-12-18: pinned NVIDIA checkpoint downloaded+verified;
  Qwen4 native architecture, reasoning/tool parsers, ModelOpt mixed precision
  verified on SM120.

## Actually-serving tiers right now (gateway :8081-:8085, 2026-12-21)

| Port | Tier id | Serving | Note |
|------|---------|---------|------|
| 8081 | pulse | BitNet b1.58 2B (ggml-model-i2_s) | CPU conductor, llama.cpp/bitnet.cpp |
| 8082 | gpu-logic | Nemotron-3-Nano-Omni-30B-Reasoning-NVFP4 (served as `gpu-logic`) | env file LOGIC_MODEL; reasoning model |
| 8083 | gpu-oracle | gpt-oss-120b (served as `gpu-oracle`) | needs harmony tool-call parser (module 76) to be agentic |
| 8084 | gpu-embed | BAAI bge-m3 | vLLM pooling, 4090 eGPU |
| 8085 | gpu-rerank | bge-reranker-v2-m3 | vLLM pooling, 4090 eGPU |

Gateway exposes tiers by ROLE, never by card. The `as-deployed` orchestration
profile mirrors exactly this table and is the reality baseline for cockpit/D-21.

## The current profile family (30 orchestration profiles, 2026-12)

`profiles/orchestration/` in sovereign-os now spans these families (the hub's
2026-07 catalog predates all of them):

- **qwen4** — nvfp4-dual-candidate (ACTIVE), oracle-candidate, logic-candidate,
  image-companion, dual-agent — the current frontier bets.
- **qwen38** — dual-agent (+256K / long variants), flash-next, flash-next-dual,
  image-companion.
- **qwythos** — deep-context, dual-memory, local-agent, three-card.
- **deepseek** — deepseek-70b-qwen-dual, oracle-deepseek.
- **glm** — oracle-glm.
- **focus variants** — coding-focus, thinking-focus, hybrid-coding-thinking,
  full-orchestration, full-hybrid, frontier-multifile-specialist.
- **baseline** — as-deployed (live tiers), dense-4090 (2-per-card embed+rerank seed).

## What this supersedes in the hub

- [[reference-local-model-routing-catalog|Local Model Routing Catalog]] (2026-07-02):
  still valid as the *selection-matrix doctrine* (task × hardware tier, ternary-heavy),
  but its concrete entries are superseded for live routing by the sovereign-os
  profile catalog above. The handwritten catalog's ternary/BitNet emphasis lives
  on in the pulse tier + the model-catalog registry (`wiki/config/model-catalog/`).
- SAIN-01 dual-GPU layout: superseded by the three-card SDD-993 build (already
  layered into [[src-sain-01-sovereign-node-spec]]).

## Relationships

- GROUNDS [[sovereign-os — Identity Profile|sovereign-os Identity Profile]] live-inference section.
- SUPERSEDES (live routing) [[reference-local-model-routing-catalog|Local Model Routing Catalog]].
- PART OF [[two-ultimate-solutions-canonical-index|Two ultimate solutions index]].
- RELATED [[concept-speculative-decoding-block-diffusion|DFlash / block-diffusion spec-decode]] — still OFF on this box (no dflash binary); 4090 draft-accel role dormant.

## Backlinks

[[local-llm-quantization|Local LLM Quantization]]
