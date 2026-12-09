---
title: "Synthesis — lyogavin/airllm — GitHub"
type: source-synthesis
domain: ai-models
status: synthesized
confidence: high
maturity: seed
layer: 1
created: 2026-12-05
updated: 2026-12-05
sources:
  - id: github-lyogavin-airllm
    type: repository
    url: https://github.com/lyogavin/airllm
    file: raw/articles/lyogavinairllm.md
    description: "GitHub repository for AirLLM, a framework for running 70B+ LLMs on low-memory GPUs without quantization, distillation, or pruning."
    author: Gavin Li
    published: 2023-11-20
    ingested: 2026-04-17
tags: [airllm, low-memory-llm, 70b-inference, quantization, model-optimization, github, 2026, source-synthesis]
---

# Synthesis — lyogavin/airllm — GitHub

## Summary

**AirLLM** is an open-source framework that enables inference of 70B-class and even 405B LLMs on consumer-grade hardware (e.g., 4GB GPU RAM) without quantization, distillation, or pruning. The approach leverages layer-wise model splitting and disk-based loading to bypass GPU memory limits, achieving up to **3× inference speedup** through block-wise weight quantization optional compression. The project supports Llama3 (including 70B), Llama3.1 (including 405B), Mistral, Baichuan, ChatGLM, QWen, and InternLM via a unified `AutoModel` interface.

A companion project, **Anima**, adapts AirLLM techniques to produce a 33B Japanese-capable LLM fine-tuned via QLoRA on a single H100 GPU in ~10k steps.

## Key Insights

### 1. Memory-Optimized Inference

AirLLM replaces conventional GPU-heavy loading with **layer-wise model splitting**:
- The base model is decomposed and saved layer-by-layer to disk
- During inference, only the current layer resides in GPU memory
- Disk I/O becomes the bottleneck instead of VRAM, enabling 70B+ models on 4GB VRAM

### 2. Optional Quantization for Speed

A secondary optimization layer enables **block-wise 4-bit or 8-bit quantization** (weights only):
- Only weights are quantized; activations remain full-precision
- Achieves up to **3× runtime speedup** with negligible accuracy loss
- Requires `bitsandbytes` for the optional compression mode

### 3. Cross-Model Compatibility

The `AutoModel` abstraction automatically detects model types:
- QWen, ChatGLM, Baichuan, Mistral, and others work via the same API
- Users avoid model-class selection errors (documented in FAQ)

## Source Reference

> [!info] Source card
>
> | Field | Value |
> |-------|-------|
> | **Title** | AirLLM: scaling large language models on low-end commodity computers |
> | **Author** | Gavin Li |
> | **Publisher** | GitHub |
> | **URL** | https://github.com/lyogavin/airllm |
> | **Published** | 2023-11-20 (initial version) |
> | **Latest** | v2.11.0 (Qwen2.5 support, 2024-08-20) |
> | **Type** | Open-source software repository |
> | **Ingested** | 2026-04-17 |

## Installation & Usage

### Quickstart

```bash
pip install airllm
```

```python
from airllm import AutoModel

MAX_LENGTH = 128
model = AutoModel.from_pretrained("garage-bAInd/Platypus2-70B-instruct")

input_text = ['What is the capital of United States?']
input_tokens = model.tokenizer(input_text,
    return_tensors="pt", 
    return_attention_mask=False, 
    truncation=True, 
    max_length=MAX_LENGTH, 
    padding=False)

generation_output = model.generate(
    input_tokens['input_ids'].cuda(), 
    max_new_tokens=20,
    use_cache=True,
    return_dict_in_generate=True)

output = model.tokenizer.decode(generation_output.sequences[0])
print(output)
```

### Compression (optional)

```python
model = AutoModel.from_pretrained(
    "garage-bAInd/Platypus2-70B-instruct",
    compression='4bit'  # or '8bit'
)
```

### Configuration options

| Option | Description |
|--------|-------------|
| `compression` | `'4bit'`, `'8bit'`, or `None` for no compression |
| `profiling_mode` | `True` to output timing breakdowns |
| `layer_shards_saving_path` | Custom directory for split-layer files |
| `hf_token` | Hugging Face token for gated models |
| `prefetching` | Overlap model loading and compute (default: `True`) |
| `delete_original` | Remove original Hugging Face cache to save disk space |

## Supported Models

- Llama2, Llama3, Llama3.1 (including 405B)
- Mistral, Baichuan, ChatGLM, QWen, InternLM
- Qwen2.5 (v2.11.0+)

## Anima — Japanese-capable 33B QLoRA Fine-tune

Based on AirLLM infrastructure, **Anima** produces a 33B Japanese language model:

- **Backbone**: `timdettmers/guanaco-33b`
- **Finetune method**: QLoRA (`r=64`, `alpha=16`)
- **Training data**: `guanaco_belle_merge_v1.0` (~10k steps)
- **Hardware**: 1× H100 GPU (or 2× A100 40GB)
- **Result**: 2nd place in Japanese Elo tournament behind ChatGPT-3.5 Turbo

See the Japanese README (`README_ja.md`) for full details.

## FAQ Highlights

| Issue | Resolution |
|-------|------------|
| `MetadataIncompleteBuffer` | Disk space exhausted; clear Hugging Face cache and retry |
| `ValueError: max() arg is an empty sequence` | Using QWen/ChatGLM with `AirLLMLlama2` class; switch to `AutoModel` |
| `401 Client Error` (gated repo) | Provide `hf_token` to `from_pretrained` |
| `Asking to pad but the tokenizer does not have a padding token` | Set `padding=False` in tokenizer call |

## Citing AirLLM

```bibtex
@software{airllm2023,
  author = {Gavin Li},
  title = {AirLLM: scaling large language models on low-end commodity computers},
  url = {https://github.com/lyogavin/airllm/},
  version = {0.0},
  year = {2023},
}
```

## Relationships

- **ENABLES** [[local-llm-quantization]] — Demonstrates block-wise weight quantization for memory-constrained inference
- **ENABLES** [[llm-inference-optimization]] — Layer splitting pattern for low-VRAM deployment
- **SOURCES** [[ai-models]] — Practical case study in accessible large-model inference
- **RELATED** [[airllm]] — Same project; this synthesis covers the repository in full

## Key Takeaways

1. **VRAM bypass** — Layer-wise disk loading enables 70B+ inference on 4GB VRAM without model modifications
2. **Optional compression** — Block-wise weight quantization (weights only) yields ~3× speedup with minimal quality loss
3. **Unified API** — `AutoModel` abstracts model-type detection, simplifying support for diverse architectures
4. **Community impact** — AirLLM + Anima have demonstrably lowered the barrier to running large, specialized models on commodity hardware

## Implementation Guidance

Organizations or researchers seeking low-memory LLM deployment should:

- Verify sufficient disk space (model splitting is disk-intensive)
- Enable `prefetching=True` to overlap I/O and compute
- Use `compression='4bit'` when throughput is critical and 4-bit accuracy loss is acceptable
- Consider Anima for Japanese language tasks requiring a 33B fine-tuned model

## References

- Repository: https://github.com/lyogavin/airllm
- Anima (Japanese 33B): https://github.com/lyogavin/Anima
- Hugging Face (Anima): https://huggingface.co/lyogavin/Anima33B
- Colab examples: https://colab.research.google.com/github/lyogavin/airllm/blob/main/air_llm/examples/run_all_types_of_models.ipynb
