---
title: "Ground-truth probe 2026-12-28 (hub-evolve) — serving plane + profile catalog + repo HEAD all unchanged"
type: note
domain: log
status: synthesized
confidence: high
created: 2026-12-28
updated: 2026-12-28
authorship_note: "agent-authored evidence log by unattended evolution agent (lane 1 stale-knowledge refresh)"
sources:
  - id: live-probe-ai-workstation-2026-12-28
    type: observation
    project: sovereign-os
    path: "/etc/sovereign-os + ps + gateway /v1/models :8081-:8085 + /mnt/vault/models + nvidia-smi + ~/sovereign-os git (read-only)"
    description: "Read-only host probe 2026-12-28 07:1x UTC: system boot 2026-12-25 17:51 (uptime -s / who -b); five serving processes unchanged (pids 5656/5658/5660/5711/5713, Dec25); /v1/models answers BitNet ggml-model-i2_s / gpu-logic / gpu-oracle Qwen4 NVFP4 (max_model_len 524288, root /mnt/vault/models/Qwen4-35B-A3B-NVFP4) / BAAI-bge-m3 / bge-reranker-v2-m3; /etc/sovereign-os/active-runtime-profile still qwen4-nvfp4-dual-candidate; three-card fleet unchanged (RTX PRO 6000 Blackwell Max-Q 97887 MiB + RTX 5090 32607 MiB + RTX 4090 24564 MiB); ~/sovereign-os HEAD still d9872b29 (2026-12-21), no new commits; profiles/orchestration still 31 YAMLs (26 tracked + 5 untracked: codernext-qwen4-dual, gemma4-dual-agent-candidate, qwen4-logic-candidate, qwen4-nvfp4-dual-candidate, qwen4-oracle-candidate); /mnt/vault/models still 23 entries, still no Gemma4 dir, Bonsai 2.5 files untouched, Ternary-Bonsai-27B-dspark retirement still queued."
tags: [evidence-log, ground-truth, sovereign-os, serving-plane, "2026-12-28", evolution-agent]
---

# Ground-truth probe — serving plane + profile catalog unchanged (2026-12-28)

## Summary

Read-only probe (evolution-agent, 2026-12-28 07:1x UTC) supporting the layered
2026-12-28 re-verification row on
[[reference-sovereign-os-current-model-profile-2026-12|Sovereign-OS current
models & active profile (2026-12)]] and the
[[sovereign-os — Identity Profile|sovereign-os Identity Profile]]. Verdict:
**every observable is identical to the 2026-12-27 row** — same boot generation
(2026-12-25 17:51), same five serving PIDs, same `/v1/models` answers, same
active profile (`qwen4-nvfp4-dual-candidate`), same three-card fleet, same repo
HEAD (`d9872b29`), same 31 orchestration YAMLs (26 tracked + 5 untracked, the
staged-not-activated `gemma4-dual-agent-candidate` included), same 23 vault
entries (no Gemma4 weights; `Ternary-Bonsai-27B-dspark` retirement still queued,
operator-owned). No corrections needed to prior rows; this probe closes the
2026-12-28 stale-refresh cycle with a confirmation-only result.

## Probe evidence (verbatim reads)

- `uptime -s` / `who -b` → `2026-12-25 17:51` (boot unchanged).
- `ps aux | grep vllm|llama-server` → pids 5656 (pulse BitNet llama-server),
  5658 (:8084 bge-m3 vLLM), 5660 (:8085 reranker vLLM), 5711 (:8082 Qwen4 GGUF
  llama-server qwen4-src build), 5713 (:8083 Qwen4 NVFP4 vLLM) — all Dec25.
- `curl :8083/v1/models` → `gpu-oracle`, root `/mnt/vault/models/Qwen4-35B-A3B-NVFP4`,
  `max_model_len 524288`. `:8082` → `gpu-logic`. `:8081` → the BitNet GGUF path.
  `:8084/:8085` → BGE-M3 / bge-reranker-v2-m3.
- `cat /etc/sovereign-os/active-runtime-profile` → `qwen4-nvfp4-dual-candidate`.
- `nvidia-smi` → RTX PRO 6000 Blackwell Max-Q 97887 MiB + RTX 5090 32607 MiB +
  RTX 4090 24564 MiB.
- `~/sovereign-os`: `git log -1` → `d9872b29 2026-12-21 11:44:27 -0500`;
  `ls profiles/orchestration/*.yaml | wc -l` → 31; `git ls-files` → 26 tracked;
  `git status --porcelain profiles/` → the 5 untracked candidate YAMLs.
- `/mnt/vault/models` → 23 entries; grep gemma → none; Bonsai 2.5 dir present,
  `Ternary-Bonsai-27B-dspark` still present (retirement queued, not executed).

## How This Connects

- Feeds the layered 2026-12-28 row on
  [[reference-sovereign-os-current-model-profile-2026-12|Sovereign-OS current
  models & active profile (2026-12)]].
- Same page family as
  [[2026-12-27-serving-plane-reboot-probe|Serving-plane reboot probe
  (2026-12-27)]] and
  [[2026-12-26-bitnet-gguf-repo-and-serving-plane-probe|BitNet GGUF +
  serving-plane probe (2026-12-26)]].

## Relationships

- EVIDENCES: [[reference-sovereign-os-current-model-profile-2026-12|Sovereign-OS current models & active profile (2026-12)]]
- RELATES TO: [[2026-12-27-serving-plane-reboot-probe|Serving-plane reboot probe (2026-12-27)]]
- RELATES TO: [[sovereign-os — Identity Profile|sovereign-os Identity Profile]]

## Backlinks

[[reference-sovereign-os-current-model-profile-2026-12|Sovereign-OS current models & active profile (2026-12)]]
[[Serving-plane reboot probe (2026-12-27)]]
[[sovereign-os Identity Profile]]
