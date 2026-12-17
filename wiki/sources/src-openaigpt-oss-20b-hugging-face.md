---
title: "openai/gpt-oss-20b · Hugging Face"
type: source-synthesis
domain: ai-models
status: synthesized
confidence: high
created: 2026-04-17
updated: 2026-12-12
sources:
  - id: raw-openaigpt-oss-20b-hugging-face
    type: article
    url: https://huggingface.co/openai/gpt-oss-20b
    file: raw/articles/openaigpt-oss-20b-hugging-face.md
    description: "Hugging Face model card for openai/gpt-oss-20b, the smaller variant of OpenAI's open-weight gpt-oss series, including reasoning levels, tool use, inference examples, and evaluation results."
    ingested: 2026-04-17
tags:
  - ai-model
  - openai
  - transformers
  - vllm
  - ollama
  - gpt-oss
---

# openai/gpt-oss-20b

**Source:** `raw/articles/openaigpt-oss-20b-hugging-face.md`  
**Ingested:** 2026-04-17  
**Domain:** ai-models  

---

## Summary

The `openai/gpt-oss-20b` model is the smaller variant of OpenAI's [[gpt-oss]] series, released under an [[apache-2.0]] license. It is an open-weight, 21B-parameter language model (3.6B active parameters in the Mixture-of-Experts architecture) designed for lower-latency inference and deployment on consumer hardware. Key features include configurable reasoning effort (low, medium, high), full chain-of-thought access for debugging, fine-tunable weights, native agentic capabilities (function calling, web browsing, Python code execution, Structured Outputs), and MXFP4 quantization enabling the model to run within 16GB of memory. The model achieved SWE-bench Verified scores of 53.2% (medium reasoning) and 60.7% (high reasoning), and reached 67.1% on GPQA Diamond with medium reasoning and tools.

## Key Insights

1. **Permissive licensing enables commercial use** — Apache 2.0 license allows free use for experimentation, customization, and commercial deployment without copyleft restrictions or patent risk.

2. **Configurable reasoning effort** — Three levels (low, medium, high) allow tuning speed vs. reasoning depth; set via system prompt (e.g., `"Reasoning: high"`).

3. **Full chain-of-thought access** — Complete visibility into the model's reasoning process enables debugging and trust; not intended for end-user display.

4. **Fine-tunable on consumer hardware** — The 20b variant can be fine-tuned on consumer hardware, unlike the larger 120b variant which requires a single H100 node.

5. **Agentic capabilities native** — Built-in support for [[function-calling]], [[web-browsing]], [[python-code-execution]], and [[structured-outputs]] without external tooling.

6. **MXFP4 quantization** — Post-trained with MXFP4 quantization of MoE weights enables the model to run within 16GB of memory.

7. **Multiple inference backends** — Works with Transformers, vLLM, Ollama, LM Studio, and various inference providers (Groq, Novita, Nscale, Together, Fireworks AI, OVHcloud, Nebius).

8. **Evaluation benchmarks** — Benchmarked on SWE-bench Verified (53.2% medium, 60.7% high), HLE (8.8 medium with tools), and GPQA (67.1% medium with tools on diamond subset).

## Relationships

- PART_OF: [[gpt-oss|gpt-oss Series]] — The 20b variant is the smaller sibling of gpt-oss-120b
- BUILDS_ON: [[transformers]] — Transformers integration is the canonical usage pattern
- DEPENDS_ON: [[vllm]] — vLLM provides OpenAI-compatible server for production deployment

## Backlinks

[[gpt-oss Series]]
[[openai/gpt-oss-mdash-openai]]
[[transformers]]
[[vllm]]
[[ollama]]
[[structured-outputs]]
[[function-calling]]
[[web-browsing]]
[[python-code-execution]]

## Source Reference

> [!info] Source card
>
> | Field | Value |
> |-------|-------|
> | **Title** | openai/gpt-oss-20b |
> | **URL** | https://huggingface.co/openai/gpt-oss-20b |
> | **Type** | Hugging Face model card |
> | **Ingested** | 2026-04-17 |

## Key Takeaways

1. **Open-weight 20B model** — 21B total parameters, 3.6B active (MoE), Apache 2.0 licensed
2. **Configurable reasoning** — Low, medium, high levels via system prompt
3. **Agentic by design** — Native function calling, web browsing, Python execution
4. **Consumer-friendly** — MXFP4 quantized, runs in 16GB RAM
5. **Multiple backends** — Transformers, vLLM, Ollama, LM Studio supported

## References

- Original: https://huggingface.co/openai/gpt-oss-20b
- Paper: https://arxiv.org/abs/2508.10925
- OpenAI blog: https://openai.com/index/gpt-oss-120b-gpt-oss-20b/
