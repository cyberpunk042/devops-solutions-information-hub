---
title: "Synthesis — AICP Pattern: Single-Active Backend with LRU Eviction (2026-04-18)"
aliases:
  - "Synthesis — AICP Single-Active Backend LRU Eviction"
  - "Single Active Backend with LRU Eviction — Vault Synthesis"
type: source-synthesis
domain: ai-infrastructure
status: synthesized
confidence: high
maturity: seed
layer: 1
created: 2026-12-26
updated: 2026-12-26
sources:
  - id: aicp-single-active-backend-pattern-draft
    type: article
    file: raw/articles/from-aicp/patterns/01_drafts/single-active-backend-with-lru-eviction.md
    title: "Pattern: Single-Active Backend with LRU Eviction (AICP contribution draft, 2026-04-18)"
    description: "AICP's 159-line contribution pattern spec for the runtime constraint that makes a 9-model library viable on one 8GB GPU: at most ONE backend per (resource-class, capability) tuple loaded at a time; a needed slot evicts the least-recently-used backend in that class; classes partition (one GPU chat model + one CPU embedder + one CPU reranker coexist under LOCALAI_MAX_ACTIVE_BACKENDS=3). Four correctness properties (atomic switch, predictable warm-vs-cold timing 10-80s cold / ms warm, configurable concurrency per class, watchdog complement — LRU evicts by usage, watchdog by health), five instances (8GB baseline, LocalAI v4.x watchdog idle-15m/busy-10m, default profile LLAMACPP_PARALLEL=2, dual-gpu profile keeping MAX=3 for coherence while loading the 18GB MoE across 8+11GB), when-to-apply/when-NOT (vLLM one-model-per-instance is the CONTRAST pattern; pipelined multi-model requests need always-loaded), and the single-active cost table with mitigations (warmup at deploy, routing hysteresis against thrash). The pattern's correctness is independent of resource size — the 19GB dual-GPU upgrade still runs MAX=3."
    author: AICP (contributed_by aicp, from ~/devops-expert-local-ai)
    ingested: 2026-04-18
  - id: live-carrier-probe-2026-12-26
    type: observation
    project: devops-solutions-information-hub
    path: "ps aux (vllm/llama-server args) + nvidia-smi + /etc/sovereign-os/active-runtime-profile (read-only)"
    description: "Read-only probe 2026-12-26 ~23:4x UTC on ai-workstation confirming the pattern's live carrier under sovereign-os: qwen4-nvfp4-dual-candidate profile serves :8081 BitNet llama-server (CPU-tier micro model) + :8082 gpu-logic Qwen4-35B-A3B GGUF (--ctx-size 131072 --parallel 1 --load-mode mmap --lazy-mode on --split-mode none) + :8083 gpu-oracle vLLM Qwen4-35B-A3B-NVFP4 (--max-model-len 524288 --gpu-memory-utilization 0.92 --max-num-seqs 1) + :8084 gpu-embed BAAI-bge-m3 vLLM (--gpu-memory-utilization 0.15) + :8085 gpu-rerank BAAI-bge-reranker-v2-m3 vLLM (--gpu-memory-utilization 0.15); three-card fleet (RTX PRO 6000 Blackwell 96GB + RTX 5090 32GB + RTX 4090 24GB), 245 GB RAM. Note: sovereign-os runs one-model-per-port (the vLLM-style contrast pattern at the serving layer) — see Live-carrier note below."
tags:
  - aicp
  - single-active-backend
  - lru-eviction
  - vram
  - gpu
  - resource-class
  - watchdog
  - local-inference
  - runtime-pattern
  - ai-infrastructure
  - source-synthesis
relationships:
  - verb: SYNTHESIZES
    targets:
      - "[[single-active-backend-with-lru-eviction|Pattern — Single-Active Backend with LRU Eviction (AICP draft)]]"
  - verb: RELATES TO
    targets:
      - "[[src-aicp-contribution-drafts-enforcement-runtime-2026-04-18|Synthesis — AICP Enforcement + Runtime Contribution Cluster (LocalAI over Ollama/vLLM decision)]]"
      - "[[src-aicp-profile-as-coordination-bundle-2026-04-18|Synthesis — AICP Profile as Coordination Bundle (2026-04-18)]]"
      - "[[src-aicp-reliability-stack-patterns-circuit-breaker-dlq-2026-04-19|Synthesis — AICP Reliability Stack Patterns (2026-04-19)]]"
      - "[[src-aicp-4-tier-router-with-profiles-2026-04-18|Synthesis — AICP 4-Tier Router with Configurable Profiles (2026-04-18)]]"
      - "[[reference-sovereign-os-current-model-profile-2026-12|Reference — Sovereign-OS Current Model Profile (2026-12)]]"
---

# Synthesis — AICP Pattern: Single-Active Backend with LRU Eviction

## Summary

This page extracts the **single-active backend with LRU eviction** pattern from the
AICP contribution draft of 2026-04-18 (staged in
`raw/articles/from-aicp/patterns/01_drafts/single-active-backend-with-lru-eviction.md`,
ingested into `wiki/patterns/00_inbox/` as a `pending-review` draft). It was the last
of the AICP contribution cluster without a dedicated `ai-infrastructure` synthesis —
the cluster-level page
[[src-aicp-contribution-drafts-enforcement-runtime-2026-04-18|Enforcement + Runtime
Cluster]] covers it at cluster altitude, but the reliability-stack, profile, router,
and skills siblings each have their own page. That gap is closed here, and the weak
`backend-ai-platform-python` domain (the draft's own declared domain, 4 pages / density
1.8) gains a properly domain-placed synthesis.

**The pattern in one paragraph:** when multi-model AI inference is constrained by a
fixed resource (VRAM above all) that any one model consumes a SIGNIFICANT fraction of,
load **at most one backend per (resource-class, capability) tuple**; when a slot is
needed, evict the **least-recently-used** backend in that class; different classes
coexist freely. This is what makes a 9-model library viable on a single 8GB GPU: one
GPU chat model + one CPU embedder + one CPU reranker under
`LOCALAI_MAX_ACTIVE_BACKENDS=3`, each class LRU-evicted within itself. The draft's
sharpest claim is that the pattern's correctness is **independent of resource size** —
the 19GB dual-GPU upgrade still runs MAX=3, because the new VRAM goes to *larger* models
(the 18GB Qwen3-30B-A3B MoE across 8+11GB), not to *more concurrent* models; the
binding constraint is application coherence (predictable warm-paths, no swap thrash),
not raw VRAM.

## Key Insights

- **Single-active per resource CLASS, not per machine.** The pattern partitions: same class → one resident model, LRU-evicted; different classes → free to coexist. That partition is why MAX=3 (chat + embed + rerank) is still "single-active."
- **Correctness is independent of resource size.** The 19GB dual-GPU upgrade keeps MAX=3 and spends the new VRAM on a *larger* model (18GB MoE across 8+11GB), not on *more concurrent* models — the binding constraint is application coherence and predictable warm-paths, not raw VRAM.
- **The cold start is made predictable, not hidden.** 10–80s cold vs millisecond warm is the pattern's price; LRU turns it into a usage-history-shaped budget instead of random OOM-or-reject roulette.
- **LRU (usage) and watchdog (health) are both required.** Either alone leaks a known failure mode: stuck-but-recent backends pin slots under LRU-only; unbounded growth under watchdog-only.
- **It has a named opposite.** vLLM-style one-model-per-instance is the contrast pattern, valid when latency budgets can't pay cold starts — and sovereign-os's serving plane (2026-12-26 probe) is exactly that contrast regime: all five models resident because the fleet finally outgrew the scarcity the pattern was built for.

## The four correctness properties

1. **Atomic switch** — eviction completes before the replacement starts loading; no two
   backends in one class concurrently allocate the constrained resource.
2. **Predictable warm-vs-cold timing** — warm hits serve in milliseconds; cold loads
   cost 10–80s (GGUF load + GPU upload, AICP-measured). The pattern doesn't hide the
   cold start; it makes it *predictable per usage history*.
3. **Configurable concurrency per class** — MAX=3 here means one slot per class; a
   chat-only deployment uses MAX=1, a richer stack (vision+speech+rerank+embed+chat)
   MAX=5. The parallelism knob (`LLAMACPP_PARALLEL` × per-slot context) tunes the
   *shape* of a slot, not whether backends coexist.
4. **Watchdog complement** — LRU evicts by **usage**; the watchdog (LocalAI v4.x:
   idle-15m / busy-10m) evicts by **health**. Both are required: LRU alone leaks
   stuck-but-recently-used backends; watchdog alone permits unbounded growth.

## When to apply / not apply (the draft's own guardrails)

Apply when: library size > simultaneous capacity; requests use one model end-to-end;
cold-start is amortizable; the operator wants a hard VRAM bound (never OOM).
Do NOT apply for: single-model deployments (trivially satisfied, adds nothing);
all-models-fit workloads (eviction buys latency for nothing); cold-intolerant
latency budgets (use the **vLLM-style one-model-per-instance contrast pattern** and
pay in hardware); pipelined multi-model requests (embed→rerank→chat in one request
need all participants always-loaded); or sessions that ping-pong many models
(LRU thrash — pin or batch instead).

The tradeoff table is honest about what single-active costs: cold-start on first use
(mitigated by deploy-time warmup, e.g. the `reliable` profile's
`warmup.models: [qwen3-8b, nomic-embed]`), thrash under alternating mixes (mitigated
by router hysteresis), lost warm cache on eviction (LRU keeps recent models warm),
and *no savings from idle compute* — idle VRAM is accepted waste because
predictability beats marginal utilization.

## Live-carrier note — sovereign-os serving plane (probed 2026-12-26, read-only)

The pattern's *spirit* — one capability class = exactly one resident model, hard
per-process resource bounds — is verified live on this host under the
`qwen4-nvfp4-dual-candidate` profile (`/etc/sovereign-os/active-runtime-profile`):
five serving processes partitioned by class, each with explicit resource ceilings —
`:8081` BitNet micro-model (llama-server, CPU-tier, the cheap always-warm tier),
`:8082` gpu-logic Qwen4-35B-A3B GGUF (`--ctx-size 131072 --parallel 1 --split-mode
none --load-mode mmap --lazy-mode on`), `:8083` gpu-oracle vLLM Qwen4-35B-A3B-NVFP4
(`--max-model-len 524288 --gpu-memory-utilization 0.92 --max-num-seqs 1` — one
sequence at a time, the strictest single-active shape), `:8084` gpu-embed
BAAI-bge-m3 (`--gpu-memory-utilization 0.15`), `:8085` gpu-rerank
BAAI-bge-reranker-v2-m3 (`--gpu-memory-utilization 0.15`). Three-card fleet (RTX PRO
6000 Blackwell 96GB + RTX 5090 32GB + RTX 4090 24GB), 245 GB RAM.

**Honest architectural difference, retained not papered over:** sovereign-os runs
one-model-per-*port* (the vLLM-style contrast pattern the draft itself names) rather
than AICP's single-active-with-eviction — because the fleet is now large enough that
AICP's constraint (a model consuming a significant fraction of a *scarce* resource)
no longer binds the same way: all five models are resident simultaneously on 96+32+24
GB of VRAM, and the per-process `gpu-memory-utilization` / `--parallel` / `--max-num-seqs`
ceilings carry the resource-class discipline the pattern argues for. The draft's
when-NOT clause ("small enough that all fit → load them all") describes exactly this
regime. The pattern remains valid doctrine for the 8GB→19GB consumer-hardware tier
(the registry's rtx-4090/rtx-pro/cpu tiers) even though the flagship host has outgrown
it. Historical AICP instance detail (docker-compose MAX=3, watchdog envs, profile
YAMLs) refers to `~/devops-expert-local-ai`, which the 2026-12-21 operator directive
retired — carried here as sourced historical detail, per the draft, not as live state.

## Relationships

- **SYNTHESIZES:** the raw draft pattern page (above).
- **RELATES TO:** the [[src-aicp-contribution-drafts-enforcement-runtime-2026-04-18|cluster
  synthesis]] (sibling LocalAI-over-Ollama decision — single-active is the runtime
  pattern `LOCALAI_MAX_ACTIVE_BACKENDS` implements); the [[src-aicp-profile-as-coordination-bundle-2026-04-18|profile
  bundle]] (profiles tune per-slot parameters: CONTEXT_SIZE, LLAMACPP_PARALLEL, warmup
  lists); the [[src-aicp-reliability-stack-patterns-circuit-breaker-dlq-2026-04-19|reliability
  stack]] (breakers gate *which* backends are tried; single-active governs *which are
  loaded*); the [[src-aicp-4-tier-router-with-profiles-2026-04-18|4-tier router]] (a
  tier change can force a model swap — router selection and eviction coordinate).
- **INFORMED BY / INFORMS:** the live serving-plane reality documented at
  [[reference-sovereign-os-current-model-profile-2026-12|Sovereign-OS current model
  profile]] — the pattern's live carrier (spirit) and its named contrast pattern
  (letter), both verified by the 2026-12-26 read-only probe.