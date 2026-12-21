---
title: "Synthesis — AICP Reliability Stack Patterns: Circuit Breaker, Failover Chain, and Dead-Letter Queue (2026-04-19)"
aliases:
  - "Synthesis — AICP Circuit Breaker + Failover + DLQ Patterns"
  - "Synthesis — AICP Three-Layer Reliability Stack"
type: source-synthesis
domain: ai-infrastructure
status: synthesized
confidence: high
maturity: seed
layer: 1
created: 2026-12-20
updated: 2026-12-20
sources:
  - id: aicp-circuit-breaker-pattern-draft
    type: article
    file: raw/articles/from-aicp/patterns/01_drafts/per-backend-circuit-breaker-with-failover-chain.md
    title: "Per-Backend Three-State Circuit Breaker with Failover-Chain Integration (AICP contribution draft, 2026-04-19)"
    description: "AICP's 227-line contribution spec for a per-backend three-state circuit breaker (CLOSED → OPEN → HALF_OPEN) wired into the failover chain: build_breakers() per backend at controller init, CircuitBreakerOpen caught alongside generic Exception so failover triggers in microseconds instead of after full backend-call timeouts, half_open_max=1 as the thundering-herd guard, profile-tunable thresholds (reliable profile: failure_threshold=2, recovery_timeout=20s vs defaults 3/30s). Only ONE auto-transition (OPEN → HALF_OPEN by elapsed time) — the breaker acts solely when called."
    author: AICP (contributed_by aicp, from ~/devops-expert-local-ai)
    ingested: 2026-04-19
  - id: aicp-dlq-pattern-draft
    type: article
    file: raw/articles/from-aicp/patterns/01_drafts/per-day-jsonl-dlq-with-retry-budget.md
    title: "Per-Day JSONL Dead-Letter Queue with Retry Budget and Status Tracking (AICP contribution draft, 2026-04-19)"
    description: "AICP's 236-line contribution spec for the third reliability layer: when the breaker + failover chain are exhausted, the failed task is appended as one JSON line to ~/.aicp/dlq/<UTC-date>.jsonl with full reconstruction context (prompt, mode, backend, project_path, error, failover_chain, retry_count, status). Enqueue happens AFTER failover exhaustion and inside an except clause so DLQ failures never mask the original error; per-line independent JSON survives partial corruption; retry_pending() filters on status, retry budget (default 3, reliable profile 5), and retry_delay_seconds (default 300s); bounded at max_entries=1000 with _prune_oldest evicting the oldest half; two invocation surfaces (CLI aicp --retry-dlq + MCP dlq_status tool) share one store."
    author: AICP (contributed_by aicp, from ~/devops-expert-local-ai)
    ingested: 2026-04-19
tags:
  - aicp
  - reliability
  - circuit-breaker
  - failover
  - dead-letter-queue
  - dlq
  - retry
  - jsonl
  - local-inference
  - inference-routing
  - profile-tunable
  - source-synthesis
relationships:
  - verb: SYNTHESIZES
    targets:
      - "[[per-backend-circuit-breaker-with-failover-chain|Per-Backend Circuit Breaker with Failover Chain]]"
      - "[[per-day-jsonl-dlq-with-retry-budget|Per-Day JSONL Dead-Letter Queue with Retry Budget]]"
      - "[[profile-as-coordination-bundle|Profile as Coordination Bundle]]"
  - verb: RELATES TO
    targets:
      - "[[src-devops-expert-local-ai-claude|Synthesis — DevOps Expert Local AI CLAUDE.md]]"
      - "[[src-aicp-postmortem-2026-04-24-k26-local-wrong-path|Synthesis — AICP Postmortem 2026-04-24: Local K2.6 Failed Twice on the Wrong Path]]"
  - verb: INFORMS
    targets:
      - "[[single-active-backend-with-lru-eviction|Single Active Backend with LRU Eviction]]"
---

# Synthesis — AICP Reliability Stack Patterns: Circuit Breaker, Failover Chain, and Dead-Letter Queue

## Summary

These two raw contribution drafts (staged in `raw/articles/from-aicp/patterns/01_drafts/` on 2026-04-19, contributed by AICP from the `~/devops-expert-local-ai` project) specify the **first two of the three layers** of AICP's production reliability stack for multi-backend AI inference: a **per-backend three-state circuit breaker** integrated with a four-backend failover chain (local LocalAI → fleet peer → OpenRouter free tier → Claude), and a **per-day JSONL dead-letter queue** with retry budget and status tracking that captures workloads when the whole chain is exhausted. Read together they show one design philosophy applied at two altitudes: *fail fast per backend so failover triggers in milliseconds; persist durably (without external dependencies) when even the failover chain fails; keep every knob profile-tunable so the same code serves permissive default duty and aggressive production duty.* The drafts are unusually explicit about rejected alternatives (global breaker, two-state breaker, sliding-window rate breaker, SQLite DLQ, single growing file, in-memory ring buffer, Redis/Kafka queues) — each rejection traces to a concrete operational constraint of a single-process, single-operator, no-daemon system.

## The three-layer stack

The two patterns are designed to compose in `aicp/core/controller.py` (lines ~432–499) into one sequential path:

1. **Circuit breaker (fast-fail per backend).** Each backend gets its own breaker instance built once at controller init via `build_breakers()`. `backend.execute()` is wrapped in `breaker.call()`. On failure, the controller catches `CircuitBreakerOpen` **in the same except clause** as generic `Exception` — the failover handler deliberately does not branch on failure type. A tripped local breaker therefore short-circuits the timeout wait and the failover chain advances immediately.
2. **Failover chain (cross-backend recovery).** The controller walks the configured chain, skipping backends whose breakers are open, until one succeeds.
3. **DLQ (durable persistence on total failure).** When every backend fails, `dlq.enqueue()` writes the task to `~/.aicp/dlq/<UTC-date>.jsonl` *inside* the except clause, before re-raising the original error. DLQ persistence failure is swallowed (`except Exception: pass`) so it can never mask the real failure.

Each layer covers a different failure scope — repeated failure of one backend, per-request backend unavailability, whole-chain exhaustion — and the drafts argue the layers stack additively: removing any one leaves a known failure mode uncovered.

## Layer 1: per-backend three-state circuit breaker

**State machine:** CLOSED (calls flow, consecutive failures counted) → OPEN after `failure_threshold` consecutive failures (default 3) → HALF_OPEN after `recovery_timeout` (default 30s) → one probe request (`half_open_max=1`) decides CLOSED (recovered) or OPEN (still bad).

Non-obvious correctness properties the draft argues from evidence:

- **Per-backend isolation, not global.** `build_breakers()` returns one breaker per backend name; a failing cloud backend never trips the healthy local breaker. A single global breaker would couple independent failure domains and defeat the failover chain.
- **Exactly one auto-transition (OPEN → HALF_OPEN, by elapsed time).** All other transitions require a request to flow through. The breaker runs no background thread or scheduler — the auto-transition is checked lazily in the `state` property getter. Simple, correct under low traffic, no spurious transitions.
- **`half_open_max=1` is the thundering-herd guard.** Without it, every concurrent waiter would probe recovery simultaneously; if the backend is still bad they all fail and the breaker re-opens after wasting N calls.
- **Distinct exception, shared handler.** `CircuitBreakerOpen` exists for diagnostics (fast-fail vs slow-fail visible in logs) but is caught by the same clause as generic failures — one breaker call site, one failover handler, one DLQ fallback.
- **Profile-tunable thresholds are a hard requirement.** The `reliable` profile ships `failure_threshold: 2, recovery_timeout: 20` (stricter than default 3/30) — same code, different config, because reliability targets are workload-specific.

**Rejected alternatives (with reasons):** no-breaker timeout-driven failover (repeated synchronous waits burn 60s×N before failover starts at scale); global breaker (couples failure domains); two-state manual-reset breaker (permanent abandonment of recovering backends); sliding-window failure-rate breaker (deferred — traffic-pattern-sensitive, hard to debug from logs; consecutive-count suffices at AICP's scale); cached/fallback response while open (rejected — an AI model response cannot be approximated by a different model's cache without changing correctness).

## Layer 2: per-day JSONL dead-letter queue

**Storage shape:** one append-only JSONL file per UTC date in `~/.aicp/dlq/`. Each line carries full retry-reconstruction context: prompt, mode, backend, project_path, error string, the failover_chain that was attempted, `retry_count: 0`, `status: "pending"`, timestamps. Rotation is implicit in the filename (archival is `mv yesterday.jsonl /backup/`); inspection is `cat`/`grep`/`jq`/`tail`; corrupt lines are skipped by `list_entries()`'s per-line try/except so corruption is local, not catastrophic.

**Retry discipline:** `retry_pending(controller, max_items=10)` selects entries that are pending, under the retry budget (`max_retries`, default 3 / reliable profile 5), and older than `retry_delay_seconds` (default 300s — long enough for transient causes like model reload or container restart to clear, short enough to succeed within a working session). Each retry runs through the same controller path that originally failed. Entries that exhaust the budget flip to `exhausted` status — visible for triage, excluded from active retry.

**Bounded storage:** `max_entries` (default 1000); on overflow `_prune_oldest` evicts the oldest *half* (amortized O(1) per insert).

**Stable contract:** the storage shape is the API. Humans retry via `aicp --retry-dlq`; fleet agents poll the `dlq_status` MCP tool; both read the same store. A third surface would only add a reader.

**Rejected alternatives (with reasons):** SQLite (dependency + schema migrations + connection management for what is fundamentally an append log; operators lose `cat`-ability); single growing file (rotation becomes logrotate-style operational debt); in-memory ring buffer (restart loses the queue — worse than no DLQ, since operators expect persistence; ~500KB disk cost buys total durability); Redis Streams/Kafka (operational cost dwarfs benefit at "occasional failure" throughput — single digits per day normally, dozens during an outage; migration path is clean because entries are already JSON); re-raise without persistence (breaks every automated caller — MCP agents can't re-type a prompt).

## Detection and measurement

Both drafts specify operational signals: breaker trip rate per backend (via `_on_trip` callback wired to Prometheus), HALF_OPEN re-open rate (flapping detector), DLQ depth and pending/succeeded/exhausted ratios, time-since-oldest-pending (>24h means the retry scheduler or operator is broken), and DLQ growth shape during incidents (spike then decay = healthy; flat-high after recovery = retries not being invoked).

## Key Insights

- The three-layer stack (per-backend breaker → cross-backend failover chain → persistent DLQ) covers disjoint failure scopes and is deliberately additive: removing any layer re-opens a known failure mode.
- Catching a distinct `CircuitBreakerOpen` exception in the SAME clause as generic failures keeps diagnostics rich while making recovery logic single-path — failover never branches on failure type.
- Only one auto-transition exists (OPEN → HALF_OPEN by elapsed time); the breaker acts solely when called — no threads, no scheduler, correct under low traffic.
- Per-line independent JSONL makes corruption local instead of catastrophic, and the storage shape (not function signatures) is the stable API — CLI and MCP surfaces share one store.
- Every reliability knob (thresholds, retry budget, retry delay, warmup) is profile-tunable, so one `make profile-use` switch tunes the whole stack coherently — the coordination-bundle pattern applied to reliability.
- The explicit rejection lists (SQLite, Redis/Kafka, in-memory ring, global breaker, cached-fallback responses) are each grounded in a concrete single-process, no-daemon, operator-inspectability constraint — the rejections are the transferable lesson.

## Why this matters for this vault

These drafts are concrete evidence of the **Local AI / inference-orchestration** domain maturing from "run a model locally" to production-grade reliability engineering, and they instantiate the second brain's Quality-model principle "fail-fast over fail-slow" in the AI-inference setting. Three transferable insights generalize beyond AICP:

1. **A distinct exception with a shared handler** keeps diagnostics rich while keeping recovery logic single-path — a pattern applicable to any multi-backend dispatch system.
2. **Per-day JSONL beats both "one big file" and "a database"** whenever the workload is low-throughput, single-writer, and operator-inspectable; the explicit rejection list is the useful part.
3. **Profile-tunability of every reliability knob** (breaker thresholds, retry budget, retry delay, warmup) means one switch tunes the whole stack coherently — which is exactly the coordination-bundle pattern AICP's `profile-as-coordination-bundle` draft describes.

The drafts also connect to the K2.6 wrong-path postmortem (2026-04-24): local backend failures of the kind the breaker/DLQ handle are precisely what a consumer GPU host with MoE model-swap hangs experiences daily, making this stack directly relevant to the host's own inference operations.

## Relationships

- SYNTHESIZES: [[per-backend-circuit-breaker-with-failover-chain|Per-Backend Circuit Breaker with Failover Chain]] — layer 1 of the stack, accepted into `wiki/patterns/01_drafts/`
- SYNTHESIZES: [[per-day-jsonl-dlq-with-retry-budget|Per-Day JSONL Dead-Letter Queue with Retry Budget]] — layer 2 (DLQ) of the stack
- RELATES TO: [[profile-as-coordination-bundle|Profile as Coordination Bundle]] — every reliability knob in both patterns is profile-tunable; the profile is the coordination bundle that switches the whole stack together
- RELATES TO: [[single-active-backend-with-lru-eviction|Single Active Backend with LRU Eviction]] — the breaker prevents repeated swap-attempt cascades when an LRU model-swap times out
- RELATES TO: [[src-aicp-postmortem-2026-04-24-k26-local-wrong-path|Synthesis — AICP Postmortem 2026-04-24: Local K2.6 Failed Twice on the Wrong Path]] — the operational reality (hung local model swaps, OOM restarts) these reliability layers are built to survive

## Backlinks

[[per-backend-circuit-breaker-with-failover-chain|Per-Backend Circuit Breaker with Failover Chain]]
[[Per-Day JSONL Dead-Letter Queue with Retry Budget]]
[[profile-as-coordination-bundle|Profile as Coordination Bundle]]
[[Single Active Backend with LRU Eviction]]
[[src-aicp-postmortem-2026-04-24-k26-local-wrong-path|Synthesis — AICP Postmortem 2026-04-24: Local K2.6 Failed Twice on the Wrong Path]]
