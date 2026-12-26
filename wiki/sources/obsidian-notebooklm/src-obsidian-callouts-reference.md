---
title: "Synthesis — Obsidian Callouts Reference"
aliases:
  - "Synthesis — obsidian-callouts-reference"
  - "Obsidian Callouts — Types, Aliases, Customization"
type: source-synthesis
layer: 1
maturity: seed
domain: tools-and-platforms
status: synthesized
confidence: high
created: 2026-12-19
updated: 2026-12-19
sources:
  - id: src-obsidian-callouts
    type: documentation
    url: https://help.obsidian.md/Editing+and+formatting/Callouts
    file: raw/articles/obsidian-callouts-reference.md
    title: "Obsidian Callouts Reference"
    ingested: 2026-04-09
tags:
  - obsidian
  - callouts
  - formatting
  - styling
  - blockquotes
  - css-snippets
  - wiki-design
relationships:
  - verb: extends
    targets:
      - Obsidian Knowledge Vault
  - verb: complements
    targets:
      - Model — Wiki Design
      - Synthesis — Obsidian Basic Formatting Syntax
      - Synthesis — Obsidian Advanced Formatting Syntax
---

## Summary

Official Obsidian help documentation for **callouts** — blockquote-based content blocks opened by a type identifier on the first line (`> [!info] Title`). It covers custom titles, title-only callouts, foldability (`+` expanded / `−` collapsed by default), arbitrary nesting, CSS-snippet customization of type color and icon (`--callout-color`, `--callout-icon` with lucide or inline SVG), and the full list of 14 built-in types with their aliases: note, abstract (summary/tldr), info, todo, tip (hint/important), success (check/done), question (help/faq), warning (caution/attention), failure (fail/missing), danger (error), bug, example, and quote (cite). Unsupported or misspelled type identifiers silently degrade to `note`; identifiers are case-insensitive.

## Reference Card

> [!info] Obsidian Callouts Reference
> - **What it is:** `[!type]` blockquote blocks — Obsidian's primary visual structuring tool
> - **Source:** https://help.obsidian.md/Editing+and+formatting/Callouts (permalink `callouts`)
> - **Mechanics:** `> [!type] Custom title`, fold with `> [!type]+` / `> [!type]-`, nest by stacking blockquote levels
> - **Types:** 14 built-ins, each with color, icon, and aliases; unknown types → `note`

## Built-in Type Vocabulary

| Type | Aliases |
|------|---------|
| `note` | (default fallback) |
| `abstract` | `summary`, `tldr` |
| `info` | — |
| `todo` | — |
| `tip` | `hint`, `important` |
| `success` | `check`, `done` |
| `question` | `help`, `faq` |
| `warning` | `caution`, `attention` |
| `failure` | `fail`, `missing` |
| `danger` | `error` |
| `bug` | — |
| `example` | — |
| `quote` | `cite` |

## Mechanics

- **Content:** callouts support full Markdown, wikilinks, and embeds in the body.
- **Titles:** any text after the type identifier replaces the default title; omitting the body yields a title-only callout.
- **Folding:** `+` after the identifier expands by default; `-` collapses by default.
- **Nesting:** multiple levels by adding blockquote `>` layers inside the callout.
- **Commands:** the `Insert callout` command creates a `[!note]` skeleton (cursor in the title field) or wraps selected content, lists, and code blocks in a callout. In Live Preview, right-click the callout name to change type.
- **Customization:** CSS snippets can define new types or override defaults via `.callout[data-callout="custom-question-type"] { --callout-color: r,g,b; --callout-icon: lucide-alert-circle; }` — icons from lucide.dev or inline SVG elements.

## Key Insights

> [!warning] Silent fallback to `note`
> A misspelled or unsupported type identifier does not error — it renders as a plain `note`. Generated pages with callout typos lose their visual semantics without any lint signal from Obsidian itself.

> [!tip] Callouts are the vault's semantic vocabulary
> [[model-wiki-design|Model — Wiki Design]] maps 8 of these 14 types to defined semantic purposes (info=reference card, tip=guidance, warning=constraint, bug=failure, example=proof, question=unresolved, etc.). This doc is the upstream source of truth for which identifiers and aliases exist — including the `+`/`-` fold convention the skill's styling standards rely on.

- Type identifiers are case-insensitive, but aliases only exist for 9 of the 14 types — generators should prefer canonical identifiers.
- Callout styling is user-customizable via CSS snippets, so a vault's rendered colors are not guaranteed to match defaults; semantics must ride on the identifier, not the color.
- Obsidian Publish supports callouts natively, so they degrade gracefully on the publish surface (to blockquotes) on non-Obsidian renderers.

## Open Questions

> [!question] Not covered by this page
> - Whether custom CSS-defined callout types are recognized when a vault is rendered by third-party tools (e.g. this wiki's validators). (Requires: external testing.)
> - The exact lucide icon version bundled per Obsidian release (the doc points at its own Credits page anchor). (Requires: Obsidian release notes.)

## Relationships

- EXTENDS: [[obsidian-knowledge-vault|Obsidian Knowledge Vault]]
- INFORMS: [[model-wiki-design|Model — Wiki Design]] (upstream source of the vault's callout styling standards)
- COMPLEMENTS: [[src-obsidian-basic-formatting-syntax|Synthesis — Obsidian Basic Formatting Syntax]]
- COMPLEMENTS: [[src-obsidian-advanced-formatting-syntax|Synthesis — Obsidian Advanced Formatting Syntax]]

## Source

- Raw capture: `raw/articles/obsidian-callouts-reference.md` (234 lines, ingested 2026-04-09)
- Also cited as the `src-obsidian-callouts` source of [[model-wiki-design|Model — Wiki Design]]

## Backlinks

[[obsidian-knowledge-vault|Obsidian Knowledge Vault]]
[[model-wiki-design|Model — Wiki Design]]
[[src-obsidian-basic-formatting-syntax|Synthesis — Obsidian Basic Formatting Syntax]]
[[src-obsidian-advanced-formatting-syntax|Synthesis — Obsidian Advanced Formatting Syntax]]
[[src-markdown-guide-extended-syntax|Synthesis — Markdown Guide: Extended Syntax]]
