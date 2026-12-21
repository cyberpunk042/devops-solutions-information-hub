---
title: "Synthesis — Operator Handwritten Model-Routing Catalog (2026-07-02): Verbatim Source Behind the Local Model Fleet Registry"
aliases:
  - "Synthesis — Operator Model-Routing Catalog (Handwritten, 2026-07-02)"
  - "Operator Model-Routing Catalog Source Synthesis"
type: source-synthesis
domain: ai-models
status: synthesized
confidence: high
maturity: seed
created: 2026-12-19
updated: 2026-12-19
sources:
  - id: operator-model-routing-catalog-2026-07-02
    type: note
    file: raw/notes/2026-07-02-operator-model-routing-catalog-handwritten-verbatim.md
    title: "Operator handwritten model-routing catalog — verbatim capture (two handwritten photos)"
    url: ""
    ingested: 2026-07-02
    description: "Verbatim transcription of two handwritten photos sent by the operator 2026-07-02 with 'new stuff are being added and we need to adapt and stay flexible on this side too'. Image 1 = workload x hardware-tier LLM routing (CPU / RTX 4090 / RTX Pro; default, orchestrator, analysis, agents rows). Image 2 = scientific models (DNA / Proteine / Particules), a mergekit mass-merging pool, a boxed reasoning/validation group, and a specialist column. Heavily ternary / BitNet-1.58-bit weighted, with 'ou' alternatives, scribbled-out sizes, and [?] uncertain readings throughout."
tags:
  - model-routing
  - local-inference
  - ternary
  - bitnet
  - 1.58-bit
  - hardware-tier
  - rtx-4090
  - rtx-pro
  - cpu-inference
  - custom-model-mission
  - intelligence-layer
  - mergekit
  - scientific-models
  - evolving-catalog
  - source-synthesis
relationships:
  - verb: FEEDS INTO
    targets:
      - reference-local-model-routing-catalog
      - reference-scientific-models-dna-protein-particle
  - verb: RELATES TO
    targets:
      - custom-tailored-senior-engineer-tier-model-group-with-recreated-intelligence-layer-research-synthesis
      - concept-1bit-ternary-weights
---

# Synthesis — Operator Handwritten Model-Routing Catalog (2026-07-02)

> [!info] Source Reference
>
> | Attribute | Value |
> |-----------|-------|
> | Type | Operator note — verbatim capture of two handwritten photos |
> | Date | 2026-07-02 |
> | File | `raw/notes/2026-07-02-operator-model-routing-catalog-handwritten-verbatim.md` |
> | Trigger message | *"new stuff are being added and we need to adapt and stay flexible on this side too"* |
> | Mission served | Custom-Tailored Senior-Engineer-Tier Model Group + Recreated Intelligence Layer (2026-05-04) |
> | Character | Evolving / tentative — `ou` = "or" alternatives, `[?]` uncertain readings, scribbled-out sizes |

## Summary

This raw note is the **verbatim seed source** for the operator's local-inference model fleet. Captured on 2026-07-02 from two handwritten photos *before* any synthesis (per the hub's log-operator-input-first doctrine), it names a two-axis routing catalog: **task type × hardware tier** (CPU, RTX 4090, RTX Pro). Image 1 routes LLM workloads — default/coding, general CPU, orchestrator, analysis, agents — to concrete models, overwhelmingly **ternary / BitNet-1.58-bit** quantized (which is what puts 70B–120B-class names on consumer/prosumer GPUs and even CPU). Image 2 extends the catalog beyond LLMs: scientific models across DNA/genomics (Evo, HyenaDNA, RoseTTAFold All-Atom), protein folding (AlphaFold3, ESMFold, OpenFold), and particle/physics simulation (NVIDIA Warp); a **mergekit mass-merging pool** of ternary/1.58-bit bases (Qwen2.5-32B trit-uniform, Ternary Bonsai, bitnet-b1.58-large, T-MoE-8x7B, Falcon3-10B-1.58bit, Qwen2.5-Coder-72B 1.58b, and tiny coder/security/starcoder entries); a boxed **reasoning/validation cluster** (Document-Ternary-3B, Recursive-Ref-Validator-2B, Llama-3-thought-8B, OpenThinking-7B); and a **specialist column** spanning kernel, math, UI, coordination, logic-validation, security, long-context, code, and large-general roles. An earlier draft of the capture mislabeled the catalog "AICP"; the note explicitly corrects this — the operator never said AICP, and the catalog serves the Custom-Tailored Model Group mission. The note's own framing ("stay flexible on this side too") is a standing requirement on the wiki structures that hold it: the catalog is a living selection surface, not a fixed spec.

## Key Insights

1. **The catalog is two-axis by construction.** Selection is `task_type × hardware_tier`, not a flat model list — the same task (e.g. agents) maps to a 3B-tiny pair on the 4090 and a `Mistral-Ternary-3×70B` replicated group on RTX Pro. This is the local-inference analogue of complexity routing: match the smallest sufficient model to the tier that can hold it, per task class.

2. **Ternary / 1.58-bit is the structural enabler, not a detail.** Nearly every large entry (BitNet-70B [Instruct] [120B], BitNet-70B-132k-context, Mistral-Large-Ternary-80B, CodeLlama-Ternary-34B, Prism-ML-Ternary-Bonsai-70B, Deepseek-V3-Ternary PT²-LLM) is ternary/BitNet-quantized. That weight class is what makes the fleet's upper tiers tractable locally and ties the catalog directly to [[concept-1bit-ternary-weights|1-bit Ternary Weights]] and local quantization practice.

3. **Tiny models own the hot paths.** Inline completion (Qwen-Coder Ternary 1.5B), agents (Llama-3-Tiny-3B + Mistral-Tiny-3B), embedding (BGE-M3), and the parenthesized CPU fallback (`TernaryLM-132M *ou* TRM-Recursive-Reasoner`) keep latency-sensitive and CPU-only paths cheap. Size variance per task class is the operator's *"various sizes and needs"* made concrete.

4. **The scientific half deliberately sits outside the LLM taxonomy.** DNA/protein/particle entries are specialist research tools — some HF-loadable (Evo, HyenaDNA, ESMFold), some GitHub/DeepMind-distributed (RoseTTAFold All-Atom, AlphaFold3, OpenFold, Warp) — which is why the wiki captured them per operator direction (*"just document them in the wiki for the science stuff"*) rather than forcing them into an LLM catalog schema.

5. **Mergekit is named as a first-class pool, not an afterthought.** The Image-2 merging column lists concrete ternary/1.58-bit bases for mass model-merging — i.e. the operator's *"Group of MoE models"* includes merged models (mergekit-style composition) alongside routed single models and expert groups.

6. **Flexibility is a registered requirement, echoed from the sacrosanct 2026-04-24 directive.** *"everything evolves and everything is flexible"* — crossings-out, `ou` alternatives, and scribbled sizes are intentional. Any structure holding this catalog (including the machine-readable `wiki/config/model-catalog/` registry) must be reshaped by small data edits, never prose rewrites.

7. **Provenance hygiene is part of the capture.** The note records its own correction (mislabeled "AICP" → actual mission), marks uncertain readings `[?]`, and was logged verbatim before synthesis — a working example of the hub's Hard Rule #3 (log operator input before acting).

> [!tip] Most important insight
> The raw note is the **single seed source** from which three wiki surfaces were derived: the human-readable [[reference-local-model-routing-catalog|Local Model Routing Catalog]] and [[reference-scientific-models-dna-protein-particle|Scientific Models]] reference pages, and the machine-readable `wiki/config/model-catalog/` registry (models.yaml / groups.yaml / profiles.yaml, 55 models / 3 group models / 10 profiles at seeding, with an HF-verification log separating real from aspirational entries). Syntheses of this note should not restate the fleet tables — they should preserve the *provenance and interpretation* the tables alone lose.

## Deep Analysis

### What the synthesis layer added beyond the verbatim capture

The downstream reference pages performed a **reality check** the raw note deliberately does not claim: HF-verified status per entry (11 real, 28 aspirational, 16 unverified — of which 14 base-backed, meaning the real upstream exists and the ternary quant is the only open step). Notable corrections surfaced during that pass: `prism-ml/Ternary-Bonsai` ships 1.7B/4B/8B — **no 70B** — and OpenThinker-7B is real but *not* ternary. The raw note's `[?]` markers and scribbled sizes are exactly where this uncertainty concentrated, which validates the capture's honesty convention: keep the tentative readings visible rather than silently resolving them.

### Relationship to the Custom-Tailored Model Group mission

The catalog is the concrete instantiation of the 2026-05-04 mission's *"Group of MoE models of various sizes and needs"* plus its **input-boundary intelligence layer**: the routing profiles (which model, per task, per tier) *are* the routing intelligence, and the group models (merged / replicated / expert compositions) are the MoE-style grouping. The mission concept page ([[custom-tailored-senior-engineer-tier-model-group-with-recreated-intelligence-layer-research-synthesis|Custom-Tailored Senior-Engineer-Tier Model Group + Recreated Intelligence Layer]]) frames the *why* (alignment cost paid once at training/composition time, not re-paid per fresh environment); this catalog is the *what* — the actual fleet being composed.

### Maintenance posture

Because the source is explicitly evolving, the wiki's contract with it is: (1) verbatim raw capture stays frozen as provenance; (2) the machine-readable registry takes additions as one-line data edits validated by `tools/validate_model_catalog.py`; (3) narrative reference pages carry `status: processing` and `confidence: medium` where handwriting readings are uncertain. Re-synthesizing the fleet tables into new pages would duplicate — the correct move when the source changes is to update the registry and the reference pages, not to mint new `src-` pages.

## Relationships

- FEEDS INTO: [[reference-local-model-routing-catalog|Local Model Routing Catalog (task × hardware tier)]] — the human-readable LLM half derived from this verbatim capture (Image 1 + mergekit + specialists).
- FEEDS INTO: [[reference-scientific-models-dna-protein-particle|Scientific Models — DNA / Protein / Particle (non-LLM)]] — the science half derived from Image 2, documented separately per operator direction.
- RELATES TO: [[custom-tailored-senior-engineer-tier-model-group-with-recreated-intelligence-layer-research-synthesis|Custom-Tailored Senior-Engineer-Tier Model Group + Recreated Intelligence Layer]] — the mission this catalog instantiates (model group + input-boundary routing profiles).
- RELATES TO: [[concept-1bit-ternary-weights|1-bit Ternary Weights]] — the weight class that makes the catalog's 70B–120B tiers locally tractable.

## Future work

- As the operator adds/swaps models (per *"new stuff are being added"*), entries move between `unverified → base-backed → real` in the verification log; the reference pages' reality-check callouts are the place those status changes land, not new synthesis pages.
- Operator-decision (open on the mission page): whether the custom-model tier becomes a 5th substitutable layer in the anti-vendor-lock-in claim or a substitutable axis within the provider layer — the fleet registry is provider-side evidence either way.

## Backlinks

[[reference-local-model-routing-catalog|Local Model Routing Catalog (task × hardware tier)]]
[[reference-scientific-models-dna-protein-particle|Scientific Models — DNA / Protein / Particle (non-LLM)]]
[[Custom-Tailored Senior-Engineer-Tier Model Group + Recreated Intelligence Layer]]
[[concept-1bit-ternary-weights|1-bit Ternary Weights]]
