---
title: "Synthesis — gpt-oss-20b Model Card"
type: source-synthesis
domain: models
status: synthesized
confidence: high
maturity: seed
layer: 1
created: 2026-04-17
updated: 2026-12-11
sources:
  - id: openai-gpt-oss-20b-hf
    type: article
    url: https://huggingface.co/openai/gpt-oss-20b
    file: raw/articles/openaigpt-oss-20b-hugging-face.md
    description: "Official Hugging Face model card for gpt-oss-20b, describing its architecture, capabilities, reasoning levels, tool use, and inference stacks."
    ingested: 2026-04-17
tags:
  - transformers
  - safetensors
  - gpt_oss
  - text-generation
  - conversational
  - eval-results
  - apache-2.0
  - arxiv:2508.10925
---

# Synthesis — gpt-oss-20b Model Card

## Summary

The gpt-oss-20b model card documents OpenAI's open-weight 21B-parameter model released under Apache 2.0. It supports configurable reasoning effort (low/medium/high), full chain-of-thought access, agentic capabilities (web browsing, function calling, Python execution, Structured Outputs), and MXFP4 quantization for ≤16GB memory inference. The model must be used with the harmony response format and is part of a series that also includes gpt-oss-120b.

## Key Insights

### 1. Model Specifications and Licensing

- **Parameters**: 21B total, 3.6B active (MoE)
- **License**: Apache 2.0 — permissive, no copyleft, no patent risk, suitable for experimentation, customization, and commercial deployment
- **Architecture**: MoE (Mixture of Experts) with select experts activated per forward pass
- **Memory footprint**: ≤16GB after MXFP4 quantization of MoE weights

### 2. Reasoning Effort Control

The model supports three reasoning levels that can be set in the system prompt:

| Level | Use case | Latency |
|-------|----------|---------|
| low   | Fast responses for general dialogue | Shortest |
| medium| Balanced speed and detail | Medium |
| high  | Deep and detailed analysis | Longest |

Example system prompt addition: `Reasoning: high`

### 3. Agentic Capabilities

- **Web browsing**: Built-in browser tools with search, open, and find operations
- **Function calling**: Native support with defined schemas and TypeScript types
- **Python execution**: Stateful Jupyter environment with 120s timeout and `/mnt/data` persistence
- **Structured Outputs**: Full support for structured JSON outputs

### 4. Inference Stacks

Multiple inference paths are supported:

| Stack | Command / Interface | Notes |
|-------|---------------------|-------|
| Transformers | `transformers serve transformers chat localhost:8000 --model-name-or-path openai/gpt-oss-20b` | Auto-detects harmony format |
| vLLM | `uv pip install --pre vllm==0.10.1+gptoss` with gpt-oss wheels | High throughput |
| Ollama | `ollama pull gpt-oss:20b` | Consumer hardware friendly |
| LM Studio | `lms get openai/gpt-oss-20b` | GUI-friendly desktop inference |

### 5. Evaluation Results

Key benchmark results on SWE-bench Verified (SWE-resolved):

| Reasoning level | Score | Rank |
|----------------|-------|------|
| high           | 60.7  | 52   |
| medium         | 53.2  | —    |
| low            | 37.4  | —    |

Higher reasoning effort correlates with improved problem-solving on complex software engineering tasks.

## The Complete Model Reference

### System Prompt Structure

The model requires the harmony response format:

- `system`: Contains model identity, knowledge cutoff, current date, reasoning effort setting, tool definitions, and channel restrictions
- `developer`: Optional initial instructions, followed by tool definitions in TypeScript-like syntax
- `user`/`assistant`/`tool` messages with `thinking` and `content` fields for CoT control
- Channels: `analysis` (CoT, hidden from user), `commentary` (tool calls), `final` (user-visible responses)

### Tool Definitions

The model renders tools in TypeScript-like schema format:

```typescript
namespace functions {
  // Description of the tool
  type toolName = (_: {
    param1: string,
    param2?: number, // optional with default
  }) => any;
}
```

Built-in tools (when enabled in `builtin_tools`) include `browser` and `python` namespaces with their respective operations.

### Inference Examples

**Transformers (Python)**:
```python
from transformers import pipeline
model_id = "openai/gpt-oss-20b"
pipe = pipeline("text-generation", model=model_id, torch_dtype="auto", device_map="auto")
outputs = pipe(messages, max_new_tokens=256)
print(outputs[0]["generated_text"][-1])
```

**Ollama CLI**:
```bash
ollama pull gpt-oss:20b
ollama run gpt-oss:20b
```

## Platform Notes

- **Chat template**: Must use harmony format; model does not work correctly otherwise
- **Reasoning visibility**: Full chain-of-thought accessible via `thinking` field, not intended for end-user display
- **Fine-tuning**: Fully supported; 20b variant can be fine-tuned on consumer hardware
- **Quantization**: MXFP4 applied to MoE weights enables ≤16GB inference for 20b variant

## Limitations

- Harmony format is mandatory; standard chat templates will produce incorrect outputs
- Full CoT is internal only — not intended for end-user visibility
- Reasoning effort must be set in system prompt, not dynamically per-turn
- Browser and Python tools require explicit enabling in `builtin_tools`

## Source Reference

> [!info] Source card
>
> | Field | Value |
> |-------|-------|
> | **Title** | gpt-oss-120b & gpt-oss-20b Model Card |
> | **URL** | https://huggingface.co/openai/gpt-oss-20b |
> | **Type** | Official model card |
> | **Ingested** | 2026-04-17 |
> | **arXiv** | arXiv:2508.10925 |

## Relationships

- **ENABLES** [[openai/gpt-oss-120b]] — Both models share the same architecture and harmony format requirement; 20b enables lower-latency and consumer-hardware deployment
- **SOURCES** [[harmony-format|harmony format]] — The required chat template structure for gpt-oss series
- **NEXT** [[gpt-oss-120b]] — Larger sibling model for production, general-purpose, high reasoning use cases

## Key Takeaways

1. **Apache 2.0 license** — Permissive, no copyleft, suitable for commercial and experimental use
2. **Configurable reasoning** — Low/medium/high via system prompt for latency/quality trade-off
3. **Full chain-of-thought** — Accessible via `thinking` field, internal-only by design
4. **Agentic by default** — Built-in web browsing, function calling, Python execution
5. **MXFP4 quantization** — Enables ≤16GB inference for gpt-oss-20b

## Implementation Guidance

Deployers should:

- Install the required stack (Transformers, vLLM, or Ollama) and verify the harmony format is used
- Set `Reasoning: <level>` in the system prompt to control latency vs quality
- Enable built-in tools (`browser` and/or `python`) only when needed for agentic workflows
- For local deployment, use MXFP4 quantized weights to stay within memory constraints
- Prefer gpt-oss-20b for lower latency, local, or specialized use cases; gpt-oss-120b for production high-reasoning workloads

## References

- Original: https://huggingface.co/openai/gpt-oss-20b
- arXiv: https://arxiv.org/abs/2508.10925
- [[openai/gpt-oss-120b]] — Larger sibling in the same series
- [[harmony-format|harmony format]] — Required chat template for gpt-oss series
