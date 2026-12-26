---
title: "Synthesis — Markdown Guide: Basic Syntax"
aliases:
  - "Synthesis — markdown-guide-basic-syntax"
  - "Markdown Basic Syntax Reference"
type: source-synthesis
layer: 1
maturity: seed
domain: tools-and-platforms
status: synthesized
confidence: high
created: 2026-12-25
updated: 2026-12-25
sources:
  - id: markdownguide-basic-syntax
    type: documentation
    url: https://www.markdownguide.org/basic-syntax/
    file: raw/articles/basic-syntax-markdown-guide.md
    title: "Basic Syntax | Markdown Guide"
    ingested: 2026-04-09
tags:
  - markdown
  - syntax-reference
  - formatting
  - portability
  - markdown-guide
  - lightweight-markup
  - documentation
relationships:
  - verb: complements
    targets:
      - Synthesis — Markdown Guide Extended Syntax
  - verb: relates-to
    targets:
      - Obsidian Basic Formatting Syntax
      - Obsidian Knowledge Vault
---

## Summary

The Markdown Guide's Basic Syntax page documents the elements from the **original Markdown design document** — the subset that nearly all Markdown applications support. It covers headings (ATX `#` and Setext `=`/`-` underlines), paragraphs, line breaks, emphasis (bold, italic, bold+italic), blockquotes (multi-paragraph, nested, containing other elements), ordered/unordered lists (nesting, multi-element list items), inline code and code blocks, horizontal rules, links (inline, titles, reference-style, angle-bracket URLs), images, backslash character escaping, and inline HTML. Its recurring theme is **portability**: for nearly every element it gives a "Best Practices" do/don't pair driven by processor disagreement — always use asterisks (not underscores) for mid-word emphasis, always put a space between `#` and heading text, never mix list delimiters in one list, use periods (not parentheses) for ordered-list delimiters, URL-encode spaces (`%20`) and parentheses (`%28`/`%29`) in link URLs, and surround block-level elements (headings, blockquotes, horizontal rules, HTML) with blank lines.

## Reference Card

> [!info] What this is
>
> | Attribute | Value |
> |-----------|-------|
> | Title | Basic Syntax | Markdown Guide |
> | Publisher | markdownguide.org (Matt Cone project, CC BY-SA 4.0) |
> | URL | https://www.markdownguide.org/basic-syntax/ |
> | Scope | Elements from the original Markdown design document |
> | Raw capture | `raw/articles/basic-syntax-markdown-guide.md` (ingested 2026-04-09) |
> | Companion | Extended Syntax page → separate synthesis in this vault |

### Elements documented (original design document)

- **Headings** — `#` through `######` (levels 1–6); alternate Setext syntax (`===` for h1, `---` for h2). Best practice: space between `#` and text; blank lines before and after.
- **Paragraphs** — separated by a blank line. Best practice: never indent paragraphs with spaces/tabs; keep lines left-aligned.
- **Line breaks** — two-or-more trailing spaces, or the `<br>` HTML tag. The page flags trailing whitespace as controversial and the backslash (CommonMark) and bare-return options as not universally supported.
- **Emphasis** — `**bold**`/`__bold__`, `*italic*`/`_italic_`, `***bold+italic***`. Best practice: use **asterisks only** for emphasis in the middle of a word — processors disagree on mid-word underscores.
- **Blockquotes** — `>` prefix; `>` on blank lines for multiple paragraphs; `>>` for nesting; can contain headings, lists, emphasis. Best practice: blank lines before/after.
- **Ordered lists** — `1.` style numbers (numbers need not be sequential; list should start at 1). Best practice: periods only — parenthesis delimiters (`1)`) are CommonMark-only.
- **Unordered lists** — `-`, `*`, or `+` markers. Best practice: never mix delimiters within one list. Escape a leading number-period with a backslash (`1968\.`) to avoid turning the item into an ordered list.
- **Elements inside lists** — indent the added element four spaces or one tab (paragraphs, blockquotes); code blocks and images inside list items need eight spaces / two tabs to stay nested. Lists nest in the other type and vice versa.
- **Inline code** — single backticks; escape contained backticks with double backticks. **Code blocks** — four-space or one-tab indent (basic syntax only; fenced blocks are extended syntax).
- **Horizontal rules** — three or more `*`, `-`, or `_` on their own line. Best practice: blank lines around them (otherwise adjacent text turns them into a Setext heading).
- **Links** — `[text](url)`; optional `"title"` tooltip; bare URLs/emails in angle brackets; formatting via asterisks/backticks around the link syntax. **Reference-style links** — split into an inline two-bracket label part (`[hobbit-hole][1]`) and a stored definition part (`[1]: <url> "title"`) that can live anywhere in the document.
- **Images** — `![alt](path "title")`; linkable images by wrapping image syntax in brackets.
- **Escaping** — backslash escapes `\` `` ` `` `*` `_` `{}` `[]` `<>` `()` `#` `+` `-` `.` `!` `|`.
- **HTML** — inline HTML allowed (e.g., for color, image sizing); best practices: blank lines around block-level HTML, don't indent HTML tags, and no Markdown syntax inside block-level HTML tags.

## Key Insights

> [!tip] Portability is the organizing principle
> The page repeatedly resolves to the same rule: when processors disagree, prefer the **most widely supported variant** — asterisks over underscores for mid-word emphasis, periods over parentheses for ordered lists, one delimiter style per list, angle brackets or `%20` encoding in URLs, and blank lines around every block-level construct. This makes the page a de facto compatibility checklist for authoring Markdown that renders identically across Obsidian, GitHub, and static-site generators.

> [!warning] Trailing-whitespace line breaks are fragile
> Two-space line breaks are invisible in editors and easily stripped by linters/editors; the page recommends `<br>` (when HTML is allowed) and explicitly does NOT recommend backslash or bare-return line breaks for compatibility reasons.

> [!tip] Four-space / eight-space nesting rules cause silent failures
> Extra elements in lists must be indented four spaces (one tab) — code blocks and images inside list items, eight spaces (two tabs). The page calls out "double check that you've indented" as the first troubleshooting step; this is the most common source of broken list rendering in practice.

## Notable Constraints and Disagreements

> [!abstract] Processor-disagreement ledger (as documented by the page)
>
> | Topic | Disagreement | Recommended safe form |
> |-------|--------------|----------------------|
> | Heading spacing | Missing space after `#` | Always `# Heading` |
> | Mid-word emphasis | Underscore handling varies | Asterisks only: `Love**is**bold` |
> | Ordered-list delimiter | `1)` CommonMark-only | Periods only: `1. item` |
> | Unordered delimiters | Mixing `-`/`*`/`+` in one list | Pick one, stick with it |
> | Line breaks | Backslash/bare-return unsupported | Two trailing spaces or `<br>` |
> | Spaces in URLs | Unencoded spaces break links | `%20` (or `<a>` tag) |
> | Parentheses in URLs | Break link parsing | `%28` / `%29` (or `<a>` tag) |
> | Block elements | No blank lines → wrong render | Blank line before/after |

## Relationships

- COMPLEMENTS: [[src-markdown-guide-extended-syntax|Synthesis — Markdown Guide Extended Syntax]] (the extended page builds on exactly these elements)
- RELATES TO: [[src-obsidian-basic-formatting-syntax|Synthesis — Obsidian Basic Formatting Syntax]] (Obsidian's baseline plus OFM-specific behaviors)
- RELATES TO: [[obsidian-knowledge-vault|Obsidian Knowledge Vault]] (this vault's pages are authored in this syntax)

## Source

- Raw capture: `raw/articles/basic-syntax-markdown-guide.md` (source page https://www.markdownguide.org/basic-syntax/, ingested 2026-04-09, 8 lines — single-paragraph scrape of the full page text)

## Backlinks

[[Synthesis — Markdown Guide Extended Syntax]]
[[src-obsidian-basic-formatting-syntax|Synthesis — Obsidian Basic Formatting Syntax]]
[[obsidian-knowledge-vault|Obsidian Knowledge Vault]]
