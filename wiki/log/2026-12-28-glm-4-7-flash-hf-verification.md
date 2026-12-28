---
title: "GLM-4.7-Flash HF-API Verification + Registry Entry (2026-12-28)"
type: note
domain: ai-models
status: active
confidence: high
created: 2026-12-28
updated: 2026-12-28
sources:
  - id: hf-api-zai-org-glm-4-7-flash
    type: web
    file: https://huggingface.co/api/models/zai-org/GLM-4.7-Flash
    title: HF API — zai-org/GLM-4.7-Flash model metadata
    ingested: 2026-12-28
tags: [model-catalog, registry-hygiene, glm, sovereign-os, hub-evolve]
---

## Summary

Hub-evolve lane-5 registry-hygiene advance, 2026-12-28: `zai-org/GLM-4.7-Flash`
was shipped in the sovereign-os model catalog (logic tier, engine vllm, status
`operator-must-confirm`, from the operator's 2026-07-19 "oracle alternatives that
fit SAIN-01" evaluation) but had **zero mentions** anywhere in the hub's
`wiki/config/model-catalog/models.yaml`. Ground-truth diff (sovereign-os
`models/catalog.yaml`, 92 ids vs hub 98 ids, last touched by the 2026-12-25
third-pass diff run) surfaced it among the truly-absent entries.

## Evidence (HF API, direct, system python3/curl, 2026-12-28)

- Repo `zai-org/GLM-4.7-Flash` live; sha `7dd20894a642a0aa287e9827cb1a1f7f91386b67`.
- License tag `license:mit`; ~546,791 downloads / 1,865 likes; created
  2026-01-19, lastModified 2026-01-29.
- Config `Glm4MoeLiteForCausalLM` (`glm4_moe_lite`), 64 routed experts
  top-4, 47 layers, hidden 2048.
- Safetensors total 31,221,488,576 params (BF16), ~62.4 GB file set — matches
  the sovereign-os catalog's `parameters_millions: 31221.5`.
- The sovereign-os entry's 2026-07-28 CORRECTION stands: the earlier
  fp8/32-GiB description referenced a checkpoint that does NOT exist at this
  repo; bf16 + 58 GiB VRAM min is the corrected state, 200K context.

## Action

Appended registry entry `glm-4.7-flash` (status `real` = upstream existence
only; no vault copy, no group/profile bindings, no serving recommendation —
runtime qualification stays with the operator; no maturity promotion).

`python3 -m tools.validate_model_catalog`: PASS, referential integrity clean —
**99 models · 60 real · 27 aspirational · 12 unverified · 37 base-backed**.
Generated JSON regenerated via `python3 -m tools.model_catalog export`.

## Remaining ground-truth gaps noted (not actioned this run — one advance per run)

Sovereign-os catalog entries still absent from the hub registry after this
pass: `Mistral-Ternary-3x-70B`, `DeepSeek-V3-Quant` (fp8 entry),
`DeepSeek-R1-Distill-Llama-70B-FP16`, the three LoRA-adapter placeholders
(`coding-style-lora`, `deepseek-coder-loras-rust-systems`,
`sovereign-os-admin-lora`), and the aspirational BitNet-b1.58-3B/13B +
Qwen-32B-Ternary-Quant targets (the last already covered by
`qwen25-32b-trit-uniform`-class target entries). Candidates for a future
lane-5 pass.