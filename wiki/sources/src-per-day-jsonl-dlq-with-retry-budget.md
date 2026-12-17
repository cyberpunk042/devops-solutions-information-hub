---
title: Per-Day JSONL Dead-Letter Queue with Retry Budget and Status Tracking
type: source-synthesis
domain: backend-ai-platform-python
layer: 5
status: synthesized
confidence: high
maturity: seed
created: 2026-12-17
updated: 2026-12-17
sources:
- id: src-per-day-jsonl-dlq-with-retry-budget
  file: raw/articles/from-aicp/patterns/01_drafts/per-day-jsonl-dlq-with-retry-budget.md
  type: raw
  description: AICP pattern synthesis source
tags:
- pattern
- reliability
- dlq
- dead-letter-queue
- persistence
- retry
- jsonl
- aicp
- backend-ai-platform-python
- transferable
---

# Per-Day JSONL Dead-Letter Queue with Retry Budget and Status Tracking

## Summary

When a layered reliability stack (per-backend circuit breakers → failover chain → final fallback) can still fail end-to-end — because every backend in the chain is unavailable, or the failure is structurally irrecoverable in the moment (network partition, all credentials expired, throttle ceiling hit) — the workload that triggered the cascade is **about to be lost** unless something captures it. AICP's pattern: **append a JSONL line per failed task to `~/.aicp/dlq/<UTC-date>.jsonl`** with full reconstruction context (prompt, mode, backend, project_path, error string, failover_chain that was attempted, retry_count starting at 0, status="pending", timestamp). One file per UTC date (auto-rotation, matches the existing history pattern), append-only writes (no locks needed for single-writer single-process), per-line independent JSON (corrupt lines don't poison the file).

## Ingested source

[[raw/articles/from-aicp/patterns/01_drafts/per-day-jsonl-dlq-with-retry-budget.md]]

## Synthesis notes

This page synthesizes the AICP pattern document on per-day JSONL DLQ. Key synthesis points:

- **Per-day file** (`~/.aicp/dlq/<UTC-date>.jsonl`) — storage with implicit rotation, no rotation daemon needed.
- **Append-only JSONL** — concurrency-safe for single-writer; corrupt line doesn't poison file.
- **Retry-delay filter** — prevents tight-loop retry on transient failures (default 300s = 5min).
- **Retry budget capped** at `max_retries` (default 3, profile-tunable to 5+) — prevents infinite reprocessing.

## Key Insights

- **Per-day file** (`~/.aicp/dlq/<UTC-date>.jsonl`) — storage with implicit rotation, no rotation daemon needed
- **Append-only JSONL** — concurrency-safe for single-writer; corrupt line doesn't poison file
- **Retry-delay filter** — prevents tight-loop retry on transient failures (default 300s = 5min)
- **Retry budget capped** at `max_retries` (default 3, profile-tunable to 5+) — prevents infinite reprocessing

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
- [[src-per-backend-circuit-breaker-with-failover-chain.md]]
