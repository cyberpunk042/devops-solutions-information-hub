---
title: "Directive — New Source Batch Ingestion (2026-04-14)"
type: source-synthesis
domain: directives
status: synthesized
confidence: high
maturity: seed
created: 2026-04-14
updated: 2026-12-12
sources:
  - id: 2026-04-14-new-source-batch-ingestion-directive
    type: note
    url: "file://raw/notes/2026-04-14-new-source-batch-ingestion-directive.md"
    ingested: 2026-04-14
tags:
  - directive
  - ingestion
  - batch
  - methodology
---

# Synthesis: Directive — New Source Batch Ingestion (2026-04-14)

## Summary

This directive instructs a deep, comprehensive ingestion of new sources into the knowledge pipeline. The operator emphasizes that a "source" is not limited to a single page but may require multiple pages to fully understand. The directive establishes a tiered priority system and requires deep engagement with each source — reading READMEs, specifications, and actual code where relevant. The goal is DEEP ingestion producing wiki pages at all levels (L1 synthesis, L2 concepts, cross-references) without discarding material — finding the important parts of each source.

## Source Reference

> [!info] Source card
>
> | Field | Value |
> |-------|-------|
> | **Title** | New Source Batch Ingestion Directive |
> | **Date** | 2026-04-14 |
> | **Type** | Operator directive note |
> | **File** | `raw/notes/2026-04-14-new-source-batch-ingestion-directive.md` |
> | **Ingested** | 2026-04-14 |

## Operator Words (Verbatim)

> "before we crystalize all this we are going to integrated a bunch of new source and we are going to process them through all the levels up to the deep integration."

> "Remember a source is not always only one pages..... its the amount of page needed for the given sources to understand it fully. that it require drilling down or searching the web at large. We cannot allow ourself to be lazy or discard important stuff like standards we need to adhere too.."

> "Buckle up. I never said they were all equal but we have to find the important part of each or discard them if really needed but I doubt it"

> "We can improve the fundation and infrastructure first if it make the ingestion of those easier and better. Obviously standards are the most important things"

## Source Inventory

### Tier 1 — Likely High Impact (methodologies, standards, frameworks)
1. [[OpenSpec]] — spec framework (Fission-AI)
2. [[spec-kit]] — GitHub spec toolkit
3. [[BMAD-METHOD]] — methodology framework

### Tier 2 — Ecosystem and Agent Architecture
4. [[code-review-graph]] — code review patterns
5. [[openclaw-billing-proxy]] — ecosystem (OpenClaw)
6. [[Agent SDK]] — Claude Agent SDK (Python)
7. [[Managed Agents tools]] — Managed Agents tools (Anthropic)
8. [[opensrc]] — Vercel open source toolkit

### Tier 3 — Skills, Config, LLM Patterns
9. (TBD) — URL reference only
10. [[skill-md-vs-claude-md-vs-agents-md]] — skill/claude/agents config comparison
11. [[Pydantic AI]] — Pydantic AI documentation
12. [[LLM architectures]] — LLM architecture gallery

### Tier 4 — Articles, Guides, Research
13. [[AutoBE]] — AutoBE local LLM (Qwen 3.5 27B)
14. [[27 questions to ask before choosing an LLM]] — LLM selection criteria
15. [[Claude AI guide 2026]] — Claude AI guide 2026

### Tier 5 — Video (transcripts needed)
16. YouTube video (TBD)
17. YouTube video (TBD)

## Key Insights

- **DEEP ingestion mandate**: The directive explicitly rejects surface summaries; sources must be read deeply including READMEs, specifications, and actual code where relevant
- **No discard policy**: "Do not discard — find the important parts of each" establishes an expectation that all sources contain value, even if not immediately obvious
- **Standards priority**: "Obviously standards are the most important things" establishes methodology and specification sources (Tier 1) as highest priority
- **E021 execution**: This directive represents Epic E021 (New Source Ingestion — 10-15 Sources Through Full Pipeline) executing ahead of schedule with DEEP rather than surface-level processing
- **Multi-page sourcing**: A single external source may require multiple wiki pages to fully capture its content and context

## Relationships

| Related Page | Relationship |
|--------------|--------------|
| [[E021 — New Source Ingestion]] | This directive is E021 executing ahead of schedule with DEEP ingestion methodology |
| [[ingestion-queue]] | Priority-based ordering of ingestion candidates; this directive establishes the criteria for which sources to prioritize |
| [[raw-idea-flow-patterns-standards]] | The flow patterns and standards for how raw sources become wiki content |
| [[methodology-standards-research]] | The research methodology that this directive formalizes |
| [[integration-vision]] | The overarching strategy for sourcing and integration that this directive advances |
| [[continuous-evolution-loop]] | The principle of steady, incremental progress driven by identified source needs |

## References

- [[OpenSpec]]: https://github.com/Fission-AI/OpenSpec
- [[spec-kit]]: https://github.com/github/spec-kit
- [[BMAD-METHOD]]: https://github.com/bmad-code-org/BMAD-METHOD
- [[code-review-graph]]: https://github.com/tirth8205/code-review-graph
- [[openclaw-billing-proxy]]: https://github.com/zacdcook/openclaw-billing-proxy
- [[Agent SDK]]: https://code.claude.com/docs/en/agent-sdk/python
- [[Managed Agents tools]]: https://platform.claude.com/docs/en/managed-agents/tools
- [[opensrc]]: https://github.com/vercel-labs/opensrc
- [[skill-md-vs-claude-md-vs-agents-md]]: https://www.termdock.com/blog/skill-md-vs-claude-md-vs-agents-md
- [[Pydantic AI]]: https://pydantic.dev/docs/ai/overview/
- [[LLM architectures]]: https://sebastianraschka.com/llm-architecture-gallery/
- [[AutoBE]]: https://dev.to/samchon/autobe-qwen-35-27b-just-built-complete-backends-from-scratch-100-compilation-25x-cheaper-lmd
- [[27 questions to ask before choosing an LLM]]: https://www.infoworld.com/article/4152738/27-questions-to-ask-before-choosing-an-llm.html
- [[Claude AI guide 2026]]: https://www.eweek.com/news/claude-ai-anthropic-guide-2026/

---

<!-- project: path:/home/jfortin/devops-solutions-information-hub -->
