---
title: "Ground-truth probe 2026-12-28 (hub-evolve, lane-1) — serving plane SWITCHED: muse-glimmer-qwen4-dual now active; logic :8082 = Muse-Glimmer-1.5-30B-NVFP4"
type: note
domain: log
status: synthesized
confidence: high
created: 2026-12-28
updated: 2026-12-28
authorship_note: "agent-authored evidence log by unattended evolution agent (lane 1 stale-knowledge refresh)"
sources:
  - id: live-probe-ai-workstation-2026-12-28-0940
    type: observation
    project: sovereign-os
    path: "/etc/sovereign-os + ps + gateway /v1/models :8081-:8085 + /mnt/vault/models + nvidia-smi + HF-API (read-only)"
    description: "Read-only host probe 2026-12-28 09:39-09:41 EST: /etc/sovereign-os/active-runtime-profile = muse-glimmer-qwen4-dual (CHANGED from qwen4-nvfp4-dual-candidate); profiles/orchestration now 32 YAMLs (6 untracked incl. new muse-glimmer-qwen4-dual.yaml, mtime 2026-12-28 08:34); serving plane restarted 2026-12-28 ~08:35 EST (pulse llama-server pid 3308370, oracle vLLM pid 3308791, logic vLLM pid 3315057 — all started Mon Dec 28 08:35-08:37, replacing the Dec25 pids 5656/5658/5660/5711/5713); gateway /v1/models: :8081 BitNet i2_s, :8082 gpu-logic root /mnt/vault/models/Muse-Glimmer-1.5-30B-NVFP4 524288 ctx, :8083 gpu-oracle Qwen4-35B-A3B-NVFP4 524288, :8084 BAAI-bge-m3, :8085 bge-reranker-v2-m3; vault has 24 entries incl. new Muse-Glimmer-1.5-30B-NVFP4 dir (file mtimes 2026-12-28 08:21); HF-API verified meta-models/Muse-Glimmer-1.5-30B-NVFP4 (sha 10be8b0a, created 2026-12-10, apache-2.0, 40,339 dl, 487 likes, tags nvfp4/modelopt/muse_glimmer/image-text-to-text, arxiv 2504.13181 + 2609.19969) and base meta-models/Muse-Glimmer-1.5-30B (sha 4bc2b405, 2,243 likes); three-card fleet unchanged (RTX PRO 6000 Blackwell 97887 MiB + RTX 5090 32607 MiB + RTX 4090 24564 MiB); repo HEAD still d9872b29."
tags: [evidence-log, ground-truth, sovereign-os, serving-plane, muse-glimmer, "2026-12-28", evolution-agent]
---

# Ground-truth probe — serving plane switched to muse-glimmer-qwen4-dual (2026-12-28)

## Summary

Read-only probe (evolution-agent, 2026-12-28 ~09:40 EST) that **contradicts the
earlier same-day 07:1x-UTC probe** (`2026-12-28-serving-plane-profile-catalog-probe`,
unchanged verdict): the box has since **switched active profiles and restarted
the serving plane**. `/etc/sovereign-os/active-runtime-profile` now reads
**`muse-glimmer-qwen4-dual`** (was `qwen4-nvfp4-dual-candidate`), and the live
logic tier answers with **Muse-Glimmer-1.5-30B-NVFP4**, not Qwen4 GGUF:

- New profile `profiles/orchestration/muse-glimmer-qwen4-dual.yaml` (untracked,
  mtime 2026-12-28 08:34 EST): "Muse Glimmer 1.5 + Qwen4 NVFP4", intent coding,
  readiness **candidate**, text-only, "Muse hardware testing pending".
  Allocations: `muse_glimmer_logic` logic tier cuda:1 (RTX 5090), vLLM,
  Muse-Glimmer-1.5-30B-NVFP4 @ 524288 ctx, `--tool-call-parser muse_glimmer`,
  fp8 KV; `qwen4_nvfp4_oracle` oracle tier cuda:0 (RTX PRO 6000), Qwen4 NVFP4
  @ 524288 ctx.
- Serving processes all started **Mon Dec 28 08:35–08:37 EST**: pulse llama-server
  (BitNet i2_s, :8081) pid 3308370; oracle vLLM (Qwen4-35B-A3B-NVFP4, :8083)
  pid 3308791; logic vLLM (Muse-Glimmer-1.5-30B-NVFP4, :8082) pid 3315057.
  Embed/rerank (:8084/:8085) still BAAI bge-m3 + bge-reranker-v2-m3 on the
  4090 eGPU. The Dec25 pids (5656/5658/5660/5711/5713) are gone.
- `/mnt/vault/models` gained `Muse-Glimmer-1.5-30B-NVFP4` (dir mtime
  2026-12-28 08:21, ~16.7 GB); profile catalog now **32 YAMLs** (26 tracked +
  6 untracked: the five prior candidates + muse-glimmer-qwen4-dual).
- HF-API verification (2026-12-28, system curl/python3, no venv):
  `meta-models/Muse-Glimmer-1.5-30B-NVFP4` — sha `10be8b0abc62ea899ac715f7d9ad29517b203604`,
  created 2026-12-10, modified 2026-12-18, apache-2.0, 40,339 downloads, 487
  likes; tags nvfp4/modelopt/muse_glimmer/image-text-to-text; arxiv
  2504.13181 + 2609.19969. Base `meta-models/Muse-Glimmer-1.5-30B` sha
  `4bc2b4050e6e7ea0d989131dbe55d7eb5b1a72aa`, 2,243 likes. Model card: "30-
  billion-parameter causal language model with a dedicated perception encoder,
  designed for agentic workflows and coding, with an emphasis on efficient
  local deployment" — NVFP4 = QAT ModelOpt checkpoint with quantized vision
  encoder for Blackwell.
- Repo HEAD unchanged (`d9872b29`); three-card fleet unchanged.

## Consequences for the hub (layered, not destructive)

- `reference-sovereign-os-current-model-profile-2026-12` active-profile +
  serving-tier rows get a dated 2026-12-28 update (old rows preserved with
  banners).
- `wiki/config/model-catalog/`: new HF-verified `muse-glimmer-1.5-30b-nvfp4`
  entry (status real, base-backed) + a second live-serving profile row
  `live-serving-2026-12-muse-glimmer`; the 2026-12-22 `live-serving-2026-12`
  row annotated as the prior generation.

## Probe evidence (verbatim reads)

- `cat /etc/sovereign-os/active-runtime-profile` → `muse-glimmer-qwen4-dual`
- `ps -o pid,lstart,args -p 3308370 3308791 3315057` → all `Mon Dec 28
  08:35:02/08:35:05/08:37:06 2026`
- `curl :8082/v1/models` → `gpu-logic /mnt/vault/models/Muse-Glimmer-1.5-30B-NVFP4 524288`
- `curl :8083/v1/models` → `gpu-oracle /mnt/vault/models/Qwen4-35B-A3B-NVFP4 524288`
- HF-API `meta-models/Muse-Glimmer-1.5-30B-NVFP4` → sha/dl/likes as above
- `nvidia-smi --query-gpu=index,name,memory.total` → PRO 6000 Blackwell
  97887 MiB, RTX 5090 32607 MiB, RTX 4090 24564 MiB

Supports the layered updates on
[[reference-sovereign-os-current-model-profile-2026-12|Sovereign-OS current
models & active profile (2026-12)]] and
`wiki/config/model-catalog/` registry hygiene (lane 5).