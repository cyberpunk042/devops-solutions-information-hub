---
title: Directive — Model Evaluation Framework + Qwopus v3 (2026-04-17)
type: note
domain: ai-models
status: synthesized
confidence: high
created: 2026-04-17
updated: 2026-12-14
sources:
  - id: 2026-04-17-directive-evaluation-framework-for-models
    type: raw-note
    file: raw/notes/2026-04-17-directive-evaluation-framework-for-models.md
    title: Directive — Model Evaluation Framework + Qwopus v3 (verbatim)
    ingested: 2026-04-17
tags: [directive, evaluation-framework, model-selection, qwopus, local-ai, open-models, operator-directive]
---

## Summary

An operator directive from 2026-04-17 asking for a **stable evaluation framework** to keep pace with the flood of open-model announcements. The directive was prompted by the Qwopus v3 release (reasoning-distilled 27B and v3-GGUF) and a meta-concern: after ingesting AirLLM, gpt-oss, and Qwopus ad-hoc, the operator needed a repeatable methodology for future model assessments — where to look, what to extract, and how to decide whether to integrate.

The directive outlines the framework the operator wants built, not the framework itself. A companion synthesis documents the actual evaluation framework design.

## Directive — verbatim operator message

> What about models like those:
> https://decrypt.co/364047/want-claude-opus-ai-potato-pc-next-best-bet
> (https://huggingface.co/Jackrong/Qwen3.5-27B-Claude-4.6-Opus-Reasoning-Distilled)
> https://huggingface.co/Jackrong/Qwopus3.5-27B-v3-GGUF
>
> At some point I dont know here to look and what to expect of what I see

## Context: why the directive emerged

Across this session the operator ingested AirLLM, gpt-oss, Qwopus — each time with ad-hoc synthesis. The directive is not just about Qwopus v3, but about **process sustainability**. Without a stable evaluation framework, every new model announcement is individually exhausting.

## Framework requirements (directive outline)

The operator identified five core questions the evaluation framework must answer:

1. **Where to look** — authoritative sources, not marketing
2. **What to extract** — standard order: size, active params, license, quantization, context, benchmarks, agentic features, deployment maturity
3. **What to expect vs suspect** — red flags, aspirational claims, latency-math traps
4. **How to slot into routing** — decide whether to test or integrate
5. **When to ignore vs integrate** — the threshold question

## Associated sources (Qwopus v3)

- Article: https://decrypt.co/364047/want-claude-opus-ai-potato-pc-next-best-bet
- Distilled model: [[Jackrong/Qwen3.5-27B-Claude-4.6-Opus-Reasoning-Distilled (HuggingFace)]]
- v3-GGUF: [[Jackrong/Qwopus3.5-27B-v3-GGUF (HuggingFace)]]

## Outcome: framework design

The evaluation framework design page lives at:
`wiki/domains/ai-models/reference-evaluation-framework-for-open-models.md`

It codifies the operator's standards and became the reference for subsequent model assessments.

## Relationships

- [[reference-evaluation-framework-for-open-models]] — the concrete framework built from this directive
- [[Jackrong/Qwen3.5-27B-Claude-4.6-Opus-Reasoning-Distilled (HuggingFace)]] — one source prompting the directive
- [[Jackrong/Qwopus3.5-27B-v3-GGUF (HuggingFace)]] — one source prompting the directive
- RELATES TO [[custom-tailored-senior-engineer-tier-model-group-with-recreated-intelligence-layer-research-synthesis|Custom-Tailored Senior-Engineer-Tier Model Group + Recreated Intelligence Layer]] — the framework feeds model selection for this mission
