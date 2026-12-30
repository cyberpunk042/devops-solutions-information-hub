---
title: "Ground-truth probe 2026-12-30 (hub-evolve) — serving plane + vault + profile catalog re-verification"
type: note
domain: log
status: synthesized
confidence: high
created: 2026-12-30
updated: 2026-12-30
sources:
  - id: live-probe-ai-workstation-2026-12-30
    type: observation
    project: sovereign-os
    path: "/etc/sovereign-os + ps + gateway /v1/models :8081-:8085 + ollama :11434 + nvidia-smi + /mnt/vault/models + ~/sovereign-os git (read-only)"
    description: "Read-only host probe 2026-12-30 ~11:39 UTC: active profile = muse-glimmer-qwen4-dual (file mtime 2026-12-28 08:35); five gateway-serving processes — llama-server 3308370 (:8081 BitNet GGUF, Dec28 08:35:02), vLLM 3308791 (:8083 gpu-oracle Qwen4-35B-A3B-NVFP4, Dec28 08:35:05), vLLM 3315057 (:8082 gpu-logic Muse-Glimmer-1.5-30B-NVFP4, Dec28 08:37:06), vLLM 5658 (:8084 bge-m3) + 5660 (:8085 bge-reranker-v2-m3), both Dec 25 17:51:57 with the boot fleet; nvidia-smi compute pids 3309135 (90936 MiB, oracle) + 3315367 (29198 MiB, logic) + 6758/6768 (embed/rerank) + 8586 (84 MiB, ollama idle-resident, ~0); ollama.service answers 0.40.25 on :11434 with no resident model context loaded; vault 24 entries; profiles/orchestration 32 YAMLs (26 tracked + 6 untracked incl. muse-glimmer-qwen4-dual.yaml and the default-profile pointer naming muse-glimmer-qwen4-dual, created Dec 29 08:49); ~/sovereign-os HEAD d9872b29, no commits since 2026-12-28; three-card fleet unchanged; boot still 2026-12-25 17:51:40."
tags: [evidence-log, ground-truth, sovereign-os, serving-plane, "2026-12-30", evolution-agent]
---

# Ground-truth probe — serving plane + vault + profile catalog (2026-12-30)

## Summary

Read-only probe (evolution-agent, 2026-12-30 ~11:39 UTC) supporting the layered
2026-12-30 refresh of
[[reference-sovereign-os-current-model-profile-2026-12|Sovereign-OS current
models & active profile (2026-12)]] and the
[[sovereign-os — Identity Profile|sovereign-os Identity Profile]]. Verdict:
**the muse-glimmer-qwen4-dual switch of 2026-12-28 is stable and now the
baseline** — same serving processes as the 2026-12-29 stability probe (pids
3308370 / 3308791 / 3315057, plus the Dec-25 embed/rerank pair), same active
profile, GPU memory still resident on both new-generation cards (oracle 90.9 GB,
logic 29.2 GB per nvidia-smi), vault at 24 entries, profile catalog at 32 YAMLs,
repo HEAD unchanged at d9872b29. The 2026-12-30 ollama idle-keeper observation
(:11434, qwen2.5:14b) re-verified: ollama 0.40.25 answers, one GPU context of
~84 MiB (idle-resident, no inference load). No corrections to prior rows needed.

## Probe evidence (verbatim reads)

- `cat /etc/sovereign-os/active-runtime-profile` → `muse-glimmer-qwen4-dual`
  (file mtime 2026-12-28 08:35).
- `ps -o pid,lstart,args` → 3308370 llama-server :8081 BitNet ggml-model-i2_s
  (started Mon 2026-12-28 08:35:02); 3308791 vLLM :8083 Qwen4-35B-A3B-NVFP4
  (08:35:05); 3315057 vLLM :8082 Muse-Glimmer-1.5-30B-NVFP4 (08:37:06); 5658
  vLLM :8084 BAAI-bge-m3 + 5660 vLLM :8085 bge-reranker-v2-m3 (both Fri
  2026-12-25 17:51:57 — boot-fleet generation).
- `curl :8081-:8085 /v1/models` → BitNet GGUF path / gpu-logic / gpu-oracle /
  gpu-embed / gpu-rerank (alias answers).
- `curl :11434/api/version` → `{"version":"0.40.25"}` (ollama idle keeper,
  unchanged from the 2026-12-30 morning probe).
- `nvidia-smi --query-compute-apps` → 3309135 90936 MiB + 3315367 29198 MiB +
  6758 1868 MiB + 6768 1954 MiB + 8586 84 MiB (ollama idle-resident).
- `ls /mnt/vault/models | wc -l` → 24.
- `ls profiles/orchestration/*.yaml | wc -l` → 32 (26 tracked + 6 untracked:
  codernext-qwen4-dual, gemma4-dual-agent-candidate,
  muse-glimmer-qwen4-dual, qwen4-logic-candidate,
  qwen4-nvfp4-dual-candidate, qwen4-oracle-candidate); `default-profile`
  pointer file (untracked, Dec 29 08:49) names `muse-glimmer-qwen4-dual`.
- `~/sovereign-os`: `git log -1` → `d9872b29` (2026-12-21); no commits since.
- `uptime -s` → 2026-12-25 17:51:40 (boot generation unchanged).

## What changed since the last hub row

- Nothing observable on the serving plane vs the 2026-12-29 stability row —
  this probe closes the 2026-12-30 re-verification cycle.
- **Hub-side staleness caught:** the sovereign-os Identity Profile's live
  inference section still presented `qwen4-nvfp4-dual-candidate` + Qwen4 GGUF
  logic as the active state; layered 2026-12-30 update written onto that page
  (adding ≠ discarding — prior rows retained).

## Relationships

- GROUNDS [[reference-sovereign-os-current-model-profile-2026-12|Sovereign-OS
  current models & active profile (2026-12)]] — 2026-12-30 re-verification row.
- GROUNDS [[sovereign-os — Identity Profile|sovereign-os Identity Profile]] —
  2026-12-30 live-inference section update.
- RELATED [[2026-12-30-ollama-idle-keeper-qwen25-14b-ground-truth-probe|Ground-truth
  probe 2026-12-30 — Ollama idle keeper]].