---
title: "Synthesis — Markdown Guide Extended Syntax: The Non-Portable Extension Layer and Its Availability Rules (Tables · Fenced Code · Footnotes · Heading IDs)"
aliases:
  - "Synthesis — Markdown Guide extended syntax"
  - "Markdown extended syntax reference"
type: source-synthesis
domain: tools-and-platforms
status: synthesized
confidence: high
maturity: seed
layer: 1
created: 2026-12-19
updated: 2026-12-19
sources:
  - id: src-markdownguide-extended-syntax
    type: article
    url: https://www.markdownguide.org/extended-syntax/
    file: raw/articles/extended-syntax-markdown-guide.md
    title: "Extended Syntax | Markdown Guide"
    ingested: 2026-04-09
    description: "Full capture of markdownguide.org's Extended Syntax reference (Matt Cone project, CC BY-SA 4.0): every element added to Markdown BEYOND the original design document — tables, fenced code blocks, syntax highlighting, footnotes, heading IDs, definition lists, strikethrough, task lists, emoji, highlight, subscript/superscript, and automatic URL linking — each presented with its Markdown source and the explicit availability caveat that support varies by processor/extension."
tags:
  - markdown
  - markdown-guide
  - extended-syntax
  - tables
  - fenced-code-blocks
  - footnotes
  - heading-ids
  - definition-lists
  - task-lists
  - portability
  - cross-processor-compatibility
  - reference
  - documentation-standards
  - source-synthesis
relationships:
  - verb: RELATES TO
    targets:
      - "[[src-markdownguide-basic-syntax|Synthesis — Markdown Guide Basic Syntax]]"
      - "[[src-obsidian-advanced-formatting-syntax|Synthesis — Obsidian Advanced Formatting Syntax]]"
      - "[[src-obsidian-callouts-reference|Synthesis — Obsidian Callouts Reference]]"
      - "[[src-remarkjs-remark|Synthesis — remarkjs/remark]]"
      - "[[src-wiki-design-syntax-research|Wiki Design — Markdown + Obsidian + Remark Syntax Research]]"
      - "[[src-cloudflare-markdown-for-agents-content-negotiation-80-percent-token-reduction-2026-02|Synthesis — Cloudflare Markdown for Agents]]"
---

> [!info] Source reference card
>
> | Field | Value |
> |---|---|
> | **Source type** | Reference documentation (markdownguide.org) |
> | **URL** | https://www.markdownguide.org/extended-syntax/ |
> | **Captured** | 2026-04-09 (`raw/articles/extended-syntax-markdown-guide.md`) |
> | **Author/Project** | Matt Cone — "The Markdown Guide" (CC BY-SA 4.0) |
> | **Scope** | Elements added BEYOND the original Markdown design document |
> | **Companion page** | [[src-markdownguide-basic-syntax\|Markdown Guide Basic Syntax]] (the baseline) |

## Summary

This source is the complete "Extended Syntax" reference from The Markdown Guide — the companion to the Basic Syntax page and the element set that the Basic Syntax page explicitly defers here ("fenced blocks deferred to Extended Syntax"). Its organizing claim is the inverse of the basic-syntax page's: where basic syntax is **near-universal** (with minor documented variations), extended syntax is **explicitly non-portable** — the page opens with an "Availability" section warning that "not all Markdown applications support extended syntax elements" and that you must check whether your application's lightweight markup language supports what you want, or whether your processor can enable it via an extension. The extensions documented are: **tables** (pipe-and-hyphen rows, per-column alignment via colons, formatting limits inside cells, pipe-escaping with `&#124;`), **fenced code blocks** (three backticks or tildes, replacing four-space indentation), **syntax highlighting** (a language tag after the opening fence), **footnotes** (`[^1]` references with `[^1]: text` definitions, identifiers without spaces, output numbered sequentially, multi-paragraph indented footnote bodies), **heading IDs** (`### Heading {#custom-id}` plus anchor links via `#custom-id`), **definition lists** (term line + `: definition` lines, mapping to `<dl>/<dt>/<dd>`), **strikethrough** (`~~`), **task lists** (`- [ ]` / `- [x]`), **emoji** (copy-paste or `:shortcode:` — shortcodes vary by application), **highlight** (`==`, uncommon, or `<mark>`), **subscript** (`~`, conflicting with single-tilde strikethrough in some processors, or `<sub>`), **superscript** (`^`, or `<sup>`), and **automatic URL linking** (bare URLs become links; suppress by wrapping in backticks). The page also names the ecosystem layer that carries these extensions: five lightweight markup languages that are Markdown supersets (CommonMark, GitHub Flavored Markdown, Markdown Extra, MultiMarkdown, R Markdown) and "dozens" of Markdown processors that accept extensions.

## Key Insights

### 1. The page's real subject is the portability cliff
Basic syntax and extended syntax are two different reliability classes, and the source draws that line explicitly. Every extended element carries an availability caveat ("some Markdown processors allow…", "depending on your Markdown processor", "this isn't common"). The practical rule it encodes: **an extended element is safe only in a pinned renderer, never in portable prose**. This is the failure-mode complement to the Basic Syntax page's compatibility rules — where basic syntax asks "which spelling behaves identically everywhere," extended syntax asks "does my target renderer support this element at all."

### 2. Extensions arrive via markup-language supersets, not Markdown itself
The page enumerates the concrete carriers of extended syntax: **CommonMark**, **GitHub Flavored Markdown (GFM)**, **Markdown Extra**, **MultiMarkdown**, and **R Markdown**. Each bundles a different subset (GFM's tables/strikethrough/task lists vs. Markdown Extra's definition lists/footnotes/heading IDs historically). This means "extended syntax support" is really a question about which superset (or which processor extension set) a renderer implements — the same axis this wiki's own renderer question lives on (Obsidian-flavored vs. CommonMark vs. remark, per [[src-wiki-design-syntax-research|Wiki Design Syntax Research]]).

### 3. Documented element-by-element rules (the portable subset of the non-portable layer)
Several elements have quirks that are worth pinning as rules, because they are exactly where generators and validators break:

> [!tip] Extended-element compatibility rules distilled
> - **Tables**: use three or more hyphens per column and pipes between columns, plus a pipe on either end of the row for compatibility; cell widths may vary without changing output; alignment is controlled by `:---` (left), `:---:` (center), `---:` (right); cells support links, inline code, and emphasis but NOT headings, blockquotes, lists, horizontal rules, images, or most HTML tags (line breaks and lists inside cells require HTML `<br>`/`<ul>` escape hatches); a literal pipe inside a cell must be written `&#124;`.
> - **Fenced code blocks**: three backticks (or tildes) before and after; no indentation of content; the language tag after the opening fence enables syntax highlighting where supported.
> - **Footnotes**: reference `[^id]`, definition `[^id]: text` anywhere in the document except inside lists/blockquotes/tables; identifiers cannot contain spaces or tabs; output numbering is sequential regardless of identifier; multi-paragraph footnote bodies are included by indenting their paragraphs; inline code inside a footnote uses single backticks.
> - **Heading IDs**: `### My Great Heading {#custom-id}` — support varies; some processors add IDs automatically. Anchor links are `[text](#custom-id)` in-file, or the full URL plus `#custom-id` from other sites.
> - **Definition lists**: term on its own line, then `: definition` on the next line; a term may carry multiple definitions (repeated `:` lines); renders to `<dl>/<dt>/<dd>`.
> - **Strikethrough vs. subscript vs. highlight**: `~~word~~` strikethrough; `==word==` highlight (uncommon; `<mark>` alternative); `~word~` subscript — and the page explicitly warns that some processors interpret a single tilde as strikethrough instead, so test before using; `<sub>`/`<sup>` HTML fallbacks exist for subscript/superscript.
> - **Task lists**: `- [ ]` unchecked, `- [x]` checked; rendered as checkboxes only in supporting applications.
> - **Emoji**: `:shortcode:` support varies by application (the shortcode list itself is application-specific); pasted literal emoji are more portable if the export pipeline is UTF-8 (the page flags UTF-8 encoding for static-site-generator HTML).
> - **Automatic URL linking**: bare `http://…` becomes a link in many processors; the documented deactivation trick is to wrap the URL in backticks (code spans).

### 4. The tilde collision is a live cross-page inconsistency
The single-tilde ambiguity (`~sub~` vs. some processors' strikethrough) is the source's own worked example of why extended syntax is renderer-pinned. It is the same class of trap the Basic Syntax page documents for intra-word underscores and `1)` list delimiters — and it maps onto this vault's own conventions, where Obsidian uses `==highlight==` (extended-layer syntax) as a first-class feature ([[src-obsidian-advanced-formatting-syntax|Obsidian Advanced Formatting Syntax]]).

### 5. Extended syntax is the substrate this wiki already depends on
This vault's pages are written in the extended layer, not the basic layer: pipe tables, fenced code blocks, footnotes-as-callouts aside, `[[wikilinks]]`, and `- [ ]`-style task lists all require GFM/Markdown-Extra/Obsidian-style support. The source's availability warning is therefore a direct input to any "will this page render elsewhere" question — and to the Cloudflare Markdown-for-Agents argument ([[src-cloudflare-markdown-for-agents-content-negotiation-80-percent-token-reduction-2026-02|Cloudflare Markdown for Agents]]), where the served markdown must be interpreted by a specific agent-side renderer, not by "Markdown" in the abstract.

## Relationship to existing wiki knowledge

## Relationships

- [[src-markdownguide-basic-syntax|Synthesis — Markdown Guide Basic Syntax]] — COMPLEMENTS: the baseline/original-design-document element set; the Basic page defers fenced blocks, tables, footnotes, and heading IDs to this page. Together they form the two-tier portability model (universal vs. pinned) this wiki's rendering decisions rest on.
- [[src-obsidian-advanced-formatting-syntax|Synthesis — Obsidian Advanced Formatting Syntax]] — RELATES TO: Obsidian's highlight (`==`) and other extensions are concrete instances of the non-portable extended layer documented here; Obsidian picks a superset and pins it.
- [[src-obsidian-callouts-reference|Synthesis — Obsidian Callouts Reference]] — RELATES TO: callouts are an even more renderer-pinned block extension than any element on this page — the same availability logic taken further.
- [[src-remarkjs-remark|Synthesis — remarkjs/remark]] — RELATES TO: remark's directive/plugin system is the mechanism by which a processor implements the extensions this page enumerates (containers, admonitions, GFM presets).
- [[src-wiki-design-syntax-research|Wiki Design — Markdown + Obsidian + Remark Syntax Research]] — RELATES TO: this vault's three-layer syntax research (Standard / Obsidian / Remark) already treats extended elements as layer-specific; this page is the canonical per-element reference behind that layering.
- [[src-cloudflare-markdown-for-agents-content-negotiation-80-percent-token-reduction-2026-02|Synthesis — Cloudflare Markdown for Agents]] — RELATES TO: the ~80%-token-reduction case for serving markdown as web content assumes a renderer that interprets extended syntax; the availability rules here bound what such a pipeline may rely on.

## Source provenance

- Raw file: `raw/articles/extended-syntax-markdown-guide.md` (captured 2026-04-09, single-line scrape of the full page; read in full before synthesis).
- Original: https://www.markdownguide.org/extended-syntax/ — © 2026 Matt Cone, CC BY-SA 4.0.
- Closes the follow-up question raised by [[src-markdownguide-basic-syntax|the Basic Syntax synthesis]] ("the companion `extended-syntax-markdown-guide.md` raw capture … is a candidate for a follow-up synthesis").