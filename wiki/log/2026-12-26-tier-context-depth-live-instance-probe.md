---
title: "Evidence log — 2026-12-26 tier-based-context-depth live-instance probe (sovereign-os ground truth)"
type: note
domain: cross-domain
status: synthesized
confidence: high
created: 2026-12-26
updated: 2026-12-26
sources:
  - id: sovereign-os-crates-probe
    type: observation
    file: ~/sovereign-os/crates/ (read-only, 2026-12-26)
    description: "Direct crate-source reads on ai-workstation"
tags: [evidence-log, tier-based-context-depth, openfleet, sovereign-os, ground-truth, probe]
---

# Evidence log — tier-based-context-depth live-instance probe (2026-12-26)

## Summary

Read-only probe on ai-workstation supporting the layered refresh of
[[tier-based-context-depth-trust-earned-through-approval-rates]].

## 1. Original instance repos absent (deprecation confirmed again)

`ls` (direct, 2026-12-26): `~/OpenFleet`, `~/openfleet`, `~/OpenArms`,
`~/openarms`, `~/AICP`, `~/devops-control-plane`, `~/devops-expert-local-ai`
all → "No such file or directory". Consistent with operator directive
2026-12-21 (verbatim, sacrosanct —
`raw/notes/2026-12-21-operator-directive-info-hub-outdated-openarms-deprecated.md`):
"the second-brain / devops-information-hub is outdated, it still talk about
openarms but that is deprecated, an old idea no longer needed".

## 2. Live context-depth machinery on sovereign-os (per-request axis, not trust-tier axis)

Crate-source reads (read-only, HEAD `d9872b29`):

- `crates/sovereign-complexity` — deterministic complexity estimator: five
  interpretable signals → `[0,1]` score → `Tier {Trivial, Simple, Moderate,
  Complex}` (<0.20 / <0.45 / <0.70 / else). Doc comment states the premise:
  "complexity-routed, $0-target inference: a trivial request ... should never
  wake the big expensive model". This is the live cost-side analogue of the
  pattern's Lightweight tier — but keyed to per-request difficulty, not to
  per-model accumulated trust.
- `crates/sovereign-context-budget` — head/tail token-budget trimming with
  lossless tokenizer round-trip ("keep a prompt within the model's context").
- `crates/sovereign-context-pack` — 0/1 knapsack packing of retrieval chunks
  into a token budget ("fit the most useful context into the window").
- `crates/sovereign-prompt-compress` — LLMLingua-style surprisal scoring,
  keep informative tokens to a budget.
- `crates/sovereign-router-7axis` — 7-axis routing (complexity/privacy/safety/
  domain/locality/latency/quality) mapping tasks to the cheapest viable SRP
  role; verbatim doctrine constant: "many prompts do not deserve the expensive
  model" (NadirClaw dump 12219).
- `crates/sovereign-srp-scheduler` — M075 SRP work placement: Conductor (CPU),
  Logic Engine (RTX 5090, D-022), Oracle Core (Blackwell PRO 6000 Max-Q).
- `crates/sovereign-routing-preference` — per-bundle 0..=100 weights
  (prefer_local/fast/cheap/quality/privacy).
- `crates/sovereign-routing-decision-log` — append-only decision log with
  per-entry `reason` strings.
- `crates/sovereign-profile-bundles` — M042 four canonical bundles:
  private / careful / fast / sovereign.

## 3. Trust-tier progression machinery: NOT found

No crate implements approval-rate tracking, per-task-type trust tiers, or
data-driven tier promotion/demotion. `sovereign-trust-boundaries` is a
containment ladder (4 zones × 4-tier sandbox A→D), a different concept.
The pattern's trust-earned-through-approval-rates mechanism therefore has
no live instance on this host; the live lineage is the
per-request complexity-routing family above.

## 4. Runtime profile ground truth

`/etc/sovereign-os/active-runtime-profile` → `qwen4-nvfp4-dual-candidate`;
`~/sovereign-os/profiles/orchestration/` populated (as-deployed.yaml,
bonsai-27b-test.yaml, codernext-*.yaml, coding-focus.yaml, etc.).

## Conclusion

The April-13 pattern page is refreshable with a dated banner: (a) OpenFleet /
OpenArms instances are historical (repos absent, directive 2026-12-21);
(b) the pattern's cost dimension lives on as sovereign-os's
complexity-routing/context-budget family (verified crate surfaces); (c) the
trust-tier progression mechanism has no live instance and is honestly named
as such — no fabrication.