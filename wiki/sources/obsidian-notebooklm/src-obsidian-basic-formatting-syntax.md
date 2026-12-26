---
title: "Synthesis — Obsidian Basic Formatting Syntax"
aliases:
  - "Synthesis — obsidian-basic-formatting-syntax"
  - "Obsidian Flavored Markdown — Basic Syntax Reference"
type: source-synthesis
layer: 1
maturity: seed
domain: tools-and-platforms
status: synthesized
confidence: high
created: 2026-12-19
updated: 2026-12-19
sources:
  - id: src-obsidian-basic-syntax
    type: documentation
    url: https://help.obsidian.md/Editing+and+formatting/Basic+formatting+syntax
    file: raw/articles/obsidian-basic-formatting-syntax.md
    title: "Obsidian Basic Formatting Syntax"
    ingested: 2026-04-09
tags:
  - obsidian
  - markdown
  - formatting
  - wikilinks
  - obsidian-flavored-markdown
  - syntax-reference
  - wiki-design
relationships:
  - verb: extends
    targets:
      - Obsidian Knowledge Vault
  - verb: complements
    targets:
      - Model — Wiki Design
      - Synthesis — Obsidian Advanced Formatting Syntax
      - Synthesis — Obsidian Callouts Reference
---

## Summary

Official Obsidian help documentation for basic formatting — the Markdown baseline plus Obsidian's specific behaviors. It covers paragraph and line-break semantics (including the **Strict Line Breaks** setting that changes how single vs. double returns render), headings, bold/italic/strikethrough/highlight syntax, the two internal-link formats (wikilink and standard markdown), external links and Obsidian URIs, external images with `|widthxheight` sizing, quotes, ordered/unordered/task/nested lists, horizontal rules, inline code and fenced code blocks (Prism highlighting, nesting rules), footnotes (inline and named), `%%` comments, and escaping special characters with backslashes.

## Reference Card

> [!info] Obsidian Basic Formatting Syntax
> - **What it is:** The formatting baseline for Obsidian notes — standard Markdown plus Obsidian-specific extensions and settings-dependent behaviors
> - **Source:** https://help.obsidian.md/Editing+and+formatting/Basic+formatting+syntax (permalink `syntax`)
> - **Companion pages:** [[src-obsidian-advanced-formatting-syntax|Advanced formatting syntax]] (tables, Mermaid, MathJax) and [[src-obsidian-callouts-reference|Callouts]]
> - **Key Obsidian-isms:** wikilinks `[[Note]]`, highlight `==text==`, task lists with any bracket character, `%%` comments, embed-resizable images

## Formatting Essentials

- **Paragraphs:** a blank line separates paragraphs; multiple adjacent spaces/newlines collapse when displayed. Use `&nbsp;` or `<br>` to defeat collapsing.
- **Line breaks:** by default `Enter` starts a new line but NOT a new paragraph; two trailing spaces or `Shift+Enter` force a `<br>`. The **Settings > Editor > Strict Line Breaks** option switches to strict-spec behavior: single return joins lines, double return makes paragraphs.
- **Headings:** up to six `#` levels, feeding the Outline.
- **Emphasis table:**

| Style | Syntax |
|-|-|
| Bold | `** **` or `__ __` |
| Italic | `* *` or `_ _` |
| Strikethrough | `~~ ~~` |
| Highlight (Obsidian) | `== ==` |
| Bold + nested italic | `**bold _nested_**` |
| Bold and italic | `*** ***` |

- **Links:** two internal formats — wikilink `[[Note]]` and markdown `[Note](Note.md)` (URL-encode spaces with `%20` or wrap in `< >`). External links plus cross-vault links via `obsidian://open?vault=…&file=…`.
- **Images:** `![](url)` for external URLs; append `|640x480` or `|100` (width only preserves aspect ratio) to size them.
- **Lists:** unordered (`-`, `*`, `+`), ordered (`1.` or `1)`), task lists (`- [ ]` / `- [x]` — any character inside the brackets marks a task complete), arbitrary nesting by indentation (`Tab`/`Shift+Tab` to change level).
- **Code:** inline single backticks (double backticks to include a literal backtick); fenced blocks with 3+ backticks or tildes, optional language tag for Prism highlighting; Tab/4-space indented blocks also work.
- **Footnotes:** `[^1]` references with `[^1]:` definitions (multi-line via 2-space indent); named footnotes render as numbers but ease linking; inline `^[like this]`.
- **Comments:** `%%inline%%` or multi-line `%% block %%` — visible only in edit view.
- **Escaping:** backslash before `*`, `_`, `#`, `` ` ``, `|`, `~`; escape the period in `1\.` to defeat auto-list formatting.

## Key Insights

> [!warning] Nesting code blocks is a fence-length discipline
> To document code blocks you must use **more** fence characters (backticks or tildes) on the outer block than any inner block, or mix fence types. This matters directly for this wiki: generated pages that show syntax examples must count fences.

> [!tip] Obsidian's deviations from plain Markdown are small but load-bearing
> `==highlight==`, `%%comments%%`, any-bracket-char task checkboxes, `obsidian://` URIs, and image resize pipes are the extensions that break in GitHub/GitLab and plain-markdown renderers. [[model-wiki-design|Model — Wiki Design]] treats this as a hard constraint: core content must be readable outside Obsidian.

- The Strict Line Breaks setting means the same file renders differently depending on user configuration — a rendering-environment variable this vault should assume is OFF when producing portable text.
- Source mode and Live Preview do not support PrismJS, so syntax highlighting differs between reading contexts.
- Inline footnotes only work in Reading view, not Live Preview — a view-dependent feature, same category as CLI/obsidian.md constraint pages should note.

## Open Questions

> [!question] Not covered by this page
> - Exact rendering differences between Obsidian Flavored Markdown and strict CommonMark (the doc links [[Obsidian Flavored Markdown]] but does not enumerate deltas). (Requires: the Obsidian Flavored Markdown help page, not yet ingested.)
> - How `Strict Line Breaks` interacts with embeds and tables. (Requires: external testing.)

## Relationships

- EXTENDS: [[obsidian-knowledge-vault|Obsidian Knowledge Vault]]
- INFORMS: [[model-wiki-design|Model — Wiki Design]] (upstream source of the wiki's formatting standards)
- COMPLEMENTS: [[src-obsidian-advanced-formatting-syntax|Synthesis — Obsidian Advanced Formatting Syntax]]
- COMPLEMENTS: [[src-obsidian-callouts-reference|Synthesis — Obsidian Callouts Reference]]
- FEEDS INTO: [[src-obsidian-cli-official-docs|Synthesis — Obsidian CLI Official Documentation]] (CLI operates on files written in this syntax)

## Source

- Raw capture: `raw/articles/obsidian-basic-formatting-syntax.md` (521 lines, ingested 2026-04-09)
- Also cited as the `src-obsidian-basic-syntax` source of [[model-wiki-design|Model — Wiki Design]]

## Backlinks

[[obsidian-knowledge-vault|Obsidian Knowledge Vault]]
[[model-wiki-design|Model — Wiki Design]]
[[src-obsidian-advanced-formatting-syntax|Synthesis — Obsidian Advanced Formatting Syntax]]
[[src-obsidian-callouts-reference|Synthesis — Obsidian Callouts Reference]]
[[src-obsidian-cli-official-docs|Synthesis — Obsidian CLI Official Documentation]]
[[src-markdown-guide-basic-syntax|Synthesis — Markdown Guide: Basic Syntax]]
