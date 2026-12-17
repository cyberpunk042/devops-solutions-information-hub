---
title: "This NotebookLM + Claude Code Workflow Is Insane"
type: source-synthesis
domain: ai-agents
status: synthesized
confidence: high
maturity: seed
created: 2026-12-11
updated: 2026-12-11
sources:
  - id: this-notebooklm-claude-code-workflow-is-insane
    type: transcript
    url: "https://www.youtube.com/watch?v=fV17ZkPBlAc"
    ingested: 2026-04-08
tags:
  - notebooklm
  - claude-code
  - competitive-analysis
  - cli-automation
  - youtube
---

# Synthesis: NotebookLM + Claude Code Workflow for Competitive Analysis

## Summary

This YouTube video demonstrates a practical integration of NotebookLM CLI (`nom-py`) with Claude Code to automate competitive analysis for product strategy. The workflow combines NotebookLM's ability to transform messy documentation into grounded knowledge bases with Claude Code's execution power to perform deep research, generate reports, and produce deliverables (markdown analysis, slide decks, mind maps) without manual intervention. Key components include: (1) installing `nom-py` via pip with browser-based authentication, (2) creating NotebookLM notebooks with up to 300 sources each, (3) using deep/fast research modes for tiered competitor analysis, and (4) leveraging CLI commands programmatically via Claude Code to orchestrate research and extract structured outputs.

> [!info] Source Reference
> | Attribute | Value |
> |-----------|-------|
> | Source | This NotebookLM + Claude Code Workflow Is Insane |
> | Type | youtube-transcript |
> | URL | https://www.youtube.com/watch?v=fV17ZkPBlAc |
> | Author | Eric (ex-Amazon/AWS/Microsoft, AI automation channel) |
> | Date | Ingested 2026-04-08 |
> | Key claim | NotebookLM CLI + Claude Code enables automated product competitor analysis at scale |

## Key Insights

- **Tool setup**: `nom-py` is an open-source Python library providing CLI and API access to NotebookLM features (create/delete notebooks, insert sources, extract content, download artifacts). Installation: `pip install nom-py[browser]` for browser login and credential persistence in root directory.

- **Authentication flow**: `nom login` opens browser for Google sign-in; credentials saved in root directory for persistent access across projects.

- **Notebook structure**: Each NotebookLM notebook supports up to 300 sources. In the demo, direct/adjacent competitors (tier 1-2) go into one notebook with 300 sources, while tier 3 competitors go into a second notebook with 171 sources.

- **Research modes**: Deep research for top 8 close competitors (250 sources total) + Fast research for tier 2 (17 sources). Outputs include markdown reports, mind maps, and slide decks generated via Banana2 SEO skills.

- **Practical workflow**:
  1. Create two notebooks: `direct-adjacent` (300 sources) and `market-landscape` (171 sources)
  2. Insert CSV competitor data into notebooks
  3. Run deep queries for top 8 competitors, fast queries for tier 2
  4. Use `nom get content` and `nom get slides` to download deliverables
  5. Pass synthesized insights to Claude Code for product vision recommendations

- **Output deliverables**: Downloaded PBT MD file and JSON for each notebook containing full competitor analysis. Slide deck generated via Banana2 shows comparative analysis across competitors.

- **Product vision insights**: Querying NotebookLM for "based on bookzero.ai product, what is our selling point and how should we focus product vision?" yielded: (1) core selling point = "ultra fast, highly accurate AI receipt extractions", (2) uniqueness = "hyper simple three-step process upload/import/match designed for US/Canadian market", (3) recommendation = "expand from receipt matching into continuous real-time ledger reconciliations".

## Deep Analysis

### notebooklm-cli-setup

The `nom-py` library exposes all web UI functionality via CLI:

- **Notebook management**: `nom create`, `nom rename`, `nom delete`
- **Source management**: `nom insert` (URLs, PDFs, docs)
- **Content extraction**: `nom get content`, `nom get questions`, `nom get conversation`
- **Artifact download**: `nom get audio`, `nom get video`, `nom get slides`
- **Chat configuration**: `nom persona`, `nom research` (deep/fast mode, auto-import)

Installation command: `pip install nom-py[browser]` (includes browser login support). Verification: `nom --version` shows v0.x.x.

Authentication is stateful: `nom login` opens browser, signs in with Google, saves credentials to `~/.nom/` or similar root directory. Subsequent CLI commands use these saved credentials automatically.

### notebooklm-claude-code-integration

The integration pattern is: Claude Code calls NotebookLM CLI commands programmatically. This is enabled by installing NotebookLM skills into Claude Code's skill ecosystem:

- **Option 1**: `npm install -g @nom/skills` (installs into root directory, available for all projects)
- **Option 2**: `npx @nom/skills` (uses OpenSkill ecosystem)

Once installed, Claude Code recognizes `/nom` slash commands or natural language references to NotebookLM capabilities.

**Tool calling example**: Claude Code might execute:
```bash
nom create notebook "direct-adjacent"
nom insert --notebook direct-adjacent --source competitors.csv
nom research --notebook direct-adjacent --query "deep research on top 8 competitors" --mode deep
nom get content --notebook direct-adjacent > analysis.md
```

This allows Claude Code to orchestrate complex research workflows without manual browser interaction.

### competitive-analysis-use-case

The demo analyzes **bookzero.ai**, an AI receipt extraction product for US/Canadian bookkeeping automation:

- **Competitor set**: 35 AI financial competitors, categorized into tiers
  - Tier 1 (direct): Top 8 close competitors → deep research
  - Tier 2 (adjacent): 17 competitors → fast research  
  - Tier 3: Remaining 10 → market landscape

- **Source allocation**: 
  - Notebook 1: 300 sources (direct + adjacent)
  - Notebook 2: 171 sources (tier 3 market landscape)

- **Research execution**:
  1. Deep queries for top 8 competitors (250 sources total)
  2. Fast queries for tier 2 (17 sources)
  3. Query NotebookLM: "Based on bookzero.ai, what is our selling point, uniqueness, and product vision recommendation?"

- **Deliverables produced**:
  - PBT MD file: Structured competitor analysis (features, pricing, strengths/weaknesses)
  - JSON file: Machine-readable analysis data
  - Slide deck: Visual comparison via Banana2 SEO skills
  - Mind map: Knowledge organization

### limitations-and-considerations

- **Source limit**: 300 sources per notebook is a hard constraint requiring tiered notebook strategy for larger competitive sets.

- **Transcript quality**: The YouTube transcript contains some speech artifacts (repetitions, filler words, unclear segments), but the key workflow steps and CLI commands are clearly transcribed.

- **Skill ecosystem dependency**: The integration relies on installing NotebookLM skills into Claude Code. The video notes both npm install options produce equivalent results, suggesting either approach is valid.

- **Scope**: This is a specific use case (competitive analysis) demonstrating general pattern. The workflow can be adapted to any research domain requiring deep source synthesis and structured output.

## Open Questions

- What are the performance characteristics of `nom-py` when inserting 300+ sources into a single notebook? Are there rate limits or timeouts?

- Can NotebookLM notebooks be programmatically updated incrementally (add new sources without recreating entire notebook)? The video doesn't address this.

- What is the token budget for NotebookLM deep research mode? How does it handle very large source corpora?

- Are there CLI limitations compared to web UI (e.g., custom persona creation, advanced research settings)?

## Relationships

- [[this-notebooklm-claude-code-workflow-is-insane]] → [[claudemd-agentsmd-three-layer-context]]
- [[notebooklm-cli-setup]] → [[nom-py]]
- [[competitive-analysis-use-case]] → [[competitive-intelligence]]
- [[notebooklm-claude-code-integration]] → [[tool-calling-automation]]
