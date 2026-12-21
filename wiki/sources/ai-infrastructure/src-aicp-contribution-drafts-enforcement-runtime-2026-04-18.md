---
title: "Synthesis — AICP Contribution Drafts: LocalAI Runtime Decision, Layered PreToolUse Hooks, Active-State Mechanism, Single-Active Backend, and Three Permission Modes (2026-04-18)"
aliases:
  - "Synthesis — AICP Enforcement + Runtime Contribution Cluster"
type: source-synthesis
domain: ai-infrastructure
status: synthesized
confidence: high
maturity: seed
layer: 1
created: 2026-12-20
updated: 2026-12-20
sources:
  - id: aicp-localai-over-ollama-decision-draft
    type: article
    file: raw/articles/from-aicp/decisions/01_drafts/localai-over-ollama-vllm-for-multi-model-orchestration.md
    title: "Decision: LocalAI v4.1.3 over Ollama / vLLM for multi-model orchestration under a VRAM constraint (AICP contribution draft, 2026-04-18)"
    description: "AICP's 156-line contribution decision spec for its local-inference runtime choice: LocalAI v4.1.3 as the single OpenAI-compatible runtime serving all 7 capability types (chat, embeddings, reranker, vision, STT, TTS, image-gen) across 14 model configs, chosen over Ollama (chat-only scope), vLLM and TGI (one-model-per-instance, opposed to the single-active-backend pattern), and a custom llama.cpp+transformers orchestrator (reinventing what LocalAI already is). Reversibility is hard: backend class, 14 model YAMLs, docker-compose, Makefile targets, and Collections-backed RAG all assume LocalAI."
    author: AICP (contributed_by aicp, from ~/devops-expert-local-ai)
    ingested: 2026-04-18
  - id: aicp-pretooluse-hooks-decision-draft
    type: article
    file: raw/articles/from-aicp/decisions/01_drafts/pretooluse-hooks-layered-approach.md
    title: "Decision: Layered PreToolUse hooks — universal R01-R04 baseline first, stage-gate enforcement later (AICP contribution draft, 2026-04-18)"
    description: "AICP's 167-line contribution decision spec for client-side Claude Code enforcement, shipped in two sequential layers: Layer A (now) is a stateless universal safety baseline — deny R01 sudo, R02 .git/ writes, R03 .env* writes, R04 git --force push — implemented as one Python PreToolUse hook (tools/hooks/pretool_safety.py) registered in .claude/settings.json; Layer B (later) is stateful stage-gate enforcement blocking writes to per-stage forbidden_zones once a live task-state mechanism exists. Motivated by the quantified compliance evidence: instructions ~25%, structured rules ~60%, hooks ~98%. Four rejected alternatives: no-hooks, all-13-rules-at-once, Layer-B-first, and four-separate-bash-one-liners."
    author: AICP (contributed_by aicp, from ~/devops-expert-local-ai)
    ingested: 2026-04-18
  - id: aicp-active-state-decision-draft
    type: article
    file: raw/articles/from-aicp/decisions/01_drafts/aicp-active-state-mechanism-for-hooks.md
    title: "Decision: AICP active-state mechanism — `.aicp/state.yaml` per-repo with git-branch fallback (AICP contribution draft, 2026-04-18)"
    description: "AICP's 184-line contribution decision spec resolving Layer B's 'what task + stage am I in?' question: adopt `.aicp/state.yaml` per-repo (gitignored; fields active_task, active_stage, mode, updated) as primary source of truth, git-branch-name inference (feat/T<id>-<slug> pattern) as advisory fallback, and a no-active-task sentinel (Layer A rules only) as final fallback. Five rejected alternatives: global ~/.aicp/active-task.json (wrong for multi-repo operators), pure branch-name inference (no stage info, convention-dependent), state-file-only (no bootstrap coverage), .env embedding (transient state must not mix with secrets), and SQLite/daemon (complexity for a single record)."
    author: AICP (contributed_by aicp, from ~/devops-expert-local-ai)
    ingested: 2026-04-18
  - id: aicp-single-active-backend-pattern-draft
    type: article
    file: raw/articles/from-aicp/patterns/01_drafts/single-active-backend-with-lru-eviction.md
    title: "Pattern: Single-Active Backend with LRU Eviction (AICP contribution draft, 2026-04-18)"
    description: "AICP's 159-line contribution pattern spec for resource-constrained multi-model inference: at most one backend per (resource-class, capability) tuple is loaded; switching forces eviction; LRU picks the victim; a watchdog (idle 15m / busy 10m) complements usage-based eviction with health-based eviction. MAX_ACTIVE_BACKENDS=3 means ONE GPU chat model + ONE CPU embedder + ONE CPU reranker. The pattern's correctness is independent of resource size — the 19GB dual-GPU upgrade keeps MAX=3 because the constraint is application coherence and predictable cold-starts, not raw VRAM. Four instances, recognition signal, when-to-apply/when-not criteria, and a cold-start/thrashing tradeoff table."
    author: AICP (contributed_by aicp, from ~/devops-expert-local-ai)
    ingested: 2026-04-18
  - id: aicp-three-permission-modes-pattern-draft
    type: article
    file: raw/articles/from-aicp/patterns/01_drafts/three-permission-modes-think-edit-act.md
    title: "Pattern: Three Permission Modes (Think / Edit / Act) — Operator-Selected AI Authority Tiers (AICP contribution draft, 2026-04-18)"
    description: "AICP's 167-line contribution pattern spec for gating AI authority: three monotonically ordered tiers — Think (read/analyze/plan only), Edit (scoped writes + diffs, no commands), Act (commands, workflows, tools) — selected per-session by the operator and mechanically enforced server-side by the guardrails layer (Think rejects Write/Edit tool calls regardless of what the model claims). Mode is also a routing dimension via profiles' force_cloud_modes: [edit, act]. Four properties: mechanical not instructional enforcement (~25% → ~98% compliance), operator-only transitions (AI cannot self-promote), per-tier backend coupling as a profile choice, and composition with stage gates. Cross-platform validation: Claude Code's Plan Mode is structurally a Think instance."
    author: AICP (contributed_by aicp, from ~/devops-expert-local-ai)
    ingested: 2026-04-18
tags:
  - aicp
  - localai
  - enforcement
  - hooks
  - pretooluse
  - stage-gate
  - permission-modes
  - single-active-backend
  - lru-eviction
  - local-inference
  - decision
  - pattern
  - source-synthesis
relationships:
  - verb: SYNTHESIZES
    targets:
      - "[[localai-over-ollama-vllm-for-multi-model-orchestration|Decision — LocalAI over Ollama / vLLM]]"
      - "[[pretooluse-hooks-layered-approach|Decision — Layered PreToolUse Hooks]]"
      - "[[aicp-active-state-mechanism-for-hooks|Decision — AICP Active-State Mechanism]]"
      - "[[single-active-backend-with-lru-eviction|Single-Active Backend with LRU Eviction]]"
      - "[[three-permission-modes-think-edit-act|Three Permission Modes (Think / Edit / Act)]]"
  - verb: RELATES TO
    targets:
      - "[[src-aicp-4-tier-router-with-profiles-2026-04-18|Synthesis — AICP Decision: 4-Tier Router with Configurable Profiles (2026-04-18)]]"
      - "[[src-aicp-profile-as-coordination-bundle-2026-04-18|Synthesis — AICP Pattern: Profile as Coordination Bundle (2026-04-18)]]"
      - "[[src-aicp-reliability-stack-patterns-circuit-breaker-dlq-2026-04-19|Synthesis — AICP Reliability Stack Patterns: Circuit Breaker, Failover Chain, and DLQ (2026-04-19)]]"
      - "[[src-devops-expert-local-ai-claude|Synthesis — AICP CLAUDE.md (devops-expert-local-ai)]]"
---

# Synthesis — AICP Contribution Drafts: LocalAI Runtime, Layered Hooks, Active-State, Single-Active Backend, Three Permission Modes

## Summary

These five raw contribution drafts (all staged in `raw/articles/from-aicp/decisions|patterns/01_drafts/` on 2026-04-18, contributed by AICP from the `~/devops-expert-local-ai` project, and since ingested into this vault's `wiki/decisions/01_drafts/` and `wiki/patterns/01_drafts/` layers) complete the AICP contribution cluster that the [[src-aicp-4-tier-router-with-profiles-2026-04-18|4-tier router]], [[src-aicp-profile-as-coordination-bundle-2026-04-18|profile coordination bundle]], and [[src-aicp-reliability-stack-patterns-circuit-breaker-dlq-2026-04-19|reliability stack]] syntheses already cover. Two are decisions about foundations: **LocalAI v4.1.3 as the unified local-inference runtime** (one OpenAI-compatible API for all 7 capability types, hard to reverse) and **layered PreToolUse hooks** (stateless R01-R04 safety baseline shipped now, stateful stage-gate enforcement deferred until task state exists). One decision resolves the deferred question: the **active-state mechanism** — `.aicp/state.yaml` per-repo with git-branch-name fallback. Two are transferable patterns that the decisions and the router lean on: **single-active backend with LRU eviction** (the runtime pattern that makes a 9-model library viable on one 8GB GPU) and **three permission modes** (Think / Edit / Act as mechanically enforced, operator-selected authority tiers that double as a routing dimension).

## The runtime decision: LocalAI over Ollama / vLLM / TGI / custom

LocalAI v4.1.3 serves chat (qwen3-8b class, qwen3-30b-a3b on dual-GPU), embeddings (nomic-embed), reranking (bge-reranker-v2-m3), vision (llava, gemma4-e4b), STT (whisper), TTS (piper-tts), image generation (sd35-medium), and a Collections endpoint for RAG — all through one OpenAI-compatible HTTP surface consumed by `aicp/backends/localai.py`. The rejected alternatives each fail a concrete constraint: **Ollama** cannot serve non-chat modalities uniformly (it would force a five-container stack with five API shapes and five failure modes); **vLLM and TGI** serve one model per instance for the process lifetime, directly opposed to single-active-backend swap-on-demand (10-80s cold start × frequent swaps = unusable); a **custom llama.cpp + transformers orchestrator** reinvents what LocalAI already is and diverts effort from AICP's actual mission (orchestrating backends, not building a runtime). Reversibility is rated **hard**: the backend class, 14 model YAMLs in LocalAI's native format, docker-compose env vars, Makefile targets, and Collections-backed RAG storage all assume the runtime. The cheaper path if a capability ever needs a different runtime is to add a sibling backend, not replace LocalAI.

## The enforcement decisions: layered hooks + active state

The **PreToolUse hooks decision** applies the vault's own enforcement evidence (instructions ~25% compliance, structured rules ~60%, hooks ~98%) to Claude Code's client-side tool calls, which bypass AICP's server-side `aicp/guardrails/` entirely. Layer A ships immediately as four stateless deny rules — R01 `sudo`, R02 `.git/` writes, R03 `.env*` writes, R04 `git push --force` — in a single Python hook registered in `.claude/settings.json`, each deny message naming its out-of-band bypass ("Edit .env directly in your terminal — this hook is for AI agent safety, not for you"). R05-R13 (query and post-execution rules) and Layer B (stage-gate enforcement) are deferred. Layer B's blocker is precisely the state question, which the **active-state decision** answers: `.aicp/state.yaml` per-repo (gitignored, fields `active_task` / `active_stage` / `mode` / `updated`) as primary, git-branch inference (`^(feat|fix|refactor|docs|chore|test)/T(\d+)-` → task file → `current_stage` frontmatter) as advisory fallback, and a no-task sentinel (Layer A only) as final fallback. The state file's `mode` field is where the Three Permission Mode lives at runtime, closing the loop between the two decisions and the modes pattern.

## The two transferable patterns

**Single-active backend with LRU eviction**: at most one backend per (resource-class, capability) tuple loaded at a time; eviction is automatic and usage-ordered; a watchdog evicts on health (idle 15m / busy 10m) where LRU evicts on usage. AICP's `MAX_ACTIVE_BACKENDS=3` partitions as ONE GPU chat model + ONE CPU embedder + ONE CPU reranker. The draft's sharpest claim: the pattern's correctness is independent of resource size — the 19GB dual-GPU upgrade keeps MAX=3 because the constraint is application coherence (predictable warm-paths, no swap thrash), and the extra VRAM buys LARGER models, not more concurrent ones. When NOT to apply: single-model deployments, models small enough to all fit, latency budgets that can't pay a 10-80s cold start, or pipelined multi-model requests that need all participants always-loaded.

**Three permission modes (Think / Edit / Act)**: authority is monotonic (Think ⊂ Edit ⊂ Act), operator-selected before the session, and mechanically enforced (guardrails reject Write/Edit calls in Think mode regardless of what the model claims — the AI cannot talk its way out). Mode is also the primary routing dimension correlated with cost-of-mistake: profiles set `force_cloud_modes: [edit, act]` so diff-producing and command-running sessions earn the stronger (cloud) backend while Think sessions stay cheap and local. Claude Code's Plan Mode is cited as independent cross-platform validation that the partition reflects a real design constraint. Documented failure modes: two modes only (collapsing the review-before-apply middle tier), three names without enforcement, AI self-promotion, and mode not composing with scope/stage dimensions.

## Key Insights

> [!tip] The cluster is one argument, not five documents
>
> The five drafts decompose AICP's architecture into exactly two foundations: a **runtime** (LocalAI, chosen for unified OpenAI-compatible multi-modality under a VRAM ceiling) and an **enforcement model** (hooks + state + modes, chosen because instruction-only compliance is measured at ~25%). Everything else in the contribution cluster rides on top: the [[src-aicp-4-tier-router-with-profiles-2026-04-18|4-tier router]] assumes the LocalAI runtime for tier 1, the [[src-aicp-profile-as-coordination-bundle-2026-04-18|profile bundle]] carries `force_cloud_modes` and `LLAMACPP_PARALLEL`/`CONTEXT_SIZE` envs, and the [[src-aicp-reliability-stack-patterns-circuit-breaker-dlq-2026-04-19|reliability stack]] protects the swap-on-demand runtime the single-active pattern defines.

- **Ship the stateless enforcement layer first.** Layer A's R01-R04 rules need no task state, no design space resolution, and remove a class of incidents (accidental `.env` commits, force-pushes to main) immediately; Layer B waits until the state mechanism exists rather than blocking Layer A on it.
- **State belongs in its own gitignored file, per repo.** `.env` is for secrets and stable config; transient per-task runtime state with a different lifecycle gets `.aicp/state.yaml`. The three-layer fallback (file → branch name → sentinel) makes removal graceful at every step, which is why reversibility is rated easy.
- **Enforcement must be mechanical to count.** Both enforcement drafts cite the same evidence chain (25% → 60% → 98%) and both refuse instruction-only designs: hooks reject tool calls regardless of model intent; guardrails reject Write/Edit in Think mode regardless of what the model claims.
- **Pattern correctness can be independent of resource size.** The dual-GPU instance of single-active (MAX stays 3 at 19GB) proves the constraint being optimized is application coherence and predictable cold-start cost, not raw VRAM — a transferable insight for any fixed-resource runtime.
- **Authority is a routing dimension.** Higher authority tiers carry higher cost-of-mistake, which justifies stronger backends; `force_cloud_modes` makes that correlation an explicit profile setting rather than an accident of caller choice.

## Why this matters for this vault

The five raw drafts were ingested into the `wiki/decisions/01_drafts/` and `wiki/patterns/01_drafts/` layers (all five now carry `contribution_status: accepted`), but unlike the sibling router/profile/reliability drafts they had no `src-*` synthesis in `wiki/sources/`. This page closes that gap and connects the enforcement cluster (hooks → state → modes) to the runtime cluster (LocalAI → single-active → profiles/router), so the full AICP contribution record is queryable from the sources layer.

## Relationships

- SYNTHESIZES: [[localai-over-ollama-vllm-for-multi-model-orchestration|Decision — LocalAI over Ollama / vLLM]], [[pretooluse-hooks-layered-approach|Decision — Layered PreToolUse Hooks]], [[aicp-active-state-mechanism-for-hooks|Decision — AICP Active-State Mechanism]], [[single-active-backend-with-lru-eviction|Single-Active Backend with LRU Eviction]], [[three-permission-modes-think-edit-act|Three Permission Modes (Think / Edit / Act)]]
- RELATES TO: [[src-aicp-4-tier-router-with-profiles-2026-04-18|Synthesis — AICP 4-Tier Router (2026-04-18)]] — the router's tier-1 backend is the LocalAI runtime decided here
- RELATES TO: [[src-aicp-profile-as-coordination-bundle-2026-04-18|Synthesis — AICP Profile Coordination Bundle (2026-04-18)]] — profiles carry the modes' `force_cloud_modes` and the runtime's Docker envs
- RELATES TO: [[src-aicp-reliability-stack-patterns-circuit-breaker-dlq-2026-04-19|Synthesis — AICP Reliability Stack (2026-04-19)]] — breakers/failover/DLQ protect the single-active swap-on-demand runtime
- RELATES TO: [[src-devops-expert-local-ai-claude|Synthesis — AICP CLAUDE.md]] — the operational record of the same stack (9 models, dual-GPU, profiles)

## Backlinks

[[Decision — LocalAI over Ollama / vLLM]]
[[Decision — Layered PreToolUse Hooks]]
[[Decision — AICP Active-State Mechanism]]
[[single-active-backend-with-lru-eviction|Single-Active Backend with LRU Eviction]]
[[Three Permission Modes (Think / Edit / Act)]]
[[Synthesis — AICP 4-Tier Router (2026-04-18)]]
[[Synthesis — AICP Profile Coordination Bundle (2026-04-18)]]
[[Synthesis — AICP Reliability Stack (2026-04-19)]]
[[Synthesis — AICP CLAUDE.md]]
