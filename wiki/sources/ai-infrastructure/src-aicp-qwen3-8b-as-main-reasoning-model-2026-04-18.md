---
title: "Synthesis — AICP Decision: Qwen3-8B as Main Reasoning Model over Hermes-7B, CodeLlama-7B, Gemma-3 4B (2026-04-18)"
aliases:
  - "Synthesis — AICP Qwen3-8B Main Reasoning Model Decision"
type: source-synthesis
domain: ai-infrastructure
status: synthesized
confidence: high
maturity: seed
layer: 1
created: 2026-12-21
updated: 2026-12-21
sources:
  - id: aicp-qwen3-8b-decision-draft
    type: article
    file: raw/articles/from-aicp/decisions/01_drafts/qwen3-8b-as-main-reasoning-model.md
    title: "Decision: Qwen3-8B as AICP's main reasoning model (over Hermes-7B, CodeLlama-7B, Gemma-3 4B) (AICP contribution draft, 2026-04-18)"
    description: "AICP's contribution decision spec for its default local reasoning model: Qwen3-8B (4.9GB GGUF, 6GB+ VRAM, thinking mode via one config flag, native tool calling, 119-language coverage) as the primary backend in config/profiles/default.yaml for general reasoning, code analysis, and tool-calling workloads. Five rejected alternatives argued in detail (Hermes-2-Pro-Mistral 7B legacy default, CodeLlama 7B code-specialist, Gemma 4 E4B multimodal, always-route-to-Claude, Qwen3-4B smallest-sufficient), each traced to a concrete operational constraint of the 8GB→19GB single-active-backend hardware envelope and the 5-stage LocalAI-independence mission. Profile-overridable: fleet-light→Gemma 4 E2B, dual-gpu→Qwen3-30B-A3B MoE, code-review→low-temperature Qwen3-8B; qwen3-8b-fast variant (~2x throughput, thinking off) covers latency-sensitive workloads."
    author: AICP (contributed_by aicp, from ~/devops-expert-local-ai)
    ingested: 2026-04-18
tags:
  - aicp
  - qwen3
  - local-inference
  - localai
  - model-selection
  - reasoning
  - decision
  - source-synthesis
relationships:
  - verb: SYNTHESIZES
    targets:
      - "[[qwen3-8b-as-main-reasoning-model|AICP Decision: Qwen3-8B as Main Reasoning Model]]"
  - verb: RELATES TO
    targets:
      - "[[src-aicp-4-tier-router-with-profiles-2026-04-18|Synthesis — AICP 4-Tier Router with Profiles (2026-04-18)]]"
      - "[[src-aicp-contribution-drafts-enforcement-runtime-2026-04-18|Synthesis — AICP Contribution Drafts: Enforcement + Runtime (2026-04-18)]]"
      - "[[src-aicp-asymmetric-kv-cache-quantization-2026-04-19|Synthesis — AICP Asymmetric KV Cache Quantization (2026-04-19)]]"
      - "[[src-devops-expert-local-ai-claude|Synthesis — AICP CLAUDE.md]]"
  - verb: ENABLES
    targets:
      - "[[single-active-backend-with-lru-eviction|Single Active Backend with LRU Eviction]]"
---

# Synthesis — AICP Decision: Qwen3-8B as Main Reasoning Model

## Summary

This raw contribution draft (staged in `raw/articles/from-aicp/decisions/01_drafts/` on 2026-04-18, contributed by AICP from the `~/devops-expert-local-ai` project) specifies **which model AICP routes general-purpose reasoning to**: Qwen3-8B, set as the primary backend in `config/profiles/default.yaml` and configured in `config/models/qwen3-8b.yaml` (4.9GB GGUF, 6GB+ VRAM, native tool calling, "thinking mode" for chain-of-reasoning, 119-language coverage). The decision's central claim is that Qwen3-8B is the only 7-8B-class model that simultaneously (a) fits the 8GB single-GPU baseline, (b) supports thinking mode via a single config flag, (c) ships native tool-calling with no prompt-template hacks, and (d) covers 119 languages for multilingual fleet operations. The draft is unusually explicit about the five rejected alternatives — the legacy Hermes default, the code-specialist and multimodal specialists, always-route-to-Claude, and the smallest-sufficient Qwen3-4B — and the crucial framing at the end: **Qwen3-8B is the default, not the only choice**; the profile system (per the sibling 4-tier-router decision) makes the choice safely reversible and workload-adaptive.

> [!info] Source Reference
>
> | Attribute | Value |
> |-----------|-------|
> | Draft | AICP contribution decision (layer 6), 2026-04-18 |
> | Chosen model | Qwen3-8B — 4.9GB GGUF, 6GB+ VRAM, 119 languages |
> | Key capabilities | thinking mode (1 flag), native tool calling, structured output |
> | Default profile | `config/profiles/default.yaml` → `backends.local.model: qwen3-8b` |
> | Reversibility | Easy — one-line profile edit + `make profile-use` |
> | Sibling decisions | asymmetric KV cache (fits it on 8GB), 4-tier router (picks it per request) |

## The workload→model matrix

The decision table maps workload classes to profile-selected models:

| Workload | Active model (per profile) |
|----------|----------------------------|
| General reasoning, code analysis, tool calling | **Qwen3-8B** (default profile) |
| Heartbeat / fleet-light operations | Gemma 4 E2B (fleet-light) — 53 tok/s, multimodal, smaller VRAM |
| Architecture / security audit | Qwen3-8B + thorough profile (deep RAG, longer context, full failover) |
| Code review / structured output | Qwen3-8B + code-review profile (low temp, structured output emphasized) |
| MoE / heavy reasoning | Qwen3-30B-A3B (dual-gpu profile, 19GB VRAM — runnable since 2026-04-17) |
| Vision tasks | Gemma 4 E4B (preferred multimodal) or LLaVA 7B (legacy fallback) |
| CPU fallback (no GPU) | Phi-2 2.7B (last resort) |

Two variants of the same weights split latency-sensitive from depth-sensitive duty: `qwen3-8b` runs thinking mode ON; `qwen3-8b-fast` keeps the weights but disables thinking and emphasizes structured output for ~2x throughput on fleet operations and high-throughput batches.

## Rejected alternatives (the transferable part)

1. **Hermes-2-Pro-Mistral 7B (the legacy default)**: rejected because it is an older generation (Mistral 7B base, 2023-2024 era) requiring explicit prompt templates for tool-calling that the router would have to assemble (duplicated logic that drifts), with English-strong but limited multilingual coverage. On AICP's qualitative test set (router complexity scoring, circuit-breaker reasoning, skill-loading decisions) Qwen3-8B produced more consistent structured outputs. Hermes remains in `config/models/hermes.yaml` as a legacy option.
2. **CodeLlama 7B for code-heavy workloads**: rejected as default but kept as specialist — CodeLlama excels at code COMPLETION (autocomplete-style) but underperforms on code REASONING (architecture decisions, debugging hypotheses, refactor analysis). AICP's actual workload mix is ~30% code generation, ~70% mixed analysis/planning/authoring; a code-specialist default would underperform on the 70%.
3. **Gemma 4 E4B as default**: rejected as default but kept as multimodal specialist — right choice when MULTIMODAL inputs are present (vision, audio paired with reasoning); for pure text reasoning, Qwen3-8B's thinking mode produces better-quality reasoning chains. "Default goes to depth; multimodal stays profile-selectable."
4. **Always route to Claude, skip local entirely**: rejected because it contradicts AICP's stated mission (LocalAI independence — progressive offload from Claude, ~80% token reduction target by Stage 5). Defaulting to Claude for general reasoning means Stage 2 (route simple operations to LocalAI) never happens. "Qwen3-8B as default is the operational expression of the mission's commitment to local-first."
5. **Qwen3-4B (smallest sufficient) as default**: rejected as default but kept for fleet-lightweight duty — thinking-mode chain quality, tool-calling reliability under ambiguous inputs, and multi-turn coherence all favor 8B over 4B for the typical operator workload.

> [!tip] The reusable selection heuristic
> Default to the model that wins on the *dominant workload axis* (here: text reasoning depth), keep specialists profile-selectable rather than deleting them, and let a one-line profile edit re-target the default when the workload mix changes. A code-specialist or multimodal model is the right answer for a minority workload, not for the default.

## Rationale highlights

- **Thinking mode + tool-calling are config flags, not prompt hacks.** `thinking: true` is a single parameter; tool calls are native with structured output schemas. The router sets flags instead of template-engineering capabilities that drift.
- **8B fits the hardware envelope comfortably.** Under the single-active-backend pattern (one chat model resident at a time), 4.9GB fits 6GB+ VRAM with margin for KV cache + context; on the 19GB dual-GPU baseline it shares space with embedders + reranker and leaves room to swap in qwen3-30b for heavier tasks. A larger default (qwen3-14b) would saturate the 8GB baseline.
- **Operationally proven since the 2026-Q1 transition off Hermes.** Model swap mechanism, watchdog timeouts, GPU loading patterns, and warmup behavior are calibrated for qwen3-8b's characteristics (4.9GB load, ~10-30s cold start, ~1-1.2s warm inference). Re-tuning for a different default is substantial work without commensurate benefit.
- **The profile system makes the choice safely reversible.** Switching the default is one line in `config/profiles/default.yaml`; other profiles keep their overrides. The decision is concentrated in the default profile, not spread across the codebase.

## Reversibility and dependencies

Rated **easy**: change `backends.local.model` in `config/profiles/default.yaml`, run `make profile-validate` then `make profile-use PROFILE=default`. Any GGUF model served by LocalAI satisfies the OpenAI-compatible chat-completions interface. The cost of reversal scales with operational embedding: routine model swap is minutes; dropping thinking mode entirely is days (router scoring + skill expectations); dropping the Qwen3 family entirely is hours (delete configs, move dual-gpu off qwen3-30b-a3b, retune circuit-breaker thresholds). Dependencies if reversed: `code-review.yaml` and `thorough.yaml` reference qwen3-8b explicitly; router complexity-scoring thresholds (`aicp/core/router.py`) were calibrated for qwen3-8b's quality envelope; many skills reference qwen3-8b as expected backend; `make benchmark-qwen3` would need a new target.

## Key Insights

- **Model choice is a mission statement.** In a local-first platform, the default model is the operational expression of the independence mission — "always route to Claude" was rejected not on quality but on roadmap grounds (Stage 2 would never happen).
- **Depth-vs-breadth specialization belongs in profiles, not the default.** Code-specialist (CodeLlama), multimodal (Gemma 4 E4B), and heartbeat-small (Gemma 4 E2B / Qwen3-4B) models all stay in the library; the default carries the dominant workload.
- **Operational calibration is a real switching cost.** Watchdog timeouts, warmup behavior, and router scoring thresholds accumulate around the incumbent model — "it's proven" is a legitimate rationale, and it is quantified (4.9GB load, ~10-30s cold, ~1-1.2s warm).
- **Two variants of one weight set split the latency/depth trade** without doubling the library: `qwen3-8b` (thinking on) vs `qwen3-8b-fast` (thinking off, ~2x throughput).

## Why this matters for this vault

This decision is the "which model" counterpart to the vault's existing AICP cluster: the [[4-tier-router-with-profiles-over-hardcoded-routing|4-tier router]] decides *when* to use the local tier, the [[single-active-backend-with-lru-eviction|single-active backend pattern]] decides *how* the model stays resident, and the asymmetric KV cache decision (synthesized in this batch) decides *how it fits* on 8GB-19GB hardware. Together the three close the loop on AICP's local-inference stack at the model-selection layer — directly relevant to this host's own consumer-GPU inference operations and Qwen-class local models.

## Relationships

- SYNTHESIZES: [[qwen3-8b-as-main-reasoning-model|AICP Decision: Qwen3-8B as Main Reasoning Model]] — the raw contribution draft this page synthesizes
- RELATES TO: [[src-aicp-4-tier-router-with-profiles-2026-04-18|Synthesis — AICP 4-Tier Router with Profiles]] — the router that picks among local/cloud per request; qwen3-8b is the local tier's default model
- RELATES TO: [[src-aicp-asymmetric-kv-cache-quantization-2026-04-19|Synthesis — AICP Asymmetric KV Cache Quantization]] — sibling decision: this is the choice of model, that is the choice of how to fit it on the hardware
- RELATES TO: [[src-aicp-contribution-drafts-enforcement-runtime-2026-04-18|Synthesis — AICP Contribution Drafts: Enforcement + Runtime]] — the companion batch covering LocalAI runtime, hooks, active-state, single-active backend, and permission modes
- RELATES TO: [[src-devops-expert-local-ai-claude|Synthesis — AICP CLAUDE.md]] — the 9-model LocalAI assessment and profile system as captured in AICP's identity profile
- ENABLES: [[single-active-backend-with-lru-eviction|Single Active Backend with LRU Eviction]] — the runtime pattern that determines qwen3-8b's GPU residency vs swap-out

## Backlinks

[[AICP Decision: Qwen3-8B as Main Reasoning Model]]
[[Synthesis — AICP 4-Tier Router with Profiles]]
[[src-aicp-asymmetric-kv-cache-quantization-2026-04-19|Synthesis — AICP Asymmetric KV Cache Quantization]]
[[Synthesis — AICP Contribution Drafts: Enforcement + Runtime]]
[[Synthesis — AICP CLAUDE.md]]
[[Single Active Backend with LRU Eviction]]
