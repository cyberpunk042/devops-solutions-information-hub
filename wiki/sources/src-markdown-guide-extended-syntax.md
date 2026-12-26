---
title: "Synthesis — Markdown Guide: Extended Syntax"
aliases:
  - "Synthesis — markdown-guide-extended-syntax"
  - "Markdown Extended Syntax Reference"
type: source-synthesis
layer: 1
maturity: seed
domain: tools-and-platforms
status: synthesized
confidence: high
created: 2026-12-25
updated: 2026-12-25
sources:
  - id: markdownguide-extended-syntax
    type: documentation
    url: https://www.markdownguide.org/extended-syntax/
    file: raw/articles/extended-syntax-markdown-guide.md
    title: "Extended Syntax | Markdown Guide"
    ingested: 2026-04-09
tags:
  - markdown
  - syntax-reference
  - formatting
  - tables
  - footnotes
  - syntax-highlighting
  - gfm
  - commonmark
  - markdown-guide
relationships:
  - verb: builds-on
    targets:
      - Synthesis — Markdown Guide Basic Syntax
  - verb: complements
    targets:
      - Obsidian Advanced Formatting Syntax
      - Obsidian Callouts Reference
---

## Summary

The Markdown Guide's Extended Syntax page documents the **superset features** that the original Markdown design document lacks, contributed by individuals and organizations over time: tables, fenced code blocks with syntax highlighting, footnotes, heading IDs and anchor links, definition lists, strikethrough, task lists, emoji (pasted characters or `:shortcode:`), highlight (`==…==`), subscript (`~H~2~O`), superscript (`X^2^`), and automatic URL linking. Its central caveat is **availability**: none of these elements are guaranteed — support depends on which lightweight markup language (CommonMark, GitHub Flavored Markdown/GFM, Markdown Extra, MultiMarkdown, R Markdown) the application uses or whether the processor's extension system is enabled. The page gives concrete syntax for each element, including table alignment colons (`:---`, `:---:`, `---:`), the limitation that table cells support only links/inline-code/emphasis (no headings, lists, blockquotes, images, or most HTML — with HTML `<br>` as the workaround), escaping pipes as `&#124;`, footnote placement rules (anywhere except inside lists, blockquotes, tables), and the single-tilde collision between subscript and strikethrough in some applications.

## Reference Card

> [!info] What this is
>
> | Attribute | Value |
> |-----------|-------|
> | Title | Extended Syntax | Markdown Guide |
> | Publisher | markdownguide.org (Matt Cone project, CC BY-SA 4.0) |
> | URL | https://www.markdownguide.org/extended-syntax/ |
> | Scope | Elements beyond the original Markdown design document |
> | Named supersets | CommonMark, GitHub Flavored Markdown (GFM), Markdown Extra, MultiMarkdown, R Markdown |
> | Raw capture | `raw/articles/extended-syntax-markdown-guide.md` (ingested 2026-04-09) |
> | Companion | Basic Syntax page → separate synthesis in this vault |

### Elements documented (extended syntax)

- **Tables** — hyphen header row + pipes; pipes on both ends recommended for compatibility; variable cell widths render the same. **Alignment** via colons in the header-row hyphens: `:---` left, `:---:` center, `---:` right. Cell content: links, inline code (backticks only — no code blocks), emphasis; no headings/blockquotes/lists/HRs/images/most HTML; use HTML for line breaks and lists inside cells. Escape literal pipes with `&#124;`.
- **Fenced code blocks** — three backticks or three tildes before/after; no indentation required (vs. the four-space basic syntax). **Syntax highlighting** by appending a language identifier after the opening fence (e.g., ```json).
- **Footnotes** — reference `[^1]` (caret + identifier, no spaces/tabs; identifiers correlate but output numbers sequentially); definition `[^1]: text` may be placed anywhere except inside lists, blockquotes, or tables; multi-paragraph and code-containing footnotes supported via indentation.
- **Heading IDs** — custom IDs via `{#custom-id}` on the heading line (some processors add them automatically); anchor links `[Heading IDs](#heading-ids)` work in-file and cross-site via the fragment in the full URL.
- **Definition lists** — term line, then `: definition` line; a leading `:` gives a definition with no term; renders as `<dl>/<dt>/<dd>`.
- **Strikethrough** — `~~text~~`; semantics: indicating a mistake not meant for inclusion.
- **Task lists** — `- [ ]` unchecked / `- [x]` checked checkboxes (a.k.a. checklists/todo lists).
- **Emoji** — copy-paste characters (export to HTML/PDF should render; encode static-site HTML as UTF-8), or `:tent:`-style shortcodes (support and shortcode sets vary by application).
- **Highlight** — `==text==` (not common; some processors) or the `<mark>` HTML tag.
- **Subscript** — `~H~2~O` (not common; `<sub>` fallback). **Superscript** — `X^2^` (not common; `<sup>` fallback).
- **Automatic URL linking** — bare `http://…` becomes a link; suppress it by wrapping the URL in backticks (code).

## Key Insights

> [!tip] Availability is the master constraint
> Every extended element is conditional on the rendering stack: check whether the application's lightweight markup language (CommonMark, GFM, Markdown Extra, MultiMarkdown, R Markdown) supports the element, or whether the processor offers an extension. This is the sharp contrast with the Basic Syntax page, whose elements are near-universal — the basic/extended split IS the portability boundary.

> [!warning] Tilde overload
> One tilde (`~text~`) means subscript in some processors and strikethrough in others; two tildes (`~~text~~`) mean strikethrough in GFM-family processors. The page explicitly advises testing in the target application before using single-tilde subscript.

> [!tip] Table cells are a formatting desert
> Cells accept only links, inline code, and emphasis — no block elements. Workarounds are HTML: `<br>` for line breaks and HTML lists inside cells. For anything richer, the page points to generator tools (Markdown Tables Generator, AnyWayData) instead of hand-authoring.

## Notable Constraints and Gotchas

> [!abstract] Application-dependent feature ledger (as documented by the page)
>
> | Feature | Support level | Safe alternative |
> |---------|--------------|------------------|
> | Fenced code blocks | Processor/editor-dependent | Four-space indented code blocks (basic syntax) |
> | Footnotes, heading IDs, definition lists | Many processors, not all | Plain text/links |
> | Highlight `==…==` | "Not common" | `<mark>` HTML tag |
> | Subscript `~…~` | "Not common", collides with strikethrough | `<sub>` HTML tag |
> | Superscript `^…^` | "Not common" | `<sup>` HTML tag |
> | Emoji shortcodes `:name:` | Vary per application | Paste literal emoji characters |
> | Auto URL linking | Many processors | Wrap URL in backticks to suppress |

## Relationships

- BUILDS ON: [[src-markdown-guide-basic-syntax|Synthesis — Markdown Guide Basic Syntax]] (the page explicitly extends the original design-document elements)
- COMPLEMENTS: [[src-obsidian-advanced-formatting-syntax|Synthesis — Obsidian Advanced Formatting Syntax]] (Obsidian's OFM superset covers overlapping territory: tables, footnotes, highlight, callouts)
- COMPLEMENTS: [[src-obsidian-callouts-reference|Synthesis — Obsidian Callouts Reference]] (callouts are an Obsidian-specific extension beyond this generic extended-syntax set)

## Source

- Raw capture: `raw/articles/extended-syntax-markdown-guide.md` (source page https://www.markdownguide.org/extended-syntax/, ingested 2026-04-09, 8 lines — single-paragraph scrape of the full page text)

## Backlinks

[[Synthesis — Markdown Guide Basic Syntax]]
[[src-obsidian-advanced-formatting-syntax|Synthesis — Obsidian Advanced Formatting Syntax]]
[[src-obsidian-callouts-reference|Synthesis — Obsidian Callouts Reference]]
