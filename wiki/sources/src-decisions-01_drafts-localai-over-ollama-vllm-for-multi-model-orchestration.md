---
title: 'Decision: LocalAI v4.1.3 over Ollama / vLLM for multi-model orchestration under a VRAM constraint'
type: source-synthesis
domain: backend-ai-platform-python
layer: 6
status: synthesized
confidence: high
maturity: seed
created: 2026-12-17
updated: 2026-12-17
sources:
- id: src-decisions-01_drafts-localai-over-ollama-vllm-for-multi-model-orchestration
  file: raw/articles/from-aicp/decisions/01_drafts/localai-over-ollama-vllm-for-multi-model-orchestration.md
  type: raw
  description: AICP decision synthesis source
tags:
- decision
- localai
- ollama
- vllm
- runtime
- infrastructure
- aicp
- backend-ai-platform-python
- transferable
- ecosystem
---

# Decision: LocalAI v4.1.3 over Ollama / vLLM for multi-model orchestration under a VRAM constraint

## Summary

AICP uses **LocalAI v4.1.3** as the single runtime for all local inference — chat (qwen3-8b / gemma4), embeddings (nomic-embed), reranker (bge-reranker-v2-m3), vision (llava / gemma4-e4b), speech (whisper / piper-tts), and image generation (sd35-medium). The alternative runtimes considered were Ollama (popular, simple) and vLLM (high-throughput, production-grade for single large models). LocalAI wins for AICP specifically because: (a) ONE OpenAI-compatible API handles all capability types (not just chat), (b) LRU backend eviction under a VRAM ceiling fits AICP's 8GB→19GB hardware reality, (c) built-in watchdog auto-recovers stuck backends, (d) the Collections endpoint provides RAG storage without a separate vector DB. Ollama can't serve non-chat modalities uniformly; vLLM requires one-model-per-instance which breaks the single-active-backend pattern. This decision is tightly coupled to the routing design (4-tier router assumes a swap-on-demand local runtime) and switching away is genuinely hard.

## Ingested source

[[raw/articles/from-aicp/decisions/01_drafts/localai-over-ollama-vllm-for-multi-model-orchestration.md]]

## Synthesis notes

This page synthesizes the raw decision document from AICP into the wiki. The key synthesis points are:

- The **seven capability types** unified under one OpenAI-compatible API (chat, embeddings, reranker, vision, STT, TTS, image-gen) form the primary argument for LocalAI.
- The **VRAM constraint** (8GB → 19GB dual GPU) necessitates the LRU eviction pattern that LocalAI supports via `LOCALAI_MAX_ACTIVE_BACKENDS`.
- The **watchdog auto-recovery** (`LOCALAI_WATCHDOG_IDLE`, `LOCALAI_WATCHDOG_BUSY`) is load-bearing for reliability without manual intervention.
- The **Collections endpoint** replaces a separate vector DB for AICP's KB size (225 entries), simplifying operation.
- The **OpenAI-compatible surface** allows future flexibility — pointing different capabilities at different backends while keeping the integration abstraction consistent.

## Key Insights

- **7 capability types** unified under one OpenAI-compatible API (chat, embeddings, reranker, vision, STT, TTS, image-gen)
- **VRAM constraint** (8GB → 19GB dual GPU) necessitates LRU eviction pattern that LocalAI supports
- **Watchdog auto-recovery** (`LOCALAI_WATCHDOG_IDLE`, `LOCALAI_WATCHDOG_BUSY`) is load-bearing
- **Collections endpoint** replaces separate vector DB for AICP's KB size (225 entries)
- **OpenAI-compatible surface** allows future flexibility — pointing different capabilities at different backends

## Relationships

- BUILDS ON: [[model-local-ai]] (Local AI $0 Target model)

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
- [[src-per-day-jsonl-dlq-with-retry-budget.md]]

## Backlinks

[[model-local-ai|model-local-ai]]
