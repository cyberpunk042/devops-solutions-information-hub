---
title: Model — Local AI ($0 Target)
aliases:
  - "Model — Local AI ($0 Target)"
  - "Model: Local AI ($0 Target)"
type: concept
domain: cross-domain
layer: spine
status: synthesized
confidence: high
maturity: growing
created: 2026-04-09
updated: 2026-12-22
sources:
  - id: src-aicp-identity-profile
    type: wiki
    file: wiki/ecosystem/project_profiles/aicp/identity-profile.md
  - id: src-airllm-layer-wise-inference-nvme-ssd-offload
    type: wiki
    file: wiki/sources/tools-integration/src-airllm-layer-wise-inference-nvme-ssd-offload.md
    title: "Synthesis — AirLLM: Layer-Wise Inference with NVMe SSD Offload"
  - id: src-gpt-oss-openai-open-weight-moe
    type: wiki
    file: wiki/sources/tools-integration/src-gpt-oss-openai-open-weight-moe.md
    title: "Synthesis — gpt-oss: OpenAI's Apache-2.0 Open-Weight MoE Models (20b + 120b)"
  - id: src-unsloth-fast-lora-consumer-hardware
    type: wiki
    file: wiki/sources/tools-integration/src-unsloth-fast-lora-consumer-hardware.md
    title: "Synthesis — Unsloth: Fast LoRA Fine-Tuning on Consumer Hardware"
  - id: src-turboquant-122b-macbook
    type: wiki
    file: wiki/sources/tools-integration/src-turboquant-122b-macbook.md
    title: Synthesis — TurboQuant 122B on MacBook
  - id: src-autobe-compiler-verified-backend-generation
    type: wiki
    file: wiki/sources/tools-integration/src-autobe-compiler-verified-backend-generation.md
    title: "Synthesis — AutoBE: Compiler-Verified Backend Generation"
  - id: src-hrm-trm-tiny-recursion-models
    type: wiki
    file: wiki/sources/ai-models/src-hrm-trm-tiny-recursion-models.md
    title: "Synthesis — HRM and TRM: Tiny Recursive Models Beat LLMs on ARC-AGI"
  - id: src-sebastianraschka-llm-architecture-gallery
    type: wiki
    file: wiki/sources/ai-models/src-sebastianraschka-llm-architecture-gallery.md
    title: Synthesis — LLM Architecture Gallery (Raschka)
tags: [model, concept, spine, local-ai, aicp, zero-cost, backend-routing, complexity-scoring, vram]
---

# Model — Local AI ($0 Target)

> [!warning] Ground-truth refresh 2026-12-22 — hardware and serving-plane sections are stale
> The concrete hardware/routing state in this page describes the **AICP-era
> 8GB→19GB VRAM baseline (2026-04)**. The live box has since moved on — verified
> on ai-workstation 2026-12-22:
>
> - **Hardware delivered:** three-card fleet — RTX PRO 6000 Blackwell 96 GB +
>   RTX 5090 32 GB + RTX 4090 24 GB (nvidia-smi), ~257 GB RAM. The "planned
>   19 GB VRAM upgrade" and "Stage 3 hardware-blocked" framing is superseded.
> - **Serving plane:** active profile `qwen4-nvfp4-dual-candidate` — Qwen4 NVFP4
>   oracle @ 512K (vLLM, RTX PRO 6000) + Qwen4-35B-A3B GGUF logic @ 128K
>   (llama.cpp, RTX 5090) + BitNet b1.58 pulse/CPU + BGE-M3/reranker on the
>   4090 (`:8081-:8085` all answering, `/v1/models` probed 2026-12-22).
> - **Model quality verdict (operator, 2026-12-21, verbatim):** *"gpt-oss-120b
>   (oracle :8083), Nemotron-3-Nano-Omni-30B are bad. its the qwen flash next
>   and qwen4 and bonsai 2.5 that are good"* — Bonsai 2.5 (prism-ml ternary
>   27B) is now provisioned on the vault; see
>   [[reference-sovereign-os-current-model-profile-2026-12|Sovereign-OS current
>   models & active profile (2026-12)]].
> - **Gemma-4 note:** the Gemma-4 family entries below (E2B/E4B/26B) reflect
>   AICP's inventory at the time; Gemma-4 artifacts are now real upstream
>   (google/gemma-4-E2B-it live on HF, verified 2026-12-22 in the hub's
>   model-catalog verification pass) — but the serving box runs Qwen4, not
>   Gemma-4.
>
> The **universal routing invariants, patterns, and decision framework in this
> page still stand** — only the concrete instance data is superseded.

## Summary

The Local AI model describes how to reduce AI costs through local inference, model routing, and intelligent fallback — the principles apply regardless of which local inference stack you use. The core pattern is universal: score task complexity, route simple tasks to free local models, reserve expensive cloud APIs for complex reasoning. AICP is one implementation of these patterns; the framework transfers to any multi-model setup.

## Key Insights

- **The $0 target is achievable for routine operations, not all operations.** The routing split is not 100% local — it is local for mechanical tasks and cloud for reasoning tasks. The 80% Claude token reduction target means ~80% of invocations are free; the remaining ~20% (synthesis, evolution, architecture) still use Claude. This is the sustainable equilibrium, not a transitional phase.

- **AICP's complexity scorer is the production routing mechanism.** Every request is scored on task signals: deterministic output? validatable by downstream tools? short context window sufficient? If yes → LocalAI. If no → Claude. The thresholds are profile-configurable, not hardcoded. Profiles like `fleet-light` and `offline` push more to local; `thorough` and `code-review` push more to cloud.

- **Circuit breakers provide reliability without compromising the model.** Each backend (LocalAI, Claude) runs an independent circuit breaker in three states: CLOSED (healthy, route freely), OPEN (failed, route away), HALF_OPEN (recovering, probe cautiously). This means a LocalAI crash does not take down the ecosystem — requests fail over to Claude automatically and circuit closes again when LocalAI recovers.

- **9 loaded models cover distinct capability tiers.** The Qwen3 family (8B, 4B, 30B MoE, fast variant) covers most text tasks. The Gemma4 family (e2b, e4b, 26B MoE) adds multimodal and stronger agentic tool-calling — particularly Gemma 4 E4B's breakthrough reliable multi-step tool execution on 9.6GB. Legacy models (hermes, codellama) cover specialized domains. Embedding models (nomic-embed, bge-reranker) enable semantic search without cloud calls.

- **VRAM is the primary physical constraint.** The Gemma 4 26B model requires 18GB VRAM minimum. The current 8GB baseline makes it unrunnable. The planned upgrade to 19GB unlocks Stage 3: running complex agent reasoning locally, which is the step that moves the routing split from ~40% local to ~80% local.

- **Gemma 4 E4B's tool-calling reliability is the key capability breakthrough.** Prior local models failed unpredictably on multi-step agentic operations (tool calls, structured output, sequential reasoning). Gemma 4 E4B at 9.6GB changed this. It reliably executes multi-step tool sequences — meaning it can run the post-chain, invoke lint, scaffold pages, and update manifests without a human in the loop.

## Deep Analysis

### Generic Local Inference Patterns

The core question is: how do you split work between free local models and paid cloud APIs? Four patterns, from simplest to most sophisticated:

| Pattern | What It Does | When To Use |
|---------|-------------|-------------|
| Single local model | One model handles everything | Solo developer, simple tasks, cost = $0 |
| Router + fallback | Local for routine, cloud for complex | Medium scale, cost optimization |
| Tiered routing | Multiple local models by capability + cloud fallback | Fleet/production, quality-sensitive |
| Cloud-only with caching | No local models, cache frequent prompts | When hardware is limited |

### Local Inference Stack Options

| Stack | Strengths | Requirements |
|-------|-----------|-------------|
| Ollama | Simple setup, broad model support | 8GB+ VRAM |
| llama.cpp / MLX | Maximum performance, fine-tuning | Technical expertise |
| LocalAI | OpenAI-compatible API, drop-in replacement | Docker or bare metal |
| vLLM | Production-grade serving, batching | Varies by model, optimized for multi-GPU |
| LM Studio | GUI, easy model management | Desktop, not server |

### Universal Routing Invariants

These hold regardless of which stack or pattern you choose:

- **Complex reasoning, security review, and novel synthesis always route to cloud** — local models are not reliable enough for high-stakes judgment
- **Circuit breakers must be active on every backend** — no routing without health checks
- **The complexity scorer threshold is the routing mechanism** — not manual human selection
- **The $0 target applies to maintenance, not creation** — knowledge creation remains cloud; routine operations become free

### Fine-Tuning as a $0-Target Tier (NEW 2026-04-17)

The routing model above assumes inference over a fixed catalog of models. With [[src-unsloth-fast-lora-consumer-hardware|Unsloth]] making LoRA fine-tuning feasible on 19 GB VRAM (Qwen3.5-4B and Llama 3.1-8B train on Colab free 16 GB T4), **fine-tuning becomes a META-tier that shapes the catalog itself**. Domain-specific LoRAs produce base+adapter pairs tuned for specific task classes — a methodology-fluent fine-tune of Qwen3.5-4B on the wiki corpus, a coding-specialized fine-tune on a code-review dataset, an agent-tool-use fine-tune for OpenFleet workflows.

> [!info] **The fine-tuning meta-tier changes how the routing catalog is built**
>
> | Layer | Without fine-tuning | With fine-tuning (Unsloth) |
> |-------|--------------------|-----------------------------|
> | Model selection | Pick from HuggingFace catalog | Pick base + fine-tune for task class |
> | Task-specific quality | Limited by generic model fit | Targeted fine-tune closes the gap |
> | Deployment footprint | Full model per task class | One base + many 10-100 MB LoRA adapters |
> | Cost to create a specialized model | Research-lab budget | 2-6 hours on consumer hardware |

**Concrete ecosystem implication**: the wiki itself (525 pages, 3,298 relationships, 16 models, 26 standards as of 2026-04-28) is a candidate SFT training corpus. Unsloth Data Recipes auto-convert structured Markdown into training pairs. A 4-8 hour fine-tune run produces a locally-deployable model that speaks fluent methodology — routable via AICP for wiki-maintenance tasks at $0 per invocation. See [[src-unsloth-fast-lora-consumer-hardware|Unsloth synthesis]] for feasibility math and the Qwopus precedent.

### How to Evaluate a New Model Announcement (NEW 2026-04-17)

With open-weight models landing weekly, the process for evaluating "should I care about this one?" must be stable, short (~1 hour for a defensible decision), and repeatable. See [[open-model-evaluation-framework|Open-Model Evaluation Framework — How to Look at a New Model Announcement]] for the 5-stage process (Identify → Size & Fit → Capability → Deployment → Slot), Principle-4 red-flag mapping, and the 2026-04 worked examples (AirLLM, gpt-oss, Qwopus v3). This is the consumable page to bookmark when a new announcement lands.

### Open-Model Landscape — 2025-2026 Competitive Parity (NEW 2026-04-17)

The $0-target model was designed under a 2024 assumption: **closed frontier models (Claude, GPT-4) decisively outperform open-weight alternatives on reasoning, tool-use, and novel synthesis.** The routing framework treated cloud as the default for anything beyond mechanical tasks, with local reserved for validation/maintenance work. That assumption is no longer true. Between late 2024 and early 2026, the open-weight landscape closed the capability gap from *years* to *months* across the tiers that matter for routing decisions.

> [!info] **2025-2026 Open-Weight Reasoning-Model Landscape**
>
> | Model | Total / Active | License | Released | Approximate closed-model parity |
> |-------|----------------|---------|----------|----------------------------------|
> | DeepSeek V3 / R1 | 671B MoE / 37B active | DeepSeek / MIT | 2024-12 / 2025-01 | GPT-4o class; R1 approaches O1 reasoning |
> | Qwen 3 family | 30B MoE, 72B dense, etc. | Apache 2.0 | 2025 H1 | GPT-4 class benchmarks; Claude 3.5 tool use |
> | Llama 3.3 / Llama 4 | 70B, 405B, MoE variants | Meta community | 2024-12 / 2025 | GPT-4o parity; Llama 4 approaches Sonnet 4 |
> | Mistral Large 3 | ~120B MoE | Mistral commercial / research | 2025 H1 | Claude 3.5 on most tasks |
> | [[src-gpt-oss-openai-open-weight-moe\|**gpt-oss 20b / 120b**]] | **21B / 3.6B · 117B / 5.1B** | **Apache 2.0** | **2025-08** | **GPT-5 reasoning-light / Claude 4 tool-use** |
> | [[src-qwopus-claude-opus-reasoning-distilled-qwen-27b\|Qwopus 27B distilled]] | 27B dense + LoRA | Apache 2.0 | 2025 H2 | Opus 4.6 on reasoning tasks |
> | Hermes 4 | 70B fine-tuned | Llama derivative | 2025 H2 | Agentic tool-use SOTA |
> | [[src-kimi-k2-6-moonshot-agent-swarm\|**Kimi K2.6 (NEW 2026-04-22)**]] | **1T / 32B active MoE · 384 experts · MLA** | **modified MIT** | **2026-04-20** | **LEADS Opus 4.6 + GPT-5.4 on agentic (HLE-Full 54.0) and real-world coding (SWE-Bench Pro 58.6); 300-sub-agent swarm native** |

**The strategic shift** — the question "can I do this locally at $0?" changed from "maybe for batch work" in 2024 to **"yes at interactive latency on consumer hardware"** in 2026. The closed-frontier advantage narrowed to: maximum-stakes novel synthesis, very long-context work (>200K), benchmark absolute leadership, and reasoning efficiency (token count per equivalent-quality answer).

**For the routing model, this means:**

1. **More tiers are local-reachable.** Previously local covered simple → moderate. Now local covers simple → substantive. Only novel / architectural / very-long-context remains cloud-only.
2. **Model sovereignty is a first-class dimension.** Apache-2.0 models (Qwen 3, gpt-oss, Qwopus) can be bundled with deployments, fine-tuned, audited. This matters for OpenFleet agent distribution, AICP deployment, and the wiki's teaching-for-adoption model.
3. **The $0-target 80% claim is structurally reachable — the blocker is integration, not capability.** AICP's Stage 5 target ("80%+ Claude token reduction") was modeled as hardware-blocked (19 GB VRAM upgrade). It is now **tool-integration-blocked**: select the open-weight models, wire them into the complexity scorer, fine-tune routing thresholds per task class.

**Principle-4 footnote.** "Open-weight" is a declaration. Its verification varies by dimension: **weights downloadable = yes**; **training reproducible = no** (no training data, no RLHF recipe released for most of these). The honest framing for the wiki and for downstream consumers: gpt-oss / Llama / Qwen are *deployable* openly; they are NOT *reproducible* openly. Depending on the consumer's threat model, that distinction may or may not matter, but it must be DECLARED explicitly. See [[declarations-are-aspirational-until-infrastructure-verifies-them|Principle — Declarations Aspirational Until Verified]].

### Disk-Offload as a New Routing Tier — AirLLM (NEW 2026-04-17)

[[src-airllm-layer-wise-inference-nvme-ssd-offload|AirLLM]] adds a strategy orthogonal to every prior approach in this model: instead of fitting a smaller model into VRAM (quantization, distillation, MoE-aware loading) or using unified memory (Apple Silicon), it **keeps the model on an NVMe SSD and streams one transformer layer at a time into VRAM**. A 70B model runs on 4 GB VRAM; a 405B model runs on 8 GB VRAM. The trade-off is brutal and transparent: the bottleneck moves from VRAM capacity to disk bandwidth. A 4-bit-quantized 70B model on Gen4 NVMe ≈ 5.7 seconds per token — unusable for interactive work, tolerable for overnight batch, excellent for capability validation.

> [!info] **Extended routing stack — AirLLM adds a local-batch tier**
>
> | Tier | Target | Latency | Fits when |
> |------|--------|---------|-----------|
> | **local-interactive** | Qwen3, Gemma4 in-VRAM | 10-60 tok/s | Short-context deterministic tasks, tool calls, real-time |
> | **local-reasoning** | Qwopus 27B (needs 19GB VRAM) | 10-30 tok/s | Complex reasoning + tool-calling, still real-time |
> | **local-batch (NEW via AirLLM)** | 70B-405B streamed from NVMe | 0.05-2 tok/s | Offline synthesis, corpus extraction, privacy-locked overnight runs, capability validation before cloud spend |
> | **cloud-light** | Opus 4.6 + medium effort | seconds | Context-heavy, inference-reliant |
> | **cloud-standard** | Opus 4.7 + high effort | seconds | Standard implementation |
> | **cloud-heavy** | Opus 4.7 + xhigh effort | seconds | Architecture, novel synthesis |

**The new dimension: VRAM sets the *latency floor*; NVMe capacity sets the *capability ceiling*.** With 19 GB VRAM alone, a 70B model does not fit (40 GB Q4) and cannot run. With 19 GB VRAM + AirLLM + enough free NVMe, it runs at ~5.7 s/tok — slow, but locally viable for batch work. These are complementary, not competing: Qwopus/Gemma4 cover interactive reasoning; AirLLM covers offline capability validation that was previously only cloud-feasible.

**When to choose the local-batch tier:**
- Prototyping whether a 70B-class model is worth cloud spend for a specific task class before paying
- Offline corpus work where wall-clock is measured in hours and cost must be $0
- Privacy-sensitive inference where data cannot leave the host
- Capability ceiling experiments — "does this task need more than a distilled 27B?"

**When NOT to choose local-batch:**
- Any interactive chat or agent loop (time-to-first-token is seconds-to-minutes)
- Multi-user serving (sequential architecture, no batch across requests)
- Any SLA tighter than "overnight"

**Concrete trade-off for operator's 19 GB VRAM:**
- Interactive/reasoning ≤27B: in-VRAM (Qwopus, Gemma4) at 10-30 tok/s
- Batch capability validation 70B-405B: AirLLM at 0.05-2 tok/s, via NVMe SSD free space
- The NVMe drive (its generation, its free space) becomes the load-bearing hardware for this tier — it is the physical substrate the model lives on while running.

**Principle-4 footnote.** AirLLM's marketing ("70B on 4GB *without quantization*") is a classroom instance of [[structural-compliance-is-not-operational-compliance|Structural Compliance Is Not Operational Compliance]] — structurally true, operationally aspirational without a latency SLO. See the [[src-airllm-layer-wise-inference-nvme-ssd-offload|synthesis page]] for the full derivation. For AICP routing, the honest declaration is "70B on 4GB VRAM at ≤0.2 tok/s via NVMe streaming" — the latency context is what makes the declaration verifiable, and therefore usable in a routing decision.

### Kimi K2.6 — Agentic Frontier at 1/20th Cost, Dual-Slot (NEW 2026-04-22)

[[src-kimi-k2-6-moonshot-agent-swarm|Kimi K2.6]] (Moonshot AI, released 2026-04-20, modified-MIT) is a **1T-total / 32B-active-per-token MoE** with 384 experts, MLA attention, 256K context, native INT4 via quantization-aware training, and a **300-sub-agent · 4,000-step · 12+h autonomous-execution** Agent Swarm that is a *model-native* capability (not an application pattern). On elite benchmarks, K2.6 **leads the closed frontier on agentic tasks** (HLE-Full with Tools: 54.0 vs Opus 4.6 at 53.0 and GPT-5.4 at 52.1) and on **real-world coding** (SWE-Bench Pro: 58.6, top rank). It trails on pure math (AIME 2026: 96.4 vs GPT-5.4 at 99.2) and multimodal (MMMU-Pro: 79.4 vs Gemini 3.1 Pro at 83.0).

The strategic point: **K2.6 is the first open-weight model to top the closed frontier on the benchmarks that matter for the operator's workloads** — and its OpenRouter pricing is **$0.80 per M input tokens · $3.50 per M output tokens**, ~**1/20th of Claude Opus 4.6**. This is not "approaching parity." This is a phase change in the economics of premium routing.

K2.6 slots in **two tiers simultaneously** on the operator's hardware (19 GB VRAM + 64 GB RAM incoming + RAID 0 NVMe with large swap):

> [!info] **K2.6 dual-slot in the routing stack**
>
> | Deployment | Tier | Latency | Cost | Use when |
> |---|---|---|---|---|
> | **OpenRouter → K2.6 (primary)** | premium/routing | seconds (first token) | $0.80/$3.50 per M | Default for agentic, coding, long-horizon work — replaces the "route to Claude" default for operator's workloads |
> | **KTransformers → K2.6 Q2 (340 GB) on NVMe + 64 GB RAM + swap** | local-batch-frontier | ~3-10 tok/s realistic (needs benchmarking) | $0 + electricity | Offline frontier capability, privacy-locked runs, no-API-key environments, $0-target experiments |
> | **Direct Moonshot API / Agent Platform** | premium/swarm | seconds | similar to OpenRouter | When full 300-sub-agent Agent Swarm programmatic invocation is required (OpenRouter may not expose full swarm API) |

**Revised 4-tier + disk routing stack (post-K2.6):**

> [!info] **2026-04-22 unified routing stack**
>
> | Tier | Target | Latency | Cost | Fits |
> |---|---|---|---|---|
> | **local-interactive** | Qwen3-8B, gpt-oss-20b, Gemma4 in VRAM | 10-60 tok/s | $0 | Short-context deterministic, tool calls |
> | **local-reasoning** | Qwopus 27B, gpt-oss-120b MoE-offload | 3-30 tok/s | $0 | Complex reasoning + tool-calling |
> | **local-batch** | AirLLM 70B-405B, K2.6 Q2 via KTransformers | 0.05-10 tok/s | $0 | Offline, privacy, overnight, frontier-local |
> | **premium-cheap-online (NEW via K2.6)** | OpenRouter → K2.6 | seconds to first token | $0.80/$3.50 per M | **Default for agentic, coding, long-horizon (replaces Claude default)** |
> | **cloud-light** | Opus 4.6 medium effort | seconds | $3/$15 per M (approx) | Context-heavy fallback |
> | **cloud-standard** | Opus 4.7 high effort | seconds | $15/$75 per M (approx) | Max stakes novel synthesis, very long context |
> | **cloud-heavy** | Opus 4.7 xhigh effort | seconds | $15+/$75+ per M | Architecture, deep review |

**The structural shift.** With Claude Opus as the routing default, the cost-optimization lever was "route more to local." With **K2.6 on OpenRouter as the premium-cheap default, the lever becomes "route more to K2.6, keep Claude for the fraction where it still wins."** Pure math, very long context >200K, and a handful of creative/writing tasks remain Opus-favored; everything else becomes K2.6-favored at ~5% of the per-token cost.

**For the 5-day self-autonomous workstation plan** (operator's Claude Code subscription transitions 2026-04-27): K2.6 via OpenRouter is the single highest-leverage move to make **before the deadline** — Claude Code CLI honors `ANTHROPIC_BASE_URL` + `ANTHROPIC_API_KEY` env vars and can route to OpenAI-compatible endpoints. Validating K2.6-via-OpenRouter as a Claude-Code backend on day 1 de-risks the entire week.

**Principle-4 footnote.** "K2.6 beats Opus 4.6 on agentic" is a vendor/benchmark declaration. Verification trail: primary sources (Moonshot blog, SiliconANGLE, MarkTechPost dated 2026-04-20) cross-validate benchmark numbers; The Decoder and BuildFastWithAI independently confirm the ranking. **Independent production verification on operator's actual workloads (wiki synthesis, DevOps orchestration, multi-step research) is PENDING** — the declaration is verified at benchmark layer but aspirational at operator-workload layer until Day-1 A/B testing lands. See [[src-kimi-k2-6-moonshot-agent-swarm|the synthesis page]] for the full State-of-Knowledge verification table.

### Cloud Model Selection — Opus 4.6 vs 4.7 (NEW 2026-04-16)

With Opus 4.7's launch, the "route to cloud" decision gains a model dimension. Not all cloud tasks should go to the same model:

> [!info] **Three-tier cloud routing**
>
> | Tier | Cloud model | Effort level | Use when |
> |---|---|---|---|
> | **Cloud-light** | Opus 4.6 + medium effort | Extended thinking available, cheaper tokenizer | Context-heavy tasks, prompts relying on inference, backward-compat |
> | **Cloud-standard** | Opus 4.7 + high effort | Adaptive thinking, better memory, literal following | Standard implementation, explicit task specs, multi-turn with scratchpad |
> | **Cloud-heavy** | Opus 4.7 + xhigh effort | Maximum reasoning for complex problems | Architecture decisions, novel synthesis, deep code review |
>
> Combined with local routing: `simple → local ($0) → moderate → cloud-light → complex → cloud-standard → novel → cloud-heavy`
>
> This extends the AICP complexity scorer from a binary decision (local/cloud) to a 4-tier routing stack. The additional tiers add granularity without changing the scoring mechanism — same complexity signal, more routing targets.

**The 35% tokenizer cost matters for routing decisions.** A task that fits comfortably in Opus 4.6's token budget may be 35% more expensive on 4.7. For context-heavy operations (large CLAUDE.md, many skills loaded, long conversation), 4.6 is cheaper per message. The routing decision should factor token economics alongside capability needs.

---

### Instance — AICP Routing

> [!info] The following sections describe AICP's specific implementation of the routing patterns above. Your stack may use different models, different thresholds, and different infrastructure.

The [[aicp|AICP]] (AI Control Platform) is this ecosystem's orchestration layer: it scores task complexity, checks circuit breaker states, and routes deterministically-validatable tasks (status checks, index rebuilds, manifest regeneration, lint) to LocalAI, while reserving Claude for complex reasoning (architecture decisions, deep synthesis, security review).

### The 5-Stage LocalAI Independence Roadmap

[[aicp|AICP]] defines a concrete roadmap with current status:

> [!info] Roadmap status
>
> | Stage | Goal | Status |
> |-------|------|--------|
> | 1 | Make LocalAI functional — models loaded, GPU acceleration, health endpoint | Complete |
> | 2 | Route simple operations to LocalAI — complexity scorer implemented | Complete |
> | 3 | Progressive offload — heartbeats, reviews, status checks, index rebuilds | **Blocked: needs 19GB VRAM** |
> | 4 | Reliability and failover — circuit breakers tuned, DLQ implemented | Planned |
> | 5 | Near-independent operation — 80%+ Claude token reduction achieved | Target state |

Stage 1 and 2 are done. Stage 3 is the hardware-blocked inflection point. Until then, the system routes ~40% of operations locally; after the VRAM upgrade, target is ~80%.

### The Routing Decision Framework

The [[local-model-vs-cloud-api-for-routine-operations|Decision — Local Model vs Cloud API for Routine Operations]] formalizes the routing logic:

> [!tip] Route to LocalAI when:
> - Output is deterministically validatable (e.g., `tools.validate` will catch errors)
> - Task fits in a short context window (4K-8K tokens)
> - Task is mechanical and repeatable (manifest regeneration, lint, scaffold generation)
> - Latency matters more than quality (heartbeats, status polling)
> - Cost matters (batch operations over many wiki pages)

> [!warning] Route to Claude when:
> - Task requires novel cross-domain synthesis
> - Output is not externally validatable (architectural decisions, security review)
> - Context window is large (full codebase analysis, deep-dive evolution)
> - The task is a one-off judgment call rather than a routine operation
> - Stakes are high and failure is expensive

**The quality threshold is per-profile, not global.** The `fleet-light` profile aggressively pushes to local (threshold 0.3); `code-review` pulls toward cloud (threshold 0.8). A wiki post-chain run uses `fleet-light`; an evolution synthesis session uses `thorough`.

### The Backend Architecture

AICP's routing stack:

```
Request → Complexity Scorer → Profile Threshold Check
    ↓ below threshold           ↓ above threshold
  LocalAI Circuit Breaker     Claude Circuit Breaker
    ↓ CLOSED                    ↓ CLOSED
  LocalAI (free, fast)         Claude (paid, powerful)
    ↓ OPEN (circuit tripped)
  Fallback to Claude
```

The circuit breaker prevents cascading failures. If LocalAI becomes unavailable (model loading, GPU OOM, network issue on the OpenAI-compatible endpoint), the circuit trips, and all traffic flows to Claude until LocalAI recovers. This keeps the ecosystem operational even when the local backend is unhealthy.

### The 9 Loaded Models and Their Roles

The current model inventory reflects deliberate capability coverage:

- **Qwen3-8B** — General text tasks, fast inference, default routing target
- **Qwen3-4B** — Ultra-fast, for simple status checks and heartbeats
- **Qwen3-30B MoE** — Higher-quality reasoning locally, for tasks just below the cloud threshold
- **Qwen3-fast** — Optimized for latency-sensitive operations
- **Gemma4-E2B** — Lightweight multimodal
- **Gemma4-E4B** — Reliable multi-step tool calling (the Stage 3 unlock)
- **Gemma4-26B MoE** — Complex agent reasoning locally (blocked on 19GB VRAM)
- **Hermes-3B / CodeLlama** — Specialized legacy models
- **nomic-embed + bge-reranker** — Semantic search and reranking without cloud

### What Remains Cloud-Only

After Stage 5, these operations will still route to Claude:
- First-pass synthesis of novel concepts with no existing wiki coverage
- Cross-domain pattern recognition requiring >100K token context
- Security review of system architecture changes
- Evolution of seed pages to canonical status (judgment-heavy)
- Resolving contradictions between existing pages

The $0 target is for routine wiki maintenance and fleet operations, not for knowledge creation. Knowledge creation remains Claude's domain; maintenance becomes local's domain.

### Hardware Dependency and the Upgrade Path

> [!note] Personal context — this ecosystem's specific hardware situation
> The current baseline is 8GB VRAM with a planned upgrade to 19GB. AICP Stages 1-2 were built on 8GB intentionally to validate the routing model before investing in hardware. The 19GB upgrade enables Gemma4-26B MoE, simultaneous model loading, and Stage 3-4 progressive offload.

The general principle: build the routing infrastructure first, scale the hardware second. VRAM is the primary physical constraint for any local inference setup — it determines which models you can run and how many simultaneously. The routing architecture should be validated on minimal hardware before scaling up.

### Key Pages

| Page | Layer | Role in the model |
|------|-------|-------------------|
| [[aicp|AICP]] | concept | The orchestration and routing platform |
| [[local-llm-quantization|Local LLM Quantization]] | concept | How large models run on consumer hardware |
| [[local-model-vs-cloud-api-for-routine-operations|Decision — Local Model vs Cloud API for Routine Operations]] | decision | The formal routing decision framework |
| [[gateway-centric-routing|Gateway-Centric Routing]] | pattern | Architectural pattern for traffic routing |
| [[deterministic-shell-llm-core|Deterministic Shell, LLM Core]] | pattern | Wrapper pattern keeping LLM inside deterministic orchestration |
| [[adapters-never-raise-failure-as-data-at-integration-boundaries\|Adapters Never Raise — Failure as Data]] | pattern | The pattern AICP's circuit breakers IMPLEMENT. LocalAI/Claude backend calls never raise; they return structured health results (CLOSED/OPEN/HALF_OPEN). Failure-as-data is what makes the routing decision mechanical and the fallback chain composable. Added 2026-04-15. |

### Lessons Learned

| Lesson | What was learned |
|--------|-----------------|
| [[cli-tools-beat-mcp-for-token-efficiency|CLI Tools Beat MCP for Token Efficiency]] | Build routing infrastructure before scaling hardware. AICP Stages 1-2 were built on 8GB VRAM intentionally — validate the routing model before investing in hardware. |
| [[hardcoded-instances-fail-build-frameworks-not-solutions|Hardcoded Instances Fail — Build Frameworks Not Solutions]] | The $0 target applies to maintenance, not creation. The routing framework (complexity scoring → threshold → local/cloud) is the reusable pattern; AICP is one instance. |
| [[infrastructure-must-be-reproducible-not-manual|Infrastructure Must Be Reproducible, Not Manual]] | Circuit breakers, fallback chains, and health checks must be automated — manual intervention for local inference failures defeats the $0 target. |

### State of Knowledge

> [!success] Well-covered
> - The 5-stage roadmap with clear status per stage
> - Routing decision framework (when local vs cloud)
> - Circuit breaker reliability model (CLOSED/OPEN/HALF_OPEN)
> - The 9 loaded models and their distinct capability tiers

> [!warning] Thin or missing
> - Empirical routing split data (Stage 3 not yet operational)
> - Context window overflow handling strategy
> - Profile auto-selection logic (manual vs automatic per operation)

### How to Adopt

> [!info] What you need
> - LocalAI or compatible OpenAI-endpoint server running locally
> - AICP installed with complexity scorer and circuit breaker modules
> - At minimum 8GB VRAM for Stages 1-2; 19GB for Stage 3+
> - Routing profiles configured per operation type

> [!warning] Invariants (do not change per project)
> - Complex reasoning, security review, and novel synthesis always route to cloud
> - Circuit breakers must be active on every backend — no routing without health checks
> - The complexity scorer threshold is the routing mechanism, not manual selection

> [!tip] Per-project adaptations
> - Profile thresholds vary by risk tolerance (`fleet-light` at 0.3 vs `code-review` at 0.8)
> - Model selection depends on available VRAM and task mix
> - The "what remains cloud-only" list may shrink as local models improve

### Breakthrough Evidence — Small Models Can Win (NEW 2026-04-14)

Three 2026 sources collectively overturn the assumption that $0 local AI requires accepting lower output quality — they demonstrate that small, targeted models can match or exceed frontier models on specific task classes.

**[[src-autobe-compiler-verified-backend-generation|AutoBE]]: Cost, Not Quality, Is Model-Dependent**

AutoBE's compiler-verified backend generator ran Qwen 3.5-27B at 25x lower cost than Claude Opus 4.6, achieving 100% compilation across generated backends. The critical finding: model capability differences in this system affected *retry count*, not *final output quality*. A weaker model simply retried more times before converging — but it converged. This empirically validates the routing model's core claim: for tasks with deterministic validators (compilers, linters, schema validators), local models are not a quality compromise, they are a cost optimization. The structural guarantee lives in the verification loop, not the model. See [[deterministic-shell-llm-core|Deterministic Shell, LLM Core]] for the pattern.

**[[src-hrm-trm-tiny-recursion-models|HRM/TRM]]: Recursion Beats Scale for Reasoning Tasks**

Hierarchical Recurrent Models (27M parameters) and Token Recurrent Models (7M parameters) beat GPT-5 and Claude 4 Opus on ARC-AGI tasks by applying multi-step recursive computation at inference time rather than relying on parameter mass. This directly challenges the premise that Stage 3 requires the 26B Gemma4 MoE — for structured reasoning tasks with defined problem spaces, sub-gigabyte models with recursive inference may match much larger models at a fraction of VRAM cost. The implication for the routing model: the VRAM constraint on Stage 3 may be a false ceiling for certain task categories.

**[[src-sebastianraschka-llm-architecture-gallery|LLM Architecture Gallery]]: MLA+MoE Convergence Normalizes Local-Cloud Parity**

Raschka's 2026 gallery documents that top model architectures have converged around Multi-head Latent Attention (MLA) + Mixture-of-Experts (MoE) — DeepSeek V3 and Mistral Large 3 use near-identical templates. Active parameter fractions of 3-10% are the norm: a 30B MoE model activates only 3B parameters per token. This means the quality gap between a local 30B MoE (e.g., Qwen3-30B MoE, already loaded) and a cloud 200B+ dense model is smaller than raw parameter counts suggest. For routing decisions, the relevant comparison is not total parameters — it is activated parameters per inference pass.

**[[src-qwopus-claude-opus-reasoning-distilled-qwen-27b|Qwopus]]: Reasoning Distillation Makes Opus-Style Local (NEW 2026-04-15)**

Developer Jackrong distilled Claude Opus 4.6's chain-of-thought reasoning into Qwen3.5-27B via LoRA fine-tuning, producing the Qwopus family. v3 uses **structural alignment** (training the model to reason step-by-step faithfully) + explicit tool-calling reinforcement. Reported: 95.73% on HumanEval; coding output beat Google's Gemma 4 (41B params) despite being 27B. Runs on Apple MacBook 32GB unified memory via GGUF + LM Studio. **1M+ downloads across the model family.** Claude Code and OpenCode compatibility tested and working without patches. Full training pipeline (Qwen base → Unsloth → LoRA → response-only fine-tuning → GGUF) published on GitHub — fully reproducible on Colab.

> [!success] **Stage 3 is no longer "future" — it's "select the right model now"**
>
> Before Qwopus: Stage 3 (complex reasoning local) was gated on the 19GB VRAM upgrade + the Gemma4-E4B landing. After Qwopus: a 27B reasoning-distilled model runs on consumer hardware today, with tool-calling intact, preserving "full thinking mode." The AICP Stage 3 roadmap gains a concrete Tier 2-3 model candidate. The routing-portfolio strategy graduates from architectural plan to operational reality.

**The fourth converging data point on training-matters-more-than-size:** AutoBE (Qwen 25× cheaper than Opus with verification) + HRM/TRM (27M beats GPT-5 on ARC-AGI) + MLA/MoE convergence (3-10% active params) + **Qwopus (27B distilled beats 41B undistilled)**. Four independent mechanisms arrive at the same conclusion: **training methodology dominates parameter count for structured reasoning tasks**. The empirical case for $0 local inference is stronger than Stage 3's original design assumed.

> [!info] **Synthesis: What this means for the routing model**
>
> | Prior assumption | Updated by evidence |
> |-----------------|-------------------|
> | Local models produce lower quality | Quality equals cloud when a verifier exists (AutoBE: 100% compilation) |
> | Stage 3 requires 26B VRAM-heavy models | Recursive 7-27M models may cover structured reasoning (HRM/TRM) |
> | 30B local << 200B+ cloud | MoE active fraction narrows the gap; 30B MoE ≈ 3B active params (Architecture Gallery) |
> | Cost reduction requires quality tradeoff | Cost reduction = more retries, same output — tradeoff is latency not quality |
>
> The routing model's VRAM-gated roadmap remains valid for current deployed models, but the theoretical ceiling for local quality is higher than Stage 3's assumptions. The $0 target applies to MORE operations than originally scoped.

### Context Depth and Routing Tier Connection (NEW)

AICP's complexity scoring tiers (simple → moderate → complex → cloud-only) parallel the context engineering tier system (lightweight → capable → expert). The connection: a task routed to a local model should also receive LESS context (lightweight tier) because local models have smaller context windows and lower comprehension. A task routed to Claude (cloud) can receive full expert-tier context. This means routing decisions inform context injection depth — the two tier systems are complementary, not independent. See [[model-context-engineering|Model — Context Engineering]] for the tier definitions and [[tier-based-context-depth-trust-earned-through-approval-rates|Tier-Based Context Depth]] for trust-earned depth.

## Open Questions

> [!question] Empirical routing split after Stage 3
> The 80% target is an estimate. Actual measurement requires Stage 3 to be operational.

> [!question] ~~Can the post-chain run entirely on local models?~~
> **RESOLVED:** Post-chain is already pure Python — no LLM needed, already $0. Evolution pipeline can route to local models via AICP.
> Stage 3 targets this, but validation of complex relationship synthesis may still require Claude.

> [!question] Context window as a hidden routing constraint
> Qwen3-8B has a 32K context limit; tasks involving full wiki analysis exceed this. How should the router handle context overflow — split the task, or escalate to cloud?

> [!question] Profile auto-selection
> Should the pipeline auto-select the AICP profile based on the operation being run, or should profiles be set manually per session?

### How This Connects — Navigate From Here

> [!abstract] From This Page → Related Knowledge
>
> | Direction | Go To |
> |-----------|-------|
> | **MCP and CLI integration** | [[model-mcp-cli-integration|Model — MCP and CLI Integration]] |
> | **Ecosystem architecture** | [[model-ecosystem|Model — Ecosystem Architecture]] |
> | **AICP project profile** | [[aicp|AICP]] |
> | **Automation pipelines** | [[model-automation-pipelines|Model — Automation and Pipelines]] |

## Relationships

- BUILDS ON: [[aicp|AICP]]
- BUILDS ON: [[local-llm-quantization|Local LLM Quantization]]
- FEEDS INTO: [[model-automation-pipelines|Model — Automation and Pipelines]]
- FEEDS INTO: [[model-quality-failure-prevention|Model — Quality and Failure Prevention]]
- RELATES TO: [[model-sfif-architecture|Model — SFIF and Architecture]]
- IMPLEMENTS: [[local-model-vs-cloud-api-for-routine-operations|Decision — Local Model vs Cloud API for Routine Operations]]
- COMPARES TO: [[gateway-centric-routing|Gateway-Centric Routing]]

## Backlinks

[[aicp|AICP]]
[[local-llm-quantization|Local LLM Quantization]]
[[model-automation-pipelines|Model — Automation and Pipelines]]
[[model-quality-failure-prevention|Model — Quality and Failure Prevention]]
[[model-sfif-architecture|Model — SFIF and Architecture]]
[[local-model-vs-cloud-api-for-routine-operations|Decision — Local Model vs Cloud API for Routine Operations]]
[[gateway-centric-routing|Gateway-Centric Routing]]
[[identity-profile|AICP — Identity Profile]]
[[agent-execution-cost-optimization-stack|Agent Execution Cost Optimization Stack]]
[[4-tier-router-with-profiles-over-hardcoded-routing|Decision — 4-Tier Router with Configurable Profiles over Hardcoded Routing]]
[[asymmetric-kv-cache-quantization-q4-keys-q2-values|Decision — Asymmetric KV Cache Quantization (q4_0 Keys + q2_K Values) for Qwen3 Models]]
[[extended-to-adaptive-thinking-migration|Decision — Extended Thinking to Adaptive Thinking Migration]]
[[localai-over-ollama-vllm-for-multi-model-orchestration|Decision — LocalAI v4.1.3 over Ollama / vLLM for multi-model orchestration under a VRAM constraint]]
[[qwen3-8b-as-main-reasoning-model|Decision — Qwen3-8B as AICP's Main Reasoning Model (over Hermes-7B, CodeLlama-7B, Gemma-3 4B)]]
[[if-you-can-verify-you-converge|If You Can Verify, You Converge]]
[[post-anthropic-self-autonomous-stack|Milestone: Post-Anthropic Self-Autonomous AI Stack]]
[[model-notebooklm|Model — NotebookLM]]
[[open-model-evaluation-framework|Open-Model Evaluation Framework — How to Look at a New Model Announcement]]
[[profile-as-coordination-bundle|Profile as Coordination Bundle]]
[[second-brain-custom-model-strategy|Second-Brain Custom Model — Training Strategy and Roadmap]]
[[2026-04-17-session-summary|Session 2026-04-17 Summary]]
[[single-active-backend-with-lru-eviction|Single-Active Backend with LRU Eviction]]
[[src-airllm-layer-wise-inference-nvme-ssd-offload|Synthesis — AirLLM: Layer-Wise Inference with NVMe SSD Offload]]
[[src-hrm-trm-tiny-recursion-models|Synthesis — HRM/TRM: Tiny Recursive Models (27M/7M parameters) Beat Frontier LLMs on ARC-AGI — Latent-Space Recursion, Two-Timescale Networks, and the Anti-Scaling Data Point (transcript-derived)]]
[[src-kimi-k2-6-claude-code-ollama-cloud|Synthesis — Kimi K2.6: Agentic Coding on Ollama Cloud]]
[[src-kimi-k2-6-moonshot-agent-swarm|Synthesis — Kimi K2.6: Moonshot's 1T/32B-Active Open-Weight Agentic Frontier Model]]
[[src-omnivoice-tts-600-languages|Synthesis — OmniVoice: Open-Source TTS Supporting 600+ Languages]]
[[src-2026-04-17-directive-open-model-ingestion-triad|Synthesis — Operator Directive (2026-04-17): The Open-Model Ingestion Triad — AirLLM + NVMe disk-offload question, the gpt-oss 'Open Models Now Compete' push, and the 'I don't know where to look' meta-question that forged the Open-Model Evaluation Framework]]
[[src-2026-04-17-directive-unsloth-lora-feasibility|Synthesis — Operator Directive (2026-04-17): Unsloth + LoRA Feasibility — 'Is This Really Possible on My Small GPUs?' — the Directive That Forged the Unsloth Synthesis and Reframed Fine-Tuning as a Zero-Cost Weekend Project]]
[[src-prime-intellect-prime-rl-async-rl-training-at-scale|Synthesis — Prime Intellect PRIME-RL: Async RL Training at Scale (1000+ GPUs, FSDP2 + vLLM, Used to Train RLM-Qwen3-8B)]]
[[src-qwen3-6-27b-dense-beats-397b-moe-agentic-coding|Synthesis — Qwen3.6-27B: Dense 27B Beats 397B MoE on Agentic Coding]]
[[src-qwopus-claude-opus-reasoning-distilled-qwen-27b|Synthesis — Qwopus — Claude Opus 4.6 Reasoning Distilled into Local Qwen 27B]]
[[src-rlm-recursive-language-models-mit-oasys|Synthesis — RLM (Recursive Language Models): Task-Agnostic Inference for Near-Infinite Contexts via REPL + Recursion (MIT OASYS, Dec 2025)]]
[[src-rlm-empirical-findings-oolong-browsecomp-rlm-qwen3-8b|Synthesis — RLM Empirical Findings: OOLONG, BrowseComp-Plus, and RLM-Qwen3-8B Approaching GPT-5 (Oct 2025 blogpost + Dec 2025/Jan 2026 arXiv 2512.24601)]]
[[src-rlm-paper-deep-dive-table-1-training-recipe-six-observations|Synthesis — RLM Paper Deep Dive: Table 1 Across 4 Tasks, RLM-Qwen3-8B Training Recipe (48 H100 hrs / prime-rl / 1000 trajectories), and Six Observations (arXiv 2512.24601 v2 Jan 2026)]]
[[src-qwen3-6-27b-2-bit-26-tool-calls-unsloth-discussion|Synthesis — Unsloth GGUF: 2-bit Qwen3.6-27B Made 26 Tool Calls]]
[[src-unsloth-fast-lora-consumer-hardware|Synthesis — Unsloth: Fast LoRA Fine-Tuning on Consumer Hardware]]
[[src-gpt-oss-hugging-face-model-cards|Synthesis — gpt-oss-20b & gpt-oss-120b Hugging Face model cards: adoption data, per-provider serving economics, and reasoning-effort benchmarks]]
[[src-gpt-oss-openai-open-weight-moe|Synthesis — gpt-oss: OpenAI's Apache-2.0 Open-Weight MoE Models (20b + 120b)]]
[[T001-test-openai-backend|Test OpenAI backend with LocalAI]]
[[2026-consumer-hardware-ai-stack|The 2026 Consumer-Hardware AI Stack — Strategic Synthesis]]
[[three-layer-autocomplete-chain-validated-in-production-fleet|Three-layer autocomplete chain validated in production fleet operation]]
