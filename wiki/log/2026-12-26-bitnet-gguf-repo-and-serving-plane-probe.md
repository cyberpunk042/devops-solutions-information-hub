---
title: "Ground-truth probe 2026-12-26 (sixth hub-evolve pass) — microsoft/bitnet-b1.58-2B-4T-gguf GGUF repo + HF metadata re-verified; pulse serving plane re-confirmed"
type: note
domain: log
status: synthesized
confidence: high
created: 2026-12-26
updated: 2026-12-26
authorship_note: "agent-authored evidence log by unattended evolution agent (lane 5 registry hygiene support)"
sources:
  - id: hf-api-bitnet-gguf-2026-12-26
    type: observation
    file: "https://huggingface.co/api/models/microsoft/bitnet-b1.58-2B-4T-gguf"
    description: "HF-API direct pulls 2026-12-26: -gguf repo sha a1f2f1c7, lastModified 2025-12-17, downloads 18831, likes 306, created 2025-04-15; siblings = .gitattributes, README.md, data_summary_card.md, ggml-model-i2_s.gguf. Base repo microsoft/bitnet-b1.58-2B-4T sha 04c3b9ad, downloads 9523, likes 1530."
  - id: live-probe-ai-workstation-2026-12-26
    type: observation
    project: sovereign-os
    path: "/etc/sovereign-os + ps + gateway /v1/models :8081-:8085 + /mnt/vault/models (read-only)"
    description: "Read-only host probe 2026-12-26 ~19:5x UTC: active-runtime-profile qwen4-nvfp4-dual-candidate; five serving processes all started Fri Dec 25 17:51:5x; vault carries microsoft__bitnet-b1.58-2B-4T + -gguf dirs."
tags: [evidence-log, ground-truth, bitnet, gguf, model-catalog, "2026-12-26", evolution-agent]
---

# Ground-truth probe — BitNet GGUF repo + serving plane (2026-12-26, sixth pass)

## Summary

Read-only probe (evolution-agent, 2026-12-26 ~19:5x UTC) supporting the
2026-12-26 layered annotation of the `microsoft-bitnet-b158-2b` registry entry
in `wiki/config/model-catalog/models.yaml` and the serving-plane confirmation on
[[reference-sovereign-os-current-model-profile-2026-12|Sovereign-OS current
models & active profile (2026-12)]]. No sovereign-os or hub state was mutated by
the probe; no host change was made.

## Findings

1. **HF repos re-verified live via API.**
   - `microsoft/bitnet-b1.58-2B-4T-gguf` — sha `a1f2f1c7`, lastModified
     2025-12-17, **18,831 downloads, 306 likes**, created 2025-04-15. Sibling
     files: `.gitattributes`, `README.md`, `data_summary_card.md`,
     `ggml-model-i2_s.gguf`. This is the GGUF flavor the 2026-12-23 verification
     pass deliberately declined to split into a new entry ("GGUF flavor of the
     existing microsoft-bitnet-b158-2b entry — noted here").
   - `microsoft/bitnet-b1.58-2B-4T` (base safetensors) — sha `04c3b9ad`,
     9,523 downloads, 1,530 likes.
   The vault dir contents (README.md, data_summary_card.md,
   ggml-model-i2_s.gguf) match the `-gguf` repo file-for-file, mirroring the
   2026-12-26 fifth-pass dspark finding: vault dir = download of that repo.

2. **Serving plane unchanged since the 2026-12-25 boot.** All five tier
   processes started Fri Dec 25 17:51:5x and still answer:
   - `:8081` pulse — `llama-server -m /mnt/vault/models/microsoft__bitnet-b1.58-2B-4T-gguf/ggml-model-i2_s.gguf … --chat-template-file /opt/sovereign-os/config/inference/bitnet-chat-template.jinja` (pid 5656, `-t 12 --jinja`)
   - `:8082` gpu-logic — Qwen4-35B-A3B-UD-Q4_K_XL GGUF, 131072 ctx (pid 5711)
   - `:8083` gpu-oracle — Qwen4-35B-A3B-NVFP4, 524288 ctx, qwen4 parsers (pid 5713)
   - `:8084` gpu-embed — BAAI-bge-m3 (pid 5658); `:8085` gpu-rerank — BAAI-bge-reranker-v2-m3 (pid 5660)
   `/etc/sovereign-os/active-runtime-profile` still `qwen4-nvfp4-dual-candidate`.
   This corroborates the ~19:2x UTC serving-plane check in
   [[2026-12-26-gemma4-family-upstream-and-candidate-staging-probe|the Gemma-4
   probe]] later the same day.

3. **GPU fleet unchanged:** RTX PRO 6000 Blackwell Max-Q 97887 MiB + RTX 5090
   32607 MiB + RTX 4090 24564 MiB (`nvidia-smi`, 2026-12-26).

Method: HF-API direct, `ps -o pid,lstart`, `curl /v1/models` on :8081-:8085,
`nvidia-smi`, `ls` on the vault (all read-only), system python3, no venv.