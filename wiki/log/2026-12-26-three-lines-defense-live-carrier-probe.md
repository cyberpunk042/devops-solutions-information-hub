---
title: "Three Lines of Defense — live enforcement carrier probe (2026-12-26)"
type: note
domain: log
note_type: completion
layer: 1
maturity: seed
status: synthesized
confidence: high
created: 2026-12-26
updated: 2026-12-26
sources:
  - id: read-only-host-probe-2026-12-26
    type: observation
    project: devops-solutions-information-hub
    path: "ls ~ project dirs + systemctl + crates grep + curl localhost:8081/8083 (read-only)"
    description: "Read-only probes 2026-12-26 ~22:2x UTC on ai-workstation: ~/OpenFleet ~/openfleet ~/OpenArms ~/openarms ~/AICP ~/devops-control-plane ~/devops-expert-local-ai ALL absent; sovereign-gatewayd active with SOVEREIGN_GATEWAY_AGENTIC=1 + SOVEREIGN_GATEWAY_MODEL=/mnt/vault/models/smollm2-1.7b-instruct; :8081 ollama BitNet ggml-model-i2_s.gguf; :8083 vLLM gpu-oracle Qwen4-35B-A3B-NVFP4 (524288 ctx); three-card fleet (RTX PRO 6000 Blackwell + 5090 + 4090), 245 GB RAM; sovereign-os HEAD d9872b29."
  - id: sovereign-os-crates-grep-2026-12-26
    type: observation
    project: sovereign-os
    path: "crates/*/Cargo.toml descriptions + crates/sovereign-gatewayd/src/lib.rs"
    description: "Live Line-1/2/3 carriers found by crates grep at HEAD d9872b29: sovereign-zfs-commit-gate (M040, 'Every agent write goes through this gate'), sovereign-trust-boundaries (M014, 4 trust zones + A/B/C/D sandbox ladder), sovereign-fs-boundary (E0123), sovereign-network-boundary (E0124, 5-rung ladder), sovereign-agent-loop + gatewayd agentic.rs (SDD-712), safety spine inside gatewayd lib.rs (SDD-206, prompt screening + secret/PII redaction, GuardConfig runtime policy, process-lifetime tallies on /metrics), sovereign-eval-plane (M048, eval-gate >= 80 for LoRA promotion), sovereign-skill-library (M016 Voyager-style), sovereign-anti-min-api + sovereign-auditor-api running services. No 'doctor' or 'immune' crate exists — the 30s doctor cycle has no live crate counterpart."
tags: [log, evidence, three-lines-of-defense, immune-system, enforcement, live-carrier, evolution-agent, registry-hygiene]
---

# Three Lines of Defense — live enforcement carrier probe (2026-12-26)

## Summary

Read-only ground-truth probe supporting the 2026-12-26 ecosystem-membership +
live-carrier banner on
[[three-lines-of-defense-immune-system-for-agent-quality|Three Lines of Defense —
Immune System for Agent Quality]]. Same probe shape as the sibling
2026-12-26 pattern probes (deterministic-shell, plan-execute-review,
tier-context-depth, ecosystem-feedback-loop): confirm the retired projects are
gone, then locate the pattern's live carriers on this host.

## Retired ecosystem projects — confirmed absent

`ls` on ai-workstation: `~/OpenFleet`, `~/openfleet`, `~/OpenArms`, `~/openarms`,
`~/AICP`, `~/devops-control-plane`, `~/devops-expert-local-ai` — all absent.
Operator directive 2026-12-21 (verbatim, sacrosanct,
`raw/notes/2026-12-21-operator-directive-info-hub-outdated-openarms-deprecated.md`):
*"it still talk about openarms but that is deprecated, an old idea no longer
needed"*. The page's three Instances (OpenFleet full 3-line, OpenArms Line-1-only,
AICP inference-reliability stack) are therefore historical evidence, not live state.

## Live carriers of the three lines (sovereign-os HEAD d9872b29 + running services)

| Line | Live carrier(s) | Evidence |
|---|---|---|
| **1. Prevention** | `sovereign-zfs-commit-gate` (M040 — snapshot → patch → test → commit-or-rollback; "Every agent write goes through this gate"), `sovereign-trust-boundaries` (M014 — 4 trust zones, A/B/C/D tool-sandbox ladder, tier→zone containment rule), `sovereign-fs-boundary` (E0123 — import-validation pipeline), `sovereign-network-boundary` (E0124 — 5-rung network ladder + scope-within-allowed gate), gateway safety spine (SDD-206 — input prompt screening + output secret/PII redaction, runtime `GuardConfig`, no rebuild to change) | Cargo.toml descriptions + `crates/sovereign-gatewayd/src/lib.rs` lines ~631, 1039-1219; `docs/src/sdd-catalog.md` SDD-206 entry |
| **2. Detection** | Safety-spine process-lifetime tallies on `/metrics` (`guard_injections` etc. — "so an operator can see the daemon is actually screening + redacting"); `sovereign-eval-plane` (M048 — 10-dimension scoring, eval-gate ≥ 80 for LoRA promotion); running `sovereign-anti-min-api` + `sovereign-auditor-api` services; hub's own 0-error post-chain as wiki-side detection | `lib.rs` metrics comments; `systemctl list-units` (sovereign-anti-min-api, sovereign-auditor-api active) |
| **3. Correction / containment** | `sovereign-trust-boundaries` sandbox ladder demotion; agent-loop step cap + repeat-guard (`sovereign-agent-loop`, gatewayd `agentic.rs` SDD-712); `sovereign-token-healing` seam repair | Cargo.toml descriptions; `systemctl show sovereign-gatewayd` (SOVEREIGN_GATEWAY_AGENTIC=1, smollm2-1.7b-instruct, active) |

**Honest negative:** no crate named or described as a *doctor cycle* exists — the
30-second orchestrator-side doctor loop (Line 2 as designed in OpenFleet) has no
live counterpart; live detection is daemon-metrics + eval-plane + scheduled
OpenClaw agents, not an in-loop doctor. Line 3's TEACH/COMPACT/PRUNE ladder
likewise has no single live crate — the closest is tier demotion + step-cap
termination. The pattern is carried **structurally** (Line 1 dense, Lines 2-3
partial), not as a faithful port.

## Serving-plane + host re-confirmation (same probe)

- `:8081` ollama — `/mnt/vault/models/microsoft__bitnet-b1.58-2B-4T-gguf/ggml-model-i2_s.gguf`
- `:8083` vLLM — `gpu-oracle` Qwen4-35B-A3B-NVFP4, max_model_len 524288
- `active-runtime-profile` = `qwen4-nvfp4-dual-candidate`; three-card fleet; 245 GB RAM
- sovereign-os HEAD `d9872b29` (matches the 2026-12-26 sibling probes)

## Relationships

- EVIDENCES: [[three-lines-of-defense-immune-system-for-agent-quality|Three Lines of Defense — Immune System for Agent Quality]]
- CONTEXT: [[2026-12-26-deterministic-shell-live-instance-probe|Deterministic Shell — live instance probe]]
- CONTEXT: [[2026-12-26-ecosystem-feedback-loop-live-carrier-probe|Ecosystem Feedback Loop — live carrier probe]]

## Backlinks

[[three-lines-of-defense-immune-system-for-agent-quality|Three Lines of Defense — Immune System for Agent Quality]]
[[Deterministic Shell — live instance probe]]
[[Ecosystem Feedback Loop — live carrier probe]]
[[2026-12-27-defense-layer-progression-carrier-probe|Ground-truth probe 2026-12-27 (hub-evolve) — Lesson: Defense Layer Progression Is Expensive — carrier re-verification: sovereign-os HEAD unchanged, Line-1 carriers intact, honest negative (no doctor cycle, no correction vocabulary) holds; OpenFleet reference absent; hub partial-Line-1 claim now stale (evolution cron carrier live)]]
