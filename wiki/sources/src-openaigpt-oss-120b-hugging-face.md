---
title: "Synthesis: openai/gpt-oss-120b on Hugging Face"
type: source-synthesis
domain: ai-inference
status: synthesized
confidence: high
maturity: seed
created: 2026-12-10
updated: 2026-12-10
sources:
  - id: openai-gpt-oss-120b-hf
    type: model-card
    url: "https://huggingface.co/openai/gpt-oss-120b"
tags:
  - gpt-oss
  - openai
  - transformers
  - vllm
  - ollama
  - reasoning-models
  - moe
  - apache-2.0
  - huggingface
  - inferencing
layer: 0
---

# Synthesis: openai/gpt-oss-120b on Hugging Face

## Summary

Synthesizes the Hugging Face model card for `openai/gpt-oss-120b` — OpenAI's open-weight 120B parameter MoE model (5.1B active) designed for powerful reasoning, agentic tasks, and versatile developer use cases. This synthesis captures the model's capabilities, inference options (Transformers, vLLM, PyTorch/Triton, Ollama), reasoning levels configuration, tool-use support (browser, Python, function calling), fine-tuning guidance, MXFP4 quantization details (80GB GPU runtime), and download/evaluation specifications. This is a Layer-0 source synthesis; for operational deployments see the downstream inference examples and integration guides.

> [!info] Source Reference
> | Attribute | Value |
> |-----------|-------|
> | Source | `huggingface.co/openai/gpt-oss-120b` |
> | Model ID | `openai/gpt-oss-120b` |
> | Model type | Causal LM (MoE, 120B total, 5.1B active) |
> | License | Apache 2.0 |
> | Inference framework | Transformers, vLLM, PyTorch/Triton, Ollama, LM Studio |
> | Eval dataset | SWE-bench Verified, HLE, GPQA Diamond |
> | Ingested | 2026-04-17 |

## Key Insights

> [!abstract] GPT-OSS series: two model flavors for different deployment tiers
> OpenAI released two models in the gpt-oss series:
> - `gpt-oss-120b` — production, general-purpose, high-reasoning (fits on single 80GB GPU)
> - `gpt-oss-20b` — lower latency, local or specialized use (runs in ~16GB RAM)

1. **Model architecture and licensing:**
   - 120B total parameters (MoE with 5.1B active), trained on harmony response format
   - Permissive Apache 2.0 license — no copyleft restrictions, no patent risk
   - Fine-tunable (full parameter fine-tuning supported)
   - Not intended for end-user-facing CoT display

2. **Reasoning levels:**
   - Configurable via system prompt: `"Reasoning: low"`, `"Reasoning: medium"`, `"Reasoning: high"`
   - Low: Fast responses, general dialogue
   - Medium: Balanced speed and detail
   - High: Deep, detailed analysis

3. **Tool-use and agentic capabilities:**
   - Native browser tool for web searches and page navigation
   - Python code execution (stateful Jupyter environment)
   - Function calling with defined schemas
   - Structured Outputs support

4. **Inference options:**
   - **Transformers:** `transformers` pipeline or `transformers serve` webserver
   - **vLLM:** `uv pip install vllm==0.10.1+gptoss` + `vllm serve openai/gpt-oss-120b`
   - **PyTorch/Triton:** Reference implementations in gpt-oss repository
   - **Ollama:** `ollama pull gpt-oss:120b` (consumer hardware)
   - **LM Studio:** `lms get openai/gpt-oss-120b`

5. **MXFP4 quantization:**
   - MoE weights post-trained with MXFP4 quantization
   - gpt-oss-120b runs on single 80GB GPU (H100/MI300X)
   - gpt-oss-20b runs within 16GB RAM
   - All evals performed with MXFP4 quantization

6. **Evaluation results (high reasoning level unless noted):**
   - SWE-bench Verified: 52.6% (medium), 47.9% (low), 62.4% (high, rank 50)
   - HLE: 19% (high with tools, rank 118), 14.9% (high)
   - GPQA Diamond: 80.9% (high with tools, rank 121), 80.1% (high)
   - SWE-Bench Pro: 16.2% (rank 41)

## Operational scaffold notes

### Installation (Hugging Face CLI)

```bash
# gpt-oss-120b
huggingface-cli download openai/gpt-oss-120b --include "original/*" --local-dir gpt-oss-120b/
```

### Python (Transformers)

```bash
pip install -U transformers kernels torch
```

```python
from transformers import pipeline
import torch

model_id = "openai/gpt-oss-120b"
pipe = pipeline(
    "text-generation",
    model=model_id,
    torch_dtype="auto",
    device_map="auto",
)
messages = [
    {"role": "user", "content": "Explain quantum mechanics clearly and concisely."},
]
outputs = pipe(messages, max_new_tokens=256)
print(outputs[0]["generated_text"][-1])
```

### vLLM Webserver

```bash
uv pip install --pre vllm==0.10.1+gptoss \
  --extra-index-url https://wheels.vllm.ai/gpt-oss/ \
  --extra-index-url https://download.pytorch.org/whl/nightly/cu128 \
  --index-strategy unsafe-best-match

vllm serve openai/gpt-oss-120b
```

### Ollama (Consumer Hardware)

```bash
ollama pull gpt-oss:120b
ollama run gpt-oss:120b
```

## Open Questions (ingestion-level, not module-level)

- Harmony response format details — the model requires this format; need to ingest the full spec
- Fine-tuning configuration — parameter details for full fine-tuning (gpt-oss-120b on single H100, gpt-oss-20b on consumer hardware)
- Reasoning-level implementation — how the "low/medium/high" switch works in the model
- Tool schemas — exact function calling schema definitions for browser and Python tools
- Evaluation methodology — how SWE-bench and HLE metrics were computed with reasoning levels and tool use

## Relationships

- BUILDS ON: [[openai-gpt-oss-20b-hugging-face|Synthesis: openai/gpt-oss-20b on Hugging Face]]
- USED BY: [[root-ghostproxy-m010-inference-tier|Root-ghostproxy M010 — Inference tier optimization]]
- RELATES TO: [[transformers|Transformers framework]]
- RELATES TO: [[vllm|vLLM inference server]]
- RELATES TO: [[ollama|Ollama inference server]]

## Backlinks

[[Synthesis: openai/gpt-oss-20b on Hugging Face]]
[[Root-ghostproxy M010 — Inference tier optimization]]
[[Transformers framework]]
[[vLLM inference server]]
[[Ollama inference server]]
