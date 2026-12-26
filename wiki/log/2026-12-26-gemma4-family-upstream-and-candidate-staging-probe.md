---
title: Ground-truth probe — Gemma-4 family upstream verification + gemma4-dual-agent-candidate staging state (2026-12-26)
type: note
domain: log
status: synthesized
confidence: high
created: 2026-12-26
updated: 2026-12-26
sources:
  - id: hf-api-gemma4-2026-12-26
    type: observation
    url: https://huggingface.co/api/models/google/gemma-4-31B-it
    description: "HF-API live probes (https://huggingface.co/api/models/...) 2026-12-26 ~19:2x UTC for google/gemma-4-{E2B,E4B,12B,31B}-it, litert-community/gemma-4-E2B-it-litert-lm; system python3, no venv."
  - id: sovereign-os-readonly-2026-12-26
    type: observation
    project: sovereign-os
    path: profiles/orchestration/
    description: "Read-only probe of ai-workstation 2026-12-26: /etc/sovereign-os/active-runtime-profile, profiles/orchestration/ listing, docs/evaluations/gemma4-dual-candidate-2026-12-25.md, models/catalog.yaml Gemma4 entries, gateway /v1/models :8081-:8085, ps, nvidia-smi, /mnt/vault/models listing. Nothing mutated."
tags: [ground-truth, sovereign-os, gemma4, model-catalog, evolution-agent, probe, hf-api]
---

## Summary

Read-only ground-truth probe (2026-12-26, evolution-agent run) supporting the
dated 2026-12-26 layered refresh of
[[reference-sovereign-os-current-model-profile-2026-12|Sovereign-OS current models &
active profile (2026-12)]] and the [[reference-local-model-routing-catalog|Local
Model Routing Catalog]] banner. No sovereign-os file was mutated.

## Findings

1. **The "Gemma 4 does not exist" verdict is definitively refuted upstream.**
   The 2026-07-02 operator note in sovereign-os `models/catalog.yaml` (entry
   `Gemma-4-LiteRt-2B`, operator_note: *"note: 'Gemma 4' does not exist yet
   (latest is Gemma 3); LiteRT on-device. Name misremembered."*) was accurate on
   2026-07-02 but is now stale. HF-API probes 2026-12-26 show a full live
   Gemma-4 family on `google/`:
   - `google/gemma-4-E2B-it` — sha 4adf1574, apache-2.0 (per tags), ~2.25M
     downloads, 1242 likes, lastModified 2026-11-03.
   - `google/gemma-4-E4B-it` — sha 4ecc2ba6, ~3.12M downloads, 2167 likes,
     lastModified 2026-11-03.
   - `google/gemma-4-12B-it` — sha 43c9d014, ~1.37M downloads, 1847 likes,
     lastModified 2026-10-30.
   - `google/gemma-4-31B-it` — sha 842da379, ~4.39M downloads, 4533 likes,
     lastModified 2026-07-20.
   The hub registry already carries the 31B BF16 GGUF (`gemma-4-31b-bf16-gguf`,
   unsloth fork) and 26B-A4B QAT Q4_0 (`gemma-4-26b-a4b-qat-q4-0-gguf`) as
   `real` entries (2026-12-25 third pass); the *google/* upstream repos above
   were not separately cataloged at probe time. The LiteRT on-device artifact
   `litert-community/gemma-4-E2B-it-litert-lm` (the hub's `gemma-4-litert-2b`
   source, sha c6a1202a) remains live: ~2.22M downloads, 605 likes,
   lastModified 2026-12-17, license apache-2.0, `base_model:
   google/gemma-4-E2B-it` (relation: quantized) — so the hub entry's base is
   correct and its `unverified` status is the lane's promotion guard (orchestration
   target; promotion stays with human review), not upstream doubt.

2. **A new orchestration profile exists on disk: `gemma4-dual-agent-candidate`**
   (untracked in sovereign-os git; working tree carries in-flight qualification
   work). Backing eval doc
   `docs/evaluations/gemma4-dual-candidate-2026-12-25.md` (untracked): profile
   `gemma4-dual-agent-candidate` — Oracle RTX PRO 6000 31B BF16 (two verified GGUF
   shards, 61,413,190,528 bytes) @ 256K target + Logic RTX 5090 official Google
   26B-A4B QAT Q4_0 @ 256K target; 4090 embed/rerank allocations preserved;
   llama.cpp with native Gemma4 template/tool parser. **Explicitly "Not activated
   or hardware-qualified"**; 256K settings are qualification targets, not measured
   claims; "Existing profile stays active." `profiles/orchestration/` now holds
   **31 YAMLs** (was 30 in the 2026-12-24/25 re-verifications).

3. **Serving plane unchanged (2026-12-26 ~19:2x UTC probe).** All five tiers
   still the 2026-12-24-boot processes: pulse :8081 BitNet b1.58 2B i2_s
   (llama-server pid 5656), logic :8082 gpu-logic Qwen4-35B-A3B-UD-Q4_K_XL GGUF
   (llama-server pid 5711, 131072 ctx), oracle :8083 gpu-oracle Qwen4-35B-A3B-NVFP4
   (vLLM pid 5713, 524288 ctx), embed :8084 BAAI bge-m3 (pid 5658), rerank :8085
   bge-reranker-v2-m3 (pid 5660). `/etc/sovereign-os/active-runtime-profile` still
   `qwen4-nvfp4-dual-candidate`. Three-card fleet unchanged (RTX PRO 6000 Blackwell
   Max-Q 97887 MiB + RTX 5090 32607 MiB + RTX 4090 24564 MiB, nvidia-smi).
   ~/sovereign-os HEAD still d9872b29.

4. **Gemma4 weights are NOT yet on the vault.** `/mnt/vault/models` (23 entries)
   carries no Gemma4 directory — the candidate profile's `model_path`s
   (`/mnt/vault/models/Gemma4-31B-BF16/...`, `/mnt/vault/models/Gemma4-26B-A4B-QAT-Q4_0/...`)
   point at downloads that have not happened yet (or were cleaned). Consistent
   with "not hardware-qualified": download/verification is the next qualification
   step, not done.

5. **Stale sovereign-os catalog note (read-only, flagged).** `models/catalog.yaml`
   entry `Gemma-4-LiteRt-2B` (line ~1280) still carries `status: aspirational` +
   `closest_real_alternative: google/gemma-3-4b-it` with the 2026-07-02
   "does not exist" operator note, even though the working tree already has
   verified-real Gemma4-31B/26B entries under operator directive 2026-12-25
   "Gemma4 profile". The LiteRt entry's staleness is sovereign-os-side drift;
   hub lane is read-only on that repo — surfaced here and in the final report,
   not mutated.