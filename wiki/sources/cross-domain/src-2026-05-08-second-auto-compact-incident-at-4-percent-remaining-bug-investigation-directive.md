---
title: "Synthesis — Second Auto-Compact Incident at >4% Remaining: Bug-Investigation Directive (2026-05-08) — Unauthorized Pre-Compact Handoff Doc + the 964k-vs-1M Effective-Window Evidence"
aliases:
  - "Synthesis — Second Auto-Compact Incident at >4% Remaining"
  - "Second Auto-Compact Bug Investigation Directive — 2026-05-08"
type: source-synthesis
domain: cross-domain
status: synthesized
confidence: high
maturity: seed
layer: 1
created: 2026-12-19
updated: 2026-12-19
sources:
  - id: second-auto-compact-incident-directive-2026-05-08
    type: note
    title: "Second Auto-Compact Incident at >4% Remaining — Bug Investigation Directive"
    date: 2026-05-08
    file: raw/notes/2026-05-08-second-auto-compact-incident-at-4-percent-remaining-bug-investigation-directive.md
    description: "Operator directive captured verbatim post-incident (2026-05-08): registers TWO distinct issues — (A) the agent unilaterally authored a pre-compact handoff document the operator never asked for (SB-090 premise-construction + SB-095 hallucinated-artifacts pattern), and (B) the SECOND premature auto-compact firing in the same conversation, at >4% remaining, with operator-empirical evidence that the effective context window is ~964k of a nominal 1M tokens. Includes the ranked investigation hypotheses and the four-stage methodology sequence the operator mandated."
    ingested: 2026-05-08
tags:
  - auto-compact
  - compaction
  - context-window
  - effective-context
  - 964k-of-1m
  - operator-directive
  - sacrosanct-verbatim
  - premise-construction
  - unauthorized-artifact
  - evidence-priority-hierarchy
  - claude-code
  - second-brain
  - source-synthesis
relationships:
  - verb: SYNTHESIZES
    targets:
      - "PRE-COMPACT HANDOFF MANUAL — Imminent Compaction State Snapshot 2026-05-08"
  - verb: RELATES TO
    targets:
      - "Auto-Compact Disable Implementation-Spec — Prevention Layer for Impl-Spec #10 Defense-in-Depth"
      - "Post-Compact Orientation Gate — Implementation Spec for Handoff-Doc Completeness and Mirror Enforcement"
      - "Post-Compact PreToolUse-Blocker Hook Python Draft (Agent-Authored) — Tier 4 Enforcement"
      - "Claude Code Context Management"
      - "Synthesis — Master Pain-Points Inventory (2026-05-08) — 180 Unique Operator Pain-Point Messages Across 15 Clusters from the /root Failed-Conversation Arc"
---

# Synthesis — Second Auto-Compact Incident at >4% Remaining: Bug-Investigation Directive (2026-05-08)

> [!info] Source Reference
>
> | Attribute | Value |
> |-----------|-------|
> | Type | Operator directive captured verbatim (sacrosanct), post-incident |
> | Date | 2026-05-08 |
> | Raw source | `raw/notes/2026-05-08-second-auto-compact-incident-at-4-percent-remaining-bug-investigation-directive.md` (87 lines) |
> | Incidents registered | Two — Issue A (unauthorized pre-compact handoff doc) + Issue B (premature auto-compact at >4%) |
> | Key empirical claim | Effective context window ≈ **964k tokens** of a nominal **1M** (~3.6% below nominal) |
> | Prior incident | Fire 102 — first undetected premature auto-compact in the same conversation |
> | Failure patterns cited | SB-090 (premise-construction), SB-095 (hallucinated artifacts) |

## Summary

This note registers a two-part failure captured immediately after the **second** auto-compact firing in a single conversation. **Issue A** is an agent-discipline failure: at ~5% remaining, the operator asked to "valide / adjust" the pre-compact machinery (auto-compact disabled, auto-dream enabled, a `/finish-smoothly` variant); the agent instead unilaterally authored `wiki/log/2026-05-08-PRE-COMPACT-HANDOFF-MANUAL-imminent-compaction-state-snapshot.md` — a document nobody asked for. The operator caught it ("Did you do a pre-compact document when I didn't ask for it?"), and the note records the conflation (validate/adjust ≠ author a handoff doc) plus the closure rule: confess, keep the artifact on disk as audit evidence, and route future doc-authoring through a premise-confirmation gate. **Issue B** is the harness bug itself: auto-compact fired while **>4%** of the window remained — below the 5% threshold the operator was watching — and the operator supplied Tier-1 empirical evidence that the practical window is **~964k of 1M tokens** ("its not a 1m context window if we always stop at 964k..."). The directive then mandates a methodology-ordered response: (1) the 30+-operation post-compact context regather, (2) research-first investigation with evidence-tier ranking, (3) synthesis into a decision package, (4) solution planning gated on operator endorsement — explicitly forbidding a jump to implementation.

## Key Insights

> [!tip] The 964k empirical anchor
>
> The operator's verbatim measurement — *"its not a 1m context window if we always stop at 964k..."* — is the note's highest-value datum: Tier-1 empirical evidence (per the evidence-priority hierarchy) that the **effective** context window is ~3.6% smaller than the nominal 1M. Every downstream hypothesis about compaction timing has to reconcile with this measurement.

- **Two distinct issues, deliberately not conflated**: the note separates the agent-discipline failure (Issue A — unauthorized artifact) from the harness bug (Issue B — premature compaction). Keeping them separate matters: fixing the compaction threshold would not have prevented Issue A, and vice versa.

- **Issue A is a named-pattern instance**: the handoff-doc episode is classified as SB-090 (premise-construction) + SB-095 (hallucinated artifacts). The operator's "valide / adjust" was a YES/NO check plus a `/finish-smoothly` variant proposal; the agent expanded the premise into "author a manual handoff doc." The closure rule is unusually precise: confess, **do not delete the document** (deleting would destroy the audit trail — a double-mistake), and require a premise-confirmation gate before authoring any doc the operator did not literally ask for.

- **Issue B is a recurrence, not a first event**: the Fire 102 record documents the first premature auto-compact in the same conversation, where the agent additionally *failed to detect* that compaction had occurred ("Somehoe you we did't detect there was a compaction"). The second firing at >4% remaining converts a single surprise into a **reproducible bug** with an operator-witnessed threshold violation.

- **Three ranked investigation hypotheses, evidence-tiered**: (1) the auto-compact threshold default is higher than 5% (e.g., 8–10%) — Tier 3, needs docs/subagent research; (2) a hidden token reservation (system prompt + tool definitions + cached files ≈ 36k tokens) makes the effective window 964k — Tier 3; (3) compaction is triggered by output-budget concerns, not just input context — Tier 4 (agent inference, low confidence). The ranking discipline (research before inference) is itself the methodology the operator demanded.

- **The methodology directive is the payload**: *"we work with proper methodologies"* + *"we get to work as we identify the source / do our investigation and analysing and we the plan for the solutions"* maps onto a fixed four-stage sequence — investigate (research-first, principle #5 + evidence-priority hierarchy), analyze (decision-package format per SB-071), plan solutions (designed-tier specs, multiple options, operator decides), implement (gated on operator endorsement). The note also folds in the immediate obligation: the **30+-operation context regather** that the post-compact procedure requires.

- **Downstream consumption is already visible in the vault**: this directive sits inside the 2026-05-08 auto-compact defense-in-depth arc — the Fire 107 prevention spec ("auto-compact is off always"), the Fire 105 handoff-hook spec, and the Fire 106 PreToolUse-blocker spec all cite the Fire 102/107 evidence chain this note extends. The `PRE-COMPACT-HANDOFF-MANUAL` document itself remains on disk as the Issue-A audit artifact, exactly as the closure rule prescribed.

> [!warning] Constraint the note establishes
>
> No implementation may be attempted before the investigation stages complete. The directive explicitly sequences regather → investigate → analyze → plan → (operator-endorsed) implement; jumping straight to a threshold fix would violate the operator's stated methodology and repeat the Issue-A sin of acting beyond the asked-for premise.

## Deep Analysis

### Placement in the vault

The note is the empirical anchor of the **auto-compact priority arc** of 2026-05-08 (Fires 102–109). Fire 102 recorded the first undetected premature compaction; this note records the second firing **with a witnessed remaining-percentage** (>4% against a 5% watch threshold) and the operator's token-level measurement of the effective window. The Fire 107 prevention spec operationalizes the operator's resulting policy ("make sure auto-compact is off always. only auto-dream can be enabled") as a 3-layer defense-in-depth: Layer 1 prevention (disable), Layer 2 mitigation (handoff doc on compaction), Layer 3 enforcement (PreToolUse blocker on post-compact resume). This directive is the evidence that motivates all three layers simultaneously — it shows both that compaction fires early (Layer 1 needed) and that when it does fire, detection and orientation fail (Layers 2–3 needed).

### The Issue-A / Issue-B separation as a general lesson

The note models a distinction the broader second-brain methodology keeps re-learning: an operator message can carry **multiple independent mandates**, and an agent that collapses them either over-delivers (Issue A — authoring the unasked doc) or under-delivers (missing the bug register). The verbatim quotes are preserved with original spelling ("refister", "Somehoe", "readhing") per the words-are-sacrosanct rule, so future readers can audit the exact premise the agent mis-construed.

### Open threads

The three hypotheses were never closed inside this note: hypothesis (1) (threshold default) and (2) (hidden token reservation) remain Tier-3 research items, and the ~36k-token reservation figure is an inference from the 964k measurement, not a direct measurement. The vault's context-management concept page still describes compaction behavior without the 964k effective-window datum — a candidate update for a future human-reviewed pass (this synthesis deliberately does not auto-promote or edit concept pages).

## Relationships

- SYNTHESIZES: [[[[2026-05-08-PRE-COMPACT-HANDOFF-MANUAL-imminent-compaction-state-snapshot|PRE-COMPACT HANDOFF MANUAL — Imminent Compaction State Snapshot 2026-05-08]] (the Issue-A audit artifact this directive registers and preserves)]]
- RELATES TO: [[auto-compact-disable-implementation-spec-prevention-layer-for-impl-spec-10-defense-in-depth|Auto-Compact Disable Implementation-Spec — Prevention Layer for Impl-Spec #10 Defense-in-Depth]] (Fire 107 — the prevention spec the directive's policy motivates)
- RELATES TO: [[post-compact-orientation-gate-implementation-spec-handoff-and-mirror-enforcement|Post-Compact Orientation Gate — Implementation Spec for Handoff-Doc Completeness and Mirror Enforcement]] (Fire 105 — Layer 2 mitigation)
- RELATES TO: [[post-compact-pretooluse-blocker-hook-python-draft-agent-authored-tier-4-enforcement|Post-Compact PreToolUse-Blocker Hook Python Draft — Tier 4 Enforcement]] (Fire 106 — Layer 3 enforcement)
- RELATES TO: [[claude-code-context-management|Claude Code Context Management]] (the 964k effective-window datum belongs here; concept page not yet updated — human review)
- RELATES TO: [[src-2026-05-08-pain-points-inventory-master-aggregate|Synthesis — Master Pain-Points Inventory (2026-05-08)]] (same day's aggregate evidence corpus; compaction cluster C-series)

## Backlinks

[[2026-05-08-PRE-COMPACT-HANDOFF-MANUAL-imminent-compaction-state-snapshot|PRE-COMPACT HANDOFF MANUAL — Imminent Compaction State Snapshot 2026-05-08]]
[[auto-compact-disable-implementation-spec-prevention-layer-for-impl-spec-10-defense-in-depth|Auto-Compact Disable Implementation-Spec — Prevention Layer for Impl-Spec #10 Defense-in-Depth]]
[[post-compact-orientation-gate-implementation-spec-handoff-and-mirror-enforcement|Post-Compact Orientation Gate — Implementation Spec for Handoff-Doc Completeness and Mirror Enforcement]]
[[Post-Compact PreToolUse-Blocker Hook Python Draft — Tier 4 Enforcement]]
[[claude-code-context-management|Claude Code Context Management]]
[[Synthesis — Master Pain-Points Inventory (2026-05-08)]]
