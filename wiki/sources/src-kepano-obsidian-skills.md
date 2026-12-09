---
title: "Synthesis — kepano/obsidian-skills — Official Obsidian Agent Skills"
type: source-synthesis
domain: tools-and-platforms
status: synthesized
confidence: high
maturity: seed
layer: 1
created: 2026-12-06
updated: 2026-12-06
sources:
  - id: kepano-obsidian-skills
    type: documentation
    url: https://github.com/kepano/obsidian-skills
    file: raw/articles/kepanoobsidian-skills.md
    title: kepano/obsidian-skills
    ingested: 2026-04-08
tags: [obsidian, agent-skills, specification, claude-code, codex-cli, opencode, skill-specification, source-synthesis]
---

# Synthesis — kepano/obsidian-skills — Official Obsidian Agent Skills

## Summary

kepano/obsidian-skills is the official repository of AI agent skills for Obsidian, created by Obsidian's creator (Osk) and maintained by Ke. The skills follow the [Agent Skills specification](https://agentskills.io/specification) and enable AI coding agents (Claude Code, Codex CLI, OpenCode) to create, read, and edit Obsidian-specific formats including Markdown with wikilinks, Bases (structured databases), JSON Canvas, and Obsidian CLI operations. The repository also includes defuddle, a web extraction tool that cleans web pages for AI processing. Five skills ship in this repository, providing canonical format definitions and basic capabilities that community extensions can build upon.

> [!info] Source Reference
>
> | Field | Value |
> |-------|-------|
> | **Repository** | kepano/obsidian-skills |
> | **Author** | Ke (Osk) |
> | **URL** | https://github.com/kepano/obsidian-skills |
> | **Type** | Official agent skills |
> | **Ingested** | 2026-04-08 |
> | **Skill specification** | agentskills.io |

## Key Insights

### 1. Five Official Skills for Obsidian Formats

The repository provides five distinct skills covering the core Obsidian content ecosystem:

| Skill | Purpose |
|-------|---------|
| obsidian-markdown | Create and edit Obsidian Flavored Markdown with wikilinks, embeds, callouts, properties |
| obsidian-bases | Create and edit Bases (structured databases with views, filters, formulas) |
| json-canvas | Create and edit JSON Canvas files with nodes, edges, groups |
| obsidian-cli | Interact with Obsidian vaults via CLI (plugin/theme development) |
| defuddle | Extract clean markdown from web pages, removing clutter to save tokens |

### 2. Multiple Installation Modes

Each skill can be installed via three pathways:

- **Marketplace**: `plugin marketplace add kepano/obsidian-skills`
- **npx skills**: `npx skills add git@github.com:kepano/obsidian-skills.git`
- **Manual**: Clone into agent-specific directory (`.claude/`, `~/.codex/skills/`, `~/.opencode/skills/`)

OpenCode requires the full repo clone (not just inner skills folder) to enable auto-discovery.

### 3. Cross-Agent Compatibility

Skills follow the agentskills.io specification and work with:
- Claude Code (plugin marketplace + manual installation)
- Codex CLI (skills directory placement)
- OpenCode (auto-discovery under `~/.opencode/skills/`)

This cross-platform support confirms SKILL.md as a de facto universal format.

### 4. defuddle as Ingestion Optimizer

The defuddle skill extracts clean markdown from web pages by removing clutter (ads, nav, sidebars). This directly supports wiki ingestion workflows by providing AI-optimized web content that reduces token waste and improves signal-to-noise ratio.

## Source Reference

> [!info] Source card
>
> | Field | Value |
> |-------|-------|
> | **Repository** | kepano/obsidian-skills |
> | **Author** | Ke (Osk) |
> | **URL** | https://github.com/kepano/obsidian-skills |
> | **Ingested** | 2026-04-08 |
> | **Skill specification** | agentskills.io |
> | **Purpose** | Official agent skills for Obsidian |

## Installation Details

### Marketplace (Claude Code)

```
/plugin marketplace add kepano/obsidian-skills
/plugin install obsidian@obsidian-skills
```

### npx skills (Generic)

```
npx skills add git@github.com:kepano/obsidian-skills.git
```

### Manual Installation

#### Claude Code

Add contents to `/.claude` folder in vault root (or whichever folder Claude Code is using). See [official Claude Skills documentation](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview).

#### Codex CLI

Copy `skills/` directory into Codex skills path (typically `~/.codex/skills`). See [Agent Skills specification](https://agentskills.io/specification) for standard format.

#### OpenCode

Clone entire repo into OpenCode skills directory:

```sh
git clone https://github.com/kepano/obsidian-skills.git ~/.opencode/skills/obsidian-skills
```

Do not copy only inner `skills/` folder — clone full repo so structure is `~/.opencode/skills/obsidian-skills/skills/<skill-name>/SKILL.md`.

OpenCode auto-discovers all `SKILL.md` files under `~/.opencode/skills/`. No config changes needed. Skills available after restart.

## Skills Specification

### obsidian-markdown

Create and edit Obsidian Flavored Markdown (`.md`) with:
- Wikilinks (`[[page]]`)
- Embeds (`![[page]]`)
- Callouts (`> [!info]`)
- Properties (YAML frontmatter)
- Other Obsidian-specific syntax

### obsidian-bases

Create and edit Bases (`.base`) with:
- Views (grid, gallery, list)
- Filters
- Formulas
- Summaries

### json-canvas

Create and edit JSON Canvas (`.canvas`) files with:
- Nodes
- Edges
- Groups
- Connections

### obsidian-cli

Interact with Obsidian vaults via CLI:
- Plugin development
- Theme development
- Full CLI command coverage

### defuddle

Extract clean markdown from web pages:
- Remove ads, navigation, sidebars
- Clean clutter to save tokens
- AI-optimized output

## Relationships

- **DERIVED FROM** [[src-kepanoobsidian-skills|kepano/obsidian-skills (raw documentation)]]
- **RELATES TO** [[obsidian-knowledge-vault|Obsidian Knowledge Vault]]
- **RELATES TO** [[obsidian-cli|Obsidian CLI]]
- **RELATES TO** [[claude-code-skills|Claude Code Skills]]
- **RELATES TO** [[skills-architecture-patterns|Skills Architecture Patterns]]
- **RELATES TO** [[llm-wiki-pattern|LLM Wiki Pattern]]
- **EXTENDS** [[agent-skills-specification|Agent Skills Specification]]

## Backlinks

[[obsidian-skills-ecosystem|Obsidian Skills Ecosystem]]
[[obsidian-knowledge-vault|Obsidian Knowledge Vault]]
[[obsidian-cli|Obsidian CLI]]
[[claude-code-skills|Claude Code Skills]]
[[skills-architecture-patterns|Skills Architecture Patterns]]
[[llm-wiki-pattern|LLM Wiki Pattern]]
[[agent-skills-specification|Agent Skills Specification]]
