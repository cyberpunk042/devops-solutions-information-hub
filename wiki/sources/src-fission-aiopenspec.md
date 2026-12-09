---
title: "Synthesis — OpenSpec — Spec-Driven Development for AI Coding Assistants"
type: source-synthesis
domain: ai-agents
status: synthesized
confidence: high
maturity: seed
layer: 1
created: 2026-12-05
updated: 2026-12-05
sources:
  - id: fission-aiopenspec
    type: documentation
    url: "https://github.com/Fission-AI/OpenSpec"
    file: raw/articles/fission-aiopenspec.md
    description: "OpenSpec README and documentation — spec-driven development framework for AI coding assistants with OPSX workflow, slash commands for 21+ tools, CLI management, delta specs, and schema customization."
    author: Tabish Bidiwale
    published: 2026-04-14
    ingested: 2026-04-14
tags:
  - openspec
  - spec-driven-development
  - ai-agents
  - anthropic
  - claude-code
  - cursor
  - windsurf
  - slash-commands
  - workflow
  - brownfield
---

# Synthesis — OpenSpec — Spec-Driven Development for AI Coding Assistants

## Summary

OpenSpec (`@fission-ai/openspec` npm package) is a lightweight spec-driven development framework that aligns humans and AI coding assistants before any code is written. It adds a specification layer that locks intent in structured artifacts (proposal, specs, design, tasks) before implementation, giving deterministic, reviewable outputs. Key characteristics:

- **Two-folder model**: `openspec/specs/` (source of truth) vs `openspec/changes/` (proposed modifications with delta specs)
- **Two workflows**: Legacy phase-locked commands (`/openspec:proposal`, `/openspec:apply`, `/openspec:archive`) and new action-based OPSX (`/opsx:propose`, `/opsx:explore`, `/opsx:apply`, `/opsx:archive`, plus expanded workflows)
- **21+ AI tools supported**: Native slash commands for Claude Code, Cursor, Windsurf, Continue, GitHub Copilot, Amazon Q, Cline, RooCode, Kilo Code, OpenCode, Qoder, Qwen Code, and more
- **Delta spec format**: `## ADDED`, `## MODIFIED`, `## REMOVED`, `## RENAMED` sections at requirement level for semantic merging
- **Schema customization**: Project-local schemas and schema management commands (`schema init`, `schema fork`, `schema validate`, `schema which`)
- **Telemetry opt-out**: Anonymous usage stats for command names and versions only (`OPENSPEC_TELEMETRY=0` or `DO_NOT_TRACK=1`)

> [!info] Source Reference
> | Attribute | Value |
> |-----------|-------|
> | Source | OpenSpec README and deep-fetch documentation |
> | URL | `https://github.com/Fission-AI/OpenSpec` |
> | Type | Official documentation |
> | Date | Ingested 2026-04-14 |
> | Key claim | Spec-driven development locks intent before implementation, eliminating vague prompts and unpredictable results |

## Key Insights

**1. Two-folder model separates source of truth from proposed changes.**

`openspec/specs/` contains the current behavior (source of truth), while `openspec/changes/<change-name>/` holds proposals with artifacts and delta specs. This separation enables parallel work streams without conflicts and makes diffs explicit and manageable.

**2. OPSX workflow replaces phase-locked commands with action-based artifacts.**

Legacy workflow linearized: proposal → apply → archive, with no easy backtracking. OPSX uses actions on a change (`explore`, `new`, `continue`, `ff`, `apply`, `verify`, `sync`, `archive`) where any artifact can be edited anytime. The artifact graph tracks state automatically.

**3. Slash command syntax varies by AI tool.**

Tools use different prefixes: colon (`/opsx:propose` for Claude Code, Qoder, Gemini CLI), hyphen (`/opsx-propose` for Cursor, Windsurf, Copilot), or full slash (`/openspec-proposal` for legacy tools). Agent skills are auto-generated and stored in `.claude/skills/` (and equivalent for other tools).

**4. Delta spec format supports semantic merging at the requirement level.**

Deltas use section headers:
- `## ADDED Requirements` — New capabilities with full requirement + scenarios
- `## MODIFIED Requirements` — Updated behavior (complete updated text)
- `## REMOVED Requirements` — Deprecated features with reason and migration notes
- `## RENAMED Requirements` — Rename preserving content

Archive parses these at the requirement level, not brittle header matching.

**5. Schema customization enables team-specific workflows.**

Built-in schemas (`spec-driven`, `spec-driven-legacy`) define artifact flows. Project-local schemas in `openspec/schemas/` override or extend them. Commands (`schema init`, `fork`, `validate`) manage schemas. Schema precedence: project → user → package.

**6. CLI commands support both interactive human use and programmatic agent use.**

Human commands (`init`, `view`, `config edit`, `feedback`, `completion install`) are interactive. Agent-compatible commands (`list`, `show`, `validate`, `status`, `instructions`, `templates`, `schemas`) support `--json` output. Status output shows artifact completion progress (`artifacts: [{id, outputPath, status}]`).

**7. OpenSpec works best with high-reasoning models (Opus 4.5, GPT 5.2).**

Model selection affects both planning and implementation quality. Context hygiene benefits from clearing context before implementation and maintaining it throughout the session.

## Deep Analysis

### OPSX Commands — Action-Based Workflow

| Command | Purpose |
|---------|---------|
| `/opsx:explore` | Think through ideas before committing to a change |
| `/opsx:new` | Start a new change scaffold (expanded workflow) |
| `/opsx:continue` | Create the next artifact based on dependencies |
| `/opsx:ff` | Fast-forward: create all planning artifacts at once |
| `/opsx:apply` | Implement tasks from the change |
| `/opsx:verify` | Validate implementation matches artifacts |
| `/opsx:sync` | Merge delta specs into main specs |
| `/opsx:archive` | Archive a completed change |
| `/opsx:bulk-archive` | Archive multiple changes with conflict detection |
| `/opsx:onboard` | Guided 15-minute walkthrough of complete workflow |

### Supported AI Tools (Native Slash Commands)

| Tool | Directory / Format |
|------|--------------------|
| Amazon Q Developer | `.amazonq/prompts/` |
| Antigravity | `.agent/workflows/` |
| Auggie | `.augment/commands/` |
| Claude Code | `/openspec:proposal`, `/openspec:apply`, `/openspec:archive` |
| Cline | `.clinerules/workflows/` |
| CodeBuddy Code | `.codebuddy/commands/` |
| Codex | Global: `~/.codex/prompts` |
| Continue | `.continue/prompts/` |
| CoStrict | `.cospec/openspec/commands/` |
| Crush | `.crush/commands/openspec/` |
| Cursor | `/openspec-proposal`, `/openspec-apply`, `/openspec:archive` |
| Factory Droid | `.factory/commands/` |
| Gemini CLI | `.gemini/commands/openspec/` |
| GitHub Copilot | `.github/prompts/` |
| iFlow | `.iflow/commands/` |
| Kilo Code | `.kilocode/workflows/` |
| OpenCode | `/openspec-proposal`, `/openspec:apply`, `/openspec:archive` |
| Qoder | `.qoder/commands/openspec/` |
| Qwen Code | `.qwen/commands/` |
| RooCode | `.roo/commands/` |
| Windsurf | `.windsurf/workflows/` |

### CLI Command Categories

| Category | Commands |
|----------|----------|
| Setup | `init`, `update` |
| Browsing | `list`, `view`, `show` |
| Validation | `validate` |
| Lifecycle | `archive` |
| Workflow | `status`, `instructions`, `templates`, `schemas` |
| Schemas | `schema init`, `schema fork`, `schema validate`, `schema which` |
| Config | `config` |
| Utility | `feedback`, `completion` |

### Installation Options

- **npm**: `npm install -g @fission-ai/openspec@latest`
- **Nix**: `nix run github:Fission-AI/OpenSpec -- init` or `nix profile install github:Fission-AI/OpenSpec`
- **Flake**: Add `inputs.openspec.url = "github:Fission-AI/OpenSpec";` to `flake.nix`

### Telemetry and Privacy

- Collects only command names and version
- No arguments, paths, content, or PII
- Automatically disabled in CI
- Opt-out: `export OPENSPEC_TELEMETRY=0` or `export DO_NOT_TRACK=1`

### Change Folder Structure

```
openspec/changes/<change-name>/
├── .openspec.yaml          # Metadata (schema, created date)
├── proposal.md             # Why and what changes
├── specs/                  # Delta specs (ADDED/MODIFIED/REMOVED/RENAMED)
│   └── <domain>/
│       └── spec.md
├── design.md               # Technical approach (optional)
└── tasks.md                # Implementation checklist
```

### Archive Process

1. Validates the change (unless `--no-validate`)
2. Prompts for confirmation (unless `--yes`)
3. Merges delta specs into `openspec/specs/`
4. Moves change folder to `openspec/changes/archive/YYYY-MM-DD-<name>/`

### Verification Dimensions

| Dimension | Validates |
|-----------|-----------|
| **Completeness** | All tasks done, all requirements implemented, scenarios covered |
| **Correctness** | Implementation matches spec intent, edge cases handled |
| **Coherence** | Design decisions reflected in code, patterns consistent |

## Open Questions

- What is the versioning strategy for `agent_toolset_20260401`? Will a `20261001` toolset appear, and what migration path exists?
- How does `setting_sources: ["user", "project", "local"]` interact with `ClaudeAgentOptions` when both specify conflicting values for the same field?
- What is the maximum number of named `AgentDefinition` objects supported per session before context overhead becomes prohibitive?
- How does `PreCompact` interact with structured output requirements?
- Is `bypassPermissions` mode available in API-hosted Managed Agents sessions, or is it SDK-only?

## Relationships

- **PROVIDES** [[openspec|OpenSpec]] — Spec-driven development framework for AI coding assistants
- **RELATES TO** [[anthropic-building-effective-ai-agents|Synthesis — Anthropic — Building Effective AI Agents — 5 Canonical Workflow Patterns]]
- **RELATES TO** [[claude-agent-sdk|Claude Agent SDK]]
- **RELATES TO** [[model-skills-commands-hooks|Model — Skills, Commands, and Hooks]]
- **RELATES TO** [[model-claude-code|Model — Claude Code]]

## Backlinks

[[openspec|OpenSpec]]
[[anthropic-building-effective-ai-agents|Synthesis — Anthropic — Building Effective AI Agents — 5 Canonical Workflow Patterns]]
[[claude-agent-sdk|Claude Agent SDK]]
[[model-skills-commands-hooks|Model — Skills, Commands, and Hooks]]
[[model-claude-code|Model — Claude Code]]
