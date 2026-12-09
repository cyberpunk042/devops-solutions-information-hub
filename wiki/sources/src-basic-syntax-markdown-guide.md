---
title: "Basic Syntax | Markdown Guide — Official Markdown Syntax Reference"
type: source-synthesis
domain: tools-and-platforms
status: synthesized
confidence: high
maturity: seed
created: 2026-04-09
updated: 2026-12-05
sources:
  - id: src-basic-syntax-markdown-guide
    type: documentation
    url: https://www.markdownguide.org/basic-syntax/
    ingested: 2026-04-09
tags:
  - markdown
  - syntax
  - documentation
  - authoring
  - formatting
  - commonmark
---

# Synthesis — Basic Syntax | Markdown Guide

## Summary

The Markdown Guide's Basic Syntax page documents the original Markdown design document's core elements, which are supported across nearly all Markdown applications with minor variations noted inline. It provides comprehensive coverage of all Markdown syntax elements: headings (6 levels, alternate syntax), paragraphs, line breaks, emphasis (bold/italic), blockquotes (nested, with multiple paragraphs), lists (ordered and unordered with nesting), code (inline, blocks, escaping), horizontal rules, links (standard, reference-style, formatting), images, escaping characters, and HTML embedding. The guide emphasizes compatibility best practices and notes CommonMark alignment where applicable.

> [!info] Source Reference
> | Attribute | Value |
> |-----------|-------|
> | Source | Basic Syntax | Markdown Guide |
> | Type | documentation |
> | URL | https://www.markdownguide.org/basic-syntax/ |
> | Date | Ingested 2026-04-09 |
> | Key claim | Complete reference to original Markdown syntax with compatibility notes and best practices |

## Key Insights

1. **Headings have two syntax forms**: Setext (underlines with `=` or `-`) for levels 1-2, and ATX (`#` prefix) for all six levels. Best practice: always include a space after `#` and add blank lines before/after for compatibility.

2. **Line breaks use trailing whitespace or HTML**: Two or more trailing spaces create a line break (`<br>`), but this is controversial because it's hard to see in editors. The HTML `<br>` tag is the recommended alternative for clarity.

3. **Emphasis uses asterisks over underscores for word-internal emphasis**: `**bold**` and `*italic*` work universally. Underscores (`__bold__`, `_italic_`) are discouraged for middle-of-word emphasis because Markdown applications disagree on how to handle them.

4. **Blockquotes support nesting with `>>`**: Each level of nesting adds another `>` prefix. Blockquotes can contain other Markdown elements including lists, paragraphs, and headings — but require blank lines for compatibility.

5. **Lists support three delimiters**: `-`, `*`, or `+` for unordered; `1.`, `1)` for ordered. Best practice: don't mix delimiters in the same list, and for ordered lists, use periods (not parentheses) for compatibility.

6. **Code blocks require 4-space indent or backticks**: Inline code uses backticks (`` `code` ``). For code containing backticks, use double backticks (`` ``inner`` ``). Fenced code blocks (triple backticks) are mentioned as an alternative to indentation.

7. **Links have reference-style form for readability**: `[text][label]` with `[label]: URL "optional title"` defined elsewhere in the document. This keeps inline text clean while keeping URL information separate.

8. **Images use exclamation mark syntax**: `![alt](path "title")`. To make an image clickable, wrap it in brackets: `[![alt](path)](link)`.

9. **HTML embedding is widely supported but security-limited**: Most Markdown applications allow raw HTML tags, but security restrictions may apply. Block-level HTML elements (`<div>`, `<table>`, `<pre>`, `<p>`) need blank lines around them, and Markdown syntax cannot be used inside block-level HTML.

10. **Character escaping uses backslash**: `\*`, `` \` ``, `\_`, `\{`, `\}`, `\[`, `\]`, `\<`, `\>`, `\(`, `\)`, `\#`, `\+`, `\-`, `\.` `\!`, `\|` produce literal characters instead of formatting.

## Deep Analysis

### Heading Syntax Comparison

| Syntax | Level | Markdown | HTML | Notes |
|--------|-------|----------|------|-------|
| ATX | 1-6 | `# Heading` | `<h1>` | All levels supported |
| ATX | 1-6 | `## Heading` | `<h2>` | All levels supported |
| Setext | 1 | `Heading\n===` | `<h1>` | Only level 1 |
| Setext | 2 | `Heading\n---` | `<h2>` | Only level 2 |

### List Nesting Rules

- **Unordered in ordered**: Indent 4 spaces or 1 tab
- **Ordered in unordered**: Indent 4 spaces or 1 tab
- **Mixed nesting**: Same indent rule applies regardless of list types

### Link URL Encoding Best Practices

The guide recommends URL encoding special characters:
- Spaces → `%20`
- Parentheses → `%28` and `%29`

Alternative: Use HTML `<a>` tag when URL encoding is impractical.

### Code Block Options Comparison

| Format | Indent | Fenced | Use Case |
|--------|--------|--------|----------|
| Standard | 4 spaces | No | Simple code blocks |
| Tab | 1 tab | No | Alternative to spaces |
| Fenced | None | Yes (```) | Code blocks without indenting |

### HTML Tag Limitations

- **Block-level**: `<div>`, `<table>`, `<pre>`, `<p>` need blank lines
- **Inline**: No special requirements
- **Markdown inside block HTML**: Not supported — `*italic*` inside `<p>*italic*</p>` renders literally

### Backtick Escaping Hierarchy

For code containing backticks:
- Single backticks: `` `code` ``
- Double backticks: `` ``code with `backticks` `` ``
- Triple backticks: Fenced code blocks preferred for multiple backticks

## Open Questions

- How do different Markdown processors handle the edge case of a single underscore in middle-of-word emphasis (e.g., `a_cat_meow` vs `A*cat*meow`)?
- Are there any Markdown applications that support the backslash line-break syntax (`\` at end of line) that are not CommonMark-compliant?
- What is the actual behavior when mixing different list delimiters in the same list (e.g., `- First` then `+ Second`) — do applications normalize or preserve?

## Relationships

- RELATES TO: [[obsidian-basic-formatting-syntax|Source — Obsidian Basic Formatting Syntax]]
- RELATES TO: [[obsidian-advanced-formatting-syntax|Source — Obsidian Advanced Formatting Syntax]]
- RELATES TO: [[obsidian-callouts-reference|Source — Obsidian Callouts Reference]]

## Backlinks

[[Source — Obsidian Basic Formatting Syntax]]
[[Source — Obsidian Advanced Formatting Syntax]]
[[Source — Obsidian Callouts Reference]]
