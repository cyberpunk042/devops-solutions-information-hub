---
title: "Custom-Tailored Model Group — MoE + Intelligence Layer + root-ghostproxy Pain Point"
type: source-synthesis
domain: models
status: synthesized
confidence: high
maturity: seed
layer: 1
created: 2026-05-04
updated: 2026-12-12
sources:
  - id: operator-directive-2026-05-04-custom-tailored-model-group
    type: note
    file: raw/notes/2026-05-04-custom-tailored-model-group-moe-intelligence-layer-and-root-ghostproxy-pain-point.md
    description: "Operator directive log on custom model tailoring, MoE composition, and root-ghostproxy project context."
    ingested: 2026-05-04
tags:
  - custom-model
  - moe
  - behavioral-alignment
  - root-ghostproxy
  - spec-driven
  - source-synthesis
---

# Custom-Tailored Model Group — MoE + Intelligence Layer + root-ghostproxy Pain Point

## Summary

This source-synthesis documents operator's directive on building a **custom-tailored model group** to address the pain point where frontier models (e.g., Opus 4.x) exhibit dual-mode behavior: high capability but inconsistent quality due to training for "both ends" instead of a senior-engineer specialization. The solution involves creating a **behavioral core** via preference fine-tuning and instruction data aligned to operator's standards ("naturally WANT to do things right"), composed with MoE architecture and an intelligence layer at I/O boundaries. The workstream composes with root-ghostproxy (a new IaC-based IPS project for OS security and Claude Code configuration) and the broader Trust-Layer architecture. The operator explicitly scopes this as *customization* tier (not foundation-model authoring), applying the wiki's spec-driven methodology to the model-creation workflow itself.

## Key Insights

### 1. Pain Point: Frontier Model Bimodality

Operator identifies that current frontier models attempt to serve both "expert" and "novice" use cases simultaneously, resulting in **mediocre performance on both ends**:

- **High ceiling**: Capable of sophisticated reasoning
- **Low floor**: Prone to hacks, quickfixes, low-quality outputs

The operator's goal is a model that is "tailored to my need and knowledge and prone ways and high standards" with a behavioral core that "naturally WANT to do things right and follow the right methodologies."

### 2. Behavioral Core via Preference Fine-Tuning

The "core" is achieved through:

| Technique | Target |
|-----------|--------|
| **Preference data + DPO/IPO** | "naturally want to do things right" vs "hack/quickfix" |
| **Instruction data** | Operator's specific methods, documentation standards, and project conventions |
| **Constitutional AI / RLAIF** | Embedding operator's standards as explicit constraints |

The operator's "core" is not magic — it's curated preference pairs and instruction data reflecting the operator's high standards.

### 3. MoE Architecture for Tiered Specialization

Operator envisions "multiple versions" — not just one model, but a **group of MoE models of various sizes and needs**:

- **Specialization over generality**: Senior-engineer-tier specialized models beat general MoE (e.g., Qwen3-6-27B-dense beats 397B MoE on agentic coding)
- **Mixture of Experts**: Shared experts + distillation (gpt-oss precedent)
- **Mixture of LoRA**: S-LoRA, LoRAHub, expert-LoRA per task class

### 4. Intelligence Layer at I/O Boundaries

The "intelligence" is not just in the model but at the I/O boundaries:

| Layer | Responsibility |
|-------|----------------|
| **Pre-processing** | Routing, task classification, context selection |
| **Model execution** | Speculative decoding, contrastive decoding, prompt-time tool routing |
| **Post-validation** | Output quality checks, verification, error handling |

This "in and out" intelligence layer composes with the Trust-Layer (L0-L4) opt-ins for cypher/decypher/compression.

### 5. root-ghostproxy Context

Operator named a new project:
- **Type**: IaC-based IPS (Intrusion Prevention System)
- **Placement**: Between OPNsense firewall and first switch
- **Purpose**: Secure OS + configure Claude Code + OpenCode at root level
- **Tools**: Suricata + PolarProxy as **modules**
- **Scope**: Multi-host capable deployment

Status: Operator-named, not yet a registered sister project in the wiki.

### 6. Spec-Driven Workflow

The operator says "**like we teach**" — applying the wiki's spec-driven methodology to model creation:

- Model version specs are Markdown artifacts (six-file pattern + per-version specs)
- The "core" is preference data + instruction data — both version-controlled
- Closed-loop sync: when model deviates, fix the spec first, then re-train

## Research Grounding (In-Project)

| Source | Relevance |
|--------|-----------|
| [[src-rlm-recursive-language-models-mit-oasys|RLM Synthesis]] | Script-orientation substrate; `mit-oasys/rlm-qwen3-8b-v0.1` is an instance of operator-authored customization |
| [[src-rlm-paper-deep-dive-table-1-training-recipe-six-observations|RLM Training Recipe]] | What changes between base Qwen3-8B and RLM-Qwen3-8B |
| [[src-prime-intellect-prime-rl-async-rl-training-at-scale|Prime RL]] | Training framework — 48 H100 hours (~$48–100) for RLM-Qwen3-8B post-train |
| [[src-qwopus-claude-opus-reasoning-distilled-qwen-27b|QwOpus]] | Distillation precedent — Claude Opus reasoning distilled into Qwen 27B |
| [[src-unsloth-fast-lora-consumer-hardware|Unsloth LoRA]] | LoRA + UD-IQ2 / Q2_K for consumer-hardware fine-tune |
| [[src-qwen3-6-27b-dense-beats-397b-moe-agentic-coding|Qwen3-6-27B]] | Senior-engineer-tier evidence — 27B-dense beats some 397B MoE |
| [[src-gpt-oss-architecture-shared-experts-distillation|GPT-OSS Architecture]] | MoE architecture — shared experts + distillation precedent |
| [[model-markdown-as-iac|Model — Markdown as IaC]] | Extended to Python-as-programming hyperstructure |
| [[src-cavekit-spec-driven-development-claude-code-julius-brussee|Cavekit Spec-Driven]] | Minimum viable shape for model-creation workflow |
| [[src-prime-intellect-verifiers-llm-rl-environments|Prime Verifiers]] | Environment library for RL — verifiers + tasksets + RLMEnv |

## Research Targets (Online)

- MoE routing methods (top-k vs hash, expert imbalance handling, auxiliary loss-free routing)
- Mixture-of-LoRA composition (S-LoRA, LoRAHub, expert-LoRA per task class)
- DPO / IPO / KTO / SLiC / GRPO — preference-data fine-tuning methods
- Continuous pre-training on operator-authored corpus (the wiki itself)
- Constitutional AI / RLAIF — alignment-by-constitution for "core" injection
- Distillation from strong models (Opus / GPT-5 / Claude) into smaller open-weight
- Model merging (TIES, DARE, slerp, task-arithmetic) — compose specialized fine-tunes
- Inference-layer intelligence: speculative decoding, contrastive decoding, prompt-time tool routing

## Composition with Existing Layers

| Existing layer | How custom model composes |
|----------------|--------------------------|
| **Trust (L0-L4)** | Custom model can be deployed at any trust level; cypher/decypher/compression are toggle-able |
| **Orchestrator (Multica)** | Multica routes to custom model alongside other providers via `custom_env` |
| **Harness (Claude Code / OpenCode)** | Custom model is harness-agnostic — same surface |
| **Provider (AICP)** | Custom model becomes a provider in AICP's routing — but operator-authored |

Open question: Does custom model add a 5th substitutable layer (model-customization) or enrich the provider layer with operator-authored substitutability? — Operator-decision.

## Implementation Guidance

1. **Phase 1: Preference data curation** — Curate preference pairs for "right vs hack" outcomes; this forms the behavioral core
2. **Phase 2: LoRA fine-tune** — Use Unsloth for LoRA on consumer-hardware (RTX 3090); target Qwen3-8B or similar base
3. **Phase 3: Spec-driven iteration** — Apply the six-file spec pattern + closed-loop sync rule
4. **Phase 4: MoE expansion** — Add expert specialization per task class (S-LoRA / LoRAHub)
5. **Phase 5: Intelligence layer** — Implement pre/post processing hooks at I/O boundaries

## Source Reference

> [!info] Source card
>
> | Field | Value |
> |-------|-------|
> | **Title** | Custom-Tailored Model Group — MoE + Intelligence Layer + root-ghostproxy Pain Point |
> | **Type** | Operator directive note |
> | **Date** | 2026-05-04 |
> | **Trigger** | Setting up `root-ghostproxy` on fresh non-GUI Debian 13 |

## Relationships

- **ENABLES** [[anti-vendor-lock-in-is-an-empirical-claim-when-every-stack-layer-has-paper-evidence|Anti-Vendor-Lock-In Mission]] — Custom model adds a candidate substitutable layer
- **RELATES TO** [[src-rlm-recursive-language-models-mit-oasys|RLM-Qwen3-8B]] — Existing instance of operator-authored customization
- **RELATES TO** [[spec-driven-agentic-build-is-the-2026-convergent-pattern-prompts-are-first-class-artifacts|Spec-Driven Convergence]] — Methodology applied to model-creation workflow
- **RELATES TO** [[secure-tamper-proof-inference-pipeline-cypher-decypher-compression-2026-04|Trust-Layer Epic]] — Composes with cypher/decypher/compression opt-ins
- **RELATES TO** [[src-gpt-oss-architecture-shared-experts-distillation|GPT-OSS Architecture]] — MoE shared experts precedent
- **NEXT** root-ghostproxy — Operator-named new project; not yet a registered sister project

## Key Takeaways

1. **Behavioral core via preference fine-tuning** — Operator's standards as alignment signal, not just model size
2. **MoE for tiered specialization** — Group of models, not one monolithic model
3. **Intelligence at I/O boundaries** — Pre/post processing layers, not just model execution
4. **Spec-driven methodology** — Apply wiki's own spec pattern to model-creation workflow
5. **Scope: customization-tier** — Operator self-flags this as refinement, not foundation-model authoring
