---
title: "Ground-truth probe 2026-12-28 (hub-evolve) — Model — Quality and Failure Prevention — spine model page last touched 2026-12-21 (body frozen 2026-04-28): re-probes its cited carriers read-only. Retired-project citations confirmed absent locally (OpenFleet doctor.py, AICP aicp/core/*.py, devops-control-plane README, OpenArms); sovereign-os line-1/2/3 carriers intact at unchanged HEAD d9872b29 (zfs-commit-gate, trust-boundaries, fs/network-boundary, agent-loop + gatewayd agentic path, eval-plane); Level-3 'deterministic orchestration' claim re-verified in-code: crates/sovereign-agent-loop/src/lib.rs StopReason{FinalAnswer,StepCap,RepeatedAction} + repeat guard at HEAD; AGENTIC-FIRST ordering comment (main.rs ~L1792) records the pre-fix silent-drop failure. No mutation of sovereign-os; hub-only writes."
type: note
domain: log
note_type: completion
layer: 1
maturity: seed
status: synthesized
confidence: high
created: 2026-12-28
updated: 2026-12-28
authorship_note: "agent-authored evidence log by unattended evolution agent (lane 1 stale-knowledge refresh); read-only probes — ls, git log, crates grep, source reads, /etc/sovereign-os/active-runtime-profile read, :8081 /v1/models curl. No mutation."
sources:
  - id: probe-local-absence-model-quality-2026-12-28
    type: observation
    file: "ls ~/OpenFleet ~/openfleet ~/OpenArms ~/openarms ~/AICP ~/aicp ~/devops-control-plane (read-only, ai-workstation)"
    description: "All absent 2026-12-28 ~23:0x UTC — consistent with sibling probes 2026-12-26/27/28. The spine page's OpenFleet doctor.py (24 rules / 16 post-mortems), AICP aicp/core/{circuit_breaker,controller,dlq}.py stack, devops-control-plane README, and OpenArms 215-line hook set are historical evidence, not live state on this host. OpenFleet's GitHub repo remains public + dormant upstream (pushed_at 2026-04-22) per sibling probe wiki/log/2026-12-28-infrastructure-enforcement-carrier-status-probe.md — its enforcement artifacts are verifiable remotely, just not local/running."
  - id: probe-sovereign-os-carriers-2026-12-28
    type: observation
    file: "~/sovereign-os crates/ (read-only) + git log -1"
    description: "sovereign-os HEAD unchanged at d9872b29 (same as 2026-12-26 three-lines probe). All Line-1 carrier crates present: sovereign-zfs-commit-gate, sovereign-trust-boundaries, sovereign-fs-boundary, sovereign-network-boundary, sovereign-eval-plane, sovereign-agent-loop. crates/sovereign-gatewayd/Cargo.toml line 62 wires sovereign-agent-loop. crates/sovereign-agent-loop/src/lib.rs at HEAD: StopReason enum {FinalAnswer, StepCap, RepeatedAction} (L61-68), repeat guard returns RepeatedAction 'instead of spinning until the step cap' (L107, L157), step-cap termination (L183), and a control-flow test asserting StepCap (L271) — the deterministic-orchestration (Level 3) property of the enforcement hierarchy is testable in-repo, not just documented."
  - id: probe-agentic-first-comment-2026-12-28
    type: observation
    file: "~/sovereign-os/crates/sovereign-gatewayd/src/main.rs L1789-1800 (read-only)"
    description: "The AGENTIC-FIRST ordering comment (added with the silent-drop fix) is itself Line-1 evidence and a live instance of the spine model's own failure taxonomy: 'This ordering was reversed, and the consequence was silent: a request naming a proxy-backed model with sovereign_agentic:true returned an ordinary proxied completion — the capability dropped without a word, no tools, no error, nothing in the journal.' Silent enforcement failure, recorded in code comments, fixed by ordering + documentation. Gateway :8081 answered /v1/models with the BitNet GGUF backend; active-runtime-profile = muse-glimmer-qwen4-dual (rotated since 2026-12-26 probe's qwen4-nvfp4-dual-candidate — serving-plane churn is owned by other lanes; this probe records only)."
tags: [evidence-log, ground-truth, quality-failure-prevention, spine-model, enforcement, carriers, sovereign-os, read-only, "2026-12-28", evolution-agent]
---

# Ground-truth probe — Model — Quality and Failure Prevention: carrier status (2026-12-28)

## Summary

Read-only probe (evolution-agent, 2026-12-28 ~23:0x UTC) supporting the layered
carrier-status banner on `wiki/spine/models/quality/model-quality-failure-prevention.md`
(spine model page; body frozen 2026-04-28, last touched 2026-12-21; DERIVED-FROM sources
moved through 2026-12-28 per `pipeline evolve --stale`). No mutation anywhere.

## Findings

1. **Retired-project citations confirmed absent.** OpenFleet, OpenArms, AICP,
   devops-control-plane local dirs all absent — the page's doctor.py /
   circuit-breaker / DLQ / hook-set citations are frozen historical evidence
   (OpenFleet repo public + dormant upstream; OpenArms GitHub 404 — sibling probes).

2. **Sovereign-os carriers intact at unchanged HEAD d9872b29.** Every Line-1
   carrier crate the sibling 2026-12-26/27 probes identified is present, and the
   Level-3 deterministic-orchestration claim is re-verified in source:
   `sovereign-agent-loop` StopReason {FinalAnswer, StepCap, RepeatedAction} +
   repeat guard + step-cap termination + a control-flow test — consumed by
   sovereign-gatewayd (SDD-712 agentic path).

3. **The page's own lesson recurs in its live carrier.** The AGENTIC-FIRST
   ordering comment in gatewayd main.rs documents a silent-drop failure
   (agentic request to a proxy model returned an ordinary completion, no error,
   nothing in the journal) — a live instance of "silent enforcement failure"
   and of the fix pattern the hub documents (fail loudly, order the more
   specific instruction first).

## Conclusion

The model's thesis (quality enforcement lives in code at execution time) HOLDS,
and its strongest live carrier is now sovereign-os's deterministic agent loop +
gateway enforcement crates; the April ecosystem instances (OpenFleet/AICP/
OpenArms) are retained verbatim as the historical evidence base. Adding ≠
discarding; no maturity promotion.