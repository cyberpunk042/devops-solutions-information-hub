---
title: "Synthesis — Wiki Design: Markdown + Obsidian + Remark Syntax Research"
type: source-synthesis
domain: cross-domain
status: synthesized
confidence: high
maturity: seed
layer: 1
created: 2026-12-03
updated: 2026-12-03
sources:
  - id: wiki-design-syntax-research
    type: article
    url: https://github.com/obsidianmd/obsidian-md
    file: raw/articles/wiki-design-syntax-research.md
    description: "Comprehensive research compiling standard Markdown, Obsidian Flavored Markdown (OFM), and Remark ecosystem syntax. Covers three layers of syntax evolution with compatibility matrix and additional Obsidian features like callouts, wikilinks, and CSS snippet customization."
    author: Compiled by research assistant
    published: 2026-04-09
    ingested: 2026-04-09
tags:
  - markdown
  - obsidian
  - remark
  - syntax
  - wiki-design
  - documentation
  - cross-domain
  - source-synthesis
---

# Synthesis — Wiki Design: Markdown + Obsidian + Remark Syntax Research

## Summary

This research compiles **three layers of markdown syntax evolution**—Standard Markdown (universal), Obsidian-Specific (Obsidian Flavored Markdown), and Remark/Advanced Ecosystem—into a practical reference for wiki authoring. It documents 14 Obsidian callout types, wikilinks, block references, Dataview inline fields, Canvas files, and the distinction between Obsidian callouts (`> [!type]`) and Remark directives (`:::type`), with a compatibility matrix showing feature coverage across Standard MD, GFM, Obsidian, and Remark. The research was compiled on 2026-04-09 from obsidian.md/help, markdownguide.org, and remarkjs.org.

## Key Insights

### 1. Three-Layer Syntax Architecture

Markdown syntax has evolved across three layers:
- **Layer 1 (Standard)** — Universal markdown (bold, italic, headings, lists, tables, code blocks) that works everywhere
- **Layer 2 (Obsidian)** — Obsidian Flavored Markdown (OFM) additions: wikilinks (`[[Page]]`), callouts (`> [!type]`), block references (`^block-id`), Dataview fields (`Key:: Value`), CSS snippets
- **Layer 3 (Remark)** — Ecosystem-specific syntax for Docusaurus/web rendering: container/leaf/text directives (`:::name[label]{attrs}`), MDX/JSX embedding

This layered model clarifies why some syntax works in Obsidian but not in web contexts—and vice versa.

### 2. Callouts Are Obsidian's Primary Styling Mechanism

Obsidian has **14 built-in callout types** (note, abstract/info, tip/success, warning/failure/danger, bug/example, quote) with optional custom titles and expand/collapse behavior via `+`/`-`. Callouts nest with additional `>` levels and support full markdown inside. Custom callouts are defined via CSS snippets targeting `data-callout="..."`.

**Critical distinction**: Callouts (`> [!type]`) are blockquote-based and Obsidian-native. For web rendering (e.g., Docusaurus), the equivalent is Remark directives (`:::tip`).

### 3. Wikilinks Enable Networked Knowledge Architecture

Obsidian's `[[Page Name]]` syntax is the core mechanism for building a web of linked knowledge:
- Aliased links: `[[Page Name|Display Text]]`
- Headings: `[[Page Name#Heading]]`
- Blocks: `[[Page Name#^block-id]]`
- Embeds: `![[Page Name]]` or `![[Image.png|640]]` (width control)

Block references (`^block-id`) make any paragraph linkable, enabling precise citation.

### 4. Dataview Enables Queryable Knowledge

When the Dataview plugin is installed:
- Inline fields: `Key:: Value` anywhere in text
- Queries: ```dataview ... ``` code blocks
- Generate tables, lists, task views from frontmatter

This transforms static notes into a queryable database.

### 5. CSS Snippets Provide Per-Page and Per-Type Styling

CSS snippets in `.obsidian/snippets/` can define:
- Custom callout colors and icons (using Lucide)
- Per-page styling via `cssclasses: [model-page]` in frontmatter
- Table, heading, tag, and graph-view customization

This enables consistent visual taxonomy across a wiki.

## Source Reference

> [!info] Source card
>
> | Field | Value |
> |-------|-------|
> | **Title** | Wiki Design — Markdown + Obsidian + Remark Syntax Research |
> | **Compiled** | 2026-04-09 |
> | **Sources** | obsidian.md/help, markdownguide.org, github.com/remarkjs/remark |
> | **Type** | Syntax reference, research compilation |
> | **Ingested** | 2026-04-09 |

## Layer 1: Standard Markdown (Universal)

### Text Formatting

| Syntax | Output |
|--------|--------|
| `**text**` or `__text__` | **Bold** |
| `*text*` or `_text_` | *Italic* |
| `***text***` | ***Bold+Italic*** |
| `~~text~~` | ~~Strikethrough~~ |
| `` `code` `` | `Inline code` |
| `\*` | Literal `*` (escape) |

### Structure

- Headings: `#` through `######`
- Paragraphs: blank line between
- Line breaks: two spaces + Enter, or `<br>`
- Horizontal rules: `---`, `***`, `___`
- Blockquotes: `> text` (nested: `>> text`)

### Lists

- Unordered: `- `, `* `, `+ ` (don't mix)
- Ordered: `1. `, `2. ` (start with 1)
- Task lists: `- [ ]` unchecked, `- [x]` checked
- Nesting: indent with Tab

### Code

- Inline: single backticks
- Blocks: triple backticks with language (` ```python `)
- Nested: outer uses more backticks than inner

### Links + Images

- Links: `[text](URL "title")`
- Reference links: `[text][label]` + `[label]: URL`
- Images: `![alt](URL "title")`
- Auto-link: `<https://example.com>`

### Tables

- Pipes and hyphens: `| Head | Head |` / `| --- | --- |`
- Alignment: `:--` left, `:--:` center, `--:` right
- Formatting inside cells: links, bold, italic, code — yes. Headings, lists — no.

### Extended Syntax

- Footnotes: `[^1]` inline + `[^1]: text` reference
- Heading IDs: `### Heading {#custom-id}`
- Definition lists: `term: definition`
- Highlight: `==text==` (not universal)
- Subscript: `H~2~O` / Superscript: `X^2^`
- Emoji: `:shortcode:` or paste directly

## Layer 2: Obsidian-Specific (Obsidian Flavored Markdown)

### Wikilinks

| Syntax | Description |
|--------|-------------|
| `[[Page Name]]` | Internal link |
| `[[Page Name\|Display Text]]` | Aliased link |
| `[[Page Name#Heading]]` | Link to heading |
| `[[Page Name#^block-id]]` | Link to block |
| `![[Page Name]]` | Embed entire page |
| `![[Image.png\|640]]` | Embed image with width |

### Highlights

- `==highlighted text==` — renders with yellow background

### Comments

- `%% hidden text %%` — visible in edit mode only, invisible in reading view

### Callouts (14 Built-in Types)

| Type | Aliases | Color | Icon | Use Case |
|------|---------|-------|------|----------|
| `note` | — | Gray | Pencil | General notes |
| `abstract` | summary, tldr | Teal | Clipboard | TL;DR, summary boxes |
| `info` | — | Blue | Info circle | Informational notes |
| `todo` | — | Blue | Checkbox | Tasks |
| `tip` | hint, important | Cyan | Flame | Best practices |
| `success` | check, done | Green | Check | Validated approaches |
| `question` | help, faq | Yellow | Question circle | Open questions |
| `warning` | caution, attention | Orange | Alert triangle | Caution, gotchas |
| `failure` | fail, missing | Red | X | Failures |
| `danger` | error | Red | Zap | Critical errors |
| `bug` | — | Red | Bug | Bugs, failures |
| `example` | — | Purple | List | Examples, proof |
| `quote` | cite | Gray | Quote | Quotes |

**Syntax**:
```
> [!type] Optional Custom Title
> Content here. Supports **all markdown** inside.
```

**Foldable**:
- `[!type]+` Expanded by default
- `[!type]-` Collapsed by default

### Math/LaTeX

- Inline: `$E = mc^2$`
- Block: `$$` on own lines wrapping expression

### Mermaid Diagrams

- Flow charts, sequence diagrams, timelines, mind maps
- Code block with `mermaid` language
- Internal links via `internal-link` class on nodes

### Inline Footnotes

- `^[inline footnote text]` — reading view only

## Layer 3: Remark / Advanced Ecosystem

### remark-directive Syntax

Three directive types:
- **Container**: `:::name[label]{attrs}` + content + `:::`
- **Leaf**: `::name[label]{attrs}`
- **Text**: `:name[label]{attrs}`

**Example tabs**:
```
:::tabs
::tab[Tab 1]
Content for tab 1
::tab[Tab 2]
Content for tab 2
:::
```

### remark-gfm

GitHub Flavored Markdown: tables, strikethrough, task lists, autolinks.

### remark-frontmatter

YAML/TOML frontmatter parsing.

### remark-toc

Auto-generate table of contents from headings.

### MDX

Markdown + JSX — embed React components directly in markdown.
Not directly relevant to Obsidian but relevant if wiki content needs to render in web contexts.

## Compatibility Matrix

| Feature | Standard MD | GFM | Obsidian | Remark |
|---------|-------------|-----|----------|--------|
| Bold/italic | ✓ | ✓ | ✓ | ✓ |
| Tables | ✗ | ✓ | ✓ | plugin |
| Task lists | ✗ | ✓ | ✓ | plugin |
| Strikethrough | ✗ | ✓ | ✓ | plugin |
| Highlight | ✗ | ✗ | ✓ | plugin |
| Callouts | ✗ | ✗ | ✓ | plugin |
| Wikilinks | ✗ | ✗ | ✓ | plugin |
| Math/LaTeX | ✗ | ✗ | ✓ | plugin |
| Mermaid | ✗ | ✓ | ✓ | plugin |
| Footnotes | ✗ | ✗ | ✓ | plugin |
| Comments | ✗ | ✗ | ✓ | ✗ |
| Embeds | ✗ | ✗ | ✓ | ✗ |
| Directives (:::) | ✗ | ✗ | ✗ | plugin |
| MDX/JSX | ✗ | ✗ | ✗ | plugin |

## Additional Findings (Second Research Pass)

### Obsidian Properties (Special Frontmatter)

- `tags: [list]` — searchable tags (MUST be plural, list format since Obsidian 1.9)
- `aliases: [list]` — alternative names for the page
- `cssclasses: [list]` — CSS classes applied to the page. Enables per-page-type styling via CSS snippets.

### Tags with Hierarchy

- `#tag/subtag` — hierarchical tags for organization
- Searchable via Obsidian search and Dataview

### Block References

- `^block-id` at end of any paragraph — makes it linkable
- `[[Page#^block-id]]` — link to specific block
- `![[Page#^block-id]]` — embed specific block

### Dataview (if Installed)

- Inline fields: `Key:: Value` anywhere in text
- Queries: ```dataview ... ``` code blocks
- Can generate tables, lists, task views from frontmatter

### Canvas (Obsidian-Native)

- `.canvas` files — infinite canvas with cards
- Cards can contain markdown, links to notes, embeds
- JSON format — can be generated programmatically

### CSS Snippets Path

`.obsidian/snippets/` — any `.css` file here is loaded by Obsidian.
Can define:
- Custom callout types with colors and Lucide icons
- Per-page styling via cssclasses
- Table styling, heading styling, tag colors
- Graph view customization

## Open Questions

- How does the callout-to-directive translation work when exporting Obsidian content to web contexts like Docusaurus? Is there a toolchain for this?
- Are there plugin conflicts between Dataview and other Obsidian features that users should be aware of?
- What is the recommended strategy for documenting syntax that exists in multiple layers (e.g., tables) to avoid confusion for readers using different tools?

## Relationships

- **SOURCES** [[llm-wiki-pattern]] — The LLM Wiki pattern uses Obsidian syntax and callouts for structured documentation
- **ENABLES** [[wiki-ingestion-pipeline]] — Syntax understanding is foundational for automated wiki page generation
- **ENABLES** [[lightrag]] — Obsidian wikilinks form the basis of the knowledge graph
- **RELATED** [[wiki-backlog-pattern]] — Syntax research informs the backlog prioritization criteria
- **RELATED** [[wiki-knowledge-graph]] — Block references and wikilinks enable graph construction

## Key Takeaways

1. **Three-layer model** — Standard Markdown (universal), Obsidian Flavored Markdown (local), Remark/Docusaurus (web) — know which layer you're writing for
2. **Callouts are Obsidian's primary styling** — 14 types for semantic document structuring; custom via CSS snippets
3. **Wikilinks enable networked knowledge** — `[[Page#^block-id]]` provides precise citation at paragraph level
4. **Dataview transforms notes to database** — `Key:: Value` inline fields + queries enable dynamic views
5. **CSS snippets provide per-page styling** — `.obsidian/snippets/` + `cssclasses:` enable consistent visual taxonomy
6. **Callouts ≠ Directives** — Obsidian callouts (`> [!type]`) work locally; Remark directives (`:::type`) work on the web; they achieve similar visual results with different syntax

## Implementation Guidance

### For Obsidian Users

- Use callouts (`> [!type]`) for all structured content (warnings, tips, examples)
- Link with `[[Page#^block-id]]` to cite specific paragraphs
- Install Dataview for queryable knowledge bases
- Define custom callouts in `.obsidian/snippets/` for project-specific semantics

### For Web Export (Docusaurus, etc.)

- Translate callouts to Remark directives (`:::tip`, `:::warning`)
- Replace `[[Page]]` with standard markdown links `[text](URL)`
- Replace `^block-id` block references with section anchors
- Use MDX for React component embedding if needed

### For Wiki Architecture

- Establish a callout usage policy (which types for which content)
- Standardize block reference naming (`^section-subsection`)
- Document frontmatter requirements (`tags`, `aliases`, `cssclasses`)
- Create CSS snippet patterns for common page types (models, decisions, lessons)

## Backlinks

- [[llm-wiki-pattern]] — LLM Wiki pattern uses Obsidian syntax and callouts for structured documentation
- [[wiki-ingestion-pipeline]] — Syntax understanding is foundational for automated wiki page generation
- [[lightrag]] — Obsidian wikilinks form the basis of the knowledge graph
- [[wiki-backlog-pattern]] — Syntax research informs the backlog prioritization criteria
- [[wiki-knowledge-graph]] — Block references and wikilinks enable graph construction

## References

- Original research compiled: 2026-04-09
- Sources: obsidian.md/help, markdownguide.org, github.com/remarkjs/remark
