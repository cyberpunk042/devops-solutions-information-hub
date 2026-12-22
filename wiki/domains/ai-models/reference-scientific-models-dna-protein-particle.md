---
title: Scientific Models — DNA / Protein / Particle (non-LLM)
aliases:
  - "Scientific Models Catalog"
  - "DNA Protein Particle Models"
type: reference
layer: 2
maturity: seed
domain: ai-models
status: processing
confidence: high
created: 2026-07-02
updated: 2026-12-21
sources:
  - id: note-operator-model-routing-catalog-2026-07-02
    type: note
    file: raw/notes/2026-07-02-operator-model-routing-catalog-handwritten-verbatim.md
    title: Operator handwritten model-routing catalog (verbatim)
    ingested: 2026-07-02
tags: [ai-models, scientific-models, dna, genomics, protein-folding, structure-prediction, physics-sim, non-llm, hardware-tier, evolving]
---

# Scientific Models — DNA / Protein / Particle (non-LLM)

> [!info] Refresh — 2026-12-21 (evolution run, layered)
> Table below is retained verbatim (the 2026-07-02 verification state). Two
> corrections layered on top, both re-verified live 2026-12-21:
> 1. **ESMFold moved orgs on HF**: `facebook/esmfold_v1` now 307-redirects to
>    `biohub/esmfold_v1` (canonical id; confirmed HTTP 200 on
>    `https://huggingface.co/api/models/biohub/esmfold_v1`). This matches the
>    model-catalog eighth-pass correction of the same date
>    (`wiki/config/model-catalog/VERIFICATION-LOG.md`).
> 2. **OpenFold has a successor**: `aqlaboratory/openfold-3` is live on GitHub
>    (verified 2026-12-21, 952 stars) alongside the original
>    `aqlaboratory/openfold` (3,468 stars).
> RoseTTAFold-All-Atom's home was re-confirmed as `baker-laboratory/
> RoseTTAFold-All-Atom` (825 stars) — the same wrong-org trap an earlier
> 2026-12-21 morning check hit when searching `RosettaCommons`.

> [!note] Why this lives in the wiki, not the sovereign-os model catalog
> These are the **science models** from the operator's 2026-07-02 handwritten
> catalog (DNA / Protéine / Particules sections). They are **not LLMs**, so they
> don't fit `sovereign-os/models/catalog.yaml`'s `class` enum
> (llm/slm/rlm/ternary-lm/embed/vision/multimodal/code/mixture/speculative/
> reranker/lora-adapter) — no protein-folding / genomics / physics-sim bucket.
> Per operator direction (2026-07-02: *"just document them in the wiki for the
> science stuff"*), they are captured here as knowledge instead. Homes verified
> on HF where a loadable checkpoint exists; the rest are GitHub/DeepMind tools.

## Summary

The operator's handwritten catalog names scientific models across three domains —
**DNA/genomics, protein structure prediction, and particle/physics simulation** —
routed by hardware tier (RTX 4090 vs RTX Pro), alongside the LLM fleet. These are
specialist scientific tools (some on Hugging Face as loadable checkpoints, some
distributed as GitHub/DeepMind code), captured here because they fall outside the
LLM model catalog's taxonomy while remaining part of the operator's model landscape.

## Catalog (task × hardware tier)

| Domain | Model | Tier (per notes) | Real home | On HF? |
|---|---|---|---|---|
| **DNA / genomics** | Evo (Arc Institute) | RTX 4090 | `arcinstitute/evo2_7b` (Evo 2); `togethercomputer/evo-1-131k-base` (Evo 1, stripedhyena) | ✅ verified 2026-07-02 |
| **DNA / genomics** | HyenaDNA | RTX 4090 | `LongSafari/hyenadna-medium-450k-seqlen-hf` | ✅ verified 2026-07-02 |
| **DNA / genomics** | RoseTTAFold All-Atom (RFAA) | RTX Pro | Baker Lab — GitHub `baker-laboratory/RoseTTAFold-All-Atom` | ❌ code/weights, not an HF model repo |
| **Protein folding** | AlphaFold3 | RTX Pro / 4090 | DeepMind — GitHub `google-deepmind/alphafold3` (weights on request) | ❌ DeepMind-distributed |
| **Protein folding** | ESMFold | RTX 4090 | `facebook/esmfold_v1` → **`biohub/esmfold_v1`** (moved; verified 2026-12-21) | ✅ verified 2026-07-02; re-verified 2026-12-21 |
| **Protein folding** | OpenFold | RTX 4090 | AQ Laboratory — GitHub `aqlaboratory/openfold`; successor `aqlaboratory/openfold-3` (live 2026-12-21) | ❌ code/weights, not an HF model repo |
| **Particle / physics sim** | Warp-Lang (NVIDIA) | RTX 4090 / RTX Pro | NVIDIA — GitHub `NVIDIA/warp` (Python/CUDA differentiable-sim library) | ❌ a library, not a model |

## Key Insights

- **Three of seven are HF-loadable** (Evo, HyenaDNA, ESMFold) — verified live on
  HF 2026-07-02. The other four (RoseTTAFold-All-Atom, AlphaFold3, OpenFold,
  Warp) are real but distributed as GitHub/DeepMind code + weights, not HF model
  repos; do not expect a `pull.sh` / `hf_repo_id` path for them.
- **They intentionally sit outside the LLM catalog.** `sovereign-os/models/
  catalog.yaml` models the Genesis-Trinity LLM fleet; forcing a protein-folding
  model into its `class` enum would be dishonest. If the operator later wants
  them hosted by sovereign-os, that needs a schema extension (new `class`
  values: e.g. `structure-prediction`, `genomics`, `sim`) — an explicit call.
- **Hardware-tier routing still applies** — the notes place the heavy
  all-atom/structure models (RoseTTAFold-All-Atom, AlphaFold3) on RTX Pro and
  the lighter sequence models (Evo, HyenaDNA, ESMFold) on the 4090.

## Relationships

- RELATES TO [[reference-local-model-routing-catalog|Local Model Routing Catalog]] — the LLM half of the same operator handwritten catalog; these are its science half.
- BUILDS ON [[concept-1bit-ternary-weights]] — contrast: the LLM fleet is ternary-weighted for local hosting; these science models run at native precision.

## Backlinks

[[src-gpt-rosalind-openai-life-sciences-2026-04-17|Synthesis — GPT-Rosalind (OpenAI Life Sciences, 2026-04-17): first release in OpenAI's Life Sciences model series; a 'frontier reasoning model built to support research across biology, drug discovery, and translational medicine' for evidence synthesis, hypothesis generation, and experimental planning; research preview in ChatGPT + API for life-science partners; free Codex plugin connecting 50+ scientific tools/data sources; launches amid the 2026-Q2 vertical-specialization race (Amazon Bio Discovery days earlier, Novo Nordisk alliance, Amgen/Moderna/Allen Institute/Thermo Fisher partners)]]
[[src-2026-07-02-operator-model-routing-catalog-handwritten-verbatim|Synthesis — Operator Handwritten Model-Routing Catalog (2026-07-02): Verbatim Source Behind the Local Model Fleet Registry]]
