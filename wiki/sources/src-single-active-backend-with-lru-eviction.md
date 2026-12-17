---
title: Single-Active Backend with LRU Eviction
type: source-synthesis
domain: backend-ai-platform-python
layer: 5
status: synthesized
confidence: high
maturity: seed
created: 2026-12-17
updated: 2026-12-17
sources:
- id: src-single-active-backend-with-lru-eviction
  file: raw/articles/from-aicp/patterns/01_drafts/single-active-backend-with-lru-eviction.md
  type: raw
  description: AICP pattern synthesis source
tags:
- pattern
- gpu
- vram
- eviction
- lru
- backend
- local-ai
- aicp
- backend-ai-platform-python
- transferable
---

# Single-Active Backend with LRU Eviction

## Summary

When multi-model AI inference is constrained by a fixed resource (VRAM, RAM, file handles, license seats) that any one model consumes a SIGNIFICANT fraction of, the right runtime pattern is **single-active per resource class with LRU (least-recently-used) eviction**: only one model per resource class is loaded at a time; switching models forces an eviction; eviction is automatic per usage history. This is what makes a 9-model library viable on a single 8GB GPU. The pattern composes with classes — AICP runs ONE chat-GPU-model + ONE CPU embedder + ONE CPU reranker simultaneously (`MAX_ACTIVE_BACKENDS=3`), each in its own resource class, LRU-evicted within its class.

## Ingested source

[[raw/articles/from-aicp/patterns/01_drafts/single-active-backend-with-lru-eviction.md]]

## Synthesis notes

This page synthesizes the AICP pattern document on single-active backend with LRU eviction. Key synthesis points:

- **Atomic switch** — eviction completes before the new backend starts loading. No two backends in the same class concurrently allocate the constrained resource.
- **Predictable warm vs cold timing** — recently-used backends serve warm requests in milliseconds; freshly-loaded backends pay the full cold-start cost (10-80s for GGUF + GPU upload).
- **Configurable concurrency per class** — `MAX_ACTIVE_BACKENDS=3` means one slot per class (chat + embed + rerank).

## Key Insights

- **Atomic switch** — eviction completes before the new backend starts loading
- **Predictable warm vs cold timing** — recently-used backends serve warm requests in milliseconds; freshly-loaded backends pay the full cold-start cost
- **Configurable concurrency per class** — `MAX_ACTIVE_BACKENDS=3` means one slot per class (chat + embed + rerank)

## Relationships


## See also

- [[src-localai-over-ollama-vllm-for-multi-model-orchestration.md]]
- [[src-4-tier-router-with-profiles-over-hardcoded-routing.md]]
- [[src-skills-as-primary-extension-pattern.md]]
- [[src-profile-as-coordination-bundle.md]]
- [[src-three-permission-modes-think-edit-act.md]]
- [[src-aicp-active-state-mechanism-for-hooks.md]]
- [[src-asymmetric-kv-cache-quantization-q4-keys-q2-values.md]]
- [[src-pretooluse-hooks-layered-approach.md]]
- [[src-qwen3-8b-as-main-reasoning-model.md]]
- [[src-per-backend-circuit-breaker-with-failover-chain.md]]
- [[src-per-day-jsonl-dlq-with-retry-budget.md]]

## Backlinks

[[4-tier-router-with-profiles-over-hardcoded-routing|Decision — 4-Tier Router with Configurable Profiles over Hardcoded Routing]]
[[asymmetric-kv-cache-quantization-q4-keys-q2-values|Decision — Asymmetric KV Cache Quantization (q4_0 Keys + q2_K Values) for Qwen3 Models]]
[[qwen3-8b-as-main-reasoning-model|Decision — Qwen3-8B as AICP's Main Reasoning Model (over Hermes-7B, CodeLlama-7B, Gemma-3 4B)]]
[[src-per-backend-circuit-breaker-with-failover-chain|Per-Backend Three-State Circuit Breaker with Failover-Chain Integration]]
