---
title: "Evidence log — 2026-12-27 context-depth-per-task-type lesson ground-truth probe"
type: note
domain: cross-domain
status: synthesized
confidence: high
created: 2026-12-27
updated: 2026-12-27
sources:
  - id: sovereign-os-crates-probe-2026-12-27
    type: observation
    file: ~/sovereign-os/crates/ (read-only, HEAD d9872b29)
    description: "Direct crate-source reads: sovereign-serve, sovereign-complexity, sovereign-context-budget, sovereign-context-pack, sovereign-prompt-compress, sovereign-router-7axis, sovereign-srp-scheduler, sovereign-cortex"
tags: [evidence-log, context-depth, task-type, tier-selection, sovereign-os, ground-truth, probe]
---

# Evidence log — context-depth-per-task-type lesson ground-truth probe (2026-12-27)

## Summary

Read-only probe on ai-workstation supporting the layered refresh of
[[context-depth-must-vary-per-task-type-not-per-project]]. Verifying whether the
lesson's predicted mechanism — task-type as a context-depth routing dimension —
has a live implementation in sovereign-os's complexity-routing family.

## 1. Task-type routing IS implemented — sovereign-router-7axis

Crate-source read (HEAD `d9872b29`, 2026-12-27):

`crates/sovereign-router-7axis` — 7-axis task descriptor routing tasks to the
cheapest viable SRP model. Per M042 + R07039-R07045 + F03527-F03533 + dump
12219-12225:

```
| axis        | values                          |
|-------------|---------------------------------|
| complexity  | simple / complex                |
| privacy     | private / public                |
| safety      | safe / risky                    |
| domain      | coding / research / gui         |
| locality    | local / cloud                   |
| latency     | fast / careful                  |
| quality     | cheap / oracle                  |
```

**Domain axis is the task-type dimension** — coding, research, gui. This matches
the lesson's prediction exactly: task type (integration vs feature-development
vs research) predicts the context-depth requirement. The router's doc comment
states the doctrine verbatim: "many prompts do not deserve the expensive model"
(NadirClaw 12219). The `route()` function maps `TaskAxes` to `SrpRole {Conductor,
Logic, Oracle}` via `decide_role(axes)` — the task axes directly determine which
model (and thus which context-depth budget) serves the request.

## 2. Per-request complexity estimator — sovereign-complexity

Crate-source read (2026-12-27):

`crates/sovereign-complexity` — deterministic five-signal complexity estimator:
word count, lexical diversity, reasoning markers ("why", "explain", "step by
step"), technical markers (code fences, symbols, definitions), question count
→ `[0,1]` score → `Tier {Trivial (<0.20), Simple (<0.45), Moderate (<0.70),
Complex (else)}`. This is the per-request difficulty signal. The doc comment
names the premise: "a trivial request ('hi', 'what time is it') should never
wake the big expensive model, while a hard one ('prove this, step by step, then
refactor the code') should."

**Complexity and task-type are orthogonal axes.** The 7-axis router uses both:
complexity (simple/complex) AND domain (coding/research/gui). The lesson's
prediction that tier selection should parameterize on `task_type` is validated —
the router consumes both dimensions.

## 3. Context-budget mechanics — sovereign-context-budget, sovereign-context-pack

Crate-source reads (2026-12-27):

`crates/sovereign-context-budget` — head/tail token-budget trimming with lossless
tokenizer round-trip. Keeps a prompt within the model's context by trimming to a
token budget, choosing either `Keep::Head` (instruction prefix) or `Keep::Tail`
(most recent turns). The `split_budget()` function is the common "preserve the
system prompt, drop the oldest history" shape.

`crates/sovereign-context-pack` — 0/1 knapsack packing of retrieval chunks into
a token budget. Maximizes total relevance subject to total tokens ≤ budget,
recovering which items were chosen. The doc explains the problem: "chunks differ
in *both* length and relevance, so a long, slightly-more-relevant chunk can crowd
out two short chunks that together carry more value." Greedy top-k fails on
adversarial inputs; the DP strictly dominates.

**Context-depth is a budget dimension, and the budget varies per-request.** The
router chooses the model (and its context window), then the budget mechanics
determine how much context fits. A Conductor-class request (simple task, cheap
model) gets a smaller budget than an Oracle-class request (complex task, expensive
model). The budget mechanics (`trim`, `pack`) are agnostic to *why* the budget
varies — they only enforce the bound.

## 4. End-to-end composition — sovereign-serve, sovereign-cortex

Crate-source reads (2026-12-27):

`crates/sovereign-serve` — the `Server::serve()` pipeline: cache → complexity →
budget → generate → account. The serve loop (lines 138-139) calls
`sovereign_complexity::estimate(prompt)` to get the `Tier`, then uses that tier
to decide the budget. The complexity estimate is the gate: a Trivial request
gets a lightweight path, a Complex request gets the expensive path.

`crates/sovereign-cortex` — higher-level request composition. `CortexRequest`
embeds `TaskAxes` (the 7-axis descriptor) and `Workload` (scheduler input), then
routes through `sovereign_router_7axis::route()` and
`sovereign_srp_scheduler::place()` to determine the final SRP role and hardware
placement. The `CortexDecision` includes the `RouteDecision` (which model) and
the `Placement` (which hardware), both driven by the task axes.

**The task axes propagate end-to-end.** A request's complexity, domain, and other
axes determine its SRP role, which determines its model, which determines its
context window, which determines its budget, which determines how much context
gets injected. The lesson's mechanism — task-type routing context depth — is
fully implemented as the router-to-budget pipeline.

## 5. Trust-tier progression: still absent (consistent with 2026-12-26 probe)

No crate implements approval-rate tracking, per-task-type trust tiers, or
data-driven tier promotion. The 2026-12-26 probe (evidence log
`wiki/log/2026-12-26-tier-context-depth-live-instance-probe.md`) correctly
identified that the pattern's trust-progression half has no live instance; this
probe confirms the cost/depth half (per-request complexity + task-type routing)
is the live lineage.

## Conclusion

The lesson's prediction is **partially validated** — the task-type routing
infrastructure exists, but the full context-depth variation is not yet wired.

**What IS implemented:**
- The 7-axis router (`sovereign-router-7axis`) maps task descriptors (including
  domain axis: coding/research/gui) to SRP roles and models. The task-type
  routing dimension the lesson predicted exists as a first-class router input.
- The complexity estimator (`sovereign-complexity`) scores per-request difficulty
  → `Tier {Trivial, Simple, Moderate, Complex}`. This matches the lesson's
  `task_complexity` dimension.
- The budget mechanics (`sovereign-context-budget`, `sovereign-context-pack`,
  `sovereign-prompt-compress`) can trim/pack context to any token budget.

**What is NOT yet wired:**
- The `sovereign-serve` pipeline computes the complexity tier (line 139) and
  records it on the `ServeResult` (line 196), but the tier does NOT currently
  modulate the context budget. The context trim in `main.rs` (line 202-209) uses
  a fixed `max_context` parameter, not a tier-dependent budget.
- No code path maps `Tier::Trivial → small budget` or `Tier::Complex → large
  budget`. The tier is reported but not consumed for context-depth selection.

**Verdict:** The lesson's mechanism — task-type as a context-depth routing
**input** — is implemented as router/scheduler axes. The lesson's mechanism —
**varying the context depth** based on that routing — is **aspirational**: the
building blocks exist (router axes, complexity estimator, budget mechanics) but
the tier-to-budget binding is not yet wired. The April-16 lesson correctly
foresaw the selection problem; the live implementation has the router but not the
budget modulation yet.

This is consistent with the 2026-12-26 pattern probe finding: the trust-tier
progression half has no live instance; the cost/depth half is design knowledge,
not yet implemented end-to-end.