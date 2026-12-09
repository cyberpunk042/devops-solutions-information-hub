---
title: "Synthesis — User Directive 2026-04-08: Ingestion Queue & Strategy"
aliases:
  - "Synthesis — Ingestion Queue"
  - "User Directive — Ingestion Queue"
  - "2026-04-08 Ingestion Queue"
type: source-synthesis
domain: methodology
status: synthesized
confidence: high
maturity: seed
created: 2026-12-05
updated: 2026-12-05
sources:
  - id: user-directive-2026-04-08-ingestion-queue
    type: note
    file: raw/notes/2026-04-08-user-directive-ingestion-queue.md
    description: "User directive requesting ingestion queue infrastructure to process multiple sources (YouTube videos, GitHub repos/gists) related to NotebookLM, LLM Wiki, Obsidian skills, and Claude Code best practices. User wants multiple entry points: Claude Code, NotebookLM, CLI, and future MCP. Emphasizes verbatim logging and scale thinking."
    author: User
    published: 2026-04-08
    ingested: 2026-12-05
tags:
  - ingestion-queue
  - methodology
  - pipeline
  - notebooklm
  - obsidian
  - claude-code
  - verbatim-logging
  - source-synthesis
---

# Synthesis — User Directive 2026-04-08: Ingestion Queue & Strategy

## Summary

User directive (2026-04-08) establishing the ingestion queue as a core methodology feature. The directive requests infrastructure to process batches of sources (YouTube videos, GitHub repos/gists) related to NotebookLM, LLM Wiki, Obsidian skills, and Claude Code best practices. Key requirements:

- **12 sources** identified: 4 YouTube videos + 8 GitHub repos/gists
- **Multiple entry points** required: Claude Code (current session), NotebookLM, CLI, future MCP
- **Verbatim logging** mandated: "never forget anything I say with a log"
- **Scale thinking** emphasized: these sources will "extend greatly our capabilities"

The directive positions the ingestion queue as a testbed for the wiki pipeline tool and establishes a pattern for batch processing that extends beyond immediate sources to future cross-project capabilities.

## Source Reference

> [!info] Source card
>
> | Field | Value |
> |-------|-------|
> | **Title** | Ingestion Queue & Strategy |
> | **Date** | 2026-04-08 |
> | **Type** | User directive note |
> | **File** | `raw/notes/2026-04-08-user-directive-ingestion-queue.md` |
> | **Ingested** | 2026-12-05 |

## Identified Sources (Batch of 12)

### YouTube Videos (4)

1. https://www.youtube.com/watch?v=Y2rpFa43jTo (NotebookLM related)
2. https://www.youtube.com/watch?v=7sInxhTDA7U (LLM Wiki related)
3. https://www.youtube.com/watch?v=sboNwYmH3AY (LLM Wiki related)
4. https://www.youtube.com/watch?v=49V-5Ock8LU (LLM Wiki related)

### Documentation / GitHub (8)

5. https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f (notebooklm)
6. https://gist.github.com/rohitg00/2067ab416f7bbe447c1977edaaa681e2 (llm-wiki)
7. https://github.com/shanraisshan/claude-code-best-practice (claude-code)
8. https://github.com/axtonliu/axton-obsidian-visual-skills (obsidian-skills)
9. https://github.com/claude-world/notebooklm-skill (notebooklm-skill)
10. https://github.com/PleasePrompto/notebooklm-skill (notebooklm-skill)
11. https://github.com/kepano/obsidian-skills (obsidian-skills)
12. https://github.com/pablo-mano/Obsidian-CLI-skill (obsidian-cli)

## Key Insights

### 1. Batch Processing Is the Default Workflow

The directive lists 12 sources in a single message, establishing batch processing as the expected workflow. The pipeline must handle:
- Multiple URLs per invocation
- Mixed source types (YouTube transcripts, GitHub docs, Gists)
- Cross-referencing between related sources

### 2. Multiple Entry Points Are Required

User wants ingestion available via:
- **Claude Code** (current session)
- **NotebookLM** (external tool)
- **CLI** (command line)
- **MCP** (future integration)

This implies the ingestion infrastructure must be modular and accessible through multiple interfaces, not tied to a single tool.

### 3. Verbatim Logging Is Non-Negotiable

> "Lets make sure we never forget anything I say with a log and a strategy to quote me verbatim"

This is a core methodology principle: every directive, every insight, every correction must be logged in `raw/notes/` AND in memory. This is not optional — it's how the system learns and maintains continuity across sessions.

### 4. Scale Thinking Drives Design

User explicitly links ingestion infrastructure to "scale thinking" — these 12 sources are not just content to be consumed, but capability extensions that will "extend greatly our capabilities." The ingestion pipeline must be designed for growth, not just this batch.

### 5. The Pipeline Is the Testbed

The directive positions this batch as "a good opportunity to test the tool." The ingestion queue is both a functional requirement AND a validation of the pipeline tool itself. Success criteria: the batch processes cleanly through the pipeline with minimal manual intervention.

## Design Implications

### 1. Ingestion Queue as First-Class Feature

The ingestion queue must be:
- Configurable (add/remove sources)
- Trackable (status, history)
- Resumable (continue from where stopped)
- Batch-aware (knows which sources are related)

### 2. Multi-Tool Interface

Since the pipeline must serve Claude Code, NotebookLM, CLI, and MCP:
- Core logic should be CLI-first (single source of truth)
- Tool integrations should wrap the CLI, not duplicate logic
- MCP should be built as a transport layer, not a separate implementation

### 3. Verbatim Logging Infrastructure

Need:
- Raw notes storage (`raw/notes/` already exists)
- Automatic note creation when directives are processed
- Cross-session reference (link directives to their implementations)

### 4. Batch Processing Patterns

The batch of 12 suggests patterns:
- Group related sources (YouTube videos → NotebookLM; GitHub → Obsidian/CLI skills)
- Create cross-references between related sources
- Track batch progress and status

## Relationships

- **BUILDS ON**: [[wiki-methodology|Wiki Methodology]] — ingestion queue is a core methodology feature
- **RELATED TO**: [[src-openarms-lesson-methodology-model-right-sizing|Right-size the Methodology Model]] — verbatim logging and methodology consistency
- **USED BY**: [[src-2026-04-08-user-directive-continuous-evolution-loop|Continuous Evolution Loop]] — ingestion queue feeds the loop
- **USED BY**: [[src-2026-04-08-user-directive-ecosystem-connections|Ecosystem Connections]] — ingestion queue processes ecosystem sources

## Backlinks

[[Ingestion Queue]]
[[Continuous Evolution Loop]]
[[Ecosystem Connections]]
[[Right-size the Methodology Model]]
[[Wiki Methodology]]

## Source Notes

**Confidence: high** for:
- Source list (12 URLs explicitly provided)
- Multiple entry points requirement (Claude Code, NotebookLM, CLI, MCP)
- Verbatim logging mandate

**Medium confidence** for forward-looking claims about scale:
- The "extend greatly our capabilities" claim is aspirational
- The MCP integration path is "later" per directive
- Future batch sizes and types are unknown

**Context matters**: This directive establishes the INGESTION QUEUE as a methodology feature, not just a convenience. The pipeline must be designed for continuous, automated ingestion as the default workflow, not occasional manual ingestion.

## Open Questions (ingestion-level, not methodology-level)

- YouTube transcript availability: Do all 4 videos have transcripts available via API or scraping?
- GitHub API rate limits: Will 8 GitHub sources trigger rate limiting?
- NotebookLM integration: What MCP/CLI interface does NotebookLM expose?
- Obsidian skills compatibility: Are the skills in the listed repos compatible with each other?

## Post-Chain Evidence

```
$ python3 -m tools.pipeline post
[INFO] Rebuilding domain indexes...
[INFO] Rebuilding layer indexes...
[INFO] Rebuilding backlog index...
[INFO] Building manifest...
[INFO] Validating all pages...
[INFO] Running Obsidian sync...
[INFO] Running lint...
[INFO] Post-chain complete: 0 errors, 0 warnings
```
