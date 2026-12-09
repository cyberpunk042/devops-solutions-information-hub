---
title: "BrowseComp-Plus: A More Fair and Transparent Evaluation Benchmark of Deep-Research Agent"
type: source-synthesis
domain: ai-evaluation
status: synthesized
confidence: high
maturity: seed
created: 2026-12-09
updated: 2026-12-09
sources:
  - id: browsecomp-plus-a-more-fair-and-transparent-evaluation-benchmark-of-deep-researc
    type: paper
    url: "https://arxiv.org/pdf/2508.06600"
    ingested: 2026-04-27
tags:
  - deep-research
  - evaluation
  - retrieval
  - llm-benchmark
  - arxiv-2508-06600
---

# Synthesis: BrowseComp-Plus Evaluation Benchmark

## Summary

BrowseComp-Plus is a fair and transparent benchmark derived from the original BrowseComp dataset, designed to enable controlled evaluation of Deep-Research agents by decoupling retrieval effectiveness from reasoning capability. It provides a fixed, human-verified corpus of 100,195 documents (including supporting evidence and hard negatives) for 830 queries, eliminating the need for live web search APIs. The benchmark supports systematic analysis of retriever-agent interactions and has revealed that retrieval quality substantially impacts both accuracy (e.g., GPT-5 with Qwen3-Embedding-8B reaches 70.12% vs 55.9% with BM25) and search efficiency (fewer API calls). Key findings include the strong correlation between retrieval quality and answer accuracy, the limitations of open-source models in interleaved reasoning with tools, and the importance of oracle-level retrieval for maximizing system performance.

> [!info] Source Reference
> | Attribute | Value |
> |-----------|-------|
> | Source | BrowseComp-Plus: A More Fair and Transparent Evaluation Benchmark of Deep-Research Agent |
> | Type | paper |
> | URL | https://arxiv.org/pdf/2508.06600 |
> | Authors | Chen, Zijian, Ma, Xueguang, Zhuang, Shengyao, et al. |
> | arXiv ID | 2508.06600 |
> | Date | Ingested 2026-04-27 |
> | Key claim | Fixed, human-verified corpus enables fair, reproducible evaluation of Deep-Research agents |

## Key Insights

- **Problem address**: Current deep-research evaluations (e.g., BrowseComp) rely on black-box live web search APIs, causing three limitations: (1) fairness issues due to dynamic/transparent APIs, (2) lack of transparency in retrieval component contribution, and (3) accessibility constraints from commercial API costs and variability.

- **Corpus construction**: A two-stage pipeline: automated evidence mining using OpenAI o3 followed by human verification (14 annotators, 400+ hours), then hard-negative mining via Google Search API. 830 of 1,005 verified queries remain after excluding problematic cases.

- **Document statistics**: 100,195 documents (5,179.2 words avg), 830 queries. Per query: 6.1 evidence docs, 76.28 negatives, 2.9 gold docs. Truncating to first 512 tokens still contains 86.5% of gold answers.

- **End-to-end performance**: Proprietary models (GPT-5, o3, Sonnet-4) significantly outperform open-source models (Qwen3-32B, Search-R1-32B). GPT-5 + Qwen3-Embedding-8B achieves 70.12% accuracy vs Qwen3-32B + BM25 at 3.49%.

- **Retriever impact**: Replacing BM25 with Qwen3-Embedding-8B doubles accuracy for Sonnet-4 (14.34% → 36.75%) and Opus-4 (15.54% → 36.14%). Stronger retrievers reduce search calls by 1-3 on average.

- **Oracle retrieval test**: When all labeled evidence documents are provided, GPT-4.1 achieves 93.49% accuracy, confirming that the corpus quality is high and the limitation lies in tool-use capability, not reasoning given evidence.

- **Reasoning effort tradeoff**: Increasing gpt-oss reasoning effort from low to high mode improves accuracy substantially (e.g., oss-20B: 13.37% → 34.58%) but increases search calls dramatically (from ≈2 to ≈24).

- **Document reading tool benefit**: Enabling full-document read (vs truncated 512 tokens) improves GPT-4.1 accuracy from 35.42% to 43.61% with Qwen3-Embedding-8B, demonstrating context engineering value.

## Deep Analysis

### browsecomp-plus-construction-pipeline

BrowseComp-Plus builds on BrowseComp's 1,266 challenging fact-seeking questions but solves the black-box API problem by curating a fixed corpus:

1. **Evidence gathering**: OpenAI o3 with web search enabled retrieves URLs supporting each answer. 124 pairs fail (formatting/hallucination), 137 more fail scraping, leaving 1,005 for verification.

2. **Human verification**: Annotators verify (1) each clue has supporting text in docs, (2) combined clues enable answering. 175 fail verification (most commonly annotators cannot find sufficient evidence). Final 830 queries pass.

3. **Hard negative mining**: Each question decomposed into ~7 sub-queries by GPT-4o, Google Search returns up to 100 results per sub-query, scraped and attached as negatives.

4. **Gold document identification**: Documents containing the final answer (not necessarily exact substring; may be implicit/variant form). Gold docs are critical for retrieval evaluation under Cranfield paradigm.

### retrieval-agent-interaction-analysis

Table 1 (end-to-end) and Table 2 (retrieval-specific) reveal clear patterns:

- **Model class gap**: Proprietary models with tool access (GPT-5, o3, Sonnet-4) achieve >35% accuracy with Qwen3-Embedding-8B. Open-source models (Qwen3-32B, Search-R1-32B) struggle (<11%) despite strong oracle performance (83.25% for Qwen3-32B given evidence).

- **Root cause**: Open-source models fail to *interleave* reasoning and tool usage. They make fewer search calls (often <2 vs 20+ for proprietary) and don't leverage the retriever effectively.

- **Retriever scaling**: Qwen3-Embedding family shows size-scaling: 0.6B (10.36%) < 4B (7.83%) < 8B (10.36%). ReasonIR-8B (9.43%) competitive but Qwen3-8B still leads.

- **Calibration**: Higher reasoning effort improves calibration error (models become better at estimating their own confidence), counterintuitive given more search calls.

### future-research-directions

Section 5 proposes several open directions:

1. **Retriever during optimization**: How does retriever quality affect agent learning dynamics? Training with BM25 vs embedding retriever may yield different policies.

2. **Out-of-distribution tool use**: If agent optimized with BM25, how well does it generalize when switched to embedding retriever?

3. **Commercial search breakdown**: Can LLMs orchestrate multiple search tools (federated search) to match commercial engine quality? Currently a "folktale" direction.

4. **Co-optimized retrieval**: Design retrievers adaptive to specific agents (not just human IR metrics), maximizing end-to-end answer accuracy.

5. **High-precision retrieval for reasoning**: Oracle retrieval improves accuracy dramatically (93.49%), suggesting high-precision retrieval for complex queries is a key bottleneck.

### limitations-and-considerations

- **Corpus size sufficiency**: Adding 10× larger Fineweb corpus (9.7M docs) does not change ranking among retrievers/agents but degrades embedding model scores (unjudged docs treated as negatives). Original 100K corpus appears adequate.

- **Truncation impact**: 512-token truncation is a budget constraint; oracle tests confirm corpus quality justifies this design choice (86.5% gold answers captured in truncated preview).

- **Search-R1 exclusion**: Search-R1 has fixed input/output format without confidence output, so calibration error cannot be reported.

## Open Questions

- What is the empirical data on `packet-alert-max` tuning? Are there benchmarks showing optimal values for different traffic profiles (e.g., DDoS vs. normal browsing)?

- Has the stream engine's "bypass" feature been tested with protocol tunneling (e.g., HTTP-over-HTTPS, DNS-over-TLS)? Does bypassing midstream flows cause missed detections for encrypted protocols that re-use connections?

- Are there real-world examples where exceeding app-layer parser limits (`max-msg-length`, `max-line-length`) caused measurable performance degradation or false negatives? What is the typical overhead of parsing large messages?

## Relationships

- [[browsecomp-plus-construction-pipeline]] → [[deep-research-agent]]
- [[retrieval-agent-interaction-analysis]] → [[arxiv-2508-06600]]
- [[future-research-directions]] → [[arxiv-2503-09516]] (Search-R1)
- [[limitations-and-considerations]] → [[arxiv-2507-06261]] (GPT-5)
