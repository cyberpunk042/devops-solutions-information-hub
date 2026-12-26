---
title: "Synthesis — Obsidian Advanced Formatting Syntax"
aliases:
  - "Synthesis — obsidian-advanced-formatting-syntax"
  - "Obsidian Flavored Markdown — Tables, Diagrams, Math Reference"
type: source-synthesis
layer: 1
maturity: seed
domain: tools-and-platforms
status: synthesized
confidence: high
created: 2026-12-19
updated: 2026-12-19
sources:
  - id: src-obsidian-advanced-syntax
    type: documentation
    url: https://help.obsidian.md/Editing+and+formatting/Advanced+formatting+syntax
    file: raw/articles/obsidian-advanced-formatting-syntax.md
    title: "Obsidian Advanced Formatting Syntax"
    ingested: 2026-04-09
tags:
  - obsidian
  - markdown
  - tables
  - mermaid
  - mathjax
  - diagrams
  - syntax-reference
  - wiki-design
relationships:
  - verb: extends
    targets:
      - Obsidian Knowledge Vault
  - verb: complements
    targets:
      - Model — Wiki Design
      - Synthesis — Obsidian Basic Formatting Syntax
      - Synthesis — Obsidian Callouts Reference
---

## Summary

Official Obsidian help documentation for advanced formatting — the three Obsidian extensions beyond baseline Markdown: **tables** (pipe syntax, column alignment via colons in the header row, escaped pipes for aliases/resized embeds inside cells, Live Preview right-click table editing, Insert Table command), **diagrams** (Mermaid code blocks for flowcharts, sequence diagrams, timelines; making diagram nodes clickable internal links via the `internal-link` class, with the caveat that diagram links do not appear in Graph view), and **math** (MathJax with LaTeX notation — `$$…$$` display blocks and `$…$` inline expressions).

## Reference Card

> [!info] Obsidian Advanced Formatting Syntax
> - **What it is:** Obsidian's three extensions to baseline Markdown: tables, Mermaid diagrams, MathJax math
> - **Source:** https://help.obsidian.md/Editing+and+formatting/Advanced+formatting+syntax (permalink `advanced-syntax`)
> - **Depends on:** [[src-obsidian-basic-formatting-syntax|Basic formatting syntax]] for in-cell styling and code blocks
> - **Companion:** [[src-obsidian-callouts-reference|Callouts]]

## Tables

- Pipe-separated columns; a hyphen header row is required with **at least two hyphens per column** (`-- | --` works); cell alignment in the source is cosmetic.
- Outer pipes are optional but recommended for readability.
- **Column alignment:** add colons to the header row — `:--` left, `:--:` center, `--:` right.
- **Escaping pipes inside cells:** any `|` that is not a column separator (wikilink aliases `[[Note\|Alias]]`, image resize `![[img.jpg\|200]]`) must be backslash-escaped.
- Live Preview: right-click a table to add/delete rows and columns, sort, and move them. The **Insert Table** command creates a basic editable skeleton.

## Diagrams (Mermaid)

- Create a ```` ```mermaid ```` code block; supported diagram types include flowcharts (`graph TD`), sequence diagrams (`sequenceDiagram`), and timelines.
- **Internal links in diagrams:** attach the `internal-link` class to nodes (`class Biology,Chemistry internal-link;`) to make them clickable links to notes; node text becomes link text.
  - For many nodes, declare the full alphabet: `class A,B,C,…,Z internal-link;`.
  - Note names with special characters need double quotes: `class "⨳ special character" internal-link`.
- Diagram links do **not** appear in the [[Obsidian Knowledge Vault|Graph view]].

## Math (MathJax)

- Display math: wrap in `$$ … $$` (multi-line LaTeX environments supported, e.g. `vmatrix`).
- Inline math: wrap in single `$` symbols.
- Syntax per the MathJax basic tutorial; package support per the TeX/LaTeX Extension List.

## Key Insights

> [!warning] Two escape traps for generated content
> Pipes inside table cells must be backslash-escaped (`[[Note\|Alias]]`), and Mermaid node names with special characters must be quoted. Both silently break rendering when a generator gets them wrong — the same fence/escape discipline as nested code blocks in [[src-obsidian-basic-formatting-syntax|basic formatting]].

> [!tip] Mermaid is the wiki's diagram substrate
> Diagram-as-code (Mermaid in a fenced block) is diff-able and agent-generatable, unlike image-based diagramming. The `internal-link` class pattern lets a diagram double as a navigation surface — at the cost of Graph view invisibility.

- Math via MathJax/LaTeX means the vault can carry formal notation as text, consistent with the graceful-degradation constraint in [[model-wiki-design|Model — Wiki Design]].
- These three extensions are precisely the surface that degrades outside Obsidian (tables survive as plain markdown; Mermaid and `$$` math need renderer support), reinforcing the "structure IS the design" rule for agent consumers.

## Open Questions

> [!question] Not covered by this page
> - Which Mermaid versions/features Obsidian ships, and update cadence. (Requires: Obsidian release notes.)
> - Which MathJax packages are actually bundled vs. loadable. (Requires: Obsidian internals documentation.)

## Relationships

- EXTENDS: [[obsidian-knowledge-vault|Obsidian Knowledge Vault]]
- INFORMS: [[model-wiki-design|Model — Wiki Design]] (tables/diagrams are part of the vault's visual standards)
- COMPLEMENTS: [[src-obsidian-basic-formatting-syntax|Synthesis — Obsidian Basic Formatting Syntax]]
- COMPLEMENTS: [[src-obsidian-callouts-reference|Synthesis — Obsidian Callouts Reference]]

## Source

- Raw capture: `raw/articles/obsidian-advanced-formatting-syntax.md` (204 lines, ingested 2026-04-09)
- Also cited as the `src-obsidian-advanced-syntax` source of [[model-wiki-design|Model — Wiki Design]]

## Backlinks

[[obsidian-knowledge-vault|Obsidian Knowledge Vault]]
[[model-wiki-design|Model — Wiki Design]]
[[src-obsidian-basic-formatting-syntax|Synthesis — Obsidian Basic Formatting Syntax]]
[[src-obsidian-callouts-reference|Synthesis — Obsidian Callouts Reference]]
[[src-markdown-guide-extended-syntax|Synthesis — Markdown Guide: Extended Syntax]]
