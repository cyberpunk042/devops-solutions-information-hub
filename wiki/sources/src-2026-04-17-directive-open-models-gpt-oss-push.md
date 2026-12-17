---
title: "User Directive — 2026-04-17 — Open-Model Landscape + gpt-oss Push"
type: source-synthesis
domain: directives
status: synthesized
confidence: high
maturity: seed
created: 2026-04-17
updated: 2026-12-14
sources:
  - id: 2026-04-17-directive-open-models-gpt-oss-push
    type: note
    file: raw/notes/2026-04-17-directive-open-models-gpt-oss-push.md
tags:
  - open-models
  - gpt-oss
  - operator-directive
  - local-ai
  - MoE
  - inference
---

# Synthesis: User Directive — 2026-04-17 — Open-Model Landscape + gpt-oss Push

## Summary

On 2026-04-17, the operator challenged the existing synthesis that positioned disk-offload (AirLLM) as "batch tier only," pushing for a broader framing: **open models are no longer second tier—they actively compete with closed models**. The directive specifically calls out OpenAI's `gpt-oss` release (gpt-oss-20b and gpt-oss-120b, Apache 2.0) as a watershed that must be integrated into the knowledge pipeline.

The directive requires:

1. **gpt-oss-specific research**: architecture, active parameter count, capabilities, hardware requirements
2. **Landscape reframing**: add "Open Models Now Compete" section to model summaries
3. **MoE math correction**: update AirLLM latency table for MoE routing (e.g., gpt-oss-120b ≈ 5B active params/token)
4. **Strategic flip**: AirLLM + gpt-oss-120b may be interactive-viable, not batch-only

The directive explicitly instructs: *continue* — do not pause, expand ingestion.

## Source Reference

> [!info] Source card
>
> | Field | Value |
> |-------|-------|
> | **Title** | Open-Model Landscape + gpt-oss Push |
> | **Date** | 2026-04-17 |
> | **Type** | Operator directive note |
> | **File** | `raw/notes/2026-04-17-directive-open-models-gpt-oss-push.md` |
> | **Ingested** | 2026-04-17 |

## Context

This directive appears after the initial AirLLM and Local AI syntheses, when the model landscape had shifted significantly:

- **DeepSeek V3/R1** demonstrated that small dense models can outperform larger closed models on specific tasks
- **Qwen3** showed competitive capabilities with open-weight releases
- **Llama 4**, **Mistral Large 3**, and **Hermes 4** continued to close the quality gap
- **gpt-oss** (OpenAI's open-weight release) arrived with Apache 2.0 licensing and competitive specs

The existing AirLLM synthesis treated disk-offload as strictly batch-tier, based on the assumption that large models are too slow to run interactively. The operator's directive recognizes this framing as outdated: MoE architectures and improved quantization have made interactive inference viable for models previously considered "batch only."

## Key Insights

### gpt-oss Architecture

- **gpt-oss-20b**: ~20B total parameters, likely MoE with sparse activation
- **gpt-oss-120b**: ~120B total parameters, **~5B active per token** (MoE routing)
- **Licensing**: Apache 2.0 — allows commercial use, modification, distribution
- **Hardware impact**: 5B active params/token means streaming bandwidth ≈ 5B dense model, not 120B

### MoE Math Correction for AirLLM

The AirLLM latency table assumed dense models. For MoE:

| Model | Total Params | Active per Token | Effective Streaming Load |
|-------|--------------|------------------|--------------------------|
| Dense 5B | 5B | 5B | 5B |
| Dense 120B | 120B | 120B | 120B |
| MoE 120B (5B active) | 120B | 5B | **5B** |

This means **gpt-oss-120b may be interactive-viable** on hardware that can stream 5B params/sec, flipping the "batch-only" conclusion from the original AirLLM synthesis.

### Landscape Shift Evidence

The Local AI synthesis has a "Breakthrough Evidence — Small Models Can Win" section but lacks a corresponding "Open Models Now Compete" section. Evidence has accumulated:

| Date | Model | Key Achievement |
|------|-------|-----------------|
| 2025-12 | DeepSeek V3 | Open-weight beats closed models on reasoning |
| 2026-03 | Qwen3 | Competitive with GPT-4 on benchmarks |
| 2026-04 | Llama 4 | Strong multilingual + coding performance |
| 2026-04 | gpt-oss | Open-weight with competitive specs, Apache 2.0 |

## Relationships

- [[src-openai-gpt-oss-mdash-openai]] — Source synthesis for gpt-oss announcement
- [[src-openai-gpt-oss-20b]] — Source synthesis for gpt-oss-20b model card
- [[src-openaigpt-oss-mdash-openai]] — Alternative gpt-oss source synthesis
- [[src-openaigpt-oss-20b-hugging-face]] — Hugging Face gpt-oss-20b source
- [[src-openaigpt-oss-120b-hugging-face]] — Hugging Face gpt-oss-120b source
- [[domains/ai-models]] — Domain: AI models landscape and evaluation
- [[domains/inference]] — Domain: Inference optimization and hardware
- [[domains/moe]] — Domain: Mixture of Experts architectures
- [[domains/quantization]] — Domain: Model quantization techniques

## Open Questions

- How does gpt-oss-120b's MoE routing overhead compare to dense 5B models in practice?
- What quantization formats (GGUF, AWQ, GPTQ) are available for gpt-oss models?
- Is there public benchmark data showing gpt-oss vs. DeepSeek V3/Qwen3 on local hardware?

## References

- OpenAI gpt-oss announcement: https://openai.com/index/gpt-oss/
- gpt-oss GitHub: https://github.com/openai/gpt-oss
- gpt-oss model card: https://huggingface.co/openai/gpt-oss
