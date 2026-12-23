---
title: "Synthesis — LongBench v2 (arXiv 2412.15204 abstract capture) + BrowseComp-Plus (arXiv 2508.06600 abstract capture) + OOLONG (arXiv 2511.02817 abstract capture): The Three arXiv Abstract-Page Records Behind the RLM Table 1 Benchmarks"
aliases:
  - "Synthesis — LongBench v2 / BrowseComp-Plus / OOLONG arXiv abstract captures"
  - "arXiv abstract captures for the three RLM Table 1 benchmarks"
type: source-synthesis
layer: 1
maturity: seed
domain: ai-models
status: synthesized
confidence: high
created: 2026-12-23
updated: 2026-12-23
sources:
  - id: arxiv-abs-2412.15204
    type: article
    url: https://arxiv.org/abs/2412.15204
    file: raw/articles/241215204-longbench-v2-towards-deeper-understanding-and-reasoning-on-realistic-l.md
    title: "arXiv abstract-listing capture of 'LongBench v2: Towards Deeper Understanding and Reasoning on Realistic Long-context Multitasks' (Bai et al., 12 authors; submitted 19 Dec 2024 v1, revised 3 Jan 2025 v2)"
    ingested: 2026-04-27
    description: "Web capture of the arXiv abs page (single dense line): full abstract, author list, version history, subject classes (cs.CL; cs.AI), comments (26 pages, 13 figures). Distinct raw file from the full-paper text at raw/papers/longbench-v2-towards-deeper-understanding-and-reasoning-on-realistic-long-contex.md."
  - id: arxiv-abs-2508.06600
    type: article
    url: https://arxiv.org/abs/2508.06600
    file: raw/articles/250806600-browsecomp-plus-a-more-fair-and-transparent-evaluation-benchmark-of-de.md
    title: "arXiv abstract-listing capture of 'BrowseComp-Plus: A More Fair and Transparent Evaluation Benchmark of Deep-Research Agent' (Chen et al., 20 authors incl. Wenhu Chen, Jimmy Lin; submitted 8 Aug 2025 v1)"
    ingested: 2026-04-27
    description: "Web capture of the arXiv abs page: full abstract, author list, submission history, subject classes (cs.CL; cs.IR). Distinct raw file from the full-paper text at raw/papers/browsecomp-plus-a-more-fair-and-transparent-evaluation-benchmark-of-deep-researc.md."
  - id: arxiv-abs-2511.02817
    type: article
    url: https://arxiv.org/abs/2511.02817
    file: raw/articles/251102817-oolong-evaluating-long-context-reasoning-and-aggregation-capabilities.md
    title: "arXiv abstract-listing capture of 'Oolong: Evaluating Long Context Reasoning and Aggregation Capabilities' (Bertsch, Pratapa, Mitamura, Neubig, Gormley; submitted 4 Nov 2025 v1)"
    ingested: 2026-04-27
    description: "Web capture of the arXiv abs page: full abstract, author list, submission history, subject classes (cs.CL; cs.AI), comments (preprint). Distinct raw file from the full-paper text at raw/papers/oolong-evaluating-long-context-reasoning-and-aggregation-capabilities.md."
tags:
  - long-context
  - benchmarks
  - longbench-v2
  - browsecomp-plus
  - oolong
  - arxiv-abstract
  - rlm-table-1
  - inference-time-scaling
  - aggregation
  - source-synthesis
relationships:
  - verb: DERIVED FROM
    targets:
      - "[[src-longbench-v2-towards-deeper-understanding-and-reasoning-on-realistic-long-contex|Synthesis — LongBench v2 (full-paper capture)]]"
      - "[[src-browsecomp-plus-a-more-fair-and-transparent-evaluation-benchmark-of-deep-researc|Synthesis — BrowseComp-Plus (full-paper capture)]]"
      - "[[src-oolong-evaluating-long-context-reasoning-and-aggregation-capabilities|Synthesis — OOLONG (full-paper capture)]]"
  - verb: RELATES TO
    targets:
      - "[[src-251224601-recursive-language-models|Synthesis — Recursive Language Models (arXiv 2512.24601 abstract capture): External-Prompt-as-Environment Inference, 100× Beyond Context Windows, RLM-Qwen3-8B +28.3%]]"
      - "[[src-browsecomp-plus-and-longbench-v2-rlm-table-1-benchmarks|Synthesis — BrowseComp-Plus (Chen et al. Aug 2025) + LongBench v2 (Bai et al. Dec 2024): Completing the RLM Table 1 Benchmark Coverage]]"
      - "[[src-oolong-and-longbench-pro-long-context-benchmarks-rlm-anchors|Synthesis — OOLONG (Bertsch et al. Nov 2025) + LongBench Pro (Chen et al. Jan 2026): The Long-Context Benchmarks Anchoring the RLM Thread]]"
---

# Synthesis — LongBench v2 / BrowseComp-Plus / OOLONG: Three arXiv Abstract-Page Records

## Summary

This batch covers the **three arXiv abstract-listing captures** in `raw/articles/` (ingested 2026-04-27) that are distinct raw files from the full-paper texts already synthesized from `raw/papers/`: **LongBench v2** (arXiv 2412.15204, Bai et al., 12 authors), **BrowseComp-Plus** (arXiv 2508.06600, Chen et al., 20 authors incl. Wenhu Chen and Jimmy Lin), and **OOLONG** (arXiv 2511.02817, Bertsch/Pratapa/Mitamura/Neubig/Gormley). Each capture is a single-dense-line web dump of the arXiv abs page carrying the authoritative bibliographic record — full abstract, author list, version history, subject classes — but no body text. Together they are the bibliographic anchors for the three evaluation benchmarks of the RLM paper's Table 1 (the fourth, LongBench Pro, has its own abstract+paper coverage). This synthesis records what each abstract page establishes, and cross-links to the deep full-paper syntheses that carry the analytical content.

> [!info] Reference card — the three arXiv records
>
> | Attribute | LongBench v2 | BrowseComp-Plus | OOLONG |
> |-----------|--------------|-----------------|--------|
> | arXiv ID | 2412.15204 | 2508.06600 | 2511.02817 |
> | Subjects | cs.CL; cs.AI | cs.CL; **cs.IR** | cs.CL; cs.AI |
> | Lead authors | Yushi Bai (12 total; Tu, Zhang, Peng, Wang, Lv, Cao, Xu, Hou, Dong, Tang, Li) | Zijian Chen, Xueguang Ma, Shengyao Zhuang (20 total; incl. Wenhu Chen, Jimmy Lin) | Amanda Bertsch, Adithya Pratapa, Teruko Mitamura, Graham Neubig, Matthew R. Gormley |
> | Version history | v1 19 Dec 2024; v2 3 Jan 2025 | v1 8 Aug 2025 | v1 4 Nov 2025 |
> | Extent | 26 pages, 13 figures | (not in capture) | preprint |
> | Core object | 503 multiple-choice questions, 8K–2M words, 6 task categories | Fixed curated corpus derived from BrowseComp; human-verified supporting docs + mined hard negatives | Two splits: OOLONG-synth (naturalistic synthetic) + OOLONG-real (conversational data) |
> | Headline numbers | Humans 53.7% (15-min constraint); best direct-answer model 50.1%; **o1-preview 57.7%** (+4 over humans) | Search-R1+BM25 3.86%; GPT-5 55.9%; GPT-5+Qwen3-Embedding-8B **70.1%** with fewer search calls | GPT-5, Claude-Sonnet-4, Gemini-2.5-Pro **all <50%** at 128K on both splits |

## Key Insights

### 1. LongBench v2 — the abstract is the canonical source of the o1-preview-beats-humans result

The abstract states the full empirical pitch: data collected from "nearly 100 highly educated individuals with diverse professional backgrounds," automated + manual review, human experts at **53.7% under a 15-minute time constraint**; best model answering directly at **50.1%**; **o1-preview with longer reasoning at 57.7%, "surpassing the human baseline by 4%."** The abstract's closing framing — "the importance of enhanced reasoning ability and **scaling inference-time compute** to tackle the long-context challenges" — is the sentence that positions LongBench v2 as evidence for the inference-time-scaling lineage rather than the bigger-window lineage. The six task categories (single-doc QA, multi-doc QA, long in-context learning, long-dialogue history, code repository understanding, long structured data) are enumerated verbatim; the code-repository category is the CodeQA split used in RLM Table 1. The submission history (v1 Dec 2024, v2 Jan 2025) and the 26-page/13-figure extent come only from this record, not the full-paper scrape.

### 2. BrowseComp-Plus — the abstract frames fairness and transparency as the methodological contribution

The abstract diagnoses live-web evaluation (BrowseComp's black-box search APIs) on two axes: **fairness** — "dynamic and opaque web APIs hinder fair comparisons and reproducibility" — and **transparency** — "lack of control over the document corpus makes it difficult to isolate retriever contributions." Its remedy is a "fixed, carefully curated corpus" where "each query … includes human-verified supporting documents and mined challenging negatives, enabling controlled experimentation." The quantitative spread is the retriever-choice multiplier: **Search-R1 + BM25 = 3.86%, GPT-5 = 55.9%, GPT-5 + Qwen3-Embedding-8B = 70.1%** (the last "with fewer search calls"). The abstract's stated goals — "insights into retrieval effectiveness, citation accuracy, and context engineering" — scope what the benchmark can and cannot measure. The cs.IR cross-listing (unique among the three captures) marks it as information-retrieval research, not just LLM evaluation.

### 3. OOLONG — the abstract defines the aggregation-vs-retrieval task class and the frontier failure

The abstract's opening argument is a taxonomy claim: existing long-context evaluations "tend to rely on retrieval from one or more sections of the context, which allows nearly all of the context tokens to be disregarded as noise. This represents only one type of task that might be performed with long context." OOLONG instead requires "analyzing individual chunks of text on an atomic level, and then **aggregating** these analyses to answer distributional questions" — classification and counting in-context, over temporal and user relations. Two splits: **OOLONG-synth** (naturalistic synthetic tasks designed for ablating components of the reasoning problem) and **OOLONG-real** (downstream reasoning over real-world conversational data). The headline failure result: **GPT-5, Claude-Sonnet-4, and Gemini-2.5-Pro all achieve less than 50% accuracy on both splits at 128K**. Data and evaluation harness released.

### 4. Why these three captures exist alongside the full-paper syntheses

Each paper was ingested twice: the full PDF text into `raw/papers/` (synthesized at [[src-longbench-v2-towards-deeper-understanding-and-reasoning-on-realistic-long-contex|LongBench v2 full-paper]], [[src-browsecomp-plus-a-more-fair-and-transparent-evaluation-benchmark-of-deep-researc|BrowseComp-Plus full-paper]], and [[src-oolong-evaluating-long-context-reasoning-and-aggregation-capabilities|OOLONG full-paper]] syntheses), and the arXiv abs page into `raw/articles/` on 2026-04-27 for the bibliographic record. Neither supersedes the other; the abstract captures additionally carry version history, subject classes, and author lists that the PDF scrapes under-report. The RLM-thread companions — [[src-browsecomp-plus-and-longbench-v2-rlm-table-1-benchmarks|BrowseComp-Plus + LongBench v2 RLM Table 1 coverage]] and [[src-oolong-and-longbench-pro-long-context-benchmarks-rlm-anchors|OOLONG + LongBench Pro RLM anchors]] — already cite these article captures directly, so this page closes the loop: every ingested raw file now has a synthesis whose `file:` frontmatter resolves to it.

## Relationships

- **DERIVED FROM:** [[src-longbench-v2-towards-deeper-understanding-and-reasoning-on-realistic-long-contex|Synthesis — LongBench v2 (full-paper capture)]] — the deep-dive on `raw/papers/longbench-v2-…`; 17-model leaderboard and RAG-saturation analysis live there.
- **DERIVED FROM:** [[src-browsecomp-plus-a-more-fair-and-transparent-evaluation-benchmark-of-deep-researc|Synthesis — BrowseComp-Plus (full-paper capture)]] — the deep-dive on `raw/papers/browsecomp-plus-…`; fixed-corpus construction detail lives there.
- **DERIVED FROM:** [[src-oolong-evaluating-long-context-reasoning-and-aggregation-capabilities|Synthesis — OOLONG (full-paper capture)]] — the deep-dive on `raw/papers/oolong-…`; split/task construction detail lives there.
- **RELATES TO:** [[src-251224601-recursive-language-models|Synthesis — Recursive Language Models (arXiv 2512.24601 abstract capture)]] — the RLM paper consumes all three benchmarks in Table 1; this page is the matching abstract-level record set on the benchmark side.
- **RELATES TO:** [[src-browsecomp-plus-and-longbench-v2-rlm-table-1-benchmarks|Synthesis — BrowseComp-Plus + LongBench v2: Completing the RLM Table 1 Benchmark Coverage]] and [[src-oolong-and-longbench-pro-long-context-benchmarks-rlm-anchors|Synthesis — OOLONG + LongBench Pro: The Long-Context Benchmarks Anchoring the RLM Thread]] — the RLM-thread syntheses that cite these three article captures.

---

*Synthesized 2026-12-23 from `raw/articles/241215204-…`, `raw/articles/250806600-…`, and `raw/articles/251102817-…` (three 8-line abstract captures, read in full). Source-synthesis only — no maturity promotion; lesson/pattern/decision promotion belongs to human review.*