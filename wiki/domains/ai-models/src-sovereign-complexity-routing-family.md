---
title: "Sovereign-Os Complexity-Routing Family — Tier Estimator, Context Budget, 7-Axis Router (live cost-side lineage of tier-based context depth)"
aliases:
  - "Sovereign-Os Complexity-Routing Family"
  - "sovereign-complexity routing family"
type: reference
domain: ai-models
layer: 2
status: synthesized
confidence: high
maturity: seed
created: 2026-12-26
updated: 2026-12-26
sources:
  - id: sovereign-os-crates-read-only-2026-12-26
    type: observation
    file: ~/sovereign-os/crates/sovereign-{complexity,context-budget,context-pack,prompt-compress,router-7axis,srp-scheduler,routing-preference,routing-decision-log,profile-bundles}/src/lib.rs
    description: "Direct crate-source reads on ai-workstation, repo HEAD d9872b29 (read-only; evidence in wiki/log/2026-12-26-tier-context-depth-live-instance-probe.md)"
  - id: tier-pattern-page
    type: wiki
    file: wiki/patterns/03_validated/knowledge/tier-based-context-depth-trust-earned-through-approval-rates.md
    description: "The April pattern whose cost dimension this family continues per-request"
tags: [sovereign-os, routing, complexity, context-budget, tiers, cost-optimization, ai-models, ground-truth, "2026-12-26"]
---

# Sovereign-Os Complexity-Routing Family

## Summary

The live successor — on ai-workstation — of the "give less context / cheaper
model to less-demanding work" principle documented in
[[tier-based-context-depth-trust-earned-through-approval-rates|Tier-Based Context Depth]].
Where the retired fleet projects keyed context depth to **per-model accumulated
trust tiers**, the sovereign-os family (verified crate surfaces, read-only
2026-12-26, HEAD `d9872b29`) keys it to **per-request difficulty and
task shape** — deterministic, explainable, no approval-rate history required.
This is the cost-side lineage; the trust-progression half of the pattern has
no live crate (named honestly — see the pattern page's 2026-12-26 banner).

## The crate family (all `#![forbid(unsafe_code)]`, SCHEMA_VERSION 1.0.0)

### Estimation & tiering

- **`sovereign-complexity`** — five interpretable signals (length, lexical
  diversity, reasoning markers, technical markers, question count) → `[0,1]`
  score → `Tier {Trivial <0.20, Simple <0.45, Moderate <0.70, Complex}`.
  Crate premise verbatim: *"complexity-routed, `$0`-target inference: a trivial
  request ('hi', 'what time is it') should never wake the big expensive model"*.
- **`sovereign-router-7axis`** — M042 7-axis routing brain (complexity,
  privacy, safety, domain, locality, latency, quality) mapping a task to the
  cheapest viable SRP role. Verbatim doctrine constant `DOCTRINE_NOT_EVERY_PROMPT`:
  *"many prompts do not deserve the expensive model"* (NadirClaw dump 12219).
  Strategy: private+risky → local Oracle (no cloud egress); simple+cheap+fast →
  Conductor; complex+careful → Oracle (Blackwell PRO 6000); in-between →
  Logic Engine (RTX 5090 NVFP4, per D-022).

### Context fitting (the mechanics of "less context")

- **`sovereign-context-budget`** — head/tail trimming to a token budget,
  measured in the runtime's own tokens; lossless tokenizer round-trip pinned
  as a test.
- **`sovereign-context-pack`** — retrieval-chunk selection as 0/1 knapsack
  (exact DP, `O(n·budget)`), strictly dominating greedy by-value/density.
- **`sovereign-prompt-compress`** — LLMLingua-style surprisal scoring
  (`−log p` under a small LM); keep informative tokens to budget, original
  order preserved, `keep_anchors` retains first/last tokens.

### Placement, preference, and audit

- **`sovereign-srp-scheduler`** — M075 SRP work placement: Conductor (CPU,
  routing & state fabric), Logic Engine (GPU 1 RTX 5090), Oracle Core (GPU 0
  Blackwell PRO 6000 Max-Q); cross-role traffic goes through Conductor.
  Doctrine verbatim (dump 813): *"To scale a sovereign node without succumbing
  to code maintenance decay, we map the Single Responsibility Principle (SRP)
  directly to physical hardware layers."*
- **`sovereign-routing-preference`** — per-bundle weights 0..=100
  (prefer_local/fast/cheap/quality/privacy), normalized at decision time.
- **`sovereign-routing-decision-log`** — append-only `RoutingEntry` log
  (trace_id, provider, bundle, mode, reason, elapsed_ms, timestamp) — the
  audit trail a trust-progression mechanism would consume.
- **`sovereign-profile-bundles`** — M042 four canonical bundles: private /
  careful / fast / sovereign.
- **`sovereign-serve`** budget gate — refuses *before* generating when the
  output would blow the token budget (`sovereign-complexity::Tier` +
  `sovereign-token-meter`).

## Relationship to the retired fleet pattern

| April pattern dimension | 2026-12 sovereign-os surface |
|---|---|
| Lightweight tier (≥70% approval) | `Tier::Trivial`/`Simple` per-request estimate |
| Expert tier (full context) | `Tier::Complex` → Oracle path |
| TierRenderer (depth by tier) | context-budget / context-pack / prompt-compress |
| Cost: 10x reduction on routine calls | "many prompts do not deserve the expensive model" |
| Approval-rate tracking → promotion | **no live instance** (design knowledge only) |
| PO decides promotion | operator gates: `sovereign-profile-bundles` + serve budget refusals |

## How This Connects — Navigate From Here

- PARENT PATTERN: [[tier-based-context-depth-trust-earned-through-approval-rates|Tier-Based Context Depth — Trust Earned Through Approval Rates]]
- COST CONTEXT: [[agent-execution-cost-optimization-stack|Agent Execution Cost Optimization Stack]]
- AGENT LOOP: [[deterministic-shell-llm-core|Deterministic Shell / LLM Core]] — the same repo's agentic path consumes these routing surfaces
- EVIDENCE: [[2026-12-26-tier-context-depth-live-instance-probe|Evidence log — live-instance probe 2026-12-26]]

## Relationships

- CONTINUES: [[tier-based-context-depth-trust-earned-through-approval-rates|Pattern — Tier-Based Context Depth]] (cost side, per-request variant)
- RELATES TO: [[reference-local-model-routing-catalog|Local Model Routing Catalog]] — task × hardware tier matrix, same routing question

## Backlinks

[[Pattern — Tier-Based Context Depth]]
[[reference-local-model-routing-catalog|Local Model Routing Catalog]]
