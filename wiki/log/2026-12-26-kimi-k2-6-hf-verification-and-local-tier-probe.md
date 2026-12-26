---
title: "Hub-evolve 2026-12-26 seventh pass — Kimi K2.6 HF-API verification + local-tier ground-truth probe"
type: note
domain: ai-models
note_type: completion
layer: 1
maturity: seed
status: synthesized
confidence: high
created: 2026-12-26
updated: 2026-12-26
sources:
  - id: hf-api-k2-6-2026-12-26
    type: online-docs
    url: https://huggingface.co/api/models/moonshotai/Kimi-K2.6
    description: "HF-API direct probes 2026-12-26 ~21:3x UTC: moonshotai/Kimi-K2.6 detail (sha 7eb5002f6aadc958aed6a9177b7ed26bb94011bb, 119,571 downloads, 1630 likes, lastModified 2026-05-19, license:other, 96 files incl .eval_results, config model_type kimi_k25); unsloth/Kimi-K2.6-GGUF (sha 47c7cab1e440dd9fcfc57c469e4737983408a6f2, 4,743 dl, lastModified 2026-04-22, dirs BF16/UD-Q2_K_XL/UD-Q4_K_XL/UD-Q8_K_XL + mmproj); GGUF tree API for UD-Q2_K_XL: 8 files, 340.5 GB total; HF search sweep (bartowski 6,124 dl, baa-ai RAM-344GB 983 dl, ubergarm 582 dl, DevQuasar 2,230 dl, ai-safety-institute eval forks)."
  - id: openrouter-api-k2-6-2026-12-26
    type: online-docs
    url: https://openrouter.ai/api/v1/models
    description: "OpenRouter /api/v1/models live probe 2026-12-26: moonshotai/kimi-k2.6 STILL listed, alongside moonshotai/kimi-k2.5, kimi-k2.7-code, kimi-k3, kimi-k3.1-pro, kimi-k3.2-flash, kimi-latest, kimi-pro-latest — the K-line has moved past K2.6 on the cloud side."
  - id: live-host-probe-2026-12-26
    type: observation
    project: devops-solutions-information-hub
    path: "/mnt/vault/models + lsblk + zpool list + nvidia-smi + free (read-only)"
    description: "Read-only host probes 2026-12-26: lsblk (only sda 0B, sr0, nvme0n1 1.8T root, nvme1n1 1.8T tank — /dev/sdd ABSENT), zpool list (tank 1.81T ONLINE, 830G free), ls /mnt/vault/models (23 entries, NO kimi/k2-6 dir), nvidia-smi -L (RTX PRO 6000 Blackwell + RTX 5090 + RTX 4090 — three-card fleet), free -g (245 GB RAM), ollama :11434 /api/tags (qwen2.5:14b only), gateway :8081-:8085 unchanged (active-runtime-profile qwen4-nvfp4-dual-candidate)."
  - id: sovereign-os-catalog-kimi-check-2026-12-26
    type: observation
    project: sovereign-os
    path: models/catalog.yaml + config/inference/m017-model-portfolio-strategy.yaml
    description: "Read-only grep 2026-12-26 (HEAD d9872b29): models/catalog.yaml carries NO kimi/K2.6 entry; only config/inference/m017-model-portfolio-strategy.yaml line 27 names 'Kimi/Qwen/DeepSeek large MoE quantized' as a fleet-vision line. profiles/orchestration = 31 profiles, none kimi-bound."
tags: [ai-models, kimi, k2-6, registry-hygiene, hf-verified, model-catalog, evolution-agent, e008, wsl-history]
---

# Hub-evolve 2026-12-26 seventh pass — Kimi K2.6 verification + local-tier probe

## Summary

Registry-hygiene pass (lane 5): the hub held a full April-2026 Kimi K2.6
source-synthesis ([[src-kimi-k2-6-moonshot-agent-swarm]]) and the E008
local-offline-frontier-tier epic, but **no registry entry** for the model
itself — a referential gap in `wiki/config/model-catalog/models.yaml`. This
pass HF-API-verified K2.6 (base + GGUF lines) against live upstream, probed
the local ground truth for the E008 premise, and appended the
`kimi-k2-6` entry (`status: real` = upstream existence only; no vault copy,
no routing bindings).

## What was verified (HF-API direct, 2026-12-26 ~21:3x UTC)

- **Base `moonshotai/Kimi-K2.6` live**: sha `7eb5002f`, **119,571 downloads**,
  1,630 likes, lastModified 2026-05-19, license tag `license:other`
  (release coverage documents modified-MIT; the tag is the registry's honest
  floor), 96 files including `.eval_results/*.yaml`; config
  `model_type: kimi_k25`.
- **GGUF lines live**: `unsloth/Kimi-K2.6-GGUF` (sha `47c7cab1`, 4,743 dl,
  dirs BF16 / UD-Q2_K_XL / UD-Q4_K_XL / UD-Q8_K_XL + mmproj files; tree API
  for UD-Q2_K_XL = **8 files / 340.5 GB** — matching the April download log's
  ~340 GB estimate), plus `bartowski` (~6.1K dl), `DevQuasar` (~2.2K dl),
  `baa-ai/Kimi-K2.6-RAM-344GB-GGUF` (983 dl), `ubergarm` (582 dl), and
  ai-safety-institute eval forks.
- **OpenRouter still serves it**: `moonshotai/kimi-k2.6` present in the live
  `/api/v1/models` listing (2026-12-26), alongside kimi-k2.5, kimi-k2.7-code,
  kimi-k3, kimi-k3.1-pro, kimi-k3.2-flash, kimi-latest, kimi-pro-latest — the
  cloud K-line has moved on; K2.6 is not delisted but is no longer the newest.

## E008 local-tier ground truth (read-only, this probe)

The synthesis and epic were written for the **WSL-era** host (19 GB VRAM
2080Ti+2080, 64 GB RAM incoming, /dev/sdd NVMe, `/mnt/models`). On the live
ai-workstation:

| Premise (April 2026) | Live ground truth 2026-12-26 |
|---|---|
| /dev/sdd WD_BLACK NVMe target | **/dev/sdd absent** (lsblk: sda 0B, sr0, two 1.8T NVMe; tank ZFS) |
| /mnt/models/kimi-k2-6-q2/ (318 GB, 8/8 SHA256-verified 2026-04-23) | **/mnt/models absent**; /mnt/vault/models 23 entries, **no kimi dir** |
| 19 GB VRAM (2080Ti+2080) + 64 GB RAM | three-card fleet (RTX PRO 6000 Blackwell + 5090 + 4090), **245 GB RAM** |
| KTransformers CUDA build (E008 M001) | still unmet — nvcc absent (log 2026-12-24 T030) |
| sovereign-os catalog would name K2.6 | **no kimi entry** in models/catalog.yaml (HEAD d9872b29); m017 names it only in fleet-vision prose |

So the **hardware premise has been overtaken favorably** (4× RAM, far more
VRAM) but the tier was never re-seeded on the live vault — the recovery
procedure in [[model-weights-manifest|the manifest]] (retarget the Q2
download to `/mnt/vault/models`) remains the operator-owned path. Tank has
830 GB free; UD-Q2_K_XL is 340.5 GB — it fits.

## Registry action

`kimi-k2-6` appended to `models.yaml` — `status: real` (HF-verified upstream
existence), `confidence: high`, `context_window: 262144`,
`base_model: null`, no group/profile bindings (a serving recommendation is
not this lane's to make; E008 recovery stays operator-owned). All April
history retained in the synthesis page verbatim (adding≠discarding).

`validate_model_catalog`: PASS, referential integrity clean — **94 models ·
55 real · 27 aspirational · 12 unverified · 33 base-backed** (was 93/54).

Method: HF API direct + OpenRouter API + read-only host probes (lsblk, zpool,
ls, nvidia-smi, free, curl localhost), system python3, no venv, 2026-12-26.

## Relationships

- VERIFIES: [[src-kimi-k2-6-moonshot-agent-swarm|Synthesis — Kimi K2.6]] (upstream existence + GGUF lines)
- CONTEXT: [[2026-12-26-model-weights-manifest-first-inventory|First Real Model-Weights Inventory (T044)]] — same-day vault manifest confirms no kimi residency
- CONTEXT: [[2026-12-24-ktransformers-install|T030 CUDA verification]] — E008 M001 prerequisite still unmet

## Backlinks

[[Synthesis — Kimi K2.6]]
[[First Real Model-Weights Inventory (T044)]]
[[T030 CUDA verification]]
