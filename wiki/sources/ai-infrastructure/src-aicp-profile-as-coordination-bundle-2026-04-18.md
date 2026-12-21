---
title: "Synthesis — AICP Pattern: Profile as Coordination Bundle (2026-04-18)"
aliases:
  - "Synthesis — AICP Profile Coordination-Bundle Pattern"
type: source-synthesis
domain: ai-infrastructure
status: synthesized
confidence: high
maturity: seed
created: 2026-12-20
updated: 2026-12-20
sources:
  - id: aicp-profile-coordination-bundle-draft
    type: article
    file: raw/articles/from-aicp/patterns/01_drafts/profile-as-coordination-bundle.md
    title: "Pattern: Profile as Coordination Bundle (AICP contribution draft, 2026-04-18)"
    description: "AICP's 156-line contribution pattern spec defining a profile as a single named handle that simultaneously coordinates settings across multiple subsystems whose tuning must move together: switching profile (make profile-use PROFILE=fast) changes backends, router thresholds, RAG depth, budget, cache, timeouts, circuit-breaker config, warmup, DLQ, metrics, reports, AND Docker envs in one atomic operation. Three properties define a coordination bundle: atomic switch, cross-subsystem validation (incoherent combinations rejected before runtime), and extends:-inheritance with deep merge. Four instances documented (default, reliable, dual-gpu, benchmark) plus recognition signals, when-to-apply/when-not criteria, and bundling-cost tradeoffs."
    author: AICP (contributed_by aicp, from ~/devops-expert-local-ai)
    ingested: 2026-04-19
tags:
  - aicp
  - profile
  - configuration
  - coordination
  - pattern
  - local-inference
  - source-synthesis
relationships:
  - verb: SYNTHESIZES
    targets:
      - "[[profile-as-coordination-bundle|Profile as Coordination Bundle]]"
  - verb: RELATES TO
    targets:
      - "[[src-aicp-4-tier-router-with-profiles-2026-04-18|Synthesis — AICP Decision: 4-Tier Router with Configurable Profiles (2026-04-18)]]"
      - "[[src-aicp-reliability-stack-patterns-circuit-breaker-dlq-2026-04-19|Synthesis — AICP Reliability Stack Patterns: Circuit Breaker, Failover Chain, and DLQ (2026-04-19)]]"
---

# Synthesis — AICP Pattern: Profile as Coordination Bundle

## Summary

This raw contribution draft (staged in `raw/articles/from-aicp/patterns/01_drafts/` on 2026-04-19, contributed by AICP from `~/devops-expert-local-ai`) generalizes AICP's profile system into a reusable pattern: a **profile is a single named handle that simultaneously coordinates settings across multiple subsystems whose tuning must move together**. Switching profile — `make profile-use PROFILE=fast` — changes backends, router thresholds, RAG depth, budget, cache, timeouts, circuit-breaker config, warmup config, DLQ config, metrics, reports, and Docker environment variables in **one atomic operation**. The pattern works because the bundled settings share meaning: "the fast profile" is more honest than asking the operator to tune 12 parameters consistently by hand. The implementation is a ~600-line loader/validator/resolver/diff engine (`aicp/core/profiles.py`) with 49 tests covering load order, `extends:` inheritance, deep merge, and circular detection.

## The recognition signal

The draft's core diagnostic: **a config has settings that are individually valid but whose combinations are not.** Example from the draft: `failover_chain: [local]` (offline) combined with `force_cloud_modes: [edit, act]` is incoherent — the chain says "no cloud" but the modes say "always cloud for edit/act." Each setting validates in isolation; only the combination is broken. That asymmetry is the signature of a bundle that should be coordinated at the profile level, with cross-subsystem validation rejecting incompatible combinations before they reach runtime.

A coordination bundle has three properties:

1. **Atomic switch** — one command changes all bundled settings at once; no intermediate state where some subsystems use the new setting and others don't.
2. **Validation across subsystems** — `make profile-validate` checks coherence between bundled settings.
3. **Inheritance with deep merge** — profiles `extends:` other profiles (`reliable extends default` = everything from default plus reliability-specific overrides), avoiding copy-paste across 9 profile files.

## The four documented instances

- **`default`** — balanced everyday use: qwen3-8b primary, full failover chain, thresholds `[0.3, 0.6]`, escalation `< 0.25`, RAG depth 3, breaker threshold 5, DLQ retries 3, `LLAMACPP_PARALLEL=2 CONTEXT_SIZE=16384`. The profile name carries the shared meaning.
- **`reliable`** — production fleet operation: aggregates 4 reliability subsystems (breaker threshold=2, warmup of qwen3-8b + nomic-embed, DLQ max_retries=5, health reports every 4h with ntfy). The subsystems make sense ONLY together — warmup without an aggressive breaker is wasteful; DLQ retries without a breaker pile failures against a dead backend.
- **`dual-gpu`** — 19GB VRAM MoE inference: qwen3-30b-a3b + asymmetric KV cache (q4_0 on the smaller GPU) + CONTEXT_SIZE=32768. Validation rejects the profile when only one GPU is detected — a **hardware-coupled sub-pattern**: bundle coherence depends on the host environment, not just config files.
- **`benchmark`** — deterministic evaluation: temperature=0 + seed=42 + escalation_threshold=0 + cache disabled + budget unlimited. The classic anti-coordination problem: benchmarking requires NO subsystem to make non-deterministic choices, but each subsystem has its own determinism knob; the profile bundles them into one named "benchmark mode."

## When to apply / when not

Apply when: multiple subsystems share a tuning intent; the operator-facing knob count exceeds 5; incoherent combinations exist; settings live across multiple files/formats (YAML + .env + docker-compose + Makefile); or environment-coupled overrides need `extends:` deltas instead of copy-paste.

Do NOT apply when: tuning a single subsystem (a CLI flag is simpler); the settings are genuinely orthogonal (bundling creates false coupling); the operator is an expert who wants per-setting control (bundles slow them down); or the settings change at different cadences (bundling forces one cadence).

Documented bundling costs: profile files multiply (mitigate with `extends:` and use-case naming); new settings must be added to all relevant profiles (validator + CI check); profile semantics drift over time (document intent in `description:`, surface drift via `make profile-diff`); ritualistic use without understanding (mandatory `description:` + `profile-show` rendering).

## Key Insights

- **Bundle by shared meaning, not by convenience.** The test is whether the bundle's name ("fast", "reliable", "benchmark") implies a coherent stance across every subsystem — not whether bundling is convenient.
- **Cross-subsystem validation is where the pattern earns its keep**: the incoherent-combination check (`failover_chain` vs `force_cloud_modes`, GPU presence vs `dual-gpu`) catches errors that per-file schema validation never can.
- **Hardware-coupled profiles extend the pattern into the environment layer** — a profile can be invalid because of what the host looks like, making the bundle the unit of deployment truth.
- The pattern is substrate-independent of AICP: any multi-subsystem operator system (including this host's own panel/daemon stack) can adopt the named-bundle + validate + resolve + diff + atomic-activate lifecycle.

## Why this matters for this vault

This draft is the conceptual glue of the AICP contribution cluster: the [[src-aicp-4-tier-router-with-profiles-2026-04-18|4-tier router decision]] consumes profiles as its policy mechanism, and the [[src-aicp-reliability-stack-patterns-circuit-breaker-dlq-2026-04-19|reliability-stack patterns]] expose every knob (breaker thresholds, retry budget, retry delay, warmup) as profile-tunable precisely because of this pattern. It also generalizes cleanly beyond AI inference — the recognition signal (individually valid, jointly invalid settings) is a broadly applicable configuration-design test.

## Relationships

- SYNTHESIZES: [[profile-as-coordination-bundle|Profile as Coordination Bundle]] — the raw contribution draft this page synthesizes
- RELATES TO: [[src-aicp-4-tier-router-with-profiles-2026-04-18|Synthesis — AICP Decision: 4-Tier Router with Configurable Profiles (2026-04-18)]] — the router decision this pattern underpins (the draft lists it as `derived_from`)
- RELATES TO: [[src-aicp-reliability-stack-patterns-circuit-breaker-dlq-2026-04-19|Synthesis — AICP Reliability Stack Patterns (2026-04-19)]] — every reliability knob is profile-tunable via this pattern

## Backlinks

[[profile-as-coordination-bundle|Profile as Coordination Bundle]]
[[Synthesis — AICP Decision: 4-Tier Router with Configurable Profiles (2026-04-18)]]
[[Synthesis — AICP Reliability Stack Patterns (2026-04-19)]]
