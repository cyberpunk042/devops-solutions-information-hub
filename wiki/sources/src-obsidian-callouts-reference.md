---
title: "Obsidian Callouts Reference"
type: source-synthesis
domain: tools/note-taking
status: synthesized
confidence: high
maturity: seed
created: 2026-04-17
updated: 2026-12-10T17:05:00-05:00
sources:
  - id: obsidian-callouts-reference
    type: article
    url: "file://raw/articles/obsidian-callouts-reference.md"
    ingested: 2026-04-17
tags:
  - obsidian
  - note-taking
  - markdown
---

# Obsidian Callouts Reference

Source synthesis of [[SRC-OBSIDIAN-CALLOUTS-REFERENCE]]. This page documents how to use callouts in Obsidian to include additional content without breaking the flow of notes.

## Overview

Callouts are blockquote-style containers that wrap supplementary content. They support Markdown, internal links, and embedded files.

**Syntax**: prefix a blockquote line with `[!<type>]`, where `<type>` is a case-insensitive identifier.

```markdown
> [!info] Here's a callout title
> Here's a callout block.
```

## Types and Aliases

| Type | Aliases | Notes |
|------|---------|-------|
| `note` | — | Default; used when an unsupported type is specified |
| `abstract` | `summary`, `tldr` | Collapseable (`[!abstract]-`) |
| `info` | — | Informational |
| `todo` | — | Task tracking |
| `tip` | `hint`, `important` | Helpful suggestion |
| `success` | `check`, `done` | Confirmation |
| `question` | `help`, `faq` | Questions/answers |
| `warning` | `caution`, `attention` | Cautionary note |
| `failure` | `fail`, `missing` | Error indicator |
| `danger` | `error` | Critical issue |
| `bug` | — | Bug report |
| `example` | — | Example code or usage |
| `quote` | `cite` | Quoted content |

## Features

### Custom titles

Append text after the type identifier to change the callout title.

```markdown
> [!tip] Callouts can have custom titles
> Like this one.
```

### Title-only callouts

Omit the body content for title-only callouts.

```markdown
> [!tip] Title-only callout
```

### Foldable callouts

Add `+` (expanded) or `-` (collapsed) after the type identifier.

```markdown
> [!faq]- Are callouts foldable?
> Yes!
```

### Nested callouts

Support multiple levels of nesting.

```markdown
> [!question] Can callouts be nested?
> > [!todo] Yes!
> > > [!example] Multiple layers supported.
```

## Customization

Custom callouts are defined via CSS snippets:

```css
.callout[data-callout="custom-type"] {
    --callout-color: 0, 0, 0;
    --callout-icon: lucide-alert-circle;
}
```

- `--callout-color`: RGB values (0–255).
- `--callout-icon`: Lucide icon ID or inline SVG.

> [!warning] Icon version note
> Obsidian periodically updates Lucide icons. Use icons from the currently included version or earlier.

## Usage

- Insert default `[!note]` callout via the Command palette (`Insert callout`).
- Wrap existing content by selecting it and running `Insert callout`.
- In Live Preview, right-click the callout name to change its type.

## Key Insights

- Callouts are a native Obsidian feature for annotating notes without disrupting flow.
- Supported types cover common documentation needs (info, warning, success, question, example, quote).
- Custom callouts are definable via CSS snippets with configurable color and icon.
- Callouts support nesting to arbitrary depth and can be foldable (expanded/collapsed by default).
- Obsidian Publish includes native callout rendering out of the box.

## Relationships

**Related pages**

- [[OBSIDIAN]] — Core platform page
- [[OBSIDIAN-COMMAND-PALETTE]] — Command for inserting callouts
- [[OBSIDIAN-VIEWS-AND-EDITING-MODE]] — Live Preview interaction
- [[OBSIDIAN-CSS-SNIPPETS]] — Customization via CSS (linked if exists)

**Derived from**

- [[SRC-OBSIDIAN-CALLOUTS-REFERENCE]]

**Used in**

- Template patterns for structured note annotation
- Documentation authoring workflows
- Task management within notes (via `todo`, `question`, `success` types)

## Summary

Obsidian callouts provide a flexible, extensible way to annotate notes without disrupting readability. Their native support across the Obsidian ecosystem (including Publish) and rich customization options (CSS snippets, custom icons) make them a foundational pattern for structured note-taking.
