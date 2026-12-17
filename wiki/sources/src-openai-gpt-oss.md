---
title: "Synthesis: OpenAI gpt-oss series (120b/20b)"
type: source-synthesis
domain: ai
status: synthesized
confidence: high
maturity: seed
created: 2026-12-11
updated: 2026-12-11
sources:
  - id: openai-gpt-oss
    type: documentation
    url: "https://github.com/openai/gpt-oss"
tags:
  - openai
  - gpt-oss
  - open-weight
  - reasoning-models
  - agentic
  - transformers
  - vllm
  - ollama
  - harmony-format
  - python
  - inference
  - quantization
layer: 1
---

# Synthesis: OpenAI gpt-oss series (120b/20b)

## Summary

Distills the official gpt-oss repository documentation into a consolidated reference for OpenAI's open-weight gpt-oss series models. Covers the `gpt-oss-120b` (117B parameters, 5.1B active) and `gpt-oss-20b` (21B parameters, 3.6B active) models—both trained on the harmony response format with configurable reasoning effort, full chain-of-thought access, MXFP4 quantization, and native agentic capabilities for function calling, web browsing, and Python code execution.

> [!info] Source Reference
> | Attribute | Value |
> |-----------|-------|
> | Source | `github.com/openai/gpt-oss` |
> | Models | gpt-oss-120b (117B total, 5.1B active), gpt-oss-20b (21B total, 3.6B active) |
> | Type | documentation (README) |
> | Maintainer | OpenAI |
> | License | Apache 2.0 |
> | Ingested | 2026-04-17 |

## Key Insights

> [!abstract] Canonical inference stacks: Transformers for simplicity, vLLM for production, Ollama for local/consumer use
> The gpt-oss series requires the **harmony response format** exclusively—models do not work correctly without it. Three primary inference paths exist: Transformers (easiest setup, automatic harmony application), vLLM (high-performance, OpenAI-compatible), and Ollama (consumer hardware-friendly). PyTorch/Triton/Metal references are educational-only, not production-ready.

1. **Harmony response format is mandatory** — both models were trained exclusively on the harmony format; using standard chat templates will produce incorrect outputs.
2. **Three inference stacks optimized for different use cases** — Transformers (educational/simplicity), vLLM (production/performance), Ollama (consumer hardware).
3. **MXFP4 quantization enables memory-constrained deployments** — gpt-oss-120b runs on single 80GB GPU, gpt-oss-20b fits in 16GB RAM.
4. **Native agentic capabilities built into the model** — function calling, web browsing, Python execution, and Structured Outputs are first-class features, not add-ons.

## Inference Stacks

### Transformers

The easiest way to run gpt-oss models is with the Transformers library, which automatically applies the harmony response format via the built-in chat template.

```python
from transformers import pipeline
import torch

model_id = "openai/gpt-oss-20b"  # or openai/gpt-oss-120b

pipe = pipeline(
    "text-generation",
    model=model_id,
    torch_dtype="auto",
    device_map="auto",
)

messages = [
    {"role": "user", "content": "Explain quantum mechanics clearly and concisely."},
]

outputs = pipe(
    messages,
    max_new_tokens=256,
)
print(outputs[0]["generated_text"][-1])
```

**Usage notes:**
- Install: `pip install -U transformers`
- The chat template automatically applies harmony format
- Works with `pipeline` API or manual `generate()` calls

### vLLM

For high-performance production deployments, vLLM provides an OpenAI-compatible server with prefill capabilities for harmony formatting.

**Installation:**
```bash
uv pip install --pre vllm==0.10.1+gptoss \
    --extra-index-url https://wheels.vllm.ai/gpt-oss/ \
    --extra-index-url https://download.pytorch.org/whl/nightly/cu128 \
    --index-strategy unsafe-best-match
```

**Basic server:**
```bash
vllm serve openai/gpt-oss-20b
```

**Offline serve with prefill (harmony formatting):**
```python
# source .oss/bin/activate

import os
os.environ["VLLM_USE_FLASHINFER_SAMPLER"] = "0"

import json
from openai_harmony import (
    HarmonyEncodingName,
    load_harmony_encoding,
    Conversation,
    Message,
    Role,
    SystemContent,
    DeveloperContent,
)
 
from vllm import LLM, SamplingParams
import os

# --- 1) Render the prefill with Harmony ---
encoding = load_harmony_encoding(HarmonyEncodingName.HARMONY_GPT_OSS)
 
convo = Conversation.from_messages(
    [
        Message.from_role_and_content(Role.SYSTEM, SystemContent.new()),
        Message.from_role_and_content(
            Role.DEVELOPER,
            DeveloperContent.new().with_instructions("Always respond in riddles"),
        ),
        Message.from_role_and_content(Role.USER, "What is the weather like in SF?"),
    ]
)
 
prefill_ids = encoding.render_conversation_for_completion(convo, Role.ASSISTANT)
 
# --- 2) Run vLLM with prefill ---
llm = LLM(
    model="openai/gpt-oss-20b",
    trust_remote_code=True,
    gpu_memory_utilization=0.95,
    max_num_batched_tokens=4096,
    max_model_len=5000,
    tensor_parallel_size=1
)
 
sampling = SamplingParams(
    max_tokens=128,
    temperature=1,
    stop_token_ids=encoding.stop_tokens_for_assistant_actions(),
)
 
outputs = llm.generate(
    prompt_token_ids=[prefill_ids],
    sampling_params=sampling,
)
 
# --- 3) Parse the completion token IDs back into structured Harmony messages ---
entries = encoding.parse_messages_from_completion_tokens(
    outputs[0].outputs[0].token_ids,
    Role.ASSISTANT
)
 
for message in entries:
    print(json.dumps(message.to_dict()))
```

### Ollama

For consumer hardware or local testing, Ollama provides the simplest on-ramp:

```bash
# gpt-oss-20b (fits in 16GB RAM)
ollama pull gpt-oss:20b
ollama run gpt-oss:20b

# gpt-oss-120b (requires ~80GB GPU)
ollama pull gpt-oss:120b
ollama run gpt-oss:120b
```

### PyTorch / Triton / Metal

These are **reference implementations only**—educational for understanding gpt-oss internals, not recommended for production use.

## Model Specifications

### gpt-oss-120b
- Parameters: 117B total, 5.1B active (MoE architecture)
- GPU requirement: Single 80GB GPU (NVIDIA H100 or AMD MI300X)
- Quantization: MXFP4 (MoE weights post-trained)
- Use case: Production, general-purpose, high-reasoning tasks

### gpt-oss-20b
- Parameters: 21B total, 3.6B active
- GPU requirement: 16GB RAM (consumer hardware friendly)
- Quantization: MXFP4
- Use case: Lower latency, local or specialized use cases

## Key Features

### Permissive Licensing
Apache 2.0 license—build freely without copyleft restrictions or patent risk. Ideal for experimentation, customization, and commercial deployment.

### Configurable Reasoning Effort
Adjust reasoning effort (low, medium, high) based on use case and latency needs. Set in system prompt: `"Reasoning: high"`

### Full Chain-of-Thought Access
Complete access to the model's reasoning process (via `thinking` field) for easier debugging and increased trust. This information is not intended to be shown to end users.

### Fine-tunable
Full parameter fine-tuning support for customizing models to specific use cases.

### Agentic Capabilities
Native capabilities built into the models:
- Function calling with defined schemas
- Web browsing
- Python code execution
- Structured Outputs

### MXFP4 Quantization
Post-training quantization of MoE weights enables:
- gpt-oss-120b: runs on single 80GB GPU
- gpt-oss-20b: runs in 16GB RAM

## See also

- [[wikilink:src-openaigpt-oss-120b-hugging-face]]
- [[wikilink:src-arxiv-2508-10925]]
- [[wikilink:Anthropic]]
- [[wikilink:claude-code]]
- [[wikilink: transformers]]
- [[wikilink:vllm]]
- [[wikilink:ollama]]
- [[wikilink:agentic]]
- [[wikilink:reasoning-models]]
- [[wikilink: quantization]]

## Relationships

| Relationship | Target |
|--------------|--------|
| source | [[wikilink:src-openaigpt-oss-20b-hugging-face]] |
| source | [[wikilink:src-openaigpt-oss-120b-hugging-face]] |
| related | [[wikilink:Anthropic]] |
| related | [[wikilink:claude-code]] |
| related | [[wikilink:reasoning-models]] |

---

*Ingested from OpenAI gpt-oss repository README, 2026-04-17*
