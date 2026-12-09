---
title: "Source — Obsidian Visual Skills Pack — Claude Code Canvas/Excalidraw/Mermaid Generator"
type: source-synthesis
domain: ai-agents
status: synthesized
confidence: high
maturity: seed
created: 2026-12-04
updated: 2026-12-04
sources:
  - id: axtonliuaxton-obsidian-visual-skills
    type: documentation
    url: https://github.com/axtonliu/axton-obsidian-visual-skills
    author: Axton Liu
    date: 2026-04-08
tags:
  - obsidian
  - canvas
  - excalidraw
  - mermaid
  - claude-code-skills
  - visual-automation
  - diagram-generation
---

# Source — Obsidian Visual Skills Pack — Claude Code Canvas/Excalidraw/Mermaid Generator

## Summary

Obsidian Visual Skills Pack is a set of three prompt-based Claude Code Skills that turn natural language requests into structured visual outputs: Excalidraw diagrams (hand-drawn style), Mermaid charts (professional flowgraphs), and Obsidian Canvas files (MindMap or freeform layouts). Each skill includes output format modes, diagram type presets, and error-prevention rules. Confidence is high because the repository provides concrete implementation examples, trigger-word mappings, and installation instructions.

> [!info] Source Reference
> | Attribute | Value |
> |-----------|-------|
> | Source | Obsidian Visual Skills Pack |
> | Type | documentation |
> | Author | Axton Liu |
> | Date | 2026-04-08 |
> | Key claim | Prompt-based Claude Code Skills can generate rich visual outputs (Excalidraw, Mermaid, Canvas) with format-specific presets and syntax guards |

## Key Insights

1. **Three distinct skills for different output formats.** The pack includes `excalidraw-diagram`, `mermaid-visualizer`, and `obsidian-canvas-creator`, each with its own `SKILL.md`, assets, and references. Skills load contextually when Claude Code detects trigger words, avoiding token bloat from always-on MCP schemas.

2. **Excalidraw has three output modes.** Obsidian mode produces `.md` (embedded in the vault); Standard mode produces `.excalidraw` (for excalidraw.com); Animated mode produces `.excalidraw` compatible with `excalidraw-animate`. Trigger words are `Excalidraw`, `diagram`, `flowchart`, `mind map`, `画图`, `流程图` for default; `标准Excalidraw` or `standard excalidraw` for Standard; `Excalidraw动画`, `动画图`, `animate` for Animated.

3. **Mermaid skill prevents common syntax errors.** It auto-detects list conflicts, subgraph naming collisions, and special characters that break rendering. Layouts are configurable (vertical/horizontal, simple/standard/detailed) with semantic color schemes. Trigger words are `Mermaid`, `visualize`, `flowchart`, `sequence diagram`, `可视化`.

4. **Canvas creator outputs valid JSON Canvas spec.** Supports MindMap (radial hierarchy from center) and Freeform (custom positioning) layouts. Nodes auto-size based on content, edges get labeled relationships, and six preset colors plus custom hex codes are supported. Trigger words are `Canvas`, `mind map`, `visual diagram`, `思维导图`.

5. **Installation options are simple.** Plugin Marketplace via `/plugin marketplace add axtonliu/axton-obsidian-visual-skills` then `/plugin install obsidian-visual-skills`, or manual copy of skill folders to `~/.claude/skills/`. Only requires Claude Code CLI and the Excalidraw plugin (for Excalidraw skill).

6. **Chinese text support has a caveats.** The skill sets `fontFamily: 5` (Excalifont) but Excalifont only covers Latin characters. CJK handwriting font (Xiaolai) loads dynamically from the network. Offline or firewall conditions cause fallback to default font.

7. **Skill structure is standardized.** Each skill contains `SKILL.md` (main definition), `assets/` (example outputs), and `references/` (specifications or templates). This pattern makes skills easy to audit, modify, or extend.

## Deep Analysis

### Trigger Word Matching

Each skill maps natural-language phrases to visual outputs:

| Skill | Trigger Words (English) | Trigger Words (Chinese) | Output File |
|-------|------------------------|------------------------|-------------|
| Excalidraw | `Excalidraw`, `diagram`, `flowchart`, `mind map` | `画图`, `流程图` | `.md` or `.excalidraw` |
| Mermaid | `Mermaid`, `visualize`, `flowchart`, `sequence diagram` | `可视化` | `.md` (with Mermaid code block) |
| Canvas | `Canvas`, `mind map`, `visual diagram` | `思维导图` | `.canvas` |

Trigger detection is substring-based within the user prompt; the skill fires as soon as any trigger word matches.

### Output Format Specifications

**Excalidraw (Obsidian mode)** produces Markdown with embedded JSON:

```markdown
# Diagram Title

```excalidraw
{"type":"excalidraw","version":2,"elements":[...],"appState":...}
```
```

The Excalidraw plugin renders the code block as an interactive canvas.

**Mermaid** outputs a Markdown code block:

```markdown
# Workflow

```mermaid
graph TB
    A[Start] --> B[Process]
    B --> C[End]
```
```

**Canvas** outputs JSON that matches the JSON Canvas spec:

```json
{
  "version": 1,
  "root": {
    "id": "root",
    "type": "root",
    "children": [...]
  }
}
```

### Error Prevention Strategies

- **List conflicts:** Detects `->` inside nested lists that would break Mermaid parsing and offers alternatives (subgraphs or indentation-based links).
- **Subgraph naming:** Warns when duplicate subgraph IDs would overwrite earlier definitions.
- **Special characters:** Escapes or replaces `#`, `(`, `)`, `{`, `}`, `|` in node labels to prevent syntax errors.

### Performance Considerations

Skills run as prompt-time LLM invocations, not as background services. The prompt includes:

- Full diagram spec (JSON Schema or Mermaid syntax)
- Trigger-word mappings
- Example input/output pairs
- Error-recovery instructions

No external dependencies are called at runtime; all logic is encoded in the prompt.

### Maintenance Status

The author explicitly labels this as **Experimental** with limited maintenance capacity. The focus is on demonstrating tool/system integration rather than maintaining the codebase. Bug reports should include reproducible cases (input + output + steps).

## Open Questions

- How does the skill handle extremely long prompts (10k+ tokens)? Is there a truncation or chunking strategy?
- Can custom diagram types be added beyond the seven Excalidraw presets and six Mermaid types?
- Does the Mermaid syntax error prevention work for complex nested graphs (e.g., state diagrams with submachines)?

## Relationships

- RELATES TO: [[model-claude-code|Model — Claude Code]]
- RELATES TO: [[claude-code-hooks-reference|Source — Claude Code Hooks Reference — Full Research]]
- RELATES TO: [[structured-context-is-proto-programming-for-ai-agents|Structured Context Is Proto-Programming for AI Agents]]
- RELATES TO: [[obsidian-notebooklm|Source — Obsidian + NotebookLM Integration]]

## Backlinks

[[model-claude-code|Model — Claude Code]]
[[src-claude-code-hooks-reference|Source — Claude Code Hooks Reference — Full Research]]
[[structured-context-is-proto-programming-for-ai-agents|Structured Context Is Proto-Programming for AI Agents]]
[[Source — Obsidian + NotebookLM Integration]]
