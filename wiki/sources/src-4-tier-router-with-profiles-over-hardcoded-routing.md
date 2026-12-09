---
title: "Synthesis: 4-tier router with configurable profiles over hardcoded routing"
type: source-synthesis
domain: backend-ai-platform-python
status: synthesized
confidence: high
maturity: seed
created: 2026-04-18
updated: 2026-12-04
sources:
  - id: aicp-router
    type: file
    url: "https://github.com/cyberpunk042/aicp/blob/main/aicp/core/router.py"
  - id: aicp-profiles
    type: file
    url: "https://github.com/cyberpunk042/aicp/tree/main/config/profiles"
  - id: aicp-circuit-breaker
    type: file
    url: "https://github.com/cyberpunk042/aicp/blob/main/aicp/core/circuit_breaker.py"
  - id: profile-tests
    type: file
    url: "https://github.com/cyberpunk042/aicp/blob/main/tests/test_profiles.py"
tags:
  - decision
  - router
  - profiles
  - architecture
  - aicp
  - backend-ai-platform-python
  - local-first
  - transferable
  - pattern
---

# Synthesis: 4-tier router with configurable profiles over hardcoded routing

## Summary

AICP routes inference requests through a 4-tier escalation chain (local LocalAI → fleet peer → OpenRouter free tier → Claude) with confidence-scoring at each tier and auto-escalation when quality scores fall below threshold. The chain order, complexity thresholds, escalation cutoff, and per-mode cloud overrides are all driven by named **configuration profiles** (9 shipped) rather than hardcoded in the router. A single `make profile-use PROFILE=<name>` switch coordinates backends, router thresholds, RAG depth, budget, cache, timeouts, circuit breaker config, and Docker envs. This is the right design because it lets the same router serve heartbeat duty ($0 target), production fleet operation, and architecture review without code changes.

> [!info] Source Reference
> | Attribute | Value |
> |-----------|-------|
> | Source | 4-tier router with configurable profiles over hardcoded routing |
> | Type | decision record |
> | Author | aicp |
> | Date | 2026-04-18 |
> | Key claim | Profile-driven routing configuration enables variable tier order and thresholds per operational mode without code changes |

## Key Insights

> [!abstract] Router must be stateful and profile-tuned
> The router is not a simple dispatcher — it maintains per-backend state (circuit breaker: CLOSED → OPEN → HALF_OPEN) and needs configuration per profile (failure_threshold, recovery_timeout). Aggressive `reliable` profile uses threshold=2 (open after 2 failures); permissive `default` uses higher threshold. Hardcoding either choice breaks the other operational modes.

- **9 profiles in production use** (default, fast, offline, thorough, code-review, fleet-light, reliable, dual-gpu, benchmark) — each tested against 49 profile tests in [tests/test_profiles.py](https://github.com/cyberpunk042/aicp/blob/main/tests/test_profiles.py) covering load order, inheritance via `extends:`, deep merge, circular detection.

- **Docker context size and parallel slots are profile-coupled** — Long-context profiles (`thorough`) want `CONTEXT_SIZE=32768 / LLAMACPP_PARALLEL=1`; latency-sensitive profiles (`fast`) want `CONTEXT_SIZE=8192 / LLAMACPP_PARALLEL=4`. The profile must write `.env` AND restart the container, not just tune the router.

- **Per-mode cloud overrides** (`force_cloud_modes: [edit, act]`) implement the "Edit/Act modes use Claude" rule from CLAUDE.md Three Permission Modes. Profile-driven means the rule is configurable per deployment (a research instance can disable Edit/Act forcing; a production instance can enforce it).

> [!tip] 4-tier escalation chain enables both $0 target and reliability
> Tier order: local LocalAI → fleet peer → OpenRouter free tier → Claude. This chain serves multiple purposes:
> - **Heartbeat duty** (`fleet-light` profile): local → fleet only, $0 target
> - **Quick interactive responses** (`fast` profile): local → OpenRouter
> - **Balanced everyday use** (`default` profile): full chain for quality
> - **Architecture review** (`thorough` profile): long context, deep RAG
> - **Production fleet** (`reliable` profile): full chain + breaker threshold=2 + DLQ retries=5
> - **Benchmark mode** (`benchmark` profile): local only, temp=0, seed=42 (no escalation)

> [!warning] Hardcoded routing cannot serve both heartbeat and audit modes
> One hardcoded threshold cannot serve both — heartbeat profile wants `[0.5, 0.9]` (push everything to local), audit profile wants `[0.1, 0.3]` (escalate aggressively). Hardcoded thresholds force every operator to fork the router.

## Deep Analysis

### Alternatives Considered (and Rejected)

**Alternative 1: Hardcoded routing (single tier order, fixed thresholds)**  
Hardcode `local → openrouter → claude` in the router with constant complexity thresholds (e.g., `[0.3, 0.6]`). No profiles, no per-mode overrides.

> [!warning] Rejected: AICP's mission spans heartbeat duty (1B-class local model is enough, $0 target) AND architecture review (Opus required, no compromise). One hardcoded threshold cannot serve both.

**Alternative 2: Per-request explicit backend (no scoring, no escalation)**  
Caller specifies `backend=local` or `backend=claude` per request. Router becomes a thin dispatcher.

> [!warning] Rejected: Pushes routing decisions to every caller. Fleet agents calling AICP would need to score complexity themselves, defeating the purpose of a centralized router.

**Alternative 3: Two-tier (local-or-cloud) without intermediate fallback**  
Router has only `local` and `claude`. No fleet peer tier, no OpenRouter free tier.

> [!warning] Rejected: Fleet peer tier (LocalAI cluster ↔ cluster) is the path to Stage 4 reliability — a single LocalAI failure shouldn't immediately escalate to paid Claude. OpenRouter free tier gives a free cloud fallback.

**Alternative 4: Single profile with runtime CLI flags only**  
Keep one default profile and let CLI flags (`--no-cloud`, `--max-tokens`, `--temperature`) override at request time.

> [!warning] Rejected: Profiles coordinate ~10 settings (backends, router, RAG, budget, cache, timeouts, circuit_breaker, warmup, dlq, metrics, reports, docker). Asking callers to pass 10 flags per request is unusable.

### Evidence Backed Rationale

1. **5-stage LocalAI Independence mission requires variable routing per stage** — Stage 1 needs heartbeat-friendly thresholds, Stage 5 needs `force_cloud_modes: []`. One hardcoded set cannot serve all five stages.

2. **Profile system is operational, not theoretical** — 9 YAML files in `config/profiles/` tested against 49 profile tests.

3. **Circuit breaker at per-backend level** means the router is stateful — needs config per profile.

4. **Docker context size and parallel slots are profile-coupled** — profile must write `.env` AND restart container.

5. **Per-mode cloud overrides implement CLAUDE.md rules** — configurable per deployment.

### Reversibility

**Easy** — `make profile-use PROFILE=<name>` switches behavior with one command. To remove a profile: delete the YAML, no code change.

**Non-reversible aspect**: Profile names in operational tooling (Makefile, .env, docker-compose) reference profile filenames. Renaming `default` to something else breaks scripts.

## Open Questions

- Has this profile-driven routing pattern been benchmarked against alternative routing strategies in real fleet scenarios? (Requires: empirical testing or external research)

- How does the profile system interact with the wiki's own 5-stage methodology? Are they isomorphic or complementary?

## Relationships

- RELATES TO: [[model-local-ai]] (second brain — Local AI $0 Target model)

## Backlinks

[[model-local-ai|model-local-ai]]
