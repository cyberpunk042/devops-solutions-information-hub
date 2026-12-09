---
title: "Synthesis — kepano/obsidian-skills"
aliases:
  - "Synthesis — kepano Obsidian Skills"
  - "Obsidian Skills Ecosystem"
type: source-synthesis
domain: tools-and-platforms
status: synthesized
confidence: high
maturity: seed
created: 2026-12-07
updated: 2026-12-07
sources:
  - id: kepanoobsidian-skills
    type: documentation
    url: "https://github.com/kepano/obsidian-skills"
    file: raw/articles/kepanoobsidian-skills.md
    description: "Agent Skills for use with Obsidian following the Agent Skills specification."
    ingested: 2026-04-08
tags:
  - obsidian
  - agent-skills
  - obsidian-plugin
  - 2026-04
---

# Synthesis — kepano/obsidian-skills

## Summary

The `kepano/obsidian-skills` repository provides **agent skills** for Obsidian that follow the [Agent Skills specification](https://agentskills.io/specification), enabling compatibility with any skills-compatible agent including Claude Code and Codex CLI. The package includes five skills: `obsidian-markdown`, `obsidian-bases`, `json-canvas`, `obsidian-cli`, and `defuddle`. Installation supports three methods: marketplace, `npx skills`, and manual clone into the agent's skills directory.

## Source Reference

> [!info] Source card
>
> | Field | Value |
> |-------|-------|
> | **Title** | kepano/obsidian-skills |
> | **Type** | Documentation / GitHub repo |
> | **URL** | https://github.com/kepano/obsidian-skills |
> | **Ingested** | 2026-04-08 |
> | **Spec** | [Agent Skills specification](https://agentskills.io/specification) |
> | **Agents** | Claude Code, Codex CLI, OpenCode |
> | **Skills** | 5 |

## Skills Overview

| Skill | Purpose |
|-------|---------|
| `obsidian-markdown` | Create and edit Obsidian Flavored Markdown (`.md`) with wikilinks, embeds, callouts, properties |
| `obsidian-bases` | Create and edit Bases (`.base`) with views, filters, formulas, summaries |
| `json-canvas` | Create and edit JSON Canvas (`.canvas`) files with nodes, edges, groups, connections |
| `obsidian-cli` | Interact with Obsidian vaults via the Obsidian CLI (plugin and theme development) |
| `defuddle` | Extract clean markdown from web pages using `defuddle-cli`, removing clutter to save tokens |

## Installation Methods

### 1. Marketplace

```
/plugin marketplace add kepano/obsidian-skills
/plugin install obsidian@obsidian-skills
```

### 2. npx skills

```
npx skills add git@github.com:kepano/obsidian-skills.git
```

### 3. Manual clone

**Claude Code** — Copy contents to `/.claude` in vault root.

**Codex CLI** — Copy `skills/` directory to `~/.codex/skills`.

**OpenCode** — Clone full repo into `~/.opencode/skills/obsidian-skills`:

```sh
git clone https://github.com/kepano/obsidian-skills.git ~/.opencode/skills/obsidian-skills
```

> [!note] OpenCode requirement  
> Clone the *entire* repo—not just the inner `skills/` folder—so the structure is `~/.opencode/skills/obsidian-skills/skills/<skill-name>/SKILL.md`.

## Integration Notes

### Claude Code

- Place `/.claude` folder in vault root (or chosen Claude Code working directory).
- Follows official [Claude Skills documentation](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview).

### Codex CLI

- Standard skill format per Agent Skills specification.
- Skills become active after restart.

### OpenCode

- Auto-discovers all `SKILL.md` files under `~/.opencode/skills/`.
- No `opencode.json` edits required.
- Skills available after restart.

## Key Insights

### 1. Spec-Compliance Guarantees Interoperability

All five skills follow the [Agent Skills specification](https://agentskills.io/specification), ensuring they work with *any* skills-compatible agent (Claude Code, Codex CLI, OpenCode). This avoids vendor lock-in and allows users to switch agents without reinstalling skills.

### 2. Three Installation Paths Cover Mainstream Workflows

| Path | Best For | Notes |
|------|----------|-------|
| Marketplace | Quick setup, no CLI | Auto-managed updates |
| `npx skills` | CLI users, Git access | Direct GitHub install |
| Manual clone | Dev/test, custom paths | Full repo control |

OpenCode requires cloning the *full* repo (not just `skills/`), otherwise auto-discovery fails.

### 3. Domain-Specific Skill Coverage

The package fills gaps in Obsidian-native workflows:
- **Markdown & Bases** — Primary Obsidian note formats
- **JSON Canvas** — Visual canvas editing via structured JSON
- **Obsidian CLI** — Plugin and theme development automation
- **Defuddle** — Web content cleanup (token-efficient RAG prep)

## Relationships

| Related Page | Relationship |
|--------------|--------------|
| [[agent-skills-specification]] | The official specification these skills follow |
| [[obsidian-cli]] | Obsidian CLI integration for plugin and theme development |
| [[notebooklm-skills]] | Similar skills package for NotebookLM |
| [[obsidian-ecosystem]] | Obsidian's broader plugin and skill ecosystem |

## See Also

- [[obsidian-cli]] — Command-line interface for Obsidian operations
- [[notebooklm-skills]] — Skills package for NotebookLM
- [[agent-skills-specification]] — The specification these skills implement

---

<!-- project: path:/home/jfortin/devops-solutions-information-hub -->
