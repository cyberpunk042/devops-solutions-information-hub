---
title: "Synthesis — remark.js/remark — Markdown Transform Ecosystem"
type: source-synthesis
domain: tools-and-platforms
status: synthesized
confidence: high
maturity: seed
layer: 1
created: 2026-12-05
updated: 2026-12-05
sources:
  - id: remarkjsremark
    type: documentation
    url: https://github.com/remarkjs/remark
    file: raw/articles/remarkjsremark.md
    description: "Official documentation for remark — a tool that transforms markdown with 150+ plugins. Covers AST-based markdown processing, unified ecosystem integration, CLI usage, and security considerations."
    author: Titus Wormer
    published: 2026-04-09
    ingested: 2026-04-09
tags: [remark, markdown, ast, unifiedjs, markdown-parser, plugins, tools-and-platforms, source-synthesis]
---

# Synthesis — remark.js/remark — Markdown Transform Ecosystem

## Summary

**remark** is a markdown transformation tool built on the unified ecosystem that processes markdown as structured data (ASTs) via plugins. It enables inspection and modification of markdown content through a plugin architecture with over 150 existing plugins. The tool operates across server, client, CLI, and Deno environments. Key components include `remark-parse` (markdown to AST), `remark-stringify` (AST to markdown), `remark` (unified + parse + stringify), and `remark-cli` (command-line interface for formatting and linting).

## Key Insights

### 1. AST-Centric Architecture

remark uses Abstract Syntax Trees (ASTs) to represent markdown structure, making it programmable. Plugins inspect and modify these trees, enabling consistent processing regardless of input/output format. This approach contrasts with regex-based parsers and enables precise, reliable transformations.

### 2. Unified Ecosystem Integration

remark is part of the broader unified ecosystem ([unifiedjs.com](https://unifiedjs.com)):
- **unified** — Core transformation engine using ASTs
- **remark** — Markdown-specific layer for unified
- **mdast** — Markdown AST specification
- **rehype** — HTML ecosystem (often paired via `remark-rehype`)

### 3. Plugin Ecosystem

The 150+ plugins cover diverse functions:
- **Syntax extensions** — GFM (tables, tasklists, footnotes, strikethrough), MDX
- **Linting** — `remark-lint` with presets for consistent style
- **Transformations** — Table of contents generation, frontmatter handling
- **Tooling** — CLI formatting, validation, and automated fixes

### 4. Recommended Alternatives

For simple markdown-to-HTML conversion without plugins, the documentation recommends **micromark** instead — a faster, lighter parser that doesn't require AST traversal or plugin infrastructure.

## Source Reference

> [!info] Source card
>
> | Field | Value |
> |-------|-------|
> | **Title** | remark.js/remark |
> | **Author** | Titus Wormer |
> | **URL** | https://github.com/remarkjs/remark |
> | **Published** | 2026-04-09 |
> | **Type** | Documentation |
> | **Ingested** | 2026-04-09 |

## Core Components

### remark-parse

Plugin to convert markdown input into a syntax tree (mdast). Uses micromark under the hood for parsing and implements 100% CommonMark compliance.

### remark-stringify

Plugin to convert a syntax tree (mdast) back into markdown output. Configurable for different markdown dialects and formatting preferences.

### remark (core)

The combined package: unified + remark-parse + remark-stringify. Useful when both input and output are markdown and you want a minimal setup.

### remark-cli

Command-line interface around remark for scripting markdown processing. Common use cases include formatting all markdown files in a project or checking style compliance.

## Examples

### Example: Markdown to HTML

Combining the remark and rehype ecosystems to transform markdown into sanitized HTML:

```js
import rehypeSanitize from 'rehype-sanitize'
import rehypeStringify from 'rehype-stringify'
import remarkParse from 'remark-parse'
import remarkRehype from 'remark-rehype'
import {unified} from 'unified'

const file = await unified()
  .use(remarkParse)
  .use(remarkRehype)
  .use(rehypeSanitize)
  .use(rehypeStringify)
  .process('# Hello, Neptune!')

console.log(String(file))
// => '<h1>Hello, Neptune!</h1>'
```

### Example: GFM and Frontmatter Support

Extending CommonMark with GitHub Flavored Markdown and YAML frontmatter:

```js
import rehypeStringify from 'rehype-stringify'
import remarkFrontmatter from 'remark-frontmatter'
import remarkGfm from 'remark-gfm'
import remarkParse from 'remark-parse'
import remarkRehype from 'remark-rehype'
import {unified} from 'unified'

const value = `---
layout: solar-system
---

# Hi ~~Mars~~Venus!
`

const file = await unified()
  .use(remarkParse)
  .use(remarkFrontmatter)
  .use(remarkGfm)
  .use(remarkRehype)
  .use(rehypeStringify)
  .process(value)

console.log(String(file))
// => '<h1>Hi <del>Mars</del>Venus!</h1>'
```

### Example: CLI Linting and Formatting

Using `remark-cli` in a project to enforce consistent markdown style:

1. Install dependencies:
   ```sh
   npm install --save-dev remark-cli remark-preset-lint-consistent remark-preset-lint-recommended remark-toc
   ```

2. Add npm script to `package.json`:
   ```json
   "scripts": {
     "format": "remark . --output"
   }
   ```

3. Configure remark in `package.json`:
   ```json
   "remarkConfig": {
     "plugins": [
       "remark-preset-lint-consistent",
       "remark-preset-lint-recommended",
       ["remark-toc", {"heading": "contents"}]
     ]
   }
   ```

4. Run:
   ```sh
   npm run format
   ```

## Syntax and AST

### Syntax

Markdown is parsed according to CommonMark by default. Plugins can extend syntax (e.g., GFM adds tables, tasklists, strikethrough). The parser uses micromark for full CommonMark and extension support.

### Syntax Tree (mdast)

The markdown AST used by remark. Example:

```js
// Input: ## Hello *Pluto*!
{
  type: 'heading',
  depth: 2,
  children: [
    {type: 'text', value: 'Hello '},
    {type: 'emphasis', children: [{type: 'text', value: 'Pluto'}]},
    {type: 'text', value: '!'}
  ]
}
```

## Types and TypeScript Support

The unified collective maintains full TypeScript type coverage. Plugins should be typed for correctness:

```ts
import {Root} from 'mdast'
import {VFile} from 'vfile'

export function myRemarkPluginAcceptingOptions(options?: Options) {
  return function (tree: Root, file: VFile) {
    // Transform logic
  }
}
```

## Compatibility

Projects follow Node.js maintenance lifecycle. Major releases drop support for unmaintained Node.js versions. The current release line targets Node.js 16+.

## Security Considerations

### XSS Risk

Markdown can be converted to HTML, and improper HTML generation creates cross-site scripting (XSS) vulnerabilities. When outputting HTML, combine remark with **rehype** and use `rehype-sanitize` to strip dangerous elements/attributes.

### DDoS Resilience

Large files or complex markdown (thousands of nested items) can cause crashes or slowdowns. Recommendations:
- Cap input size (500KB accommodates large books)
- Process content in worker threads with timeouts
- Implement request queuing for untrusted input

### Plugin Risk

Third-party plugins may contain vulnerabilities. Always assess plugin quality, maintainership, and security track record before inclusion.

## Contribute

See [`contributing.md`](https://github.com/remarkjs/.github/blob/main/contributing.md) in `remarkjs/.github` for contribution guidelines. The project follows a code of conduct; interactions must abide by its terms.

## Sponsor

Support via [OpenCollective](https://opencollective.com/unified). Sponsors include Vercel, Motif, HashiCorp, GitBook, Gatsby, Netlify, Coinbase, ThemeIsle, Expo, Boost Note, Markdown Space, and Holloway.

## License

MIT © Titus Wormer ([wooorm.com](https://wooorm.com))

## Relationships

- **ENABLES** [[obsidian-knowledge-vault]] — remark's AST approach enables Obsidian's plugin system and vault operations
- **ENABLES** [[aicp]] — Markdown transformation pipeline supports AICP's content processing layer
- **RELATED** [[remarkjsremark]] — This page documents the ecosystem
- **RELATED** [[llm-wiki-pattern]] — Markdown is the input format for many LLM wiki implementations
- **RELATED** [[markdown-obsidian-remark-syntax-research]] — Broader research on markdown ecosystems including remark

## Key Takeaways

1. **AST foundation** — remark processes markdown as structured data, enabling reliable, plugin-based transformations
2. **Ecosystem leverage** — Integration with unified, mdast, and rehype creates a complete content pipeline
3. **Plugin diversity** — 150+ plugins cover linting, formatting, syntax extensions, and cross-format conversion
4. **CLI automation** — remark-cli enables scriptable markdown processing in CI/CD and local workflows
5. **Security-conscious** — Built-in guidance for XSS mitigation and DDoS resilience

## Implementation Guidance

Organizations adopting remark should:

1. **Choose the right entry point**:
   - Use `remark` (core) for markdown-in/markdown-out workflows
   - Use `remark-cli` for formatting/linting across multiple files
   - Use `remark-parse` or `remark-stringify` individually when transforming between markdown and ASTs only

2. **Select plugins carefully**:
   - Prefer plugins in `@remarkjs` organization for first-party maintenance
   - Evaluate plugin quality (test coverage, release frequency, issue response)
   - Test plugins in isolation before integrating into pipelines

3. **Implement security controls**:
   - Always use `rehype-sanitize` when outputting HTML
   - Set input size limits for untrusted sources
   - Run processing in isolated worker threads with timeouts

4. **Integrate with toolchains**:
   - Add `remark --output` to editor config for auto-formatting
   - Include linting in CI pipelines to enforce style consistency
   - Use frontmatter plugins to drive metadata-driven workflows

## References

- Original repository: https://github.com/remarkjs/remark
- unified ecosystem: https://unifiedjs.com
- Markdown AST spec: https://github.com/syntax-tree/mdast
- micromark parser: https://github.com/micromark/micromark
- rehype HTML ecosystem: https://github.com/rehypejs/rehype
