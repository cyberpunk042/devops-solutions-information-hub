---
title: "Synthesis — Decision: LocalAI v4.1.3 over Ollama / vLLM for multi-model orchestration under a VRAM constraint"
type: source-synthesis
domain: backend-ai-platform-python
status: synthesized
confidence: high
maturity: seed
layer: 1
created: "2026-12-12"
updated: "2026-12-12"
sources:
  - id: localai-over-ollama-vllm-for-multi-model-orchestration
    type: decision
    file: raw/articles/from-aicp/decisions/01_drafts/localai-over-ollama-vllm-for-multi-model-orchestration.md
    description: "AICP decision document comparing LocalAI v4.1.3, Ollama, and vLLM as local inference runtimes for multi-model orchestration under VRAM constraints."
    ingested: 2026-04-18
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
---

# Synthesis — Decision: LocalAI v4.1.3 over Ollama / vLLM for multi-model orchestration under a VRAM constraint

## Summary

AICP selected **LocalAI v4.1.3** as the unified local-inference runtime to serve all 7 capability types (chat, embeddings, reranker, vision, STT, TTS, image generation) through a single OpenAI-compatible HTTP API. This decision was driven by the requirement to orchestrate 14 models under a VRAM ceiling (8GB → 19GB) with LRU backend eviction, watchdog auto-recovery, and built-in RAG storage (Collections endpoint). Alternatives Ollama and vLLM were rejected because Ollama lacks non-chat modalities uniformly and vLLM requires one-model-per-instance, both incompatible with AICP's single-active-backend pattern and multi-model swap workflow.

## Key Insights

1. **Unified API for 7 capabilities** — LocalAI is the only runtime exposing chat, embeddings, reranker, vision, STT, TTS, and image generation through a single OpenAI-compatible surface. Ollama serves primarily chat models; vLLM is optimized for single large chat models.

2. **Single-active-backend under VRAM ceiling** — `LOCALAI_MAX_ACTIVE_BACKENDS` + LRU eviction fits AICP's hardware reality (8GB → 19GB with dual GPU); Ollama and vLLM lack equivalent swap-on-demand semantics without multi-container orchestration.

3. **Watchdog auto-recovery** — Idle/busy timeouts (15m/10m) auto-kill stuck backends and respawn them; critical for reliability without human intervention. Ollama + Docker restart is manual.

4. **Collections endpoint replaces vector DB** — RAG storage/retrieval via `/api/agents/collections/<name>/search` backed by chromem; no separate Qdrant/Weaviate needed for AICP's ~225-entry knowledge base.

5. **OpenAI-compatible abstraction** — `aicp/backends/localai.py` speaks the OpenAI SDK shape (`openai.ChatCompletion.create(...)` with `base_url=http://localhost:8090/v1`); switching providers for individual capabilities remains possible.

6. **\$0 target achievable** — Self-hosted LocalAI has no per-token cost, aligning with the Local AI ($0 Target) model's goal that ~80% of operations should route local once Stage 3 is operational.

## Decision

Use LocalAI v4.1.3 as the unified local-inference runtime. Consume it via its OpenAI-compatible HTTP API.

| Capability | LocalAI endpoint | Model |
|------------|-----------------|-------|
| Chat completion | `POST /v1/chat/completions` | qwen3-8b (main), qwen3-8b-fast, qwen3-4b, gemma4-e2b/e4b, qwen3-30b-a3b (dual-GPU) |
| Embeddings | `POST /v1/embeddings` | nomic-embed (CPU, batch 2048) |
| Reranker | LocalAI-specific | bge-reranker-v2-m3 |
| Vision | `POST /v1/chat/completions` (multimodal) | llava, gemma4-e4b |
| Speech-to-text | `POST /v1/audio/transcriptions` | whisper |
| Text-to-speech | `POST /v1/audio/speech` | piper-tts |
| Image generation | `POST /v1/images/generations` | sd35-medium |
| RAG store | `POST /api/agents/collections/<name>/search` | Collections backed by chromem |

All consumption goes through `aicp/backends/localai.py`, which speaks the OpenAI-compatible shape. Changes to the runtime stack would require this backend class to be rewritten.

## Alternatives

### Alternative 1: Ollama (Rejected)

Ollama is the most popular local-LLM runtime — simple CLI (`ollama run qwen3:8b`), solid chat completions, growing ecosystem.

**Rejection reasons:**
- Ollama's scope is **chat models only** — does not natively serve embeddings (only partial support), reranker, TTS, STT, or image generation.
- AICP needs all 7 capability types through ONE runtime to keep the backend layer simple.
- Multi-runtime stack (Ollama for chat + TEI for embeddings + Whisper for STT + Coqui for TTS + ComfyUI for SD) would require managing separate APIs, lifecycles, and failure modes.

### Alternative 2: vLLM (Rejected)

vLLM is the high-throughput production runtime for large single models — PagedAttention, continuous batching, state-of-the-art serving performance.

**Rejection reasons:**
- vLLM serves **ONE model per instance** — AICP's single-active-backend pattern (one GPU model at a time under 8GB VRAM, swap on demand) is directly opposed to vLLM's "load once, serve for process lifetime" model.
- Running AICP's 9 models via vLLM would require 9 containers with orchestration on top — or one vLLM instance restarted for each swap (10-80s cold start × frequent swaps = unusable).
- vLLM does not serve embeddings/reranker/vision/audio/image-gen uniformly — same Alternative 1 problem at higher scale.

### Alternative 3: Text Generation Inference (TGI, HuggingFace) (Rejected)

HuggingFace's TGI is production-grade for chat + embeddings — similar tradeoffs to vLLM but with broader capability support.

**Rejection reasons:**
- Same **one-model-per-instance** problem as vLLM — doesn't fit single-active-backend.
- TGI is heavily Docker/GPU-first; AICP's CPU fallback path (phi-2, nomic-embed) benefits from LocalAI's uniform handling of GPU vs CPU models in the same API, which TGI doesn't prioritize.

### Alternative 4: Build a custom orchestrator (Rejected)

Skip all runtimes; use llama.cpp directly for GGUF models, HuggingFace transformers for everything else, custom Python to swap them.

**Rejection reasons:**
- Reinventing what LocalAI provides — LocalAI v4.x IS this orchestrator, maintained by a community, OpenAI-compatible, battle-tested.
- AICP's mission is NOT "build a local inference runtime" — it's "orchestrate AI backends" at a higher level.
- Building custom glue duplicates what LocalAI does well and diverts effort from AICP's actual mission (progressive offload from Claude to local).

## Rationale

> [!info] Evidence-backed reasons
>
> 1. **AICP requires 7 capability types through ONE API.** Chat + embeddings + reranker + vision + STT + TTS + image-gen — documented in `config/models/` (14 model YAMLs) and consumed by `aicp/backends/localai.py` through a single HTTP client. No other runtime unifies all 7 under OpenAI-compatible shape.
>
> 2. **Single-active backend under VRAM ceiling is the operational reality.** 8GB VRAM (yesterday) → 19GB (today with dual GPU) forces `LOCALAI_SINGLE_ACTIVE_BACKEND=false` + `LOCALAI_MAX_ACTIVE_BACKENDS=3` — LRU eviction across GPU model + embed (CPU) + reranker (CPU). Dual-GPU profile (`config/profiles/dual-gpu.yaml`) now lets the 30B MoE run while still swap-eviction-friendly. LocalAI's MAX_ACTIVE_BACKENDS is the exact knob needed; Ollama doesn't have a semantic equivalent.
>
> 3. **Watchdog auto-recovery is load-bearing.** `LOCALAI_WATCHDOG_IDLE=true` (15m timeout) + `LOCALAI_WATCHDOG_BUSY=true` (10m timeout) auto-kills stuck backends and respawns them. AICP's reliability profile depends on this — without it, a stuck model swap freezes all inference until a human restarts the container. Ollama + Docker compose restart is manual.
>
> 4. **Collections endpoint replaces a separate vector DB.** `POST /api/agents/collections/aicp-kb/search` provides RAG storage/retrieval backed by chromem. AICP syncs `docs/kb/` + `docs/knowledge-map/` into Collections via `make kb-sync`. No separate Qdrant / Weaviate / Milvus / pgvector container to operate. For a 225-entry KB at AICP's scale, this is materially simpler than running a dedicated vector DB.
>
> 5. **OpenAI-compatible surface is the integration abstraction.** `aicp/backends/localai.py` uses the OpenAI Python SDK shape (`openai.ChatCompletion.create(...)` with `base_url=http://localhost:8090/v1`). If LocalAI proved insufficient for a specific capability, AICP could point the SDK at a different provider for that one capability (e.g., Claude backend for chat + LocalAI for embeddings). Custom orchestrator or non-OpenAI runtimes foreclose this flexibility.
>
> 6. **The \$0 target (second brain's Local AI model) is achievable via LocalAI.** Per the Local AI ($0 Target) model, ~80% of operations should route local once Stage 3 is operational. LocalAI's pricing is \$0 (self-hosted, no per-token cost). Any cloud-inference alternative (AWS Bedrock local, Azure OpenAI) defeats the \$0 target.

## Reversibility

**Hard** — the decision is load-bearing for:

- `aicp/backends/localai.py` (entire module assumes LocalAI's OpenAI-compatible API with LocalAI-specific extensions like Collections)
- `config/models/*.yaml` (14 YAML files in LocalAI's native format — not directly portable to Ollama's `Modelfile` or vLLM's launch args)
- `docker-compose.yaml` (LocalAI container + env vars are the runtime definition)
- `Makefile` targets (`make setup`, `make model-*`, `make kb-sync`, `make sd35-test`) all assume LocalAI
- `.mcp.json` (AICP's MCP server routes through the LocalAI backend)

Switching away requires: rewriting `aicp/backends/localai.py` against the new runtime's API, re-extracting 14 model configs to the new format, rewriting Docker compose, rewriting Makefile IaC, potentially adding a separate vector DB to replace Collections. Multiple weeks of work. Easier path: add a second backend alongside LocalAI (e.g., `aicp/backends/ollama.py`) if a specific capability needs Ollama-specific features — but DON'T replace LocalAI outright.

## Dependencies

If reversed (switch primary runtime away from LocalAI):

- **All 14 model configs** must be rewritten for the new runtime's format
- **aicp/backends/localai.py** rewritten (or aliased + new backend added)
- **docker-compose.yaml** rewritten for the new runtime's env vars, ports, volumes
- **Makefile model-* targets** rewritten for the new runtime's model-install mechanism
- **KB Collections** replaced by a separate vector DB (Qdrant, Weaviate, pgvector)
- **Reliability stack** (circuit breaker, DLQ) continues to work at AICP's layer; watchdog semantics may differ
- **Profiles** (9 YAML files) retain their shape but `backends:` section may need runtime-specific tuning

If extended (add a SECOND runtime alongside LocalAI):

- New backend module (e.g., `aicp/backends/ollama.py`)
- Router needs new tier or per-capability dispatch logic (currently assumes one local runtime per tier)
- `config/models/` may need subdirectories per runtime OR a `runtime:` field per YAML
- MCP server `aicp_route` tool needs to return which runtime served the request

## Relationships

- **BUILDS ON**: [[model-local-ai]] (Local AI $0 Target model)
- **RELATES TO**: [[4-tier router with profiles over hardcoded routing]] (sibling decision — router's per-tier backend selection assumes LocalAI for the first tier)
- **RELATES TO**: [[skills-as-primary-extension-pattern]] (sibling decision — both concern AICP's foundational architectural shape)
- **RELATES TO**: [[profile-as-coordination-bundle]] (dual-gpu profile couples LocalAI-specific envs CONTEXT_SIZE + LLAMACPP_PARALLEL with the 19GB hardware reality)
- **ENABLES**: AICP's unified 7-capability inference stack via one container
- **CONSTRAINS**: future capability additions — new modalities must be expressible through LocalAI or justify a second runtime
