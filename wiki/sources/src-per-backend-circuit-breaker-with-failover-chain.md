---
title: Per-Backend Three-State Circuit Breaker with Failover-Chain Integration
type: source-synthesis
domain: backend-ai-platform-python
layer: 5
status: synthesized
confidence: high
maturity: seed
created: 2026-12-17
updated: 2026-12-17
sources:
- id: src-per-backend-circuit-breaker-with-failover-chain
  file: raw/articles/from-aicp/patterns/01_drafts/per-backend-circuit-breaker-with-failover-chain.md
  type: raw
  description: AICP pattern synthesis source
tags:
- pattern
- reliability
- circuit-breaker
- failover
- backend
- state-machine
- aicp
- backend-ai-platform-python
- transferable
---

# Per-Backend Three-State Circuit Breaker with Failover-Chain Integration

## Summary

When a system orchestrates multiple interchangeable backends behind a failover chain (try local → fleet → cloud → escalation), the failure mode that ruins reliability isn't *individual* backend failure — it's **repeated synchronous waits on a known-bad backend** that block the failover chain from triggering. AICP's circuit breaker pattern solves this with a per-backend three-state machine (`CLOSED → OPEN → HALF_OPEN`) wired so that backend failures **count** toward a threshold (default 3 consecutive), tripping OPEN; OPEN state raises a specific `CircuitBreakerOpen` exception that the controller catches **alongside** generic exceptions, immediately advancing to the next failover backend; OPEN auto-transitions to HALF_OPEN after `recovery_timeout` (default 30s); HALF_OPEN allows ONE probe request through, and the probe's success/failure decides whether to close the breaker (recovered) or re-open it (still bad). The pattern's two non-obvious correctness properties: (a) the breaker raises a **distinct exception type** but is caught by the **same except clause** as generic failures — this is intentional, because the failover chain doesn't need to know whether the backend was slow-failing or fast-failing, only that it failed; (b) the breaker is **per-backend**, not per-controller — meaning a tripped local breaker doesn't affect the cloud breaker, so failover to a healthy backend works even when one is fully out.

## Ingested source

[[raw/articles/from-aicp/patterns/01_drafts/per-backend-circuit-breaker-with-failover-chain.md]]

## Synthesis notes

This page synthesizes the AICP pattern document on per-backend circuit breakers. Key synthesis points:

- **State machine** (`CLOSED/OPEN/HALF_OPEN`) tracks per-backend health; OPEN avoids synchronous-wait failure mode; HALF_OPEN avoids permanent abandonment.
- **Per-backend isolation** preserves failover correctness when individual backends are unhealthy.
- **Profile-tunable thresholds** let operators dial reliability vs permissiveness per workload.
- **Three-layer reliability** composition (breaker + failover + DLQ) covers the full failure spectrum.

## Key Insights

- **State machine** (`CLOSED/OPEN/HALF_OPEN`) tracks per-backend health; OPEN avoids synchronous-wait failure mode; HALF_OPEN avoids permanent abandonment
- **Per-backend isolation** preserves failover correctness when individual backends are unhealthy
- **Profile-tunable thresholds** let operators dial reliability vs permissiveness per workload
- **Three-layer reliability** composition (breaker + failover + DLQ) covers the full failure spectrum

## Relationships


## See also

- [[src-localai-over-ollama-vllm-for-multi-model-orchestration.md]]
- [[src-4-tier-router-with-profiles-over-hardcoded-routing.md]]
- [[src-skills-as-primary-extension-pattern.md]]
- [[src-profile-as-coordination-bundle.md]]
- [[src-single-active-backend-with-lru-eviction.md]]
- [[src-three-permission-modes-think-edit-act.md]]
- [[src-aicp-active-state-mechanism-for-hooks.md]]
- [[src-asymmetric-kv-cache-quantization-q4-keys-q2-values.md]]
- [[src-pretooluse-hooks-layered-approach.md]]
- [[src-qwen3-8b-as-main-reasoning-model.md]]
- [[src-per-day-jsonl-dlq-with-retry-budget.md]]
