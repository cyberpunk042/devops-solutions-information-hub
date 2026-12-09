---
title: Spec Kit — Spec-Driven Development Toolkit
slug: githubspec-kit
original: githubspec-kit.md
domain: tools-and-platforms
type: source-synthesis
confidence: high
created: 2026-12-07
updated: 2026-12-07
status: synthesized
sources:
  - id: 1
    name: githubspec-kit.md
    path: raw/articles/githubspec-kit.md
    type: file
    file: raw/articles/githubspec-kit.md
tags:
  - spec-driven-development
  - github
  - tooling
  - ai-agents
---

# Spec Kit — Spec-Driven Development Toolkit

**Source:** https://github.com/github/spec-kit  
**Ingested:** 2026-12-07  
**Type:** documentation

## Summary

Spec Kit is an open-source toolkit developed by GitHub that enables **Spec-Driven Development (SDD)** — a methodology where specifications become executable artifacts that directly generate working implementations, rather than being discarded scaffolding after implementation. The toolkit provides templates, scripts, and a CLI (`specify`) that guide development teams through a structured workflow: constitution → specification → plan → tasks → implementation. It supports multiple AI coding assistants and can be extended via plugins (extensions and presets).

## Key Insights

### Core Philosophy

Spec-Driven Development emphasizes:

- **Intent-driven development** — specifications define the "*what*" before the "*how*"
- **Rich specification creation** — using guardrails and organizational principles
- **Multi-step refinement** — rather than one-shot code generation from prompts
- **Heavy reliance on advanced AI model capabilities** — for specification interpretation and implementation

### Development Workflow

The SDD lifecycle consists of six main phases:

| Phase | Focus | Key Activities |
|-------|-------|----------------|
| **0-to-1 Development** | Generate from scratch | Start with high-level requirements → generate specifications → plan implementation steps → build production-ready applications |
| **Creative Exploration** | Parallel implementations | Explore diverse solutions → support multiple technology stacks & architectures → experiment with UX patterns |
| **Iterative Enhancement** | Brownfield modernization | Add features iteratively → modernize legacy systems → adapt processes |

### Supported AI Agents

Spec Kit supports 20+ AI coding assistants including Claude Code, GitHub Copilot, Cursor, Qwen Code, Gemini CLI, Codex CLI, Windsurf, Junie, Kiro CLI, Amp, Auggie CLI, CodeBuddy CLI, Forge, opencode, Pi Coding Agent, Kilo Code, Tabnine CLI, Mistral Vibe, Kimi Code, iFlow CLI, Trae, SHAI, IBM Bob, and Antigravity.

### Extension System

Spec Kit can be tailored through **extensions** (add new capabilities) and **presets** (customize workflows). Extension categories include docs, code, process, integration, and visibility. Notable community extensions include AIDE, MAQA, FixIt, CI Guard, DocGuard, MemoryLint, and Spec Refine.

## Relationships

- **Related to:** [[tools-and-platforms/structured-prompt-driven-development-spdd]] — SDD methodology foundation
- **Related to:** [[devops-control-plane-docs-architecture]] — DevOps Control Plane integration
- **Related to:** [[devops-control-plane-claude]] — Claude Code agent configuration

## Overview

Spec Kit is an open-source toolkit developed by GitHub that enables **Spec-Driven Development (SDD)** — a methodology where specifications become executable artifacts that directly generate working implementations, rather than being discarded scaffolding after implementation.

The toolkit provides templates, scripts, and a CLI (`specify`) that guide development teams through a structured workflow: constitution → specification → plan → tasks → implementation. It supports multiple AI coding assistants and can be extended via plugins (extensions and presets).

## Core Philosophy

Spec-Driven Development emphasizes:

- **Intent-driven development** — specifications define the "*what*" before the "*how*"
- **Rich specification creation** — using guardrails and organizational principles
- **Multi-step refinement** — rather than one-shot code generation from prompts
- **Heavy reliance on advanced AI model capabilities** — for specification interpretation and implementation

## Development Workflow

The SDD lifecycle consists of six main phases:

| Phase | Focus | Key Activities |
|-------|-------|----------------|
| **0-to-1 Development** | Generate from scratch | Start with high-level requirements → generate specifications → plan implementation steps → build production-ready applications |
| **Creative Exploration** | Parallel implementations | Explore diverse solutions → support multiple technology stacks & architectures → experiment with UX patterns |
| **Iterative Enhancement** | Brownfield modernization | Add features iteratively → modernize legacy systems → adapt processes |

### Workflow Steps

1. **Establish project principles** — `/speckit.constitution` creates project governing principles (constitution) in `.specify/memory/constitution.md`
2. **Create project specifications** — `/speckit.specify` defines functional requirements and user stories
3. **Clarify requirements** — `/speckit.clarify` resolves ambiguities before planning (structured, coverage-based questioning)
4. **Generate implementation plan** — `/speckit.plan` specifies tech stack and architectural choices
5. **Break down into tasks** — `/speckit.tasks` creates actionable task list with dependency ordering and parallel markers
6. **Execute implementation** — `/speckit.implement` executes tasks in correct order, respecting dependencies

Optional quality gates:
- `/speckit.analyze` — cross-artifact consistency & coverage analysis
- `/speckit.checklist` — generate custom quality checklists (like "unit tests for English")

## CLI Reference

The `specify` CLI bootstraps projects and manages integrations.

### Basic Commands

```bash
# Initialize new project
specify init <PROJECT_NAME>

# Initialize in current directory
specify init --here
specify init . --ai claude

# Check installed tools and agent compatibility
specify check

# Show version
specify version
```

### Options (common)

| Option | Description |
|--------|-------------|
| `--ai <agent>` | AI assistant to use (claude, gemini, copilot, cursor-agent, qwen, codex, windsurf, junie, kiro-cli, etc.) |
| `--here` | Initialize in current directory instead of creating new one |
| `--force` | Force merge/overwrite when initializing in current directory |
| `--ai-skills` | Install Prompt.MD templates as agent skills (required for Codex) |
| `--no-git` | Skip git repository initialization |
| `--ignore-agent-tools` | Skip checks for AI agent tools like Claude Code |
| `--branch-numbering <strategy>` | `sequential` (001, 002, …) or `timestamp` (YYYYMMDD-HHMMSS) |

## Supported AI Agents

Spec Kit supports the following AI coding assistants:

| Agent | Support | Notes |
|-------|---------|-------|
| Claude Code | ✅ | Installs skills in `.claude/skills` |
| GitHub Copilot | ✅ | |
| Cursor | ✅ | |
| Qwen Code | ✅ | |
| Gemini CLI | ✅ | |
| Codex CLI | ✅ | Requires `--ai-skills`, installs to `.agents/skills` |
| Windsurf | ✅ | |
| Junie | ✅ | |
| Kiro CLI | ✅ | `--ai kiro-cli` |
| Amp | ✅ | |
| Auggie CLI | ✅ | |
| CodeBuddy CLI | ✅ | |
| Forge | ✅ | CLI tool: `forge` |
| opencode | ✅ | |
| Pi Coding Agent | ✅ | |
| Kilo Code | ✅ | |
| Tabnine CLI | ✅ | |
| Mistral Vibe | ✅ | |
| Kimi Code | ✅ | |
| iFlow CLI | ✅ | |
| Trae | ✅ | |
| SHAI (OVHcloud) | ✅ | |
| IBM Bob | ✅ | IDE-based |
| Antigravity (agy) | ✅ | Requires `--ai-skills` |

## Extension System

Spec Kit can be tailored through **extensions** (add new capabilities) and **presets** (customize workflows).

| Component | Purpose | Example |
|-----------|---------|---------|
| **Extension** | Add new commands/workflows | Jira integration, post-implementation code review, V-Model test traceability |
| **Preset** | Customize existing templates | Regulatory compliance format, domain-specific terminology, organizational standards |

### Extension Categories

- `docs` — reads, validates, or generates spec artifacts
- `code` — reviews, validates, or modifies source code
- `process` — orchestrates workflow across phases
- `integration` — syncs with external platforms (GitHub Issues, Jira, Azure DevOps, Confluence)
- `visibility` — reports on project health or progress

### Effect Types

- `Read-only` — produces reports without modifying files
- `Read+Write` — modifies files, creates artifacts, or updates specs

### Notable Community Extensions (selected)

| Extension | Category | Effect | Purpose |
|-----------|----------|--------|---------|
| AIDE | process | Read+Write | Structured 7-step workflow from vision through implementation |
| MAQA | process | Read+Write | Coordinator → feature → QA agent workflow with parallel worktree |
| FixIt | code | Read+Write | Spec-aware bug fixing — maps bugs to spec artifacts |
| CI Guard | process | Read-only | Spec compliance gates for CI/CD |
| DocGuard | docs | Read+Write | Canonical-Driven Development enforcement with automated checks |
| MemoryLint | process | Read+Write | Agent memory governance — audits boundary conflicts between AGENTS.md and constitution |
| Spec Refine | process | Read+Write | Update specs in-place, propagate changes to plan and tasks |

### Preset Examples

| Preset | Purpose |
|--------|---------|
| AIDE In-Place Migration | Adapts AIDE workflow for technology migrations (X → Y pattern) |
| Canon Core | Adapts SDD workflow to work with Canon extension |
| Multi-Repo Branching | Coordinates feature branch creation across multiple git repos |
| Pirate Speak | Transforms all SDD output into pirate vernacular |
| Table of Contents Navigation | Adds navigable ToC to spec.md, plan.md, and tasks.md |

## Project Directory Structure

After initialization, a project contains:

```text
.specify/
├── memory/
│   └── constitution.md           # Project governing principles
├── scripts/
│   ├── check-prerequisites.sh    # Pre-flight checks
│   ├── common.sh                 # Shared utilities
│   ├── create-new-feature.sh     # Branch/feature setup
│   ├── setup-plan.sh             # Plan scaffolding
│   └── update-claude-md.sh       # Context update
├── specs/
│   └── <feature-id>/             # Feature-specific directory
│       ├── spec.md               # Functional requirements
│       ├── plan.md               # Technical plan
│       ├── tasks.md              # Task breakdown
│       ├── contracts/            # API/protocol specs
│       ├── data-model.md         # Data model
│       └── research.md           # Tech stack research
└── templates/
    ├── spec-template.md
    ├── plan-template.md
    └── tasks-template.md
```

## Integration Architecture

Spec Kit's agent integrations use a **plugin-based architecture**:

- Each agent has its own subpackage under `src/specify_cli/integrations/<agent_key>/`
- Integration classes extend base classes (`IntegrationBase`, `MarkdownIntegration`, `TOMLIntegration`, `YamlIntegration`, `SkillsIntegration`)
- Registry (`INTEGRATION_REGISTRY`) is the single source of truth for Python integration metadata
- `specify init --ai <agent>` instantiates the appropriate integration class

### Priority Stack (runtime template resolution)

Templates are resolved top-down:

1. **Project-local overrides** — `.specify/templates/overrides/`
2. **Presets** — `.specify/presets/templates/`
3. **Extensions** — `.specify/extensions/templates/`
4. **Spec Kit Core** — `.specify/templates/`

## Community Walkthroughs

Community-contributed examples demonstrating SDD in action:

- **Greenfield .NET CLI tool** — Timezone Utility with GitHub Copilot agents
- **Greenfield Spring Boot + React platform** — LLM analytics platform
- **Brownfield ASP.NET CMS extension** — Docker Compose + REST API for existing CMS
- **Brownfield Java runtime extension** — Server Admin Console for Jakarta EE runtime
- **Brownfield Go / React dashboard** — Terminal-driven Hermes ground support system extension
- **Pirate-speak preset demo** — SDD in full pirate vernacular without changing tooling
- **AIDE extension demo** — Alternative 7-step workflow for family trading platform

## Prerequisites

- Linux/macOS/Windows
- Supported AI coding agent
- [uv](https://docs.astral.sh/uv/) for package management
- Python 3.11+
- Git

## References

- **Project:** https://github.com/github/spec-kit
- **Documentation:** https://github.github.io/spec-kit/
- **Community Extensions:** https://speckit-community.github.io/extensions/
- **Community Walkthroughs:** See above section
- **License:** MIT

## License

This synthesis was derived from the official Spec Kit repository documentation (MIT license). Original copyright © 2026 GitHub, Inc.

---

*Synthesis date:* 2026-12-07  
*Ingested from:* `raw/articles/githubspec-kit.md`  
*Status:* synthesized (source text retained in `raw/` for traceability)
