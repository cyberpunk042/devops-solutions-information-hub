---
title: Wiki Design — Markdown + Obsidian + Remark Syntax Research
type: source-synthesis
domain: knowledge-systems
status: draft
confidence: high
created: 2026-12-18
updated: 2026-12-18
sources:
  - id: wiki-design-syntax-research
    type: article
    url: https://obsidian.md/help
    file: raw/articles/wiki-design-syntax-research.md
    title: "Wiki Design — Markdown + Obsidian + Remark Syntax Research"
    compiled: 2026-04-09
    ingested: 2026-12-18
tags:
  - wiki-design
  - markdown
  - obsidian
  - remark
  - syntax-reference
relationships:
  - verb: enables
    targets:
      - Second Brain Architecture
      - Obsidian Knowledge Vault
  - verb: relates to
    targets:
      - Obsidian Skills Ecosystem
      - Design.md Pattern
---

## Summary

A comprehensive research synthesis covering three layers of markdown-based wiki syntax: Standard Markdown (universal), Obsidian-Specific (Obsidian Flavored Markdown), and Remark/Advanced Ecosystem. This page documents the syntax, features, and compatibility matrix across these systems, with practical guidance for building and maintaining knowledge bases.

## Key Insights

### Layer 1: Standard Markdown (Universal)

Standard Markdown provides the foundation with support for:
- **Text formatting**: bold, italic, bold+italic, strikethrough, inline code
- **Structure**: headings, paragraphs, line breaks, horizontal rules, blockquotes
- **Lists**: unordered (-, *, +), ordered (1., 2.), task lists (- [ ], - [x])
- **Code**: inline (backticks) and blocks (triple backticks with language)
- **Links + Images**: inline links, reference links, images, auto-links
- **Tables**: pipe and hyphen syntax with alignment control
- **Extended features**: footnotes, heading IDs, definition lists, subscript/superscript, emoji shortcodes

### Layer 2: Obsidian-Specific (Obsidian Flavored Markdown)

Obsidian extends standard Markdown with powerful features for personal knowledge management:

#### Wikilinks
- `[[Page Name]]` — internal link
- `[[Page Name|Display Text]]` — aliased link  
- `[[Page Name#Heading]]` — link to heading
- `[[Page Name#^block-id]]` — link to specific block
- `![[Page Name]]` — embed entire page
- `![[Image.png|640]]` — embed image with width

#### Callouts (Styling Powerhouse)
14 built-in types: note, abstract, info, todo, tip, success, question, warning, failure, danger, bug, example, quote, custom
- Syntax: `> [!type] Title` with foldable variants (`+` expanded, `-` collapsed)
- Supports nesting and custom CSS styling

#### Additional Features
- **Highlights**: `==highlighted text==` — yellow background
- **Comments**: `%% hidden text %%` — edit mode only
- **Math/LaTeX**: `$E = mc^2$` (inline) and `$$` (block)
- **Mermaid Diagrams**: `mermaid` code block for flow charts, sequence diagrams, etc.
- **Inline Footnotes**: `^[text]` — reading view only

### Layer 3: Remark / Advanced Ecosystem

Remark provides extensibility for web-based markdown rendering:
- **Container directives**: `:::name[label]{attrs}` + content + `:::`
- **Leaf directives**: `::name[label]{attrs}`
- **Text directives**: `:name[label]{attrs}`
- **Tabs, admonitions, custom components**: via plugins
- **MDX**: Markdown + JSX for React component embedding

### Compatibility Matrix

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

### Obsidian Properties (Frontmatter)

- `tags: [list]` — searchable tags (plural, list format since Obsidian 1.9)
- `aliases: [list]` — alternative names for the page
- `cssclasses: [list]` — CSS classes for per-page styling via snippets
- **Hierarchical tags**: `#tag/subtag` for organization

### Block References
- `^block-id` — makes paragraph linkable
- `[[Page#^block-id]]` — link to specific block
- `![[Page#^block-id]]` — embed specific block

### Dataview (if installed)
- Inline fields: `Key:: Value`
- Queries: `dataview ...` code blocks
- Generate tables, lists, task views from frontmatter

### CSS Snippets Path
`.obsidian/snippets/` — any `.css` file loads automatically. Enables:
- Custom callout types with colors and Lucide icons
- Per-page styling via cssclasses
- Table/heading styling, tag colors
- Graph view customization

### Canvas Files
`.canvas` files — infinite canvas with cards containing markdown, links, embeds. JSON format.

## Key Distinctions

- **Obsidian callouts** (`> [!type]`) — blockquote-based, works in Obsidian
- **Remark directives** (`:::type`) — container-based, works in Docusaurus/web
- Both achieve similar visual results but different syntax
- For this wiki (Obsidian-first), callouts are primary
- For future web rendering, remark directives would be the equivalent

## Relationships

- **ENABLES**: [[second-brain-architecture|Second Brain Architecture]] — wiki design is foundational to the LLM Wiki Pattern
- **ENABLES**: [[obsidian-knowledge-vault|Obsidian Knowledge Vault]] — syntax features enable rich knowledge organization
- **RELATES TO**: [[obsidian-skills-ecosystem|Obsidian Skills Ecosystem]] — syntax knowledge informs skill design
- **RELATES TO**: [[design-md-pattern|Design.md Pattern]] — similar structured documentation approach

## Relationships (Extended)

- USED BY: [[llm-wiki-pattern|LLM Wiki Pattern]]
- USED BY: [[wiki-ingestion-pipeline|Wiki Ingestion Pipeline]]
- USED BY: [[wiki-knowledge-graph|Wiki Knowledge Graph]]
- USED BY: [[notebooklm-skills|NotebookLM Skills]]
- USED BY: [[claude-code-context-management|Claude Code Context Management]]
- COMPATIBLE WITH: [[obsidian-cli|Obsidian CLI]]
- COMPATIBLE WITH: [[skim-ls|skim-ls]]
