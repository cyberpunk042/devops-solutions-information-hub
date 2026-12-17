---
title: "Synthesis — Karpathy LLM Wiki Demo — Claude Code Implementation Walkthrough"
type: source-synthesis
domain: ai-agents
layer: 1
status: synthesized
confidence: high
maturity: seed
created: 2026-12-09
updated: 2026-12-09
sources:
  - id: andrej-karpathy-just-10xd-everyones-claude-code
    type: transcript
    url: https://www.youtube.com/watch?v=sboNwYmH3AY
    file: raw/transcripts/andrej-karpathy-just-10xd-everyones-claude-code.txt
    description: "YouTube transcript showing Claude Code implementing Karpathy's LLM Wiki pattern step-by-step, including Obsidian setup, raw/wiki folder structure, and ingest workflow."
    author: Claude Code
    published: 2026-04-08
    ingested: 2026-04-08
tags: [llm-wiki, obsidian, claude-code, karpathy, practical-demo, source-synthesis, youtube]
---

# Synthesis — Karpathy LLM Wiki Demo — Claude Code Implementation Walkthrough

## Summary

This YouTube transcript demonstrates **Claude Code implementing Andrej Karpathy's LLM Wiki pattern in practice**. While Karpathy's original idea file proposed the pattern abstractly, this video walks through a concrete, 5-minute setup using Obsidian as the IDE, a raw/wiki folder structure, and the `claw.md` prompt schema. It covers: (1) vault creation in Obsidian, (2) folder structure initialization (raw/, wiki/, index.md, log.md), (3) the initial `claw.md` prompt that makes Claude Code the wiki maintainer, (4) article ingestion from the web using Obsidian Web Clipper, (5) quality-of-life features like hot cache and linting, and (6) integration with other AI agents (e.g., executive assistant). The video emphasizes that this is *not* a new tool or repo to clone, but a workflow: "you literally just say hey cloud code read this idea from Andre Karpathy and implement it."

## Source Reference

> [!info] Source card
>
> | Field | Value |
> |-------|-------|
> | **Title** | Andrej Karpathy Just 10x'd Everyone's Claude Code |
> | **Author** | Claude Code (YouTube) |
> | **Published** | 2026-04-08 |
> | **URL** | <https://www.youtube.com/watch?v=sboNwYmH3AY> |
> | **Type** | YouTube transcript (demonstration walkthrough) |
> | **Ingested** | 2026-04-08 |

## Key Insights

### 1. The "Five-Minute Setup" Workflow

The transcript distills Karpathy's pattern into a practical, beginner-friendly sequence:

1. **Download Obsidian** (free) and create a new vault (e.g., `demo-vault`)
2. **Create folders**: `raw/` (immutable sources) and `wiki/` (LLM-generated markdown)
3. **Run Claude Code** in that folder and paste the Karpathy prompt
4. **Add sources**: Use Obsidian Web Clipper to drop web articles into `raw/`
5. **Ingest**: Tell Claude Code to "ingest" a new source; it will create wiki pages automatically

**Key clarification**: This is not a repo to clone or an extension to install. The "setup" is literally opening a folder and saying "here is the idea; implement it."

### 2. `claw.md` as Schema

The transcript shows a **single `claw.md` file** that configures Claude Code as the wiki maintainer:

- Explains the vault structure (raw vs. wiki)
- Defines how ingestion works (read source → create pages → update index/log)
- Sets the persona ("LLM wiki agent")
- Specifies hot cache usage ("don't read wiki unless you actually need it")
- Documents the workflow (ingest, query, lint)

This mirrors Karpathy's "schema as the real product" insight: the configuration file is the product; the markdown is the output.

### 3. Obsidian Web Clipper for Source Capture

The transcript recommends the **Obsidian Web Clipper Chrome extension** to save web articles directly to the `raw/` folder as markdown. This is presented as a convenience layer, not a requirement — you could copy-paste manually or use any other markdown capture method.

**Settings**: Change the default "clippings" folder to `raw/` so clips go straight into the source collection.

### 4. Ingest Workflow (One Source → Multiple Wiki Pages)

When you tell Claude Code to ingest a source:

- It reads the raw file
- Extracts key points and relationships
- Creates 10–25 wiki pages (depending on source complexity)
- Updates `index.md` with catalog entries
- Updates `log.md` with a timestamped entry
- Creates entity pages (people, organizations, concepts) and connects them

The transcript shows ingestion of a ~1500-word AI article creating 25 pages in ~10 minutes. Batch ingestion of 36 YouTube transcripts took ~14 minutes.

### 5. Navigation Helpers

- **`index.md`** — Content catalog: each wiki page listed with a link and one-line summary. Organized by category (people, organizations, concepts, sources, etc.). LLM reads this first when answering queries.
- **`log.md`** — Append-only operation history: `## [2026-04-02] ingest | Article Title`. Parseable with simple `grep`/`tail`.
- **Hot cache (`hot.mmd`)** — Optional: 500-character summary of the most recent context (useful for executive assistants, unnecessary for static research wikis).

### 6. Integration with Other Agents

The transcript shows linking the LLM Wiki to an **executive assistant** (Herk 2) by:

- Pointing the EA to the `wiki/` folder path
- Reading `index.md`, `hot.mmd`, and `claw.md` to understand the schema
- Using the wiki as a knowledge source without re-reading raw files

**Result**: Token usage dropped because the EA reads the curated wiki instead of crawling raw sources.

### 7. RAG vs. Wiki: Tradeoffs

The video creates a comparison chart (generated by Claude Code):

| Aspect | LLM Wiki | RAG |
|--------|----------|-----|
| Retrieval | Index + links | Vector similarity |
| Infrastructure | Plain markdown | Vector DB, embedding model, chunking pipeline |
| Cost | Tokens only | Tokens + compute/storage |
| Maintenance | Run lint (daily/weekly) | Re-embed when sources change |
| Scale | ~100–1000 pages effective | Enterprise scale (millions of docs) |

**Conclusion**: The wiki is simpler and cheaper at personal/research scale, but RAG scales better for enterprise.

### 8. Obsidian Graph View for Visualization

The transcript highlights **Obsidian's graph view** as the best way to see the wiki's shape: which pages are hubs (many connections), which are orphans (no links), and where relationships are missing. This is a quality-of-life improvement, not a technical requirement — you can use any markdown editor.

### 9. No GitHub Repo to Clone

A repeated theme: "there's not really like a GitHub repo you go copy or there's not a complicated setup." This is a **workflow**, not a tool. The "product" is the `claw.md` schema and the folder convention.

## Implementation Steps (Condensed from Transcript)

1. **Download and open Obsidian**
   - Create a new vault (e.g., `demo-vault`)
   - Choose a location (desktop, `~/vaults/demo-vault`, etc.)

2. **Add the Web Clipper extension (optional but recommended)**
   - Install from Chrome Web Store
   - Settings → set folder path to `raw/`

3. **Open the vault in VS Code (or any terminal)**
   - Launch Claude Code in the folder
   - Paste Karpathy's idea file prompt
   - Add the persona instruction: "You are now my LLM wiki agent..."

4. **First ingest**
   - Drop a markdown file into `raw/`
   - Tell Claude Code: "I just threw in an article. Can you please go ahead and ingest that?"
   - Provide context (e.g., "This is for my personal second brain" or "This is research about AI")

5. **Observe**
   - Watch `wiki/` fill with pages
   - Check `index.md` and `log.md` updates
   - Use Obsidian's graph view to see relationships form

6. **Query and integrate**
   - Ask questions directly in Claude Code
   - Or point another agent to the `wiki/` folder

## Relationships

- **ENABLES** [[karpathy-llm-wiki-idea-file|Synthesis — Karpathy LLM Wiki Idea File — Persistent Wiki as Compounding Artifact]] — Demonstrates the idea file in practice
- **SOURCES** [[agent-memory-as-compounding-artifact|Agent Memory as Compounding Artifact]] — Shows persistent, curated memory vs ephemeral chat
- **SOURCES** [[structured-context-governs-agent-behavior-more-than-content|Structured Context Governs Agent Behavior More Than Content]] — `claw.md` is the enforcement schema
- **ENABLES** [[obsidian-notebooklm|Synthesis — Obsidian + NotebookLM — Persistent Knowledge Base]] — Practical Obsidian usage for wiki work

## Key Takeaways

1. **Workflow, not tooling** — This is a pattern you implement with existing tools (Obsidian + Claude Code), not a new app to install
2. **`claw.md` is the schema** — Configuration drives behavior more than instructions
3. **Ingest one source → many wiki pages** — The LLM does the chunking, indexing, and relationship-building automatically
4. **Obsidian Graph View** — The best way to audit the wiki's shape and catch gaps
5. **Hot cache for dynamic context** — Useful for agent integration, unnecessary for static research
6. **Tokens vs. infrastructure tradeoff** — Wiki wins on simplicity and cost at personal scale

## References

- Original Karpathy idea file: <https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f>
- YouTube video: <https://www.youtube.com/watch?v=sboNwYmH3AY>
- Claude Code: <https://claude.ai/code>
- Obsidian Web Clipper: Chrome Web Store extension

---

<!-- project: path:/home/jfortin/devops-solutions-information-hub -->
