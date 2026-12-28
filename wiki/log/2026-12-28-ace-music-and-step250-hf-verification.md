---
title: "Hub-evolve 2026-12-28 lane-5 pass — ACE-Music ACX3 + LLaMA-3.2-3B Step250 HF-API verification"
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
  - id: hf-api-ace-music-acx3-2026-12-28
    type: online-docs
    url: https://huggingface.co/api/models/Ooriginador/ACE-Music-V1-Flash-ACX3-Q2_0
    description: "HF-API direct probes 2026-12-28 (repo detail + config.json raw + README raw + tree API + author listing): Ooriginador/ACE-Music-V1-Flash-ACX3-Q2_0 live, sha ac1e4929, apache-2.0, 418 dl, created + lastModified 2026-12-16; text-to-music GGUF (ace-music-v1-flash-lm-acx3-v3-q2_0_q8emb.gguf ~1.31 GB + chat_template.jinja + example_usage.py); Qwen3_5ForConditionalGeneration / qwen3_5_text, 262144 ctx; ACX-03 Track 1 + H-Opt + FP Surgery; WildSongBench model-index metrics verified:false (recorded, not validated)."
  - id: hf-api-llama32-step250-2026-12-28
    type: online-docs
    url: https://huggingface.co/api/models/Ooriginador/LLaMA-3.2-3B-Checkpoint-Step250
    description: "HF-API direct probes 2026-12-28: repo Ooriginador/LLaMA-3.2-3B-Checkpoint-Step250 live, sha 2e0f1eee, apache-2.0, 0 dl, created 2026-08-31; single weight file llama-3.2-3b-step250.ark (.ark container, not GGUF) + tokenizer.json; STE + Poincare hyperbolic alignment, 250 steps, base meta-llama/Llama-3.2-3B-Instruct; vendor 185/290 tok/s RDNA2 claims recorded not validated. Author listing (23 repos) re-enumerated — no other uncatalogued releases remained."
  - id: registry-entry-2026-12-28c
    type: observation
    project: devops-solutions-information-hub
    path: "wiki/config/model-catalog/models.yaml (entries ace-music-v1-flash-acx3-q2-0-gguf, llama-3-2-3b-checkpoint-step250) + VERIFICATION-LOG.md"
    description: "Two new models.yaml entries appended (both status: real, upstream existence only; no vault copy, no group/profile bindings, no serving recommendation); VERIFICATION-LOG 2026-12-28 third-pass entry; model-catalog.generated.json regenerated via python3 -m tools.model_catalog export."
tags: [model-catalog, huggingface, ternary, arkheionnet, acx-03, registry-hygiene, hub-evolve]
---

# Hub-evolve 2026-12-28 lane-5 pass — ACE-Music ACX3 + LLaMA-3.2-3B Step250 HF-API verification

## Summary

Lane-5 registry hygiene, third pass of 2026-12-28: the **Ooriginador
(ArkheionNet)** author listing was re-enumerated in full (23 repos) to close out
the mapping started earlier the same day. Two previously uncatalogued releases
were found and verified against the HF API, and appended as new `status: real`
entries — completing the author line for upstream-existence scope:

1. **`ace-music-v1-flash-acx3-q2-0-gguf`** — the ACX-03 training program's first
   **non-text-modality** release in the registry: text-to-music generation.
   Q2_0 1.58-bit ternary (g=64) + Q8_0 embeddings off ACE-Music-V1-Flash
   (Qwen3.5-2B Looped [8,8,8] + orthoinj), via ACX-03 Track 1 (ark-compact) +
   H-Opt activation-weighted quantization + FP Surgery. ~1.31 GB single GGUF.
2. **`llama-3-2-3b-checkpoint-step250`** — an intermediate ArkCompact training
   checkpoint (.ark container, **not** GGUF): 3.21B 1.58-bit Base-3 ternary
   STE/Poincare fine-tune of Llama-3.2-3B-Instruct, 250 steps. Sibling of the
   already-noted `LLaMA-3.2-3B-ArkCompact-1.58bit` release (cited in the
   `llama-3-tiny-3b` entry notes), an earlier stage of the same program.

## What was verified (HF-API direct, 2026-12-28)

- `Ooriginador/ACE-Music-V1-Flash-ACX3-Q2_0` — sha `ac1e4929`, apache-2.0,
  418 downloads, created 2026-12-16. Files: single
  `ace-music-v1-flash-lm-acx3-v3-q2_0_q8emb.gguf` (1,312,120,224 bytes ≈
  1.31 GB via tree API), `chat_template.jinja`, `config.json`,
  `example_usage.py`, tokenizers. config.json:
  `Qwen3_5ForConditionalGeneration` / `model_type: qwen3_5_text`, 262144
  max_position_embeddings, vocab 131072, 24 layers. Model-index (WildSongBench,
  `verified: false` in the card itself): cosine similarity 0.82 vs BF16, KL
  divergence 4.28, top-1 accuracy 85.2, compression ratio 3.2 — **vendor
  numbers recorded, not independently validated**.
- `Ooriginador/LLaMA-3.2-3B-Checkpoint-Step250` — sha `2e0f1eee`, apache-2.0,
  0 downloads, created 2026-08-31. Files: `llama-3.2-3b-step250.ark` +
  `tokenizer.json`. README: 3.21B params, 128k RoPE-scaled context claimed,
  185 tok/s single-stream / 290 tok/s speculative on RX 6600M (RDNA2), STE +
  Poincare hyperbolic alignment for 250 steps — **vendor claims, not
  independently validated**. Confidence medium: the `.ark` container format is
  unprobed and no consumer is identified.
- Full author listing re-enumerated (23 repos, HF-API `?author=Ooriginador`):
  all other repos were either already catalogued or already cited as family
  context in existing entries' notes (Q4_K_M ArkCompact cuts, 1.58-bit
  siblings, the Qwen4 line, Ark-Cortex-v3, qwen2.5-coder-32b-arkcompact-gold,
  plain Q4_K_M re-uploads with 0 downloads). No further uncatalogued releases.

## Scope

Both entries: `status: real` = **upstream existence only**. No sovereign-os
catalog entry, no vault copy resident, no group/profile bindings, no serving
recommendation. No maturity promotion. Sovereign-os and host state untouched
(read-only HF probes only, system python3, no venv).

`validate_model_catalog`: PASS, referential integrity clean (**98 models · 59
real · 27 aspirational · 12 unverified · 37 base-backed**). Generated JSON
regenerated via `python3 -m tools.model_catalog export`.