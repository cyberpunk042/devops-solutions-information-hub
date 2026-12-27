---
title: "Ground-truth probe 2026-12-27 (hub-evolve) — serving plane unchanged across 2026-12-25 17:51 boot; current-process start-date correction"
type: note
domain: log
status: synthesized
confidence: high
created: 2026-12-27
updated: 2026-12-27
authorship_note: "agent-authored evidence log by unattended evolution agent (lane 1 stale-knowledge refresh)"
sources:
  - id: live-probe-ai-workstation-2026-12-27
    type: observation
    project: sovereign-os
    path: "/etc/sovereign-os + ps + gateway /v1/models :8081-:8085 + /mnt/vault/models + nvidia-smi (read-only)"
    description: "Read-only host probe 2026-12-27 13:0x UTC: system boot 2026-12-25 17:51; five serving processes all started Fri Dec 25 17:51:5x (pids 5656/5658/5660/5711/5713); /v1/models answers BitNet / gpu-logic / gpu-oracle Qwen4 NVFP4 (524288 ctx) / BGE-M3 / bge-reranker; active-runtime-profile qwen4-nvfp4-dual-candidate; vault 23 entries (Bonsai 2.5 7.2G+7.4G+595M, dspark dir mtime 2026-09-11); three-card fleet unchanged; ~/sovereign-os HEAD d9872b29; profiles/orchestration 31 YAMLs (5 untracked incl. gemma4-dual-agent-candidate + 4 qwen4/codernext candidates)."
tags: [evidence-log, ground-truth, sovereign-os, serving-plane, "2026-12-27", evolution-agent]
---

# Ground-truth probe — serving plane + process-identity correction (2026-12-27)

## Summary

Read-only probe (evolution-agent, 2026-12-27 13:0x UTC) supporting the layered
2026-12-27 re-verification row on
[[reference-sovereign-os-current-model-profile-2026-12|Sovereign-OS current
models & active profile (2026-12)]]. Findings:

1. **Serving plane unchanged.** Gateway `:8081-:8085` still answers
   BitNet b1.58 (pulse, llama-server pid 5656) / gpu-logic
   Qwen4-35B-A3B-UD-Q4_K_XL GGUF (llama-server pid 5711, 131072 ctx) /
   gpu-oracle Qwen4-35B-A3B-NVFP4 (vLLM pid 5713, 524288 ctx) / gpu-embed
   BAAI bge-m3 (pid 5658) / gpu-rerank bge-reranker-v2-m3 (pid 5660).
   `/etc/sovereign-os/active-runtime-profile` still
   `qwen4-nvfp4-dual-candidate`. Three-card fleet unchanged (RTX PRO 6000
   Blackwell Max-Q 97887 MiB + RTX 5090 32607 MiB + RTX 4090 24564 MiB).
2. **Correction:** the current processes all started **Fri 2026-12-25
   17:51:5x** with the host boot (`who -b`: system boot 2026-12-25 17:51;
   `uptime -s`: 2026-12-25 17:51:40). The 2026-12-26 row on the reference page
   carried these pids under a "started 2026-12-24 09:02" label — that start
   time belongs to the *previous* boot generation; the 2026-12-25 17:51 boot
   (already noted in
   [[2026-12-26-bitnet-gguf-repo-and-serving-plane-probe|the BitNet GGUF
   probe's source line]]) is what these five processes date from.
3. **Repo/profile state unchanged:** ~/sovereign-os HEAD still d9872b29;
   `profiles/orchestration/` still 31 YAMLs (26 tracked + 5 untracked,
   including `gemma4-dual-agent-candidate.yaml`, staged-not-activated);
   vault `/mnt/vault/models` still 23 entries, no Gemma4 dir, Bonsai 2.5
   unchanged (Q2_0 7.2G + Q2_0-mtp 7.4G + mmproj-Q8_0 595M; dir mtime
   2026-12-21), old `Ternary-Bonsai-27B-dspark` (mtime 2026-09-11) still on
   disk — retirement still queued.

Method: read-only host probes (uptime, who, ps, curl /v1/models :8081-:8085,
nvidia-smi, ls/du /mnt/vault/models, git log/status in ~/sovereign-os),
system python3, no venv, 2026-12-27.

Relationships:
- [[reference-sovereign-os-current-model-profile-2026-12]] — the page this
  probe re-verifies.
- [[2026-12-26-bitnet-gguf-repo-and-serving-plane-probe]] — prior pass that
  already recorded the 2026-12-25 17:51:5x process starts.