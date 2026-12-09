---
title: "Synthesis — Decision: LocalAI v4.1.3 over Ollama / vLLM for Multi-Model Orchestration Under VRAM Constraint"
aliases:
  - "LocalAI v4.1.3 over Ollama / vLLM Decision"
  - "aicp localai ollama vllm decision"
type: source-synthesis
domain: backend-ai-platform-python
status: synthesized
confidence: high
maturity: seed
layer: 1
created: 2026-04-18
updated: 2026-12-04
sources:
  - id: localai-over-ollama-vllm-for-multi-model-orchestration
    type: decision
    file: raw/articles/from-aicp/decisions/01_drafts/localai-over-ollama-vllm-for-multi-model-orchestration.md
    description: "AICP decision document comparing LocalAI v4.1.3, Ollama, and vLLM for unified local inference runtime under 8GB→19GB VRAM constraint."
    ingested: 2026-04-27
    author: aicp
    published: 2026-04-18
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
  - multi-model-orchestration
  - vram-constraint
---

# Synthesis — Decision: LocalAI v4.1.3 over Ollama / vLLM for Multi-Model Orchestration

## Summary

AICP uses **LocalAI v4.1.3** as the single unified runtime for all local inference capabilities: chat (qwen3-8b/gemma4), embeddings (nomic-embed), reranker (bge-reranker-v2-m3), vision (llava/gemma4-e4b), speech-to-text (whisper), text-to-speech (piper-tts), and image generation (sd35-medium). This decision was made after evaluating Ollama and vLLM as alternatives.

**LocalAI wins** because:
1. ONE OpenAI-compatible API handles all 7 capability types (Ollama only serves chat models)
2. LRU backend eviction under VRAM ceiling fits AICP's 8GB→19GB hardware reality
3. Built-in watchdog auto-recovers stuck backends (critical for reliability)
4. Collections endpoint provides RAG storage without a separate vector DB

This decision is **hard to reverse** — it's load-bearing for 14 model configs, the LocalAI backend client module, Docker Compose, and Makefile targets. The decision is tightly coupled to the 4-tier router design.

## Key Insights

> [!abstract] Single unified runtime beats multi-runtime stack under VRAM constraint
> AICP requires 7 capability types (chat, embeddings, reranker, vision, STT, TTS, image-gen) through ONE API. Ollama only serves chat models; vLLM/TGI serve one model per instance. A multi-runtime stack (Ollama for chat + TEI for embeddings + Whisper for STT + Coqui for TTS + ComfyUI for SD) would have 5 APIs, 5 lifecycles, and 5 failure modes. LocalAI unifies all under OpenAI-compatible shape.

> [!abstract] LRU backend eviction is load-bearing for VRAM-constrained hardware
> 8GB VRAM → 19GB (dual GPU) forces LRU eviction. LocalAI's `LOCALAI_SINGLE_ACTIVE_BACKEND=false` + `LOCALAI_MAX_ACTIVE_BACKENDS=3` knob is the exact mechanism needed. Ollama has no semantic equivalent; vLLM requires 9 containers with orchestration on top or constant restarts (10-80s cold start × frequent swaps = unusable).

> [!abstract] Watchdog auto-recovery is not optional
> `LOCALAI_WATCHDOG_IDLE=true` (15m) + `LOCALAI_WATCHDOG_BUSY=true` (10m) auto-kills stuck backends. Without it, a stuck model swap freezes all inference until human restart. Ollama + Docker compose restart is manual.

> [!abstract] Collections endpoint replaces a separate vector DB
> `POST /api/agents/collections/aicp-kb/search` provides RAG storage/retrieval backed by chromem. AICP syncs docs into Collections via `make kb-sync`. No separate Qdrant/Weaviate/pgvector container needed at 225-entry KB scale.

> [!abstract] OpenAI-compatible surface is the integration abstraction
> `aicp/backends/localai.py` uses OpenAI Python SDK shape. If LocalAI proves insufficient for a specific capability, AICP can point the SDK at a different provider for that one capability. Custom orchestrator or non-OpenAI runtimes foreclose this flexibility.

> [!abstract] The $0 target is achievable via LocalAI
> Per the Local AI ($0 Target) model, ~80% of operations should route local once Stage 3 is operational. LocalAI's pricing is $0 (self-hosted, no per-token cost). Any cloud-inference alternative defeats the $0 target.

## Decision

> [!success] Use LocalAI v4.1.3 as the unified local-inference runtime. Consume it via its OpenAI-compatible HTTP API.

| Capability | LocalAI endpoint | Model |
|------------|-----------------|-------|
| Chat completion | `POST /v1/chat/completions` | qwen3-8b (main), gemma4 |
| Embeddings | `POST /v1/embeddings` | nomic-embed (CPU, batch 2048) |
| Reranker | LocalAI-specific | bge-reranker-v2-m3 |
| Vision | `POST /v1/chat/completions` (multimodal) | llava, gemma4-e4b |
| Speech-to-text | `POST /v1/audio/transcriptions` | whisper |
| Text-to-speech | `POST /v1/audio/speech` | piper-tts |
| Image generation | `POST /v1/images/generations` | sd35-medium |
| RAG store | `POST /api/agents/collections/<name>/search` | Collections backed by chromem |

All consumption goes through `aicp/backends/localai.py`, which speaks the OpenAI-compatible shape.

## Alternatives Considered (and Rejected)

### Ollama
- **Why considered**: Most popular local-LLM runtime, simple CLI, solid chat completions
- **Why rejected**: Ollama's scope is **chat models only**. It does not natively serve embeddings, reranker, TTS, STT, or image-gen. AICP needs all 7 capability types through ONE runtime. Using Ollama would force a multi-runtime stack (Ollama for chat + TEI for embeddings + Whisper for STT + Coqui for TTS + ComfyUI for SD) — each with its own API, lifecycle, and failure modes. AICP tried TEI for embeddings and reverted to LocalAI.

### vLLM
- **Why considered**: High-throughput production runtime for large single models, PagedAttention, continuous batching
- **Why rejected**: vLLM serves ONE model per instance. AICP's single-active-backend pattern (one GPU model at a time under 8GB VRAM, swap on demand) is directly opposed to vLLM's "load once, serve for process lifetime" model. Running 9 models via vLLM would require 9 containers with orchestration on top, or one instance that's restarted for each swap (10-80s cold start × frequent swaps = unusable).

### Text Generation Inference (TGI)
- **Why considered**: Production-grade for chat + embeddings from HuggingFace
- **Why rejected**: Same one-model-per-instance problem as vLLM; no semantic equivalent to LocalAI's MAX_ACTIVE_BACKENDS knob; heavily Docker/GPU-first, doesn't prioritize CPU fallback paths

### Custom Orchestrator
- **Why considered**: Direct llama.cpp + transformers + custom glue
- **Why rejected**: Re-inventing what LocalAI provides. LocalAI v4.x IS this orchestrator, maintained by a community, OpenAI-compatible, battle-tested. AICP's mission is NOT "build a local inference runtime" — it's "orchestrate AI backends" at a higher level.

## Evidence-Backed Rationale

1. **7 capability types through ONE API**: Chat + embeddings + reranker + vision + STT + TTS + image-gen — documented in 14 model YAMLs and consumed by `aicp/backends/localai.py` through a single HTTP client. No other runtime unifies all 7 under OpenAI-compatible shape.

2. **Single-active backend under VRAM ceiling**: 8GB VRAM → 19GB (dual GPU) forces `LOCALAI_SINGLE_ACTIVE_BACKEND=false` + `LOCALAI_MAX_ACTIVE_BACKENDS=3` — LRU eviction across GPU model + embed (CPU) + reranker (CPU). LocalAI's MAX_ACTIVE_BACKENDS is the exact knob needed.

3. **Watchdog auto-recovery is load-bearing**: `LOCALAI_WATCHDOG_IDLE=true` (15m) + `LOCALAI_WATCHDOG_BUSY=true` (10m) auto-kills stuck backends and respawns them. Without it, a stuck model swap freezes all inference until human restart.

4. **Collections endpoint replaces a separate vector DB**: `POST /api/agents/collections/aicp-kb/search` provides RAG storage/retrieval backed by chromem. AICP syncs docs into Collections via `make kb-sync`. No separate Qdrant/Weaviate/pgvector container.

5. **OpenAI-compatible surface is the integration abstraction**: `aicp/backends/localai.py` uses OpenAI Python SDK shape (`openai.ChatCompletion.create(...)` with `base_url=http://localhost:8090/v1`). If LocalAI proved insufficient for a specific capability, AICP could point the SDK at a different provider for that one capability.

6. **The $0 target is achievable via LocalAI**: Per the Local AI ($0 Target) model, ~80% of operations should route local once Stage 3 is operational. LocalAI's pricing is $0 (self-hosted, no per-token cost). Any cloud-inference alternative defeats the $0 target.

## Reversibility

**Hard** — the decision is load-bearing for:

- `aicp/backends/localai.py` (entire module assumes LocalAI's OpenAI-compatible API)
- `config/models/*.yaml` (14 YAML files in LocalAI's native format)
- `docker-compose.yaml` (LocalAI container + env vars)
- `Makefile` targets (all assume LocalAI)
- `.mcp.json` (routes through LocalAI backend)

**Cost of reversal**: Rewriting `aicp/backends/localai.py`, re-extracting 14 model configs, rewriting Docker compose, rewriting Makefile IaC, potentially adding a separate vector DB. Multiple weeks of work.

**Easier path**: Add a second backend alongside LocalAI (e.g., `aicp/backends/ollama.py`) if a specific capability needs Ollama-specific features — but DON'T replace LocalAI outright.

## Dependencies

If reversed (switch primary runtime away from LocalAI):
- All 14 model configs must be rewritten for the new runtime's format
- `aicp/backends/localai.py` rewritten (or aliased + new backend added)
- `docker-compose.yaml` rewritten
- `Makefile model-*` targets rewritten
- KB Collections replaced by a separate vector DB
- Watchdog semantics may differ (circuit breaker/DLQ continue to work)

If extended (add a SECOND runtime alongside LocalAI):
- New backend module (e.g., `aicp/backends/ollama.py`)
- Router needs new tier or per-capability dispatch logic
- `config/models/` may need subdirectories per runtime OR a `runtime:` field
- MCP server `aicp_route` tool needs to return which runtime served the request

## Relationships

- **BUILDS ON**: `model-local-ai` — Local AI $0 Target model (second brain)
- **RELATES TO**: `4-tier router with profiles over hardcoded routing` — sibling decision; router's per-tier backend selection assumes LocalAI for the first tier
- **RELATES TO**: `Skills as primary extension pattern` — sibling decision; both concern AICP's foundational architectural shape
- **RELATES TO**: `Profile as Coordination Bundle` — dual-gpu profile couples LocalAI-specific envs (CONTEXT_SIZE, LLAMACPP_PARALLEL) with 19GB hardware reality
- **ENABLES**: AICP's unified 7-capability inference stack via one container
- **CONSTRAINS**: Future capability additions — new modalities must be expressible through LocalAI or justify a second runtime

## Backlinks

[[model-local-ai|model-local-ai]]
[[4-tier router with profiles over hardcoded routing|4-tier router with profiles over hardcoded routing]]
[[Skills as primary extension pattern|Skills as primary extension pattern]]
[[Profile as Coordination Bundle|Profile as Coordination Bundle]]
