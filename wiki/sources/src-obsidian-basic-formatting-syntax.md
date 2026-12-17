---
title: "Synthesis — Obsidian Basic Formatting Syntax"
type: source-synthesis
domain: tools-and-platforms
status: synthesized
confidence: high
maturity: seed
layer: 1
created: 2026-12-09
updated: 2026-12-09
sources:
  - id: obsidian-basic-formatting
    type: documentation
    url: https://help.obsidian.md/How+to/Format+your+notes
    file: raw/articles/obsidian-basic-formatting-syntax.md
    description: "Obsidian's official guide to Markdown-based basic formatting including paragraphs, headings, bold/italic, links, images, quotes, lists, code blocks, footnotes, and escaping."
    ingested: 2026-04-08
tags: [obsidian, markdown, formatting, wikilinks, internal-links, external-links, documentation]
---

# Synthesis — Obsidian Basic Formatting Syntax

## Summary

Obsidian's basic formatting is built on standard Markdown with subtle variations and extensions that improve the writing experience. This guide covers core formatting patterns (paragraphs, headings, text styling), link handling (internal wikilinks vs Markdown links, external URLs), image embedding with size control, quotes, ordered/unordered/task lists with nesting, horizontal rules, inline and block code with syntax highlighting, footnotes, and comment syntax. The key insight is that Obsidian follows standard Markdown rules while adding helpful features like strict line breaks, HTML escaping, and automatic wikilink detection.

## Key Insights

### 1. Markdown Compatibility with Obsidian Extensions

- **Paragraph behavior**: Standard Markdown — blank line separates paragraphs; single newline continues same paragraph (soft break)
- **Line break control**: Add two trailing spaces or use Shift+Enter for explicit `<br>` line breaks
- **Strict line breaks setting**: Obsidian offers an editor toggle to enforce standard Markdown behavior where single Enter creates new paragraph

### 2. Internal Linking — Wikilinks Over Markdown Format

- **Wikilink format**: `[[Page name]]` or `[[Page name|Link text]]` — automatic linking with graph view integration
- **Markdown format**: `[text](page.md)` — requires exact filename with URL encoding for spaces (`%20`)
- **Obsidian URI format**: `[note](obsidian://open?vault=MainVault&file=Note.md)` — external vault linking

### 3. Image Embedding with Size Control

- **External images**: `![alt](https://example.com/image.jpg)` — standard Markdown
- **Size specification**: `![alt|640x480]`, `![alt|640]` (width only, auto-ratio) — Obsidian extension
- **Internal embedding**: `![[Filename]]` — embeds from vault, supports size same as external

### 4. Text Styling — Standard Markdown Plus Highlights

| Style | Syntax | Example |
|-------|--------|---------|
| Bold | `**text**` or `__text__` | `**Bold text**` |
| Italic | `*text*` or `_text_` | `*Italic text*` |
| Strikethrough | `~~text~~` | `~~Striked out~~` |
| Highlight | `==text==` | `==Highlighted text==` |
| Bold+Italic | `***text***` or `___text___` | `***Bold italic***` |

### 5. Code Formatting — PrismJS with Editor Limitation

- **Inline code**: Single backticks `` `code` ``
- **Code blocks**: Triple backticks (or tildes) with optional language for syntax highlighting
- **Nested code blocks**: Outer fence uses more backticks than inner fence
- **PrismJS limitation**: Syntax highlighting renders in Reading view only — Source mode and Live Preview show plain text

### 6. Escaping Syntax for Literal Characters

- **Escape characters**: Prefix with backslash `\` — `\*`, `\_`, `\#`, ``\` ``, `\|`, `\~`
- **List numbering**: `1\. Item` prevents automatic list formatting

## The Complete Formatting Reference

### Paragraphs and Line Breaks

```md
This is paragraph one.

This is paragraph two. Blank line separates them.

Line one  
Line two (two trailing spaces = explicit line break)

Line one
Line two (single newline = same paragraph in standard Markdown)
```

### Headings

```md
# Heading 1 (H1)
## Heading 2 (H2)
### Heading 3 (H3)
#### Heading 4 (H4)
##### Heading 5 (H5)
###### Heading 6 (H6)
```

### Bold, Italic, Strikethrough, Highlight

```md
**Bold** or __Bold__
*Italic* or _Italic_
~~Strikethrough~~
==Highlighted==
***Bold italic*** or ___Bold italic___
```

### Internal Links

```md
[[Page name]] — wikilink format
[[Page name|Link text]] — wikilink with custom text
[Page name](Page%20name.md) — Markdown format (spaces encoded as %20)
```

### External Links

```md
[Obsidian Help](https://help.obsidian.md)
[Note](<obsidian://open?vault=MainVault&file=My Note.md>) — angle brackets escape spaces
```

### Images

```md
![Engelbart](https://example.com/image.jpg) — basic
![Engelbart|640x480] — fixed size
![Engelbart|640] — width only, auto-ratio
![[Engelbart.jpg]] — internal vault image
![[Engelbart.jpg|100]] — internal with size
```

### Quotes

```md
> Human beings face ever more complex and urgent problems...
\- Doug Engelbart, 1961

> [!tip]- Tip
> Turn quotes into callouts with [!type]- Label
```

### Lists

```md
- Unordered item 1
- Unordered item 2

1. Ordered item 1
2. Ordered item 2

- [ ] Task item (unchecked)
- [x] Task item (checked)

- [ ] Parent task
  - [ ] Subtask 1
  - [ ] Subtask 2
```

### Horizontal Rule

```md
***
****
* * *
---
----
_ _ _
```

### Code Blocks

```md
```
cd ~/Desktop
```

```js
function fancyAlert(arg) {
  if(arg) {
    $.facebox({div:'#foo'})
  }
}
```

````md
Nested code blocks: outer uses 4 backticks, inner uses 3
```js
console.log("Hello world")
```
````
````

### Footnotes

```md
This is a footnote[^footnote].

[^footnote]: This is the referenced text.
[^1]: This is the referenced text.
[^note]: Named footnotes use labels.
```

### Inline Comments

```md
This is an %%inline%% comment.

%%
This is a block comment.
Block comments span multiple lines.
%%
```

### Escaping Markdown Syntax

```md
\*Not italicized\*
\_Not italicized\_
\#Not a heading\`
\`Not a backtick\`
\|Not a table pipe\|
\~Not a strikethrough\~

1\. Not a list item
```

## Platform Notes

- **Reading view**: PrismJS syntax highlighting renders; footnotes display inline
- **Live Preview**: PrismJS syntax highlighting does NOT render; shows plain text
- **Source mode**: PrismJS syntax highlighting does NOT render; shows plain text
- **Graph view**: Wikilinks create connections between notes
- **Outline/Table of contents**: HTML headings (h1-h6) create outline entries

## Limitations

- Inline footnotes work only in Reading view, not Live Preview
- PrismJS syntax highlighting only visible in Reading view
- Markdown format links require URL encoding for spaces (`%20`)
- Multiple files with same name cause `file=` parameter to fail (use `path=` instead)

## Source Reference

> [!info] Source card
>
> | Field | Value |
> |-------|-------|
> | **Title** | Obsidian Basic Formatting Syntax |
> | **URL** | https://help.obsidian.md/How+to/Format+your+notes |
> | **Type** | Official documentation |
> | **Fetched** | 2026-04-08 |

## Relationships

- **ENABLES** [[obsidian-knowledge-vault|Obsidian Knowledge Vault]] — Basic formatting is the foundation of note structure and link creation in the vault
- **SOURCES** [[obsidian-cli]] — CLI commands generate formatted markdown for scripting
- **SOURCES** [[obsidian-skills-ecosystem]] — Skills generate and consume formatted markdown
- **PARALLELS** [[wiki-basic-syntax]] — Wiki formatting follows similar patterns for consistency
- **NEXT** [[obsidian-advanced-formatting-syntax|Obsidian Advanced Formatting Syntax]] — Tables, diagrams (Mermaid), and math expressions

## Key Takeaways

1. **Wikilinks are preferred** — `[[Page name]]` auto-links and integrates with graph view
2. **Two trailing spaces = line break** — Shift+Enter is the keyboard shortcut alternative
3. **Images support size** — `![alt|640x480]` or `![alt|640]` for width-only scaling
4. **PrismJS has editor limitation** — Syntax highlighting renders only in Reading view
5. **Escape with backslash** — `\*`, `\_`, `\#`, etc. for literal characters

## Implementation Guidance

Users should:
- Prefer wikilinks `[[Page name]]` over Markdown format `[text](page.md)` for internal linking
- Use two trailing spaces or Shift+Enter for explicit line breaks within paragraphs
- Apply `![alt|width]` for consistent image sizing across notes
- Wrap multi-line code blocks in triple backticks with language specifier for PrismJS syntax highlighting
- Use escaped characters `\*`, `\_`, `\#` when needing literal Markdown syntax
- Write footnotes in Reading view; inline footnotes won't render in Live Preview

## References

- Original: https://help.obsidian.md/How+to/Format+your+notes
- Obsidian Help center
- [[Obsidian Flavored Markdown]] — Obsidian's Markdown extensions
- [[Obsidian CLI]] — CLI can generate formatted markdown
