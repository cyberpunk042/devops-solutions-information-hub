---
title: "Ground-truth probe 2026-12-29 (hub-evolve, lane-1) — muse-glimmer-qwen4-dual stable 16 h after switch; default-profile pointer formalized; vault 24 entries"
type: note
domain: log
status: synthesized
confidence: high
created: 2026-12-29
updated: 2026-12-29
authorship_note: "agent-authored evidence log by unattended evolution agent (lane 1 stale-knowledge refresh)"
sources:
  - id: live-probe-ai-workstation-2026-12-29-1924
    type: observation
    project: sovereign-os
    path: "/etc/sovereign-os + ps + gateway /v1/models :8081-:8085 + /mnt/vault/models + profiles/orchestration (read-only)"
    description: "Read-only host probe 2026-12-30 00:24 UTC (2026-12-29 ~19:24 EST): active profile still muse-glimmer-qwen4-dual; same pids 3308370/3308791/3315057 (started 2026-12-28 08:35-08:37) — switch stable 16 h; embed/rerank pids 5658/5660 unchanged from 2026-12-25 17:51 boot; profiles/orchestration 32 YAMLs + new default-profile pointer file (mtime 2026-12-29 08:49 EST) naming muse-glimmer-qwen4-dual; 7 untracked; vault 24 entries incl. Muse-Glimmer-1.5-30B-NVFP4 (dir mtime 2026-12-28 08:30); Ternary-Bonsai-27B-dspark still on disk; no Gemma4 dir; HEAD d9872b29; muse-glimmer profile YAML description cites 'OpenClaw tested through 408,292 input tokens on Logic'."
tags: [evidence-log, ground-truth, sovereign-os, serving-plane, muse-glimmer, "2026-12-29", evolution-agent]
---

# Ground-truth probe 2026-12-29 — serving plane + profile catalog + vault (hub-evolve, lane 1)

## Summary

Read-only probe of ai-workstation, 2026-12-30 00:24 UTC (2026-12-29 evening EST).
No mutation. Purpose: stale-knowledge refresh check for
[[reference-sovereign-os-current-model-profile-2026-12|Sovereign-OS current models
& active profile (2026-12)]] after the 2026-12-28 muse-glimmer switch.

## Observables

| Observable | Value | vs 2026-12-28 rows |
|---|---|---|
| `/etc/sovereign-os/active-runtime-profile` | `muse-glimmer-qwen4-dual` | unchanged since 2026-12-28 ~08:35 EST switch |
| Boot generation | `who -b`: 2026-12-25 17:51 | unchanged |
| :8081 pulse | BitNet b1.58 2B i2_s, llama-server pid 3308370 (started 2026-12-28 08:35:02) | pid differs from the pre-switch pids — expected after the switch |
| :8082 gpu-logic | Muse-Glimmer-1.5-30B-NVFP4, root `/mnt/vault/models/Muse-Glimmer-1.5-30B-NVFP4`, max_model_len 524288, vLLM pid 3315057 (started 08:37:06), `--tool-call-parser muse_glimmer`, `--kv-cache-dtype fp8` | confirms the 2026-12-28 switch is still live and stable (16 h uptime, same pids) |
| :8083 gpu-oracle | Qwen4-35B-A3B-NVFP4, 524288 ctx, vLLM pid 3308791 (started 08:35:05), `--tool-call-parser qwen4 --reasoning-parser qwen4` | unchanged |
| :8084/:8085 | BAAI bge-m3 / bge-reranker-v2-m3, vLLM pids 5658/5660 (started 2026-12-25 17:51:57) | unchanged |
| Profile catalog | `profiles/orchestration/` = **32 YAMLs** + `default-profile` pointer file (reads `muse-glimmer-qwen4-dual`); 7 untracked incl. `default-profile`, `gemma4-dual-agent-candidate`, `muse-glimmer-qwen4-dual` | `default-profile` pointer file is new (mtime 2026-12-29 08:49 EST) — switch now formalized in the repo working tree |
| Repo HEAD | d9872b29 (unchanged since 2026-12-24) | unchanged |
| Vault `/mnt/vault/models` | **24 entries**: `Muse-Glimmer-1.5-30B-NVFP4` (dir mtime 2026-12-28 08:30, root-owned); `Ternary-Bonsai-27B-dspark` 59 GB dir **still on disk** (retirement still queued); no Gemma4 dir | Muse weights present (the switch artifact); dspark retirement still pending |

## New facts worth layering into the hub

1. **The 2026-12-28 profile switch is stable**: same pids 16+ hours later; the
   `default-profile` pointer file in `profiles/orchestration/` (created
   2026-12-29 08:49 EST) now explicitly names `muse-glimmer-qwen4-dual` — the
   switch has been formalized in the repo working tree (untracked).
2. **Muse logic tier passed a real context test per its own YAML**: the profile
   description states "OpenClaw tested through 408,292 input tokens on Logic" —
   upgrading the prior "hardware testing pending" note to *partially tested,
   readiness still candidate*.
3. Vault Muse weights present (root-owned, 2026-12-28 08:30).

## Conclusion

Serving plane = muse-glimmer-qwen4-dual, stable. No further switch. Lane-1
refresh: layered dated confirmation + the two new facts into
`wiki/domains/ai-models/reference-sovereign-os-current-model-profile-2026-12.md`
(adding ≠ discarding; prior rows preserved).