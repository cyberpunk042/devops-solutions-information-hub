---
title: Evidence Log — Hardware-Pending Pages vs Live 3-Card Fleet Probe (2026-12-26)
aliases:
  - "Evidence Log — Hardware-Pending Pages vs Live 3-Card Fleet Probe (2026-12-26)"
type: note
domain: ai-infrastructure
status: verified
confidence: high
created: 2026-12-26
updated: 2026-12-26
sources:
  - id: nvidia-smi-probe
    type: observation
    project: sovereign-os
    path: "nvidia-smi --query-gpu=name,memory.total (read-only, ai-workstation)"
    description: "Live nvidia-smi probe 2026-12-26 ~01:5x UTC: RTX PRO 6000 Blackwell Max-Q 97887 MiB + RTX 5090 32607 MiB + RTX 4090 24564 MiB (3 cards)"
  - id: vault-models-listing
    type: observation
    project: sovereign-os
    path: "/mnt/vault/models (read-only, ai-workstation)"
    description: "ls /mnt/vault/models 2026-12-26: 23 entries; no RLM-Qwen3-8B / mit-oasys checkpoint; Qwen4-35B-A3B-{NVFP4,Q8_0,UD-Q4_K_XL}, Qwen3.6/3.8 family, Bonsai 2.5 ternary, BitNet 2B, gpt-oss-120b, BGE-m3/reranker present"
  - id: active-runtime-profile
    type: observation
    project: sovereign-os
    path: "/etc/sovereign-os/active-runtime-profile + ~/sovereign-os git log (read-only)"
    description: "/etc/sovereign-os/active-runtime-profile = qwen4-nvfp4-dual-candidate (read-only); sovereign-os HEAD d9872b29; 31 orchestration profiles"
  - id: gateway-models-probe
    type: observation
    project: sovereign-os
    path: "gateway /v1/models :8081-:8085 + ss -tlnp (read-only, ai-workstation)"
    description: "curl :8083/v1/models -> gpu-oracle = /mnt/vault/models/Qwen4-35B-A3B-NVFP4, max_model_len 524288, vLLM; curl :8082/v1/models -> gpu-logic GGUF llama.cpp; :8081 BitNet + :8084/:8085 BGE embed/rerank listening"
  - id: hardware-stack-page
    type: wiki
    file: wiki/spine/references/2026-consumer-hardware-ai-stack.md
  - id: trust-layer-concept
    type: wiki
    file: wiki/domains/cross-domain/secure-tamper-proof-model-on-shared-gpu-research-synthesis.md
  - id: custom-model-group-concept
    type: wiki
    file: wiki/domains/cross-domain/custom-tailored-senior-engineer-tier-model-group-with-recreated-intelligence-layer-research-synthesis.md
  - id: rlm-ops-plan
    type: wiki
    file: wiki/domains/cross-domain/rlm-qwen3-6-27b-fine-tune-operations-plan.md
  - id: rlm-vs-qwen-comparison
    type: wiki
    file: wiki/comparisons/rlm-qwen3-8b-vs-qwen3-6-27b-tier-0-long-context-candidate.md
tags: [evidence-log, staleness-probe, hardware, fleet, read-only]
---

# Evidence Log — Hardware-Pending Pages vs Live 3-Card Fleet Probe (2026-12-26)

## Summary

Read-only ground-truth probe (2026-12-26 ~01:5x UTC) of the live ai-workstation
serving fleet, run to resolve a recurring stale framing across four hub pages:
the **RTX 4090 as "incoming / ordered, not delivered" hardware-pending gate**
(2026-04/05-era framing). The probe establishes the 4090 has been **resident and
loaded for months** — and that the host now runs a **three-card fleet** the
pending-era pages never projected.

## Probe findings (all read-only, no mutation)

1. **GPU inventory (nvidia-smi).** Three cards resident:
   - NVIDIA RTX PRO 6000 Blackwell Max-Q Workstation Edition — 97887 MiB (oracle tier)
   - NVIDIA GeForce RTX 5090 — 32607 MiB (logic tier)
   - NVIDIA GeForce RTX 4090 — 24564 MiB (the "incoming" 4090 is here)
   System RAM 245 GB total. The 2080 Ti "current tier-0 until 4090 delivered"
   framing is gone — no Turing card in the fleet.
2. **Active profile.** `/etc/sovereign-os/active-runtime-profile` =
   `qwen4-nvfp4-dual-candidate`; sovereign-os HEAD `d9872b29`; 31 orchestration
   profiles in `profiles/orchestration/`.
3. **Serving plane (ports :8081-:8085 all listening).**
   - `:8083` gpu-oracle — vLLM, root `/mnt/vault/models/Qwen4-35B-A3B-NVFP4`,
     `max_model_len` 524288.
   - `:8082` gpu-logic — GGUF llama.cpp (Qwen4-35B-A3B family).
   - `:8081` BitNet llama-server; `:8084` BAAI-bge-m3 embed; `:8085`
     BAAI-bge-reranker-v2-m3.
4. **Vault models.** 23 entries in `/mnt/vault/models/` (listing in sources).
   Notably: **no RLM-Qwen3-8B / mit-oasys checkpoint present** — the
   Phase-1 "pull-and-run" candidate of the RLM comparison/ops-plan pages is
   not resident on this box.
5. **Cross-check.** `wiki/spine/references/2026-consumer-hardware-ai-stack.md`
   (updated 2026-12-24) already documents the three-card fleet + oracle/logic
   tiers; this probe independently re-confirms it. The 4090-resident fact is
   consistent with prior 2026-12-23/25/26 probes cited in hub git history
   (e.g. `rlm-qwen3-6-27b-fine-tune-operations-plan.md` 2026-12-23 banner).

## Pages carrying the stale hardware-pending gate (this run's refresh targets)

| Page | Stale framing | updated: at probe time |
|---|---|---|
| `wiki/domains/cross-domain/secure-tamper-proof-model-on-shared-gpu-research-synthesis.md` | "RTX 4090 (incoming mid-May 2026)" gate on L2 default path | 2026-12-24 |
| `wiki/domains/cross-domain/custom-tailored-senior-engineer-tier-model-group-with-recreated-intelligence-layer-research-synthesis.md` | "HARDWARE-PENDING — RTX 4090 ordered, not yet delivered" banner | 2026-12-22 |
| `wiki/comparisons/rlm-qwen3-8b-vs-qwen3-6-27b-tier-0-long-context-candidate.md` | "incoming RTX 4090" + "RTX 2080 Ti until 4090 delivered" rows; 4090-delivery as open-question moot | 2026-04-28 |
| `wiki/domains/cross-domain/rlm-qwen3-6-27b-fine-tune-operations-plan.md` | already carries a 2026-12-23 fleet banner (verified current — no re-banner needed this run) | 2026-12-23 |

## What the probe does NOT claim

- It does **not** claim the trust-layer (L0-L4) or custom-model-group (M001-M006)
  designs are executed — neither is deployed on this host; the refresh only
  resolves the *hardware-gate* framing (hardware landed; design decisions remain
  operator-triggered).
- It does **not** promote any maturity tier or reverse any decision.
- RLM-Qwen3-8B absence from the vault is observed state, not a verdict on the
  comparison's conclusion.

## Verdict

Hardware-pending gates on the three pages above are factually resolved: the
4090 is resident and loaded, the fleet is 3-card Blackwell/Ada/Blackwell-mobile
class, and the live serving plane anchors on Qwen4 NVFP4 + GGUF + BitNet + BGE.
Layered dated banners applied to the three target pages (adding ≠ discarding);
all historical projection text retained verbatim.