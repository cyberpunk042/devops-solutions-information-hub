---
title: "openai/gpt-oss: Open Weight Models for Reasoning and Agentic Tasks"
type: source-synthesis
domain: infrastructure
status: synthesized
confidence: high
created: 2026-12-11
updated: 2026-12-11
sources:
  - id: github-openai-gpt-oss
    url: https://github.com/openai/gpt-oss
    type: repository
    accessed: 2026-12-11
  - id: arxiv-2508.10925
    url: https://arxiv.org/abs/2508.10925
    type: paper
    accessed: 2026-12-11
tags:
  - openai
  - open-weight
  - reasoning
  - agentic
  - tools
---

# openai/gpt-oss: Open Weight Models for Reasoning and Agentic Tasks

## Summary

The gpt-oss series is OpenAI's open-weight model family (gpt-oss-120b and gpt-oss-20b) designed for powerful reasoning, agentic tasks, and developer use cases. Both models were trained on OpenAI's harmony response format and include native capabilities for function calling, web browsing, Python code execution, and Structured Outputs. The gpt-oss-120b model fits on a single 80GB GPU, while gpt-oss-20b runs in 16GB of memory.

## Overview

gpt-oss is OpenAI's open-weight model series released under the permissive Apache 2.0 license, providing commercial deployment freedom without copyleft restrictions or patent risk. The series includes:

- **gpt-oss-120b** (117B parameters, 5.1B active): Production-ready, general-purpose, high-reasoning model that fits on a single 80GB GPU
- **gpt-oss-20b** (21B parameters, 3.6B active): Lower-latency model for local or specialized use cases, running within 16GB of memory

Both models were trained using OpenAI's [harmony response format](https://github.com/openai/harmony) and should only be used with this format.

## Highlights

- **Permissive license**: Apache 2.0 — build freely for experimentation, customization, and commercial deployment
- **Configurable reasoning effort**: Three levels (low, medium, high) to balance speed and detail
- **Full chain-of-thought**: Complete access to the model's reasoning process for debugging and trust
- **Fine-tunable**: Full parameter fine-tuning for specialized use cases
- **Agentic capabilities**: Native function calling, web browsing, Python code execution, and Structured Outputs
- **MXFP4 quantization**: Post-trained quantization of MoE weights enabling gpt-oss-120b on 80GB GPU and gpt-oss-20b in 16GB memory

## Inference Backends

### Transformers

Use with Hugging Face Transformers library. The chat template automatically applies the harmony response format.

```python
from transformers import pipeline
import torch

model_id = "openai/gpt-oss-120b"
pipe = pipeline("text-generation", model=model_id, torch_dtype="auto", device_map="auto")
messages = [{"role": "user", "content": "Explain quantum mechanics clearly and concisely."}]
outputs = pipe(messages, max_new_tokens=256)
print(outputs[0]["generated_text"][-1])
```

### vLLM

Spin up an OpenAI-compatible web server using vLLM.

```bash
uv pip install --pre vllm==0.10.1+gptoss \
    --extra-index-url https://wheels.vllm.ai/gpt-oss/ \
    --extra-index-url https://download.pytorch.org/whl/nightly/cu128 \
    --index-strategy unsafe-best-match

vllm serve openai/gpt-oss-20b
```

### Ollama

Run locally on consumer hardware.

```bash
ollama pull gpt-oss:20b
ollama run gpt-oss:20b
```

### PyTorch / Triton / Metal

Reference implementations for educational purposes:
- **Torch**: Non-optimized PyTorch implementation (requires 4×H100 GPUs)
- **Triton**: Optimized implementation using Triton kernels with MXFP4 support (single 80GB GPU)
- **Metal**: Apple Silicon implementation for macOS

## Tools

### Browser Tool

The model was trained with a browser tool exposing `search`, `open`, and `find` methods. The reference implementation uses backends like ExaBackend or YouComBackend.

### Python Tool

A stateless Python tool for internal reasoning, executed in a permissive Docker container (for educational purposes only).

### Apply Patch

Local file creation, update, or deletion capability.

## Clients

### Terminal Chat

Basic terminal chat application supporting PyTorch, Triton, and vLLM backends with optional python and browser tools.

### Responses API

Example Responses API server compatible with most basic use cases, supporting triton, metal, ollama, vllm, and transformers backends.

### Codex

Supports [[codex]] client integration. Configure `~/.codex/config.toml` with local provider pointing to a compatible server.

## Citation

```bibtex
@misc{openai2025gptoss120bgptoss20bmodel,
      title={gpt-oss-120b & gpt-oss-20b Model Card},
      author={OpenAI},
      year={2025},
      eprint={2508.10925},
      archivePrefix={arXiv},
      primaryClass={cs.CL},
      url={https://arxiv.org/abs/2508.10925},
}
```

## Key Insights

The gpt-oss series represents a significant shift in OpenAI's open model strategy:
- Permissive Apache 2.0 licensing enables commercial deployment and customization without legal constraints
- Native agentic capabilities (function calling, browser, Python) make these models suitable for autonomous workflows
- MXFP4 quantization of MoE weights enables efficient inference on consumer hardware and single-GPU servers
- Harmony response format provides a consistent interface across all inference backends
- Full chain-of-thought access supports transparency and debugging in production systems

## Relationships

The gpt-oss series is closely related to:
- [[ai-models]] — AI model catalog including other open-weight models
- [[openaigpt-oss-20b-hugging-face]] — Hugging Face model card for gpt-oss-20b
- [[aicp-model-ecosystem-full-map-2026-04-24]] — Model ecosystem overview
- [[openarms-lesson-epic-readiness-sparse-children]] — Agent coordination patterns

## See Also

- [[ai-models]] — AI model catalog
- [[aicp-model-ecosystem-full-map-2026-04-24]]
- [[openaigpt-oss-20b-hugging-face]]
