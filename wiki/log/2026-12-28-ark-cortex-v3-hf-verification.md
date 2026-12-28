---
title: "Hub-evolve 2026-12-28 lane-5 pass — Ark-Cortex-v3-8B ACX-03 HF-API verification"
type: note
domain: ai-models
note_type: completion
layer: 1
maturity: seed
status: synthesized
confidence: high
created: 2026-12-28
updated: 2026-12-28
sources:
  - id: hf-api-ark-cortex-v3-2026-12-28
    type: online-docs
    url: https://huggingface.co/api/models/Ooriginador/Ark-Cortex-v3-8B-Ternary-GGUF
    description: "HF-API direct probes 2026-12-28 (repo detail + config.json raw + README raw + author listing): Ooriginador/Ark-Cortex-v3-8B-Ternary-GGUF live, sha 31c74431, apache-2.0, ~130 dl / 1 like, created + lastModified 2026-10-27; single-file acx3_8b_live_q2_0.gguf (4.14 GB per README); tags ternary/1.58-bit/q2_0/ark-cortex/arkheionnet/hip-wave32/amd-rocm; config.json says qwen3_vl / Qwen3VLForConditionalGeneration with image_token_id + 262144 max_position_embeddings while the README describes a text-only Qwen3-8B CoT distill — exact config ambiguous; author line re-listed via HF author query (ArkCompact siblings unchanged)."
  - id: registry-entry-2026-12-28b
    type: observation
    project: devops-solutions-information-hub
    path: "wiki/config/model-catalog/models.yaml (entry ark-cortex-v3-8b-ternary-gguf) + VERIFICATION-LOG.md"
    description: "New models.yaml entry ark-cortex-v3-8b-ternary-gguf (status: real, confidence medium — upstream existence only; no vault copy, no group/profile bindings, no serving recommendation); VERIFICATION-LOG 2026-12-28 second-pass entry; model-catalog.generated.json regenerated via python3 -m tools.model_catalog export."
tags: [model-catalog, huggingface, ternary, ark-cortex, arkheionnet, registry-hygiene, hub-evolve]
---

# Hub-evolve 2026-12-28 lane-5 pass — Ark-Cortex-v3-8B ACX-03 HF-API verification

## Summary

Lane-5 registry hygiene: a second uncatalogued release from the **Ooriginador
(ArkheionNet)** author line — mapped earlier the same day via the `arkcompact`
search — was found on the author listing and verified.
**Ark-Cortex-v3-8B-Ternary-GGUF** (ACX-03) is registered as a new
`status: real` entry `ark-cortex-v3-8b-ternary-gguf`. It is the training
program behind the Qwen4 ArkCompact V2 QAT cut (`acx-03/qat` tag, entry
`qwen4-35b-a3b-arkcompact`), released as an 8.19B native 1.58-bit Base-3
ternary GGUF off a Qwen3 full-precision base.

## What was verified (HF-API direct, 2026-12-28)

- `Ooriginador/Ark-Cortex-v3-8B-Ternary-GGUF` — sha `31c74431`, apache-2.0,
  ~130 downloads / 1 like, created + lastModified 2026-10-27.
  Single model file `acx3_8b_live_q2_0.gguf`; README claims 4.14 GB weights
  (74.7% reduction from 16.38 GB BF16) and up to 68 tok/s on AMD RDNA2/RDNA3
  via fused HIP Wave32 kernels.
- Method: two-stage QAT with Orthogonal Trit Gradient Evolution + continuous
  distillation against DeepSeek-R1 reasoning trajectories, g=64 FP16 scales
  over ternary trits (official Q2_0 block spec); 4 chained MTP heads.
  Vendor benchmarks (GSM8K 78.4, MATH-500 67.4, MMLU 74.2, ~91.8% teacher
  retention vs Qwen3-8B dense) recorded from the README — **not independently
  validated**.
- Drift/ambiguity note: repo tags + config.json say `qwen3_vl` /
  `Qwen3VLForConditionalGeneration` (image_token_id, 262144 max positions)
  while the README describes a text-only Qwen3-8B CoT model. Entry carries
  `confidence: medium` and `context_window: 262144` from the config, flagged
  until probed.

## Scope

status: real = upstream existence only. No sovereign-os catalog entry, no
vault copy resident, no group/profile bindings, no serving recommendation.
Sovereign-os and host state untouched (read-only probes only, system python3,
no venv).

`validate_model_catalog`: PASS, referential integrity clean (**96 models · 57
real · 27 aspirational · 12 unverified · 35 base-backed**).