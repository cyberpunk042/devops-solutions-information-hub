---
title: 27 Questions to Ask Before Choosing an LLM
type: source-synthesis
domain: llm
status: draft
confidence: high
created: 2026-12-17
updated: 2026-12-17
sources:
  - id: 27-questions-to-ask-before-choosing-an-llm-infoworld
    type: article
    url: https://www.infoworld.com/article/4152738/27-questions-to-ask-before-choosing-an-llm.html
    title: "27 Questions to Ask Before Choosing an LLM — InfoWorld"
    author: Peter Wayner
    ingested: 2026-04-14
tags:
  - llm-evaluation
  - model-selection
  - technical-specs
  - cost-analysis
  - compliance
relationships:
  - verb: complements
    targets:
      - LLM Architecture
      - Model Evaluation Framework
---

## Summary

A comprehensive evaluation framework for selecting large language models, organized into six categories: performance & technical specs, capabilities & features, licensing & availability, cost & environment, legal & compliance, and implementation considerations. Each of the 27 questions addresses a specific dimension that organizations should evaluate before committing to a model.

## Key Insights

### Performance & Technical Specs
- **Model Size** (parameter count) indicates encoded information capacity but must be balanced against available hardware
- **Time to First Token (TTFT)** is critical for interactive, real-time applications where latency matters
- **Context Window Size** determines maximum prompt length — essential for long-document processing or complex multi-turn conversations

### Capabilities & Features
- **Reasoning vs. Speed Tradeoff**: Iterative thinking (step-by-step reasoning) improves accuracy but increases response time
- **Tool Use Capability** enables integration with external functions, databases, and APIs — crucial for agentic workflows
- **Agentic Features** allow multi-model coordination and complex reasoning patterns beyond basic completion

### Cost & Environment
- **Environmental Impact** measures electricity and water consumption per response — increasingly important for sustainability goals
- **Renewable Energy Use** indicates whether infrastructure uses clean power sources, affecting ESG compliance

### Legal & Compliance
- **Training Data Provenance** determines whether synthetic data was used, affecting model reliability and bias
- **Indemnification Guarantees** provide contractual protection against infringement claims — essential for enterprise deployment

### Implementation
- **Human-in-the-Loop Support** enables human oversight in reasoning processes, critical for high-stakes decisions
- **Model Quirks** are distinctive behavioral patterns that affect usability — must be documented for each model

## Relationships

- **LLM Architecture** [[COMPLEMENTS]]: These questions provide evaluation criteria that complement architectural decision frameworks
- **Model Evaluation Framework** [[BUILDS ON]]: This synthesis aggregates industry-standard evaluation questions into a practical checklist
