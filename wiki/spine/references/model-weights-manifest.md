---
title: "Model Weights Manifest (/mnt/vault/models)"
aliases:
  - "Model Weights Manifest"
  - "Model Weights Manifest (/mnt/models)"
type: reference
domain: cross-domain
layer: spine
status: synthesized
confidence: high
maturity: seed
created: 2026-12-26
updated: 2026-12-29
sources:
  - id: live-inventory-probe-2026-12-29
    type: observation
    project: devops-solutions-information-hub
    path: /mnt/vault/models + zfs list tank/models + du -sb sweep + find file counts
    description: "Read-only re-inventory 2026-12-29 07:1x UTC: 24 model directories, 1009.1 GiB enumerated (tank/models 984G used / 814G avail); new entry Muse-Glimmer-1.5-30B-NVFP4 (16.2 GB, 52 files, 2026-12-28) — now the ACTIVE gpu-logic tier per the 2026-12-28 serving-plane switch; companion files still absent vault-wide; no .inventory.json (vault root still root-owned)."
  - id: live-inventory-probe-2026-12-26
    type: observation
    project: devops-solutions-information-hub
    path: /mnt/vault/models + zfs list tank/models + du -sb sweep
    description: "Read-only ground-truth inventory of the live model vault 2026-12-26: 23 model directories, 992.9 GiB enumerated by the E010-M004 inventory logic (tools/inventory_models.sh python block) against /mnt/vault/models; tank/models zfs reports 968G used / 830G avail; no .source.url or .sha256-verified companion files exist on any entry; /mnt/models (WSL-era path) absent."
  - id: e010-m004-model-weights-inventory
    type: wiki
    file: wiki/backlog/modules/e010-m004-model-weights-inventory.md
    title: "E010 M004 — Model Weights Inventory Tool and Manifest (module spec, Step 2 outline)"
  - id: k2-6-q2-download-complete-2026-04-23
    type: wiki
    file: wiki/log/2026-04-23-k2-6-q2-download-complete.md
    title: "K2.6 Q2 Download + SHA256 Verify Complete (E008 M002 closed, WSL era)"
  - id: operator-workstation-storage-tiering
    type: wiki
    file: wiki/spine/references/operator-workstation-storage-tiering.md
    title: "Operator Workstation — Storage Tiering (authoritative disk map; /mnt/models → /mnt/vault/models supersession)"
  - id: reference-sovereign-os-current-model-profile-2026-12
    type: wiki
    file: wiki/domains/ai-models/reference-sovereign-os-current-model-profile-2026-12.md
    title: "Sovereign-OS current models & active profile (2026-12) — live serving plane"
tags: [models, weights, inventory, manifest, storage, tank-models, zfs, recovery-plan, e010-m004, evolution-agent]
---

# Model Weights Manifest (/mnt/vault/models)

## Summary

Running inventory of the model weights on the live model vault — **`/mnt/vault/models/`** (ZFS `tank/models` dataset on the Samsung 990 EVO Plus 2TB, mounted at `/mnt/vault/models`). Weights are public and re-downloadable, so this page is the **recovery plan, not a backup**: inventory + source URLs, no binary backups. First populated inventory 2026-12-26: **23 model directories, 992.9 GiB enumerated** (tank/models: 968G used, 830G avail).

> [!note] Re-inventory — 2026-12-29 (evolution-agent, read-only)
> The vault grew by one directory since the first inventory: **24 model directories,
> 1009.1 GiB enumerated** (tank/models now 984G used / 814G avail). The new entry is
> **Muse-Glimmer-1.5-30B-NVFP4** (16.2 GB, 52 files, mtime 2026-12-28) — the weights
> of the now-ACTIVE `gpu-logic` serving tier (serving-plane switched
> 2026-12-28 ~08:35 EST to profile `muse-glimmer-qwen4-dual`; see
> [[2026-12-28-serving-plane-switch-muse-glimmer-probe|switch probe]] and
> [[reference-sovereign-os-current-model-profile-2026-12|current-profile page]]).
> The table below is the 2026-12-29 state; the 2026-12-26 table it replaces differs
> only by this entry and rounding (percentages re-based on the new total).

> [!warning] Path supersession — `/mnt/models` is history; the live vault is `/mnt/vault/models/`
> The E010-M004 module spec (2026-04-22) and the WSL-era E008-M002 download module
> target `/mnt/models` (the ext4 mount of the WSL models VHDX). That path **does not
> exist** on the current ai-workstation host (verified 2026-12-26; see
> [[operator-workstation-storage-tiering|Operator Workstation — Storage Tiering]],
> 2026-12-24 banner: "the K2.6 Q2 318 GB weights and the VHDX map below are history").
> The live model vault is the ZFS dataset `tank/models` at `/mnt/vault/models/`, and
> this manifest is written against it. Historical `/mnt/models` content is retained in
> the referenced logs/modules verbatim (adding ≠ discarding).

## Current inventory

Generated 2026-12-26, refreshed 2026-12-29 (24 dirs, Muse-Glimmer row added), by applying the E010-M004 inventory logic
(`tools/inventory_models.sh`, python block — `du -sb` per entry, companion-file
pickup) to `/mnt/vault/models`. Regenerate the same way after each major download;
see the gotcha below about the script's default root.

| Model dir | Size | % of vault | Files | Modified | Source URL | Verified |
|-----------|------|-----------|-------|----------|------------|----------|
| Qwen3.8-Flash-Next-GSQ-RCO-IQ3_S | 121.4 GB | 12.2% | 10 | 2026-10-05 | — | — |
| GGML-Qwen3.6-27B-Coder | 111.0 GB | 11.2% | 43 | 2026-09-16 | — | — |
| FLUX.2-dev | 105.1 GB | 10.6% | 66 | 2026-10-09 | — | — |
| Ternary-Bonsai-27B-dspark | 80.6 GB | 8.1% | 49 | 2026-09-11 | — | — |
| Qwythos-9B-Claude-Mythos-5-1M-GGUF | 73.9 GB | 7.4% | 40 | 2026-09-10 | — | — |
| Qwen3-Coder-Next-Q6_K | 61.0 GB | 6.1% | 16 | 2026-09-25 | — | — |
| gpt-oss-120b | 60.8 GB | 6.1% | 103 | 2026-08-03 | — | — |
| Qwen3-Coder-32B-Instruct | 56.9 GB | 5.7% | 85 | 2026-09-11 | — | — |
| Qwen4-35B-A3B-Q8_0 | 55.9 GB | 5.6% | 10 | 2026-12-17 | — | — |
| Qwen4-35B-A3B-NVFP4 | 44.0 GB | 4.4% | 52 | 2026-12-17 | — | — |
| DeepSeek-R1-Distill-Llama-70B-Q4_K_M | 39.6 GB | 4.0% | 86 | 2026-09-20 | — | — |
| Qwen4-35B-A3B-UD-Q4_K_XL | 33.8 GB | 3.4% | 10 | 2026-12-17 | — | — |
| Qwen-Image-2.1-Uncensored-BF16 | 30.2 GB | 3.0% | 16 | 2026-10-09 | — | — |
| Qwen3.6-27B-Coder | 28.8 GB | 2.9% | 241 | 2026-09-11 | — | — |
| Qwen3.8-27B-Q8_0 | 26.6 GB | 2.7% | 7 | 2026-09-24 | — | — |
| Nemotron-3-Nano-Omni-30B-Reasoning-NVFP4 | 20.9 GB | 2.1% | 81 | 2026-08-02 | — | — |
| Qwen3.8-27B-Q4_K_M | 17.7 GB | 1.8% | 7 | 2026-09-24 | — | — |
| Muse-Glimmer-1.5-30B-NVFP4 | 16.2 GB | 1.6% | 52 | 2026-12-28 | — | — |
| Ternary-Bonsai-2.5-27B | 15.1 GB | 1.5% | 18 | 2026-12-21 | — | — |
| smollm2-1.7b-instruct | 3.2 GB | 0.3% | 4 | 2026-07-31 | — | — |
| BAAI-bge-m3 | 2.1 GB | 0.2% | 48 | 2026-08-14 | — | — |
| BAAI-bge-reranker-v2-m3 | 2.1 GB | 0.2% | 27 | 2026-08-14 | — | — |
| microsoft__bitnet-b1.58-2B-4T-gguf | 1.1 GB | 0.1% | 13 | 2026-08-21 | — | — |
| microsoft__bitnet-b1.58-2B-4T | 1.1 GB | 0.1% | 31 | 2026-08-20 | — | — |

**Total enumerated: 1009.1 GiB across 24 directories** (2026-12-29). `tank/models`
(ZFS) reports 984G used / 814G avail — the dataset is essentially full of model
weights.

> [!tip] Serving-plane cross-reference
> Which of these weights are actually *serving* (as opposed to stored) is documented
> on [[reference-sovereign-os-current-model-profile-2026-12|Sovereign-OS current
> models & active profile (2026-12)]]. This manifest answers "what's on disk and how
> do I get it back", not "what's loaded".
>
> **2026-12-29 update (supersedes the 2026-12-25 snapshot below, which is retained
> for history):** live snapshot 2026-12-28/29 — pulse tier BitNet b1.58 i2_s GGUF
> (:8081), **gpu-logic = Muse-Glimmer-1.5-30B-NVFP4** (:8082, vLLM, RTX 5090, 512K
> ctx, `--tool-call-parser muse_glimmer`), gpu-oracle = Qwen4-35B-A3B-NVFP4 (:8083,
> vLLM 512K), bge-m3 + reranker on the 4090 eGPU (:8084/:8085); active runtime
> profile `muse-glimmer-qwen4-dual`. Muse-Glimmer is therefore a **serving tier —
> never a deletion candidate** until the operator retires it.

## Re-download procedures

Weights are public; a lost vault is re-downloadable, not lost. Source URLs were not
recorded per-entry at download time (all `.source.url` companions are absent — see
gotchas), so the table below carries the known recovery anchors.

### Qwen4-35B-A3B (NVFP4 / Q8_0 / UD-Q4_K_XL) — live serving tier
Downloaded 2026-12-17 as part of the Qwen4 qualification arc on sovereign-os.
Canonical recovery: Hugging Face model card for the exact variant (search
`Qwen4-35B-A3B` on hf.co; the sovereign-os repo's model-sync tooling and
[[reference-sovereign-os-current-model-profile-2026-12|the current-profile page]]
carry the exact repo ids used at qualification time). Do not re-derive repo ids
from memory — verify against the live repo before downloading.

### Ternary / Bonsai family (Ternary-Bonsai-2.5-27B, Ternary-Bonsai-27B-dspark)
PrismML ternary Bonsai family — see [[concept-1bit-ternary-weights|1-bit Ternary
Weights]] and the model-catalog registry
(`wiki/config/model-catalog/models.yaml`, ids `prism-ml-ternary-bonsai-2.5-27b` /
`prism-ml-ternary-bonsai-27b-dspark` family entries) for HF source lines.

### Kimi K2.6 Q2 (UD-Q2_K_XL, 8 shards, 318 GB) — NOT on this vault
Downloaded 2026-04-22/23 to the **WSL-era** `/mnt/models/kimi-k2-6-q2/` and
SHA256-verified 8/8 — see
[[2026-04-23-k2-6-q2-download-complete|K2.6 Q2 Download + SHA256 Verify Complete]]
(shard manifest with SHA256s retained verbatim there). Those weights are **history**:
`/mnt/models` does not exist on this host and the K2.6 GGUF does not appear in the
2026-12-26 vault inventory. Recovery source: `https://huggingface.co/unsloth/Kimi-K2.6-GGUF`
(via [[e008-m002-k2-6-q2-gguf-download-and-verify|E008 M002]] procedure, retargeted
to `/mnt/vault/models/kimi-k2-6-q2/`). E008's KTransformers offline-frontier tier
remains aspirational on this hardware generation.

### Muse-Glimmer-1.5-30B-NVFP4 — live gpu-logic serving tier
Downloaded 2026-12-28 (vault dir mtime 2026-12-28, ~16.7 GB as staged per the
switch probe; 16.2 GB enumerated 2026-12-29). Canonical recovery:
`https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4` (HF-API verified
2026-12-28: sha `10be8b0abc62ea899ac715f7d9ad29517b203604`, apache-2.0 — see
[[2026-12-28-serving-plane-switch-muse-glimmer-probe|switch probe]] and
`wiki/config/model-catalog/models.yaml` id `muse-glimmer-1.5-30b-nvfp4`).

### Other entries
For any dir not covered above, the HF repo is findable by directory name (each dir
matches its upstream repo slug or quantization variant). **Record the URL when you
re-download**: drop a `.source.url` file in the model dir and a `.sha256-verified`
date file after checksum verification — the inventory script picks both up
automatically.

## Storage accounting

- `tank/models`: 968G used, **830G avail** (ZFS, single-vdev `nvme1n1p1`, scrub
  2026-12-20: 0 errors — see [[operator-workstation-storage-tiering|Storage Tiering]]).
- Largest single entry: Qwen3.8-Flash-Next-GSQ-RCO-IQ3_S (121.4 GB, 12.0%).
- Top 5 entries = 48.8% of the vault (2026-12-29 re-base); the three
  Qwen4-35B-A3B variants together are 133.6 GB (13.2%).

## When the vault fills up

Procedure (per E010-M004): delete largest non-serving entries first, re-download on
demand. Serving-plane weights (per the current-profile page) must never be deleted
while their tier runs. Before deleting anything, check it against
[[reference-sovereign-os-current-model-profile-2026-12|the live serving snapshot]]
and the operator's quality verdict (2026-12-21, verbatim, sacrosanct): gpt-oss-120b
and Nemotron-3-Nano-Omni-30B are "bad"; qwen flash next, qwen4, and bonsai 2.5 are
"good" — deletion candidates first among the "bad" and superseded-quant entries.

## Gotchas (verified 2026-12-26)

> [!warning] `tools/inventory_models.sh` cannot write `.inventory.json` on this vault
> `/mnt/vault/models/` is root-owned (mode 755, drwxr-xr-x root:root). The script's
> JSON output (`$ROOT/.inventory.json`) fails with PermissionError for the operator
> user; a real-data run today was done by invoking the script's python block directly
> (read-only) and recording results on this page. Durable fix belongs to an operator:
> either chown/grant write on the vault root or point `OUT_JSON` elsewhere — not done
> by this agent (no host mutation in the evolution lane).

> [!warning] Companion files do not exist yet
> No `.source.url` or `.sha256-verified` files exist under any of the entries
> (verified 2026-12-26; re-verified vault-wide 2026-12-29 — still none, including
> the new Muse-Glimmer dir), so Source/Verified columns render `—`. The inventory
> logic supports them; the data was never recorded at download time. Seed them
> going forward.

> [!info] Script default root still `/mnt/models`
> The script's default argument is the WSL-era path; on this host always pass
> `/mnt/vault/models` explicitly (`./tools/inventory_models.sh /mnt/vault/models`).
> Changing the default is a script edit left to operator review.

## Relationships

- PART OF: [[e010-m004-model-weights-inventory|E010-M004 — Model Weights Inventory Tool and Manifest]]
- PRODUCED BY: [[`tools/inventory_models.sh` (T043, [[T043-author-inventory-models-script|task page]])]]
- REFERENCED BY: [[e008-m002-k2-6-q2-gguf-download-and-verify|E008-M002 — K2.6 Q2 GGUF Download and Verify]] (historical target), [[operator-workstation-storage-tiering|Operator Workstation — Storage Tiering]]
- RELATES TO: [[reference-sovereign-os-current-model-profile-2026-12|Sovereign-OS current models & active profile (2026-12)]], [[concept-1bit-ternary-weights|1-bit Ternary Weights]], [[model-registry|Model Registry]]

## Backlinks

[[E010-M004 — Model Weights Inventory Tool and Manifest]]
[[task page]]
[[E008-M002 — K2.6 Q2 GGUF Download and Verify]]
[[Operator Workstation — Storage Tiering]]
[[reference-sovereign-os-current-model-profile-2026-12|Sovereign-OS current models & active profile (2026-12)]]
[[concept-1bit-ternary-weights|1-bit Ternary Weights]]
[[model-registry|Model Registry]]
[[2026-12-26-model-weights-manifest-first-inventory|First Real Model-Weights Inventory + model-weights-manifest Page (T044)]]
