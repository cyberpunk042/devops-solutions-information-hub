---
title: "Synthesis — 27 Questions to Ask Before Choosing an LLM (InfoWorld, Peter Wayner): A Six-Category Model-Selection Checklist"
aliases:
  - "Synthesis — 27 questions before choosing an LLM"
  - "27-questions LLM selection checklist"
type: source-synthesis
domain: ai-models
status: synthesized
confidence: high
maturity: seed
created: 2026-12-22
updated: 2026-12-23
sources:
  - id: infoworld-27-questions-choosing-llm
    type: article
    title: "27 Questions to Ask Before Choosing an LLM"
    author: Peter Wayner
    url: https://www.infoworld.com/article/4152738/27-questions-to-ask-before-choosing-an-llm.html
    file: raw/articles/27-questions-to-ask-before-choosing-an-llm-infoworld.md
    ingested: 2026-04-14
tags:
  - llm-selection
  - model-evaluation
  - procurement
  - inference
  - compliance
  - sovereign-ai
relationships:
  - verb: COMPLEMENTS
    targets:
      - "[[src-251224601-recursive-language-models|Synthesis — Recursive Language Models]]"
---
# Synthesis — 27 Questions to Ask Before Choosing an LLM

## Summary

Peter Wayner's InfoWorld piece is a pragmatic procurement checklist: it argues that **"not every application requires the same support"** and that a model must be matched to a specific use case rather than ranked on generic benchmarks. It enumerates 27 evaluation questions organized into six categories — Performance & Technical Specs, Capabilities & Features, Licensing & Availability, Cost & Environment, Legal & Compliance, and Implementation Considerations — spanning everything from parameter count and time-to-first-token (TTFT) through copyright provenance of training data to human-in-the-loop support. The synthesis below preserves the full question inventory because the checklist's value lies in its completeness: the categories most often skipped (Legal & Compliance, Cost & Environment) are exactly where deployment risk hides.

## The Six Categories

### 1. Performance & Technical Specs (Q1–5)

| # | Question | Why it matters |
|---|----------|----------------|
| 1 | Model size (parameter count) | Encoded information capacity |
| 2 | Hardware compatibility | Whether the model fits and runs on available infrastructure |
| 3 | Time to first token (TTFT) | Speed for interactive, real-time applications |
| 4 | Rate limits | Processing capacity constraints from providers or hardware |
| 5 | Context window size | Maximum prompt length the model can handle |

### 2. Capabilities & Features (Q6–13)

| # | Question | Why it matters |
|---|----------|----------------|
| 6 | Reasoning vs. speed balance | Tradeoff between iterative thinking and response time |
| 7 | Model stability | Consistency; avoids divergent, nonsensical outputs |
| 8 | Knowledge cutoff date | Training-data recency for embedded facts |
| 9 | Fine-tuning support | Ability to conduct domain-specific additional training |
| 10 | Supported media types | Input/output formats (text, images, PDFs, etc.) |
| 11 | Prompting structure | How the model responds to different prompt formats |
| 12 | Tool use capability | Integration with external functions, databases, APIs |
| 13 | Agentic features | Multi-model coordination and reasoning capabilities |

### 3. Licensing & Availability (Q14–16)

| # | Question | Why it matters |
|---|----------|----------------|
| 14 | Open-source status | Access to weights and freedom to modify |
| 15 | Guaranteed lifespan | Commitment to ongoing support and availability |
| 16 | Batch architecture support | Discounted delayed-processing options |

### 4. Cost & Environment (Q17–19)

| # | Question | Why it matters |
|---|----------|----------------|
| 17 | Pricing model | Cost structure relative to usage frequency |
| 18 | Environmental impact | Electricity and water consumption per response |
| 19 | Renewable energy use | Whether infrastructure uses clean power sources |

### 5. Legal & Compliance (Q20–25)

| # | Question | Why it matters |
|---|----------|----------------|
| 20 | Training data provenance | Whether synthetic data was used in development |
| 21 | Copyright issues in training set | Potential pirated or unlicensed content |
| 22 | Third-party audit availability | Independent verification of training data |
| 23 | Indemnification guarantees | Contractual protection against infringement claims |
| 24 | Compliance requirements | SOC2, HIPAA, GDPR adherence capabilities |
| 25 | Geographic location | Physical server location relative to data regulations |

### 6. Implementation Considerations (Q26–27)

| # | Question | Why it matters |
|---|----------|----------------|
| 26 | Human-in-the-loop support | Capability for human oversight in reasoning processes |
| 27 | Model quirks | Distinctive behavioral patterns affecting usability |

## Key Insights

## Core Thesis and Synthesis Assessment

- **Fit over rank.** The article's central claim is that comprehensive evaluation matters precisely because applications differ: a latency-sensitive interactive product weights Q3/Q6 heavily, while a regulated enterprise deployment weights Q20–Q25 heavily. There is no single "best" model, only the best model for a declared use case.
- **The checklist is a risk register.** Q20–25 (provenance, copyright, audits, indemnification, compliance, data residency) read less like model-quality questions and more like a procurement legal review — they are the questions that surface after a bad deployment, which is the argument for asking them before.
- **Sovereign-AI relevance.** On a self-hosted inference tier, Q2 (hardware compatibility), Q14 (open weights), and Q25 (geographic location of data) become primary rather than optional: an operator running models on their own GPU fleet is implicitly answering "hardware compatibility" and "data residency" for every candidate, and the open-weights question determines whether fine-tuning (Q9) is even possible.
- **Limits.** The source is a listicle: it gives the questions but no scoring method, weighting guidance, or worked examples, so adopting it requires pairing it with a decision framework of your own (e.g., tiered gates or a weighted scorecard).

## Relationships

- COMPLEMENTS: [[src-251224601-recursive-language-models|Synthesis — Recursive Language Models]] — that page evaluates a single frontier-adjacent capability (long-context inference-time scaling); this checklist is the broader selection frame such capability questions slot into.
- SITS_WITH: model-selection and AICP (AI infrastructure decision) material in the ai-models and ai-infrastructure domains — the checklist's Q2/Q17 map directly onto local-vs-API routing and cost projections.

## Backlinks

[[src-rlm-recursive-language-models-mit-oasys|Synthesis — Recursive Language Models]]
