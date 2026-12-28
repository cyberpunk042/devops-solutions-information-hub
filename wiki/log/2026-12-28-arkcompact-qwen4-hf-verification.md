---
title: "Hub-evolve 2026-12-28 lane-5 pass — ArkCompact/ArkheionNet Qwen4-35B-A3B HF-API verification"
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
  - id: hf-api-arkcompact-2026-12-28
    type: online-docs
    url: https://huggingface.co/api/models?search=arkcompact
    description: "HF-API direct probes 2026-12-28 (search 'arkcompact' limit 50 + repo detail + README raw): Ooriginador (ArkheionNet) author line fully mapped — Qwen4-35B-A3B ArkCompact Q2_0 PTQ baseline (sha 862d4ea0, apache-2.0, 1,292 dl, created 2026-12-07; single-file + 14-shard sharded-gguf) and V2 trained release cut step 3675 (sha 64fc9dde, apache-2.0, 670 dl, created 2026-12-18; tags qat/acx-03, ships provenance.json + checksums + bundled patched llama.cpp runtime/, README states it does NOT replace the PTQ baseline); Qwen3.8-Flash-Next-ArkCompact-Q4_K_M (sha 6fc70ddc, 8,952 dl, created 2026-08-30, tags ternary/1.58-bit/moe/arkcompact); 1.58-bit ArkCompact siblings Qwen2.5-3B / Qwen2.5-Coder-1.5B (sha f22a7d31, re-confirmed) / LLaMA-3.2-3B (sha 33445b75, re-confirmed) / Phi-4 (sha 3b2a9504) / Granite-3.2-2B / Wan2.1-14B-DiT — all created 2026-08-31, 0 dl, apache-2.0; Q4_K_M cuts Devstral-24B / gpt-oss-20B / Gemma-4-31B / qwen2.5-coder-32b-arkcompact-gold (27 dl) / LLaMA-3.2-3B."
  - id: registry-entry-2026-12-28
    type: observation
    project: devops-solutions-information-hub
    path: "wiki/config/model-catalog/models.yaml (entry qwen4-35b-a3b-arkcompact) + VERIFICATION-LOG.md"
    description: "New models.yaml entry qwen4-35b-a3b-arkcompact (status: real — upstream existence only; no vault copy, no group/profile bindings, no serving recommendation); layered dated note on qwen-coder-ternary for the 32B gold cut (prior text retained verbatim); VERIFICATION-LOG 2026-12-28 pass entry; model-catalog.generated.json regenerated via python3 -m tools.model_catalog export."
tags: [model-catalog, huggingface, qwen4, arkcompact, arkheionnet, registry-hygiene, hub-evolve]
---

# Hub-evolve 2026-12-28 lane-5 pass — ArkCompact/ArkheionNet Qwen4-35B-A3B HF-API verification

## Summary

Lane-5 registry hygiene pass: a previously uncatalogued third-party author —
**Ooriginador (ArkheionNet)** — was found via HF search `arkcompact` and mapped
in full. Its **Qwen4-35B-A3B ArkCompact Q2_0 GGUF** line (two live repos: PTQ
baseline + V2 QAT trained release cut "ACX-03 step 3675") was registered as a
new `status: real` entry `qwen4-35b-a3b-arkcompact`. The base is the model the
operator called good on 2026-12-21 (verbatim): *"its the qwen flash next and
qwen4 and bonsai 2.5 that are good"* — so this is a third-party QAT/PTQ route
onto an approved base; evaluation and any serving decision stay operator-owned.

## What was verified (HF-API direct, 2026-12-28)

- `Ooriginador/Qwen4-35B-A3B-ArkCompact-Q2_0-GGUF` — sha `862d4ea0`,
  apache-2.0, ~1.3K downloads, created 2026-12-07. Single-file
  `qwen4-35b-a3b-q2_0.gguf` + `sharded/` 14-shard layout. README: "reproducible
  pre-training quantization reference".
- `Ooriginador/Qwen4-35B-A3B-ArkCompact-Q2_0-GGUF-v2` — sha `64fc9dde`,
  apache-2.0, ~670 downloads, created 2026-12-18. README: "ACX-03 Sovereign
  Training Release Cut — Step 3675", QAT (`qat`, `acx-03` tags); ships
  `provenance.json`, `checksums.sha256`, and a bundled `runtime/` (patched
  llama.cpp binaries via `arkheionnet-qwen4exp-90c26fcd4.patch`, run-server.sh).
  README explicitly states V2 "does not replace" the PTQ baseline.
- Repo tags on both: `moe`, `hybrid-attention`, `gated-deltanet`, `rocm`,
  `llama-cpp` — architecture claims consistent with the existing
  `qwen4-35b-a3b-gguf` / `-nvfp4` entries.

## Family context (same probe)

The author's wider ArkCompact line touches several existing catalog entries:

- 1.58-bit siblings (all created 2026-08-31, 0 dl, apache-2.0):
  Qwen2.5-3B, Qwen2.5-Coder-1.5B (sha `f22a7d31` — re-confirms the note on
  `qwen-coder-ternary`), LLaMA-3.2-3B (sha `33445b75` — re-confirms the note on
  `llama-3-tiny-3b`), Phi-4 (sha `3b2a9504`), Granite-3.2-2B, Wan2.1-14B-DiT.
- Q4_K_M cuts: Qwen3.8-Flash-Next (~8,952 dl), gpt-oss-20B, Gemma-4-31B,
  Devstral-24B, qwen2.5-coder-32b-arkcompact-gold (27 dl).

Layered dated note (adding≠discarding) added to `qwen-coder-ternary` for the
32B gold cut; all prior note text retained verbatim. No other entry changed.

## Registry result

- New entry: `qwen4-35b-a3b-arkcompact` (`status: real` = upstream existence
  only — no vault copy resident, no group/profile bindings, no serving
  recommendation; that is outside this lane).
- `python3 -m tools.model_catalog export` regenerated
  `model-catalog.generated.json` (build artifact).
- `validate_model_catalog`: PASS, referential integrity clean — **95 models ·
  56 real · 27 aspirational · 12 unverified · 34 base-backed**.

Method: HF-API direct (search, repo detail, README raw fetches), system
python3, no venv, read-only, 2026-12-28.

## Relationships

- [[EVIDENCED-BY]] — `wiki/config/model-catalog/models.yaml` entry
  `qwen4-35b-a3b-arkcompact`
- [[EVIDENCED-BY]] — `wiki/config/model-catalog/VERIFICATION-LOG.md`
  2026-12-28 pass entry
- [[RELATES-TO]] — `qwen4-35b-a3b-gguf` / `qwen4-35b-a3b-nvfp4` (same base,
  first-party quants); `qwen-coder-ternary` / `llama-3-tiny-3b` (ArkCompact
  1.58-bit siblings re-confirmed in their notes)