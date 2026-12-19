---
title: "Synthesis — remarkjs/remark: Markdown-as-Structured-Data and the unified Plugin Ecosystem"
aliases:
  - "Synthesis — remarkjs/remark"
  - "remarkjs/remark"
type: source-synthesis
domain: tools-integration
status: synthesized
confidence: high
maturity: seed
layer: 1
created: 2026-12-19
updated: 2026-12-19
sources:
  - id: src-remarkjs
    type: documentation
    url: https://github.com/remarkjs/remark
    file: raw/articles/remarkjsremark.md
    title: "remarkjs/remark — GitHub repository capture (README, MIT © Titus Wormer)"
    ingested: 2026-04-09
    description: "Full README capture of remarkjs/remark: the plugin ecosystem that transforms markdown with ASTs (mdast) on top of unified. Covers the four monorepo packages (remark-parse, remark-stringify, remark, remark-cli), the four worked examples (markdown→HTML, GFM+frontmatter, programmatic linting, CLI formatting), the mdast syntax-tree model, TypeScript typing conventions for plugins, Node.js compatibility policy, and the security guidance (XSS via rehype-sanitize, DDoS input caps, plugin supply-chain assessment)."
tags:
  - markdown
  - remark
  - unified
  - mdast
  - ast
  - plugins
  - commonmark
  - gfm
  - micromark
  - rehype
  - linting
  - tooling
  - wiki-design
relationships:
  - verb: RELATES TO
    targets:
      - "[[Model — Wiki Design]] — remark is the third formatting context (public docs / Docusaurus) defined by the wiki design model; this synthesis is the primary-source documentation for that layer"
  - verb: RELATES TO
    targets:
      - "[[Wiki Design — Markdown + Obsidian + Remark Syntax Research|Wiki Design Syntax Research]] — the compiled three-layer syntax research that references remark as Layer 3; this page is the dedicated source synthesis for the raw remarkjs/remark capture"
  - verb: PARALLELS
    targets:
      - "[[Wiki Ingestion Pipeline]] — remark-lint is the ecosystem's answer to the same problem this wiki solves with its own post-chain (validate + lint): machine-checkable markdown consistency enforced by tooling rather than by prose style guides"
  - verb: ENABLES
    targets:
      - "[[Obsidian Knowledge Vault]] — remark's markdown→HTML pipeline (remark-rehype + rehype-sanitize + rehype-stringify) is the standard path for publishing vault content to the web"
---

# Synthesis — remarkjs/remark: Markdown-as-Structured-Data and the unified Plugin Ecosystem

> [!info] Source Reference
>
> | Attribute | Value |
> |-----------|-------|
> | Source | [github.com/remarkjs/remark](https://github.com/remarkjs/remark) |
> | Capture type | repository README (full) |
> | Ingested | 2026-04-09 |
> | License | MIT © Titus Wormer |
> | Positioning | "world's most popular markdown parser" — 100% CommonMark, 100% GFM/MDX with a plugin, 150+ plugins |
> | Core abstraction | markdown as structured data (mdast ASTs) transformed by plugins on the unified processor |

## Summary

remark is a tool that transforms markdown with plugins — programs that inspect and change markdown markup by operating on its abstract syntax tree (mdast). It is the markdown layer of the [unified](https://github.com/unifiedjs/unified) collective: unified is the core AST-processing project, remark adds markdown support to it, and mdast is the markdown syntax tree remark uses. The README's central claim is an architectural one: "ASTs make it easy for programs to deal with markdown." Instead of regexing or string-munging text, every transformation (headings bumped, tables rendered, style warnings emitted, HTML generated) is a plugin that visits and mutates a JSON-object tree, and the 150+ existing plugins are composable in a pipeline.

The repository is a monorepo with four packages: `remark-parse` (markdown → mdast), `remark-stringify` (mdast → markdown), `remark` (the convenience bundle of unified + parse + stringify for markdown-in/markdown-out), and `remark-cli` (a CLI for inspecting and formatting markdown files in scripts). The README gives four worked examples — markdown→HTML via the rehype ecosystem, GFM + YAML frontmatter support via plugins, programmatic style checking with the lint presets, and a `package.json`-driven CLI formatting workflow — then documents the syntax model (CommonMark via micromark), the tree shape, TypeScript typing conventions, Node.js compatibility policy, and a notably candid security section covering XSS, DDoS-by-large-input, and plugin supply-chain risk.

## Key Insights

### 1. The AST Pipeline Is the Whole Design

> [!tip] Markdown is data, not text
> A remark plugin receives the mdast tree (and the vfile) and returns a transform. Everything — from `# Hello, *Mercury*!` becoming `<h1>Hello, <em>Mercury</em>!</h1>` to a heading-depth incrementer — is the same shape: parse to tree, visit/mutate nodes, serialize. The README's smallest custom plugin is five lines: visit every node of `type === 'heading'` and do `node.depth++`.

This uniformity is what makes the ecosystem scale to 150+ plugins: extending syntax (remark-gfm), inspecting trees (remark-lint), changing trees, and transforming to other syntax trees (remark-rehype) are all "just plugins," and the README explicitly presents them as exemplary of the four distinct plugin behaviors.

### 2. Four Packages, Chosen by Input/Output Shape

The README's "When should I use this?" section is a decision table for the monorepo:

| Situation | Use |
|-----------|-----|
| Input is markdown, output is anything | `remark-parse` + `unified` |
| Output is markdown, input is a tree | `remark-stringify` + `unified` |
| Both input and output are markdown | `remark` on its own |
| Inspect/format markdown files in a project | `remark-cli` |
| *Only* want markdown → HTML, no plugins | use [`micromark`](https://github.com/micromark/micromark) instead |
| No plugins, want manual tree handling | `mdast-util-from-markdown` / `mdast-util-to-markdown` directly |

> [!warning] The README tells you when NOT to use remark
> Both escape hatches matter for tool selection: micromark for plain HTML conversion (remark's plugin pipeline is overhead there), and the raw mdast utils when the plugin layer is unwanted. Choosing the smallest tool that fits the input/output shape is stated guidance, not an inference.

### 3. CommonMark by Default, Extensions by Plugin

remark parses and serializes according to CommonMark (using micromark internally). Non-standard syntax — GFM's autolink literals, footnotes, strikethrough, tables, tasklists, plus YAML frontmatter — is never built in; it is added with `remark-gfm` and `remark-frontmatter`. This is the same default-minimal/extend-explicitly posture the wiki's own formatting contexts follow: standard markdown is the portable baseline, and richer constructs are opt-in layers (see [[Model — Wiki Design]] for how this maps onto Obsidian callouts vs remark directives).

### 4. Linting as a First-Class Use Case

The README devotes a full example to `remark-lint` with the consistent and recommended presets, showing real warning output (`ordered-list-marker-style`, `emphasis-marker`, `final-newline`) including the `[cause]` chain that explains *where* a style was first defined. This is machine-checkable style enforcement over markdown — precisely the function this wiki's own post-chain (validate + lint, 0-errors gate) performs over its pages, from a different ecosystem.

### 5. CLI Formatting Is Config-Driven

The `remark-cli` workflow is fully expressible in `package.json`: a `format` script (`remark . --output`), a `remarkConfig` block listing plugins (`remark-preset-lint-consistent`, `remark-preset-lint-recommended`, `remark-toc` with a `heading: contents` option), and stringify settings (e.g. `bullet: "*"`). The README even warns that JSON comments are unsupported in the config example — a small but real footgun for copy/paste adoption.

### 6. Security Guidance Is Unusually Explicit

> [!warning] Three attack surfaces named in the README
>
> | Risk | Mitigation the README prescribes |
> |------|----------------------------------|
> | XSS when turning markdown into HTML | combine remark with rehype and use `rehype-sanitize` |
> | DDoS / crashes from big or deeply-nested files (thousands of lists/links) | cap accepted input size (README: "500kb can hold a big book") and process in a separate thread or worker so it can be stopped |
> | Malicious or low-quality plugins | "carefully assess the quality of remark plugins" — same dependency-vetting rule as any npm package |

The plugin supply-chain caveat is notable given the ecosystem size: some plugins are maintained inside `@remarkjs`, others "by folks elsewhere," and the README explicitly extends normal dependency-assessment discipline to them.

## Deep Analysis

### The mdast Tree Model

mdast represents markdown constructs as JSON objects with positional info. The README's example:

```markdown
## Hello *Pluto*!
```

yields a `heading` node (`depth: 2`) whose children are `text` and `emphasis` nodes. Because the tree is plain data, every plugin composes: a tree produced by `remark-parse` can be consumed by any number of transformers before `remark-stringify` (or `remark-rehype`) writes it out. Typing is handled through `@types/mdast` and JSDoc typedefs — the README shows the canonical plugin signature `(options) => (tree, file) => undefined`, which is the pattern any custom plugin must follow.

### Relation to the Wiki's Three Formatting Contexts

The Wiki Design model defines three coexisting formatting contexts: universal markdown (baseline), Obsidian Flavored Markdown (this wiki), and remark/Docusaurus (public docs). This source is the primary documentation for the third context. The mapping table in the model — `> [!tip]` ↔ `:::tip`, `[[Page]]` ↔ `[text](./path)`, plus tabs and component injection that only exist in the remark-directive/MDX world — is the operational consequence: content authored with Obsidian callouts degrades to blockquotes outside Obsidian, and a future web-publishing pipeline would run vault markdown through a remark/rehype processor (with `rehype-sanitize`) rather than expect callouts to render natively.

### remark-lint vs This Wiki's Post-Chain

There is a clean architectural parallel worth preserving: remark's ecosystem treats markdown quality as a *tooling* problem (lint presets, CLI formatting, config-driven rules), and this wiki treats it as a *pipeline* problem (`python3 -m tools.pipeline post` → indexes → manifest → validate → wikilinks → lint, with a 0-errors gate). Both enforce consistency mechanically so that prose style guides stay descriptive rather than prescriptive. If this wiki ever publishes via Docusaurus or similar, the remark pipeline becomes the enforcement layer on the output side — the input side is already covered by the existing post-chain.

### Ecosystem Position

remark sits inside the unified collective (unified → remark for markdown, rehype for HTML; mdast/hast for trees; micromark for parsing; vfile for the file wrapper). Its sponsorship table (Vercel, HashiCorp, Netlify, Coinbase, Gatsby, GitBook, and others) marks it as infrastructure embedded in the static-site and docs industry — relevant context for any decision to render public-facing documentation from markdown sources.

## Relationships

- RELATES TO: [[[[Model — Wiki Design|Model — Wiki Design]] — remark is the documented engine behind the model's third formatting context (public docs / Docusaurus)]]
- RELATES TO: [[[[Wiki Design — Markdown + Obsidian + Remark Syntax Research|Wiki Design Syntax Research]] — compiled syntax research that references remark as Layer 3; this page is the dedicated source synthesis]]
- PARALLELS: [[[[Wiki Ingestion Pipeline|Wiki Ingestion Pipeline]] — remark-lint vs this wiki's validate+lint post-chain: machine-enforced markdown consistency]]
- ENABLES: [[[[Obsidian Knowledge Vault|Obsidian Knowledge Vault]] — the remark-rehype-sanitize-stringify pipeline is the standard markdown→HTML publication path]]
- EXTENDS: [[[[LLM Wiki Pattern|LLM Wiki Pattern]] — provides the tooling layer for rendering wiki content beyond Obsidian]]

## Backlinks

[[model-wiki-design|Model — Wiki Design]]
[[Wiki Design Syntax Research]]
[[wiki-ingestion-pipeline|Wiki Ingestion Pipeline]]
[[obsidian-knowledge-vault|Obsidian Knowledge Vault]]
[[llm-wiki-pattern|LLM Wiki Pattern]]
