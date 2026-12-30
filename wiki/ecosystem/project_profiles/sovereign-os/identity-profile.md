---
title: "sovereign-os — Identity Profile"
aliases:
  - "sovereign-os — Identity Profile"
type: reference
domain: cross-domain
status: synthesized
confidence: high
maturity: seed
created: 2026-12-21
updated: 2026-12-30
sources:
  - id: probe-serving-plane-2026-12-30
    type: observation
    file: wiki/log/2026-12-30-serving-plane-muse-glimmer-stability-probe-2.md
    description: "Read-only probe 2026-12-30 ~11:39 UTC: muse-glimmer-qwen4-dual switch stable; same pids 3308370/3308791/3315057 + Dec-25 embed/rerank pair; GPU memory resident 90.9 GB oracle / 29.2 GB logic; vault 24 entries; 32 orchestration YAMLs; HEAD d9872b29; ollama 0.40.25 idle-resident."
  - id: probe-serving-plane-2026-12-28
    type: observation
    file: wiki/log/2026-12-28-serving-plane-profile-catalog-probe.md
    description: "Read-only probe 2026-12-28 07:1x UTC: serving plane, active profile, fleet, repo HEAD, profile catalog (31 YAMLs), and vault all unchanged from 2026-12-27 (confirmation-only row on [[reference-sovereign-os-current-model-profile-2026-12]])."
  - id: two-ultimate-solutions
    type: wiki
    file: wiki/ecosystem/two-ultimate-solutions-canonical-index.md
    title: "Two ultimate solutions — canonical architecture index (selfdef + sovereign-os)"
  - id: sain01-spec-synthesis
    type: wiki
    file: wiki/sources/src-sain-01-sovereign-node-spec.md
    title: "SAIN-01 Sovereign AI Node Master Specification (synthesis)"
  - id: operator-directive-info-hub-outdated
    type: directive
    file: raw/notes/2026-12-21-operator-directive-info-hub-outdated-openarms-deprecated.md
    title: "Operator directive 2026-12-21 — hub outdated; OpenArms deprecated; refresh latest models / best profile"
  - id: sovereign-os-repo-live
    type: observation
    project: sovereign-os
    path: profiles/orchestration/
    description: "Live ground-truth read 2026-12-21: 30 orchestration profiles; /etc/sovereign-os/active-runtime-profile = qwen4-nvfp4-dual-candidate; inference env files; gateway tiers live on :8081-:8085."
tags: [ecosystem, project-profile, sovereign-os, identity, goldilocks, sain-01, inference, two-ultimate-solutions]
---

# sovereign-os — Identity Profile

## Summary

The second brain's understanding of sovereign-os as an ecosystem member and one
of the operator's **two ultimate solutions** (with selfdef). Sovereign-os is a
Debian-13-derived operator runtime for the SAIN-01 bare-metal AI workstation:
bootable custom images, the operator cockpit dashboards, `sovereign-osctl`
operations, and the local inference plane (Pulse / Logic / Oracle + embed/rerank
tiers). Repo: `cyberpunk042/sovereign-os` (~729 crates, v0.3.0). It is NOT a
kernel fork (tuned upstream Linux 6.12+), NOT a distribution, NOT a fleet
orchestrator, NOT a model registry — see the repo's IS-NOT boundaries.

## Identity (Goldilocks)

> [!info] sovereign-os Identity Profile
>
> | Dimension | Layer | Value | Evidence |
> |-----------|-------|-------|----------|
> | **Type** | Stable | product (operator runtime / cockpit / image-build) | sovereign-osctl verbs + Makefile + scripts/ + profiles/ |
> | **Domain** | Stable | Operator runtime + local AI inference plane (Rust monorepo, 729 crates) | repo layout, IaC modules 72/76/84 |
> | **Phase** | State | production (daily use on SAIN-01 / ai-workstation) | live gateway tiers :8081-:8085 serving 2026-12-21 |
> | **Scale** | State | large (~729 crates, 13k+ R-rows, 41 dashboards) | two-ultimate-solutions index (2026-05-29) |
> | Execution Mode | Consumer/Task (default) | solo | human + agent with Plan Mode + QCFA standing mandates |
> | SDLC Profile | Consumer/Task (default) | stage-gated (SDD chain) | docs/sdd/* with lint + mandate wiring; "Layer-1 lint is the law" (~6900 tests) |
> | PM Level | Consumer/Task (default) | L1 | repo CLAUDE.md/AGENTS.md directives |
> | Trust Tier | Consumer/Task (default) | operator-supervised | QCFA + user-approval standing mandates |

## Live inference placement (SAIN-01 ground truth, 2026-12-30)

> [!warning] Serving-plane update 2026-12-30 (evolution-agent, probe-verified)
> The 2026-12-28 switch is now the stable baseline: `/etc/sovereign-os/
> active-runtime-profile` = **`muse-glimmer-qwen4-dual`** — :8082 gpu-logic =
> **Muse-Glimmer-1.5-30B-NVFP4** (vLLM, 524288 ctx, RTX 5090, pid 3315057,
> 29.2 GB resident) + :8083 gpu-oracle = Qwen4-35B-A3B-NVFP4 (vLLM, 524288 ctx,
> RTX PRO 6000, pid 3308791, 90.9 GB resident); pulse :8081 BitNet GGUF and
> embed/rerank :8084/:8085 BGE unchanged. Stable across the 2026-12-29 and
> 2026-12-30 re-probes. Vault 24 entries; profile catalog **32 YAMLs** (26
> tracked + 6 untracked incl. `muse-glimmer-qwen4-dual.yaml`; the untracked
> `default-profile` pointer names muse-glimmer-qwen4-dual). The table below
> shows the prior-generation (2026-12-21→28) placement, preserved per adding ≠
> discarding. Evidence: [[2026-12-30-serving-plane-muse-glimmer-stability-probe-2|Ground-truth probe 2026-12-30]] and
> [[reference-sovereign-os-current-model-profile-2026-12|Sovereign-OS current
> models & active profile (2026-12)]].

Three-GPU layout (SDD-993 supersession of the original dual-GPU plan):

| Card | Tier / port | Serving model | Engine |
|------|-------------|---------------|--------|
| RTX PRO 6000 Blackwell 96GB | `gpu-oracle` :8083 | **Qwen4-35B-A3B-NVFP4 (vLLM, 512K ctx, qwen4 parsers)** — live since the candidate-profile switch; gpt-oss-120b was the prior stale-IaC name | vLLM |
| RTX 5090 32GB | `gpu-logic` :8082 | **Qwen4-35B-A3B-UD-Q4_K_XL (GGUF, 128K ctx)** — live; Nemotron-3-Nano-Omni-30B was the prior stale-IaC name | llama.cpp (qwen4-src build) |
| RTX 4090 24GB (OcuLink eGPU x4) | `gpu-embed` :8084 + `gpu-rerank` :8085 | BGE-M3 + bge-reranker-v2-m3 | vLLM pooling |
| Ryzen 9900X CCD0 | `pulse` :8081 | BitNet b1.58 (ternary) | bitnet.cpp / llama.cpp |

- Gateway (`sovereign-gatewayd`) exposes tiers by ROLE (oracle/logic/pulse/embed/rerank), never by card.
- **Active runtime profile: `qwen4-nvfp4-dual-candidate`** (`/etc/sovereign-os/active-runtime-profile`) —
  Qwen4-35B-A3B NVFP4 Oracle at 512K + Qwen4 GGUF Logic at 128K; readiness=candidate,
  broader coding/vision qualification pending (docs/evaluations/qwen4-nvfp4-qualification-2026-12-18.md).
  **Correction 2026-12-21 (late re-verification):** this candidate profile is what the box is
  ACTUALLY running (live `ps` + `/v1/models` probes: Qwen4 NVFP4 vLLM on :8083, Qwen4 GGUF
  llama-server on :8082); the gpt-oss/Nemotron serving table earlier in this profile section
  was read from stale static `/etc/sovereign-os/inference-*.env` IaC files. See
  [[reference-sovereign-os-current-model-profile-2026-12|Sovereign-OS current models & active
  profile (2026-12)]] for the full correction banner.
- The `as-deployed` profile is the reality baseline; 30 orchestration profiles exist under
  `profiles/orchestration/` (qwen38/qwen4/qwythos/deepseek/GLM families + focus variants).
  **Update 2026-12-28 (probe-verified):** the directory now holds **31 YAMLs** — 26
  tracked + 5 untracked candidates, incl. the staged-not-activated
  `gemma4-dual-agent-candidate` (operator directive 2026-12-25 "Gemma4 profile";
  weights not yet on the vault, "Existing profile stays active" per its eval doc).
  Serving plane re-probed unchanged 2026-12-28 (active profile still
  `qwen4-nvfp4-dual-candidate`, same PIDs from the 2026-12-25 17:51 boot). See
  [[reference-sovereign-os-current-model-profile-2026-12|Sovereign-OS current
  models & active profile (2026-12)]] for the dated re-verification chain.
- Per-tier model swap on `trinity profile switch` + restart is real; N-models-per-card /
  new tiers from a profile is the SDD-903 reconciler arc (phases 0-1b done, 2-3 gated on live env).
- **Operator quality verdict (2026-12-21, verbatim):** *"gpt-oss-120b (oracle :8083),
  Nemotron-3-Nano-Omni-30B are bad. its the qwen flash next and qwen4 and bonsai
  2.5 that are good."* Serving status ≠ quality endorsement; the good models are
  Qwen Flash-Next (readiness: ready), Qwen4 (candidate), Bonsai (experimental).
  See [[reference-sovereign-os-current-model-profile-2026-12|Sovereign-OS current
  models & active profile (2026-12)]].
- **Bonsai 2.5 provisioning (2026-12-21):** operator authorized replacing the old
  Bonsai line ("you can replace the old bonsai, cleanup and all"). Catalog entry
  `Ternary-Bonsai-2.5-27B` added (verified-real); old 27B/-dspark/-vision entries
  removed; `bonsai-27b-test` profile repointed to Bonsai 2.5 Q2_0; vault download
  via allowlisted `models download` job.

## What sovereign-os contributes to the ecosystem

- The operator runtime target itself: images, cockpit, control verbs, inference plane.
- Ground-truth pressure on the hub: live profiles/tiers are the "latest models /
  best profile" knowledge the hub must keep current (2026-12-21 directive).
- Standing mandates honored by every AI session in-repo: Plan Mode, user approval,
  QCFA, generated-artifact generators (never hand-edit), full verb chain for new
  sovereign-osctl verbs, Layer-1 lint.

## Relationships

- PART OF [[two-ultimate-solutions-canonical-index|Two ultimate solutions — canonical index]] (with selfdef).
- DESCRIBED BY [[src-sain-01-sovereign-node-spec|SAIN-01 Sovereign AI Node Master Specification]].
- ROUTES MODELS VIA [[reference-local-model-routing-catalog|Local Model Routing Catalog]] + `wiki/config/model-catalog/`.
- SUPERSEDES (for live inference) the older dual-GPU layout in the SAIN-01 synthesis.

## Deprecated context

OpenArms (previously listed as an ecosystem member) is deprecated as of
2026-12-21 — see [[openarms — Identity Profile|OpenArms Identity Profile]] banner.
Sovereign-os + selfdef are the live anchors.

## Backlinks

[[ecosystem-feedback-loop-wiki-as-source-of-truth|Ecosystem Feedback Loop — Wiki as Source of Truth]]
