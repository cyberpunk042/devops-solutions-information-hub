---
title: "Synthesis — AICP Decision: 4-Tier Router with Configurable Profiles over Hardcoded Routing (2026-04-18)"
aliases:
  - "Synthesis — AICP 4-Tier Router + Profile-Driven Routing"
type: source-synthesis
domain: ai-infrastructure
status: synthesized
confidence: high
maturity: seed
created: 2026-12-20
updated: 2026-12-20
sources:
  - id: aicp-4tier-router-decision-draft
    type: article
    file: raw/articles/from-aicp/decisions/01_drafts/4-tier-router-with-profiles-over-hardcoded-routing.md
    title: "Decision: 4-tier router with configurable profiles over hardcoded routing (AICP contribution draft, 2026-04-18)"
    description: "AICP's 148-line contribution decision spec for its inference router: a 4-tier escalation chain (local LocalAI → fleet peer → OpenRouter free tier → Claude) with confidence-scoring at each tier and auto-escalation when quality scores fall below threshold (default score < 0.25 → retry on next tier). Chain order, complexity thresholds, escalation cutoff, and per-mode cloud overrides (force_cloud_modes: [edit, act]) are all driven by named configuration profiles — 9 shipped (default, fast, offline, thorough, code-review, fleet-light, reliable, dual-gpu, benchmark) — rather than hardcoded in the router. A single `make profile-use PROFILE=<name>` switch coordinates backends + router thresholds + RAG depth + budget + cache + timeouts + circuit breaker + Docker envs. Four rejected alternatives are argued in detail: hardcoded routing, per-request explicit backend, two-tier without intermediate fallback, and single-profile-with-CLI-flags."
    author: AICP (contributed_by aicp, from ~/devops-expert-local-ai)
    ingested: 2026-04-19
tags:
  - aicp
  - inference-routing
  - router
  - profiles
  - local-inference
  - localai
  - failover
  - architecture
  - decision
  - source-synthesis
relationships:
  - verb: SYNTHESIZES
    targets:
      - "[[4-tier-router-with-profiles-over-hardcoded-routing|AICP Decision: 4-Tier Router with Configurable Profiles]]"
  - verb: BUILDS ON
    targets:
      - "[[profile-as-coordination-bundle|Profile as Coordination Bundle]]"
  - verb: RELATES TO
    targets:
      - "[[src-aicp-reliability-stack-patterns-circuit-breaker-dlq-2026-04-19|Synthesis — AICP Reliability Stack Patterns: Circuit Breaker, Failover Chain, and DLQ (2026-04-19)]]"
      - "[[src-aicp-profile-as-coordination-bundle-2026-04-18|Synthesis — AICP Pattern: Profile as Coordination Bundle (2026-04-18)]]"
      - "[[src-devops-expert-local-ai-claude|Synthesis — AICP CLAUDE.md (devops-expert-local-ai)]]"
---

# Synthesis — AICP Decision: 4-Tier Router with Configurable Profiles over Hardcoded Routing

## Summary

This raw contribution draft (staged in `raw/articles/from-aicp/decisions/01_drafts/` on 2026-04-18/19, contributed by AICP from the `~/devops-expert-local-ai` project) specifies the routing architecture at the center of AICP's LocalAI-independence mission: inference requests escalate through a **4-tier chain** — local LocalAI → fleet peer → OpenRouter free tier → Claude — with **confidence-scoring at each tier** and **auto-escalation** when the produced quality score falls below a threshold (default `score < 0.25` → auto-retry on the next tier). The decision's central claim is that the chain order, the complexity thresholds, the escalation cutoff, and the per-mode cloud overrides must NOT be hardcoded: they are all driven by **named configuration profiles** (9 shipped: default, fast, offline, thorough, code-review, fleet-light, reliable, dual-gpu, benchmark), and a single `make profile-use PROFILE=<name>` switch coordinates backends, router thresholds, RAG depth, budget, cache, timeouts, circuit-breaker config, warmup, DLQ, metrics, reports, and Docker envs in one atomic operation. The router (`aicp/core/router.py`) reads thresholds from the active profile **at request time**; adding a profile is a YAML file, adding a tier is a code change with backwards-compatible defaults.

## The routing chain

| Tier | Backend | Role in the mission |
|------|---------|---------------------|
| 1 | Local LocalAI (qwen3-8b class) | The $0 target — ~80% of operations should route here once Stage 3 is operational |
| 2 | Fleet peer (LocalAI cluster ↔ cluster) | The path to Stage 4 reliability — a single LocalAI failure should not immediately escalate to paid Claude |
| 3 | OpenRouter free tier (qwen3-8b:free) | The path to Stage 5 — free cloud fallback when local is degraded but the task doesn't warrant Claude |
| 4 | Claude | "Cannot compromise" for architecture/security review; hard-gated last resort in the post-Anthropic operating posture |

Per-profile chain examples from the draft's decision table: `offline` and `fleet-light` run local → fleet only (air-gapped / heartbeat duty, $0); `default` runs the full chain; `code-review` runs local → openrouter → claude; `thorough` runs the full chain with long context and deep RAG; `reliable` adds breaker threshold=2, warmup, DLQ retries=5, and reports every 4h; `dual-gpu` makes qwen3-30b-a3b the primary; `benchmark` is local-only with temp=0 and seed=42.

## Rejected alternatives (the transferable part)

The draft argues four rejections, each grounded in a concrete operational constraint:

1. **Hardcoded routing** (single tier order, fixed thresholds like `[0.3, 0.6]`): rejected because AICP's mission spans heartbeat duty (a 1B-class local model is enough, $0 target — profile wants thresholds `[0.5, 0.9]` pushing everything local) AND architecture review (Opus required — profile wants `[0.1, 0.3]` escalating aggressively). One hardcoded threshold cannot serve both; operators would have to fork the router.
2. **Per-request explicit backend** (caller names the backend, router is a thin dispatcher): rejected because it pushes complexity scoring onto every caller — fleet agents would have to score complexity themselves — and breaks the $0 target: without auto-escalation on quality score, callers either over-call Claude (waste) or accept low-quality local-only responses.
3. **Two-tier (local-or-cloud) without intermediate fallback**: rejected because it removes the fleet-peer tier (Stage-4 reliability) and the OpenRouter free tier (Stage-5 economics), making the chain "brittle and expensive."
4. **Single profile with runtime CLI flags only**: rejected because profiles coordinate ~10-12 settings (backends, router, RAG, budget, cache, timeouts, circuit_breaker, warmup, dlq, metrics, reports, docker) — asking callers to pass 10 flags per request is unusable — and because `make profile-use` must write `.env` so Docker containers (LocalAI) restart with matching `CONTEXT_SIZE` / `LLAMACPP_PARALLEL`; runtime flags cannot reach the container.

## Rationale highlights

- **The 5-stage LocalAI Independence mission requires variable routing per stage** — Stage 1 (functional) needs heartbeat-friendly thresholds, Stage 3 (progressive offload) needs aggressive local-first thresholds, Stage 5 (near-independence) needs `force_cloud_modes: []`. One hardcoded set cannot serve all five stages without recompiling.
- **The profile system is operationally proven, not theoretical**: 9 profiles under test in `tests/test_profiles.py` (49 tests covering load order, `extends:` inheritance, deep merge, circular detection).
- **The router is stateful** — per-backend circuit breakers (CLOSED → OPEN → HALF_OPEN) need per-profile config (`reliable` uses failure_threshold=2; `default` is more permissive). Hardcoding either choice breaks the other.
- **Docker context size and parallel slots are profile-coupled**: `thorough` wants CONTEXT_SIZE=32768 / LLAMACPP_PARALLEL=1; `fast` wants 8192 / 4. The profile must write `.env` AND restart the container.
- **Per-mode cloud overrides** (`force_cloud_modes: [edit, act]`) implement the Three Permission Modes rule that Edit/Act use Claude — configurable per deployment (research instances can disable the forcing; production can enforce it).
- **The escalation threshold is a tunable**: `benchmark` sets it to 0 (no escalation, deterministic); `reliable` sets it to 0.5 (aggressive). Hardcoding would make benchmark mode meaningless.

## Reversibility and dependencies

Rated **easy**: `make profile-use PROFILE=<name>` switches behavior with one command; removing a profile is deleting a YAML. The only non-reversible aspect is that profile *names* are referenced by operational tooling (Makefile, .env, docker-compose), so renaming `default` breaks scripts. If the design were reversed back to hardcoded routing, the profile loader/resolver/diff engine (~600 lines), the 49 profile tests, the Makefile profile targets, the 9 YAMLs, and the per-profile tuning of the reliability stack (circuit breaker, DLQ, warmup, health reports) would all become dead code — and fleet integration would lose per-agent tier selection. Extending to a 5th tier (e.g., Bedrock) is opt-in per profile via `failover_chain`.

## Key Insights

- **Separate the routing policy (chain order, thresholds, overrides) from the routing mechanism (dispatch + scoring).** The mechanism is code; the policy is config, and the config unit is the named profile.
- **Auto-escalation on a quality score is what makes local-first economically safe**: without it, local-first either degrades quality silently or over-calls paid tiers. The `benchmark` profile's threshold=0 shows the same knob doubles as a determinism switch.
- **The rejections are the lesson**: hardcoded routing fails multi-mode missions; caller-side routing fails centralization; two-tier fails reliability staging; CLI-flag-only fails cross-cutting coordination (especially Docker env coupling).
- The draft is the routing-layer companion to the reliability-stack drafts (breaker + failover + DLQ) and the [[profile-as-coordination-bundle|Profile as Coordination Bundle]] pattern draft — the three were contributed the same week and describe one coherent architecture.

## Why this matters for this vault

This decision is the canonical worked example of **profile-driven AI infrastructure** in the vault: it turns "route cheaply, escalate carefully" from a slogan into a concrete, testable configuration architecture, and it is directly relevant to this host's own inference operations (LocalAI on consumer GPUs, K2.6/Qwen-class local models, Claude as hard-gated last resort). It also connects the routing layer to the reliability layer already synthesized in this vault: the failover chain this decision defines is exactly the chain the circuit breaker short-circuits and the DLQ catches when exhausted.

## Relationships

- SYNTHESIZES: [[4-tier-router-with-profiles-over-hardcoded-routing|AICP Decision: 4-Tier Router with Configurable Profiles]] — the raw contribution draft this page synthesizes
- BUILDS ON: [[profile-as-coordination-bundle|Profile as Coordination Bundle]] — the profile mechanism the router's policy depends on (see also [[src-aicp-profile-as-coordination-bundle-2026-04-18|the companion synthesis]])
- RELATES TO: [[src-aicp-reliability-stack-patterns-circuit-breaker-dlq-2026-04-19|Synthesis — AICP Reliability Stack Patterns (2026-04-19)]] — the breaker/failover/DLQ layers that operate on this router's chain
- RELATES TO: [[src-devops-expert-local-ai-claude|Synthesis — AICP CLAUDE.md]] — the 4-tier routing table and 9 profiles as captured in AICP's identity profile

## Backlinks

[[AICP Decision: 4-Tier Router with Configurable Profiles]]
[[profile-as-coordination-bundle|Profile as Coordination Bundle]]
[[Synthesis — AICP Reliability Stack Patterns (2026-04-19)]]
[[Synthesis — AICP CLAUDE.md]]
