---
title: "Synthesis — AirLLM (Gavin Li, 2023–2024): Layer-Wise Weight Streaming to Run 70B–405B LLMs on 4–8GB VRAM"
type: source-synthesis
domain: ai-models
status: synthesized
confidence: high
maturity: seed
created: 2026-12-20
updated: 2026-12-20
sources:
  - id: github-lyogavin-airllm
    type: documentation
    url: https://github.com/lyogavin/airllm
    file: raw/articles/lyogavinairllm.md
    description: "AirLLM README (lyogavin/airllm, ingested 2026-04-17) — layer-wise weight streaming inference that runs 70B LLMs on a single 4GB GPU and Llama 3.1 405B on 8GB VRAM without quantization, distillation, or pruning; optional block-wise 4/8-bit weight compression for up to 3× speed-up. Raw capture also bundles the README_ja.md deep-fetch for Anima (first QLoRA-based 33B fully open-source Chinese LLM, trained on 1×H100 for 10,000 steps, Elo 1096.69)."
tags:
  - airllm
  - layer-wise-inference
  - weight-streaming
  - low-vram
  - consumer-hardware
  - block-wise-quantization
  - prefetching
  - qwen
  - chatglm
  - local-llm
  - qlora
  - anima
relationships:
  - verb: relates-to
    targets:
      - Local LLM Quantization
      - Local Model Routing Catalog (task × hardware tier)
  - verb: builds-on
    targets:
      - Local LLM Quantization
---

# AirLLM — Layer-Wise Weight Streaming for Low-VRAM LLM Inference

> [!info] Source Reference
>
> | Attribute | Value |
> |-----------|-------|
> | Project | AirLLM (lyogavin/airllm) |
> | Author | Gavin Li (Aiwrite Technology) |
> | License | Apache 2.0 |
> | Installed via | `pip install airllm` (PyPI) |
> | Headline claim | 70B LLMs on a single 4GB GPU; 405B Llama 3.1 on 8GB VRAM |
> | Constraint removed | No quantization, distillation, or pruning required for the base path |
> | Optional compression | Block-wise 4-bit/8-bit weights → up to 3× inference speed-up |
> | Platform support | Linux (CUDA), macOS (Apple silicon, via MLX), CPU inference |
> | Version at capture | v2.11.0 (2024-08-20, Qwen2.5 support); lineage back to airllm 2.0 (2023-12-01) |

## Summary

AirLLM is a Python inference library that sidesteps the VRAM wall by **decomposing a transformer into layer shards and streaming weights from disk through GPU memory layer-by-layer**, so the peak GPU footprint is roughly one transformer layer instead of the whole model. That single design choice is what lets the README advertise 70B-class models (e.g., `garage-bAInd/Platypus2-70B-instruct`) on a 4GB consumer GPU and the 405B Llama 3.1 model on 8GB — at full precision, with no accuracy-affecting quantization, distillation, or pruning on the default path.

The API is deliberately minimal: `AutoModel.from_pretrained(...)` returns an object used like a regular HuggingFace transformer (`.generate()` after tokenizing). The cost of the design is latency — every forward pass re-reads weights from disk — which the project attacks two ways: **prefetching** (overlap layer loading with compute, ~10% speed-up, v2.5) and optional **block-wise quantization** of weights (`compression='4bit'` / `'8bit'`, backed by bitsandbytes and the arXiv 2212.09720 compression paper) for up to 3× speed-up. The README is explicit about why weight-only quantization suffices here: the bottleneck is disk loading, not compute, so activations are left untouched and accuracy loss is "almost ignorable."

Operationally, the model is split **layer-wise into shards on first use and cached in the HuggingFace cache directory** (redirectable via `layer_shards_saving_path`), which makes the first run very disk-hungry — the FAQ's most common failure (`MetadataIncompleteBuffer` safetensors error) is a full disk during sharding. A `delete_original=True` option halves the disk footprint by dropping the original download after transformation.

The raw capture also deep-fetched a second file, `README_ja.md`, covering the author's companion project **Anima**: the first QLoRA-based 33B fully open-source Chinese LLM, fine-tuned from `timdettmers/guanaco-33b-merged` for 10,000 steps on a single H100 (batch 16, lr 1e-4, LoRA r=64/alpha=16, per the QLoRA paper's grid-search conclusions), evaluated by GPT-4 Elo tournament on translated Vicuna questions (Anima 33B: 1096.69, second only to ChatGPT-3.5-turbo at 1341.98, ahead of Belle and Chinese-Vicuna). Anima is the *training-side* counterpart to AirLLM's *inference-side* story: QLoRA makes 33B fine-tuning affordable on one GPU, just as layer-wise streaming makes 70B+ inference affordable on 4GB.

## Key Insights

- **The memory bottleneck and the compute bottleneck are different problems.** Quantization targets both weights and activations to buy speed; AirLLM only needs the *loading* size smaller, so weight-only block-wise quantization is enough and avoids outlier/accuracy pain. This is a clean articulation of when to reach for which technique — see [[Local LLM Quantization]].

- **Layer-wise streaming trades bandwidth for memory.** Peak VRAM ≈ one layer, but every token re-reads all weights from disk. The mitigation stack (prefetch overlap, quantized weights, OS page cache) is the same trade-off later projects like Unsloth's and GGUF-offload approaches make in different packaging.

- **Disk is the real currency.** Sharding a model doubles storage demand transiently (original + shards); the FAQ is essentially a disk-space troubleshooting guide (`delete_original`, cache clearing, `MetadataIncompleteBuffer`). For a local-inference routing decision on constrained hardware, disk headroom gates feasibility before VRAM does — relevant to [[Local Model Routing Catalog (task × hardware tier)]].

- **`AutoModel` auto-detects architecture; wrong-class errors are the classic footgun.** Loading Qwen/ChatGLM through the Llama2 class raises `ValueError: max() arg is an empty sequence`; the fix is always `AutoModel` instead of a family-specific class. Gated repos need `hf_token`; tokenizers without padding tokens need `padding=False`.

- **Model coverage at capture (v2.11.0):** Llama 2/3/3.1 (incl. 405B), Qwen/Qwen1.5/Qwen2/Qwen2.5, ChatGLM, Baichuan, InternLM, Mistral, Mixtral (AirLLMMixtral), plus safetensors support — "all top 10 models in the open LLM leaderboard" as of 2023-12. CPU inference and non-sharded models arrived in v2.10.1.

- **macOS support is Apple-silicon-only** (requires MLX + torch, python native bindings) — the same ecosystem constraint that governs MLX-based approaches like TurboQuant in [[Local LLM Quantization]].

- **Compression lineage is documented:** airllm 2.0 (2023-12-01) shipped block-wise quantization-based compression with a claimed 3× run-time speed-up, explicitly citing arXiv 2212.09720; the credit for the original sharding trick goes to SimJeg's Kaggle LLM-Science-exam notebook for running Platypus2-70B with Wikipedia RAG.

> [!tip] Practical takeaway for local-LLM planning
> AirLLM is the "fit anything, accept the latency" option: when the target hardware has enough disk but tiny VRAM, layer-wise streaming + weight compression extends the feasible model size by an order of magnitude at the cost of tokens/second. It complements — rather than competes with — quantized-weight loading (GGUF/MLX), which wins when the model fits in RAM/VRAM and throughput matters.

> [!example]- Anima (training-side companion, from the bundled Japanese README)
>
> - Backbone: `timdettmers/guanaco-33b-merged`; adapter: `lyogavin/Anima33B` (PEFT) / `Anima33B-merged` (standalone) on HuggingFace.
> - Training: 1×80GB H100 (or 2×A100 40GB via Accelerate), 10,000 steps, dataset `guanaco_belle_merge_v1.0` (Chinese-Vicuna/Belle merge), hyperparameters copied from the QLoRA paper's appendix recommendations (batch 16, lr 1e-4, LoRA r=64, alpha=16, seq len 512/512 after a token-length distribution check).
> - Evaluation: GPT-4-judged Elo tournament on GPT-4-translated Vicuna questions, 300 rounds, K=32, initial rating 1000: ChatGPT-3.5-turbo 1341.98 > **Anima 33B 1096.69** > Belle 937.71 > Chinese-Vicuna 623.62.
> - Stated thesis: model scale drives logical-reasoning capability, and QLoRA is the cost-effective way to fine-tune the *largest* model a given hardware budget allows; 10k steps is the ROI sweet spot (more samples ≠ better QLoRA fine-tunes).
> - Provenance: Aiwrite Technology team (Silicon Valley alumni), building AI content-creation tooling on Chinese social-media trend data.

## Deep Analysis

AirLLM occupies a distinct niche in the local-inference toolbox captured in this vault. Where [[Local LLM Quantization]] covers *shrinking the resident footprint* (TurboQuant/MXFP4 for speed on Apple silicon; Ollama/GGUF for convenience), AirLLM covers *streaming what will never fit*: the 405B-on-8GB claim is unreachable by any quantization scheme short of extreme 1–2-bit methods, because 405B at even 2 bits exceeds 8GB. The two axes are orthogonal — memory feasibility (AirLLM) vs. throughput/quality-per-byte (quantization) — and the block-wise compression option shows the authors bridging the axes deliberately rather than seeing quantization as redundant.

For the sovereign-stack context, the durable lessons are (1) weight-streaming makes *occasional* use of very large models viable on commodity hardware when throughput is not the point (batch analysis, one-off summarization, RAG over a big model), and (2) the operational failure modes of that approach are host-level — disk capacity and cache management — not model-level, which is exactly the class of constraint the local model routing catalog exists to encode.

## Relationships

- **Relates to** [[Local LLM Quantization]] — AirLLM is the streaming alternative to the quantization-first strategies documented there; its optional weight-only block-wise compression is a memory-driven (not speed-driven) use of the same technique family.
- **Builds on** [[Local LLM Quantization]] — the block-wise quantization path (bitsandbytes, arXiv 2212.09720) reuses established weight-compression research inside a layer-streaming runtime.
- **Relates to** [[Local Model Routing Catalog (task × hardware tier)]] — AirLLM defines a hardware tier the catalog should represent: tiny-VRAM + ample-disk hosts that trade tokens/second for model size.

## Open Questions

> [!question] AirLLM-era techniques vs. 2025+ local stacks (Requires: benchmark evidence)
> The capture is current to v2.11.0 (Aug 2024). Whether layer-wise streaming still wins on today's hardware against MoE offloading, llama.cpp mmap behavior, and 1–2-bit ternary approaches (see [[1-bit Ternary Weights]]) is not established by this source.