---
title: "Synthesis — Markdown Guide Basic Syntax: The Portable-Markdown Element Reference and Its Cross-Processor Compatibility Rules"
aliases:
  - "Synthesis — Markdown Guide basic syntax"
  - "Markdown basic syntax reference"
type: source-synthesis
domain: tools-and-platforms
status: synthesized
confidence: high
maturity: seed
layer: 1
created: 2026-12-19
updated: 2026-12-19
sources:
  - id: src-markdownguide-basic-syntax
    type: article
    url: https://www.markdownguide.org/basic-syntax/
    file: raw/articles/basic-syntax-markdown-guide.md
    title: "Basic Syntax | Markdown Guide"
    ingested: 2026-04-09
    description: "Full capture of markdownguide.org's Basic Syntax reference (Matt Cone project, CC BY-SA 4.0): every element of the original Markdown design document — headings, paragraphs, line breaks, emphasis, blockquotes, ordered/unordered lists, code, horizontal rules, links, images, character escaping, and inline HTML — each presented with its Markdown/HTML/rendered triple and a dedicated 'Best Practices' compatibility note."
tags:
  - markdown
  - markdown-guide
  - basic-syntax
  - portability
  - cross-processor-compatibility
  - reference
  - documentation-standards
  - source-synthesis
relationships:
  - verb: RELATES TO
    targets:
      - "[[src-obsidian-basic-formatting-syntax|Synthesis — Obsidian Basic Formatting Syntax]]"
      - "[[src-obsidian-advanced-formatting-syntax|Synthesis — Obsidian Advanced Formatting Syntax]]"
      - "[[src-obsidian-callouts-reference|Synthesis — Obsidian Callouts Reference]]"
      - "[[src-cloudflare-markdown-for-agents-content-negotiation-80-percent-token-reduction-2026-02|Synthesis — Cloudflare Markdown for Agents]]"
---

> [!info] Source reference card
>
> | Field | Value |
> |---|---|
> | **Source type** | Reference documentation (markdownguide.org) |
> | **URL** | https://www.markdownguide.org/basic-syntax/ |
> | **Captured** | 2026-04-09 (`raw/articles/basic-syntax-markdown-guide.md`) |
> | **Author/Project** | Matt Cone — "The Markdown Guide" (CC BY-SA 4.0) |
> | **Scope** | Elements from the *original* Markdown design document only |
> | **Companion pages** | Cheat Sheet, Extended Syntax, Hacks, Tools, Book |

## Summary

This source is the complete "Basic Syntax" reference from The Markdown Guide, documenting the Markdown elements that appear in the original design document. Its organizing claim is that **nearly all Markdown applications support this basic syntax, but minor variations and discrepancies between processors exist — and the page records each discrepancy inline**. Every element is presented in a consistent triple (Markdown source → rendered HTML → output) followed by a "Best Practices" compatibility rule. The elements covered are: **headings** (ATX `#`–`######`, plus the alternate setext-style `===`/`---` underlines for levels 1–2), **paragraphs** (blank-line separation; never indent), **line breaks** (two-or-more trailing spaces, or the `<br>` tag; backslash and bare-return alternatives are explicitly not recommended), **emphasis** (bold `**`/`__`, italic `*`/`_`, bold+italic `***`/`___`/mixed), **blockquotes** (`>`, multi-paragraph, nestable with `>>`, and capable of containing other elements), **lists** (ordered with periods-only delimiters; unordered with `-`/`*`/`+`, pick one per list; four-space/tab indentation to attach paragraphs, blockquotes, code blocks, images and nested lists to a parent item; backslash-escape a period to start an unordered item with a number), **code** (inline backticks, double-backtick escaping, four-space-indented code blocks — fenced blocks deferred to Extended Syntax), **horizontal rules** (`***`/`---`/`___`, three or more, with blank lines around them or they become a heading), **links** (inline, with optional title, angle-bracket auto-links for URLs/emails, emphasis-on-link formatting, and two-part reference-style links whose label definitions may live anywhere in the document), **images** (`!` + alt text + path/URL, optional title, and click-through image links), **character escaping** (a backslash before any of the roughly 16 listed ASCII punctuation characters), and **inline HTML** (allowed, but support varies for security reasons; block-level HTML must be separated by blank lines, must not be indented, and cannot contain Markdown syntax inside it).

## Key Insights

### 1. The page's real subject is portability, not syntax
Every "Best Practices" block is a cross-processor compatibility ruling, and they share a coherent philosophy: **prefer the form that behaves identically in the widest set of renderers**. Concretely:

> [!tip] The compatibility rules distilled
> - Always put a space after `#` in headings, and blank lines before/after headings, blockquotes, and horizontal rules.
> - Use **asterisks** (not underscores) for emphasis inside a word — processors disagree on intra-word underscores.
> - Use periods only (`1.`) for ordered-list delimiters; `1)` is CommonMark-ish but not universal.
> - Pick one unordered delimiter per list; never mix `-`, `*`, `+`.
> - URL-encode spaces (`%20`) and parentheses (`%28`/`%29`) inside link URLs, or fall back to the `<a>` tag.
> - For line breaks prefer trailing double-space or `<br>`; avoid backslash and bare-return forms.

### 2. Documented processor disagreements
The source enumerates the specific places Markdown processors diverge, which is valuable as a failure-mode list for any tool that generates or validates Markdown (including this wiki's own pipeline): missing space after `#`; intra-word `__`/`_` emphasis; `1)`-style ordered delimiters; mixed list delimiters; the `em`/`strong` tag order for bold+italic (may be reversed by the processor); spaces and parentheses in URLs; trailing-whitespace visibility in editors; and inconsistent support for inline HTML (some applications allow only a subset of tags, for security).

### 3. Structural indentation rules are the fiddliest part
Nested content inside lists must be indented **four spaces or one tab** (eight spaces/two tabs for a code block inside a list item) to stay attached to the parent item — the page flags this as the most common source of "it doesn't render the way I expected" bugs. Ordered lists may start anywhere numerically but should begin at 1, and list types can be freely nested in either direction.

### 4. Reference-style links as a readability mechanism
Reference-style links split the label (`[text][1]`, label case-insensitive, may be written in three near-equivalent forms) from the definition (`[1]: <url> "title"` with four equivalent title-quoting styles: double quotes, single quotes, parentheses, or angle-bracketed URL), and the definition may live anywhere in the document. The stated motivation is readability: long URLs (the hobbit/Wikipedia example) clutter prose inline, while references keep the reading text clean — a pattern that maps directly onto wikilink-plus-source-frontmatter style separation used in knowledge wikis.

### 5. HTML escape hatch with hard limits
Inline HTML is permitted (useful for attributes Markdown lacks — image width, text color), but the page warns: support varies (security), block-level HTML elements (`<div>`, `<table>`, `<pre>`, `<p>`) need surrounding blank lines and no indentation, and **Markdown syntax inside block-level HTML tags is not parsed** (`<p>**bold**</p>` won't work).

## Relationship to existing wiki knowledge

## Relationships

- [[src-obsidian-basic-formatting-syntax|Synthesis — Obsidian Basic Formatting Syntax]] — RELATES TO: the Obsidian-flavored subset of the same baseline elements.
- [[src-obsidian-advanced-formatting-syntax|Synthesis — Obsidian Advanced Formatting Syntax]] — RELATES TO: Obsidian's extensions beyond the basic/original-design-document element set.
- [[src-obsidian-callouts-reference|Synthesis — Obsidian Callouts Reference]] — RELATES TO: blockquote extension used throughout this vault's pages.
- [[src-cloudflare-markdown-for-agents-content-negotiation-80-percent-token-reduction-2026-02|Synthesis — Cloudflare Markdown for Agents]] — RELATES TO: the token-economics case for markdown-as-web-format rests on the low-overhead structure documented here.

This vault already maintains Obsidian-flavored syntax pages ([[src-obsidian-basic-formatting-syntax|Obsidian Basic Formatting Syntax]], [[src-obsidian-advanced-formatting-syntax|Obsidian Advanced Formatting Syntax]], [[src-obsidian-callouts-reference|Obsidian Callouts Reference]]); the Markdown Guide complements them as the **baseline standard** against which Obsidian's extensions (callouts, wikilinks, embeds) and CommonMark's additions (fenced code, tables) layer. It is also the "what is markdown and why is it cheap" foundation referenced by [[src-cloudflare-markdown-for-agents-content-negotiation-80-percent-token-reduction-2026-02|Cloudflare Markdown for Agents]] — the ~80% token-reduction argument for serving markdown instead of HTML only makes sense given markdown's explicit, low-overhead structure documented here.

> [!question] Open questions
> The capture covers Basic Syntax only. The companion `extended-syntax-markdown-guide.md` raw capture (tables, fenced blocks, definition lists, strikethrough, heading IDs) exists in `raw/articles/` and is a candidate for a follow-up synthesis (Requires: next research batch).

## Source provenance

- Raw file: `raw/articles/basic-syntax-markdown-guide.md` (captured 2026-04-09, single-line scrape of the full page; read in full before synthesis).
- Original: https://www.markdownguide.org/basic-syntax/ — © 2026 Matt Cone, CC BY-SA 4.0.