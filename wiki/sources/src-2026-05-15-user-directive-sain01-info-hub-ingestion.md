---
title: "SAIN-01 Sovereign Node Ingestion Directive — 2026-05-15"
type: source-synthesis
domain: methodology
status: synthesized
confidence: high
maturity: seed
layer: 1
created: 2026-12-13
updated: 2026-12-13
sources:
  - id: sain-01-ingestion-directive
    type: note
    url: null
    file: raw/notes/2026-05-15-user-directive-sain01-info-hub-ingestion.md
    description: "User directive establishing the SAIN-01 Sovereign Node ingestion workflow via the info-hub pipeline, including raw transposition, stage-gated synthesis, and eventual transposition into selfdef."
    author: Operator
    published: 2026-05-15
    ingested: 2026-05-15
tags: [sain-01, sovereignty, ingestion, methodology, directive, selfdef, bitnet, dflash, amd-znver5, avx512]
---

## Summary

This directive authorizes the **SAIN-01 Sovereign Node** project ingestion workflow: content from an external Claude conversation will be transposed into the info-hub's L0 raw layer, then progressively synthesized through the standard pipeline (L1 sources → L2 concepts → L3 comparisons → L4 lessons → L6 decisions). Once mature in the info-hub, relevant portions will be transposed into the `cyberpunk042/selfdef` daemon's development programme.

The directive emphasizes **do not minimize, reduce, conflate, hack, or shortcut** — strict adherence to the info-hub's stage-gated workflow and schema compliance is mandatory.

## Key Topics Identified

### 1. Transposition Workflow: Another Conversation → Info-Hub → selfdef

**Stage 1 — Ingestion via info-hub**
- Raw dump from the SAIN-01 conversation lands in `raw/` (L0)
- Progressive synthesis: L1 (sources) → L2 (concepts) → L3 (comparisons) → L4 (lessons) → L6 (decisions)
- Follows the existing wiki's "proper workflow" (`python3 -m tools.pipeline post`, `python3 -m tools.gateway`, stage gates, schema compliance)

**Stage 2 — Transposition into selfdef**
- Once SAIN-01 lives in info-hub at L1-L6 maturity, relevant parts become new Epics/Modules/Tasks/Specs in `cyberpunk042/selfdef`'s audit programme (deployment on Sovereign OS, Tetragon policy, state-fabric placement on `tank/context`)

### 2. Quality of Source Material — Hallucinations Flagged

Operator explicitly flagged the dump contains:
- **AI hallucinations** ("piece of hallucination")
- **Ignorance of THIS context** (SAIN-01 conversation didn't know about selfdef/info-hub)
- BUT contains **real points**: future custom OS, new hardware build, 1-bit notion, 512-bit advantages, ideas

→ Ingestion must filter: preserve verbatim in L0, identify real vs hallucinated at L1 synthesis, build authoritative concept pages at L2 from real material only.

### 3. Explicit Technical Topics to Surface

| Topic | Status | Notes |
|-------|--------|-------|
| Future custom OS | Real | Sovereign OS / SAIN-01 |
| New hardware build | Real | Ryzen 9 9900X + RTX PRO 6000 Blackwell 96GB + RTX 3090 24GB + ASUS ProArt X870E-Creator |
| 1-bit notion | Real | BitNet b1.58 ternary weights, `bitnet.cpp` runtime |
| 512-bit advantages | Real | Zen 5 single-cycle AVX-512 datapath |
| DFlash | Real | arXiv:2602.06036 (Feb 2026, Z-Lab); 3× on code tasks, 2.5× over EAGLE-3; math500: 8.02ms → 1.40ms/token; HumanEval: 3.5×+ |
| `inclusionAI/Ling-2.6-flash` | Real | 107B params, `bailing_hybrid` architecture, MIT; at BF16 = ~214GB → does NOT fit on 96GB Blackwell at full precision |
| `nvidia/Nemotron-3-Nano-Omni-30B-A3B-Reasoning-BF16` | Real | 33B params, multimodal MoE; at BF16 = ~66GB → fits on 96GB Blackwell with KV cache headroom |

### 4. Quality Bar

> "DO not minimize, do not reduze, do not conflate, do not hack or try to take shortcuts. we do this right all the way"

No compression of the dump. No paraphrasing of operator words. No skipping the stage-gated workflow. The info-hub's own standards apply: 0 errors required from `pipeline post`, page minimums (150/300/500 lines by type), YAML frontmatter compliance, relationship graph maintained.

## Hallucinations Flagged for Correction at L1 Synthesis

| Identified in Raw | Reality Check |
|-------------------|---------------|
| `bwarw tools-compiler` | Not a real Debian package |
| `CONFIG_MNATIVE_AMD` | Not a real Linux kernel config symbol |
| `CONFIG_AQC111` for Marvell 10GbE | Wrong symbol; AQC113C lives under `CONFIG_ATLANTIC` |
| `WASMTIME_COMPARE_OPTIONS` | Not a real wasmtime environment variable |
| `wasmtime compile --target znver5 -O speed` | `--target` takes a triple, not a CPU codename |
| `vllm-vulkan` | Not a real vLLM backend (vLLM is CUDA-first; Vulkan backend exists in `llama.cpp` only) |
| `BitNet-b1.58-13B` | Confirmed hallucination; Microsoft's actual releases are b1.58-2B + research-scale 3B |
| `Qwen-32B-Ternary-Quant` | Not a canonical model ID |
| `DeepSeek-R1-Distill-Llama-70B-FP16` | Distill exists but standard packaging is BF16, not FP16 |
| `friction-audit` script's "≥ 2 x8 widths" check | Counts every PCIe x8 link, not scoped to GPU BDFs |
| OpenZFS `O_DIRECT` semantics | Only properly supported from OpenZFS 2.2+; older ZoL silently falls back to buffered |

## Key Insights

**Ingestion Priority**: The directive establishes a two-stage ingestion workflow where external conversations are first transposed into L0 raw, then progressively synthesized through the info-hub's stage-gated pipeline before any transposition into downstream projects (e.g., `selfdef`). This ensures the info-hub remains the authoritative source of truth.

**Quality Gate**: Operator explicitly forbids compression, reduction, or conflation of content. Every hallucination identified at L0 must be preserved verbatim, with corrections documented separately at L1 synthesis. This preserves provenance while enabling filtering.

**Technical Scope**: SAIN-01 encompasses both software (1-bit/ternary weights, DFlash, AVX-512 acceleration) and hardware (Ryzen 9 9900X, RTX PRO 6000 Blackwell 96GB) components, with explicit model candidates (`inclusionAI/Ling-2.6-flash`, `nvidia/Nemotron-3-Nano-Omni-30B-A3B-Reasoning-BF16`) identified for the Blackwell platform.

**Stage-Gated Maturity**: The directive expects pages to reach L1-L6 maturity in the info-hub before any transposition into `selfdef`. This separates the research/synthesis phase (info-hub) from the implementation phase (selfdef daemon development).

## Relationships

- **FEEDS INTO**: `[[src-2026-05-15-sain-01-master-spec-other-conversation-transposition]]` (the L0 source this directive authorizes ingestion of)
- **ENABLES**: future `[[src-sain-01-sovereign-node-spec]]` (L1 synthesis target)
- **ENABLES**: future `[[src-bitnet-b158-ternary-llm]]` (L1 target)
- **ENABLES**: future `[[src-dflash-block-diffusion-spec-dec]]` (L1 target)
- **ENABLES**: future `[[concept-1bit-ternary-weights]]` (L2 concept)
- **ENABLES**: future `[[concept-speculative-decoding-block-diffusion]]` (L2 concept)
- **ENABLES**: future `[[concept-zfs-tiered-storage-llm-inference]]` (L2 concept)
- **ENABLES**: future `[[concept-vfio-gpu-isolation-amd-iommu]]` (L2 concept)
- **ENABLES**: future `[[concept-srp-trinity-pulse-weaver-auditor]]` (L2 concept)
- **ENABLES**: future `[[concept-dual-ccd-cache-partitioning-9900x]]` (L2 concept)
- **RELATES TO**: existing `[[cyberpunk042/selfdef]]` repo (Stage 2 transposition target)

## Next Steps (Per Directive)

1. **DONE (L0 verbatim provenance)**: This file and `raw/dumps/2026-05-15-sain-01-master-spec-other-conversation-transposition.md`
2. **NEXT (separate work — L1 source-synthesis)**:
   - `wiki/sources/src-sain-01-sovereign-node-spec.md`
   - `wiki/sources/src-bitnet-b158-ternary-llm.md`
   - `wiki/sources/src-dflash-block-diffusion-spec-dec.md`
   - `wiki/sources/src-zen5-avx512-single-cycle.md`
3. **AFTER (L2 concept pages)**: Multiple concept pages for the identified topics
4. **AFTER (L3 comparison pages)**: Multiple comparison pages
5. **AFTER (L6 milestone)**: `wiki/backlog/milestones/sain-01-sovereign-node.md`
6. **EVENTUAL (Stage 2)**: Transposition into `selfdef` Epics
