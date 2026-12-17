---
title: "Six-File Context Methodology"
type: source-synthesis
domain: methodology
status: synthesized
confidence: high
maturity: seed
created: 2026-12-17
updated: 2026-12-17
sources:
  - id: Six-File+Context+Methodology
    type: dump
    url: "file://raw/dumps/Six-File+Context+Methodology/README.md"
    ingested: 2026-05-15
tags:
  - ai-driven-development
  - context-engineering
  - spec-driven-development
---

# Synthesis: Six-File Context Methodology

## Summary

The Six-File Context Methodology is a system for AI-driven development that establishes six structured context files before any code is written. These files give coding agents the foundational understanding they need to build consistently across sessions. The methodology shifts responsibility from "AI, figure it out" to "AI, execute what I've already figured out," with the developer as the architect and the AI as the implementation engine. The six files are: `project-overview.md`, `architecture.md`, `code-standards.md`, `ai-workflow-rules.md`, `ui-context.md`, and `progress-tracker.md`. Each serves a specific purpose in defining what is being built, how it fits together, what rules must be followed, and where the project currently stands.

## Source Reference

> [!info] Source card
>
> | Field | Value |
> |-------|-------|
> | **Title** | From Idea to Product: The AI-Driven Developer's Playbook |
> | **Author** | JavaScript Mastery |
> | **Type** | Documentation (README) |
> | **File** | `raw/dumps/Six-File+Context+Methodology/README.md` |
> | **Ingested** | 2026-05-15 |
> | **URL** | https://github.com/javascript-mastery/ai-builders-playbook |

## Context

This methodology addresses two common failure modes in AI-assisted development:

1. **Vibe coding collapse**: AI produces initial code quickly but then contradicts itself as decisions compound without a foundation
2. **Feature drift**: AI forgets architectural decisions between sessions because it has no persistent memory

Both failures stem from the same root cause: developers did not give the agent a system to work within before building. The Six-File Context System solves this by externalizing the thinking before the first prompt is sent.

The methodology was created alongside the Ghost AI build, a real-time collaborative system design tool built entirely using AI-driven development. All concepts in the playbook were used in practice, not invented in theory.

## Core Principle

**You are the architect. The AI is the implementation engine.**

The thinking — what you're building, how it fits together, what the rules are, where boundaries lie — stays with you. Always. The AI executes that thinking at speed. It does not replace it.

Most developers who struggle with AI are trying to outsource the thinking. They give the agent a vague goal and expect it to figure out the system design, architecture, component boundaries, naming conventions, and data flow on its own. Sometimes it gets lucky. Usually it doesn't. And when it doesn't, the developer blames the tool.

The developers who build serious things with AI bring the thinking first. They design the system before the agent touches the code. They define the rules before the first prompt is sent. And then they use AI to execute that system at a speed no human could match alone.

## The Six Context Files

### 1. project-overview.md

**Purpose**: Defines what you are building and why — goals, core user flow, features, scope boundaries, and success criteria.

**Why it matters**: This is the file your agent uses to understand intent when a spec is ambiguous. The out-of-scope section is particularly important — explicitly listing what you are not building tells the agent not to suggest dependencies or write code for features you don't need yet.

**AI prompt to generate**:
```
Based on our conversation about my project, help me write a project-overview.md file.
It should include:
- A one paragraph overview of what the application does
- A numbered list of goals
- A step-by-step core user flow from start to finish
- A features section broken down by category
- An in-scope section listing what we are building
- An out-of-scope section listing what we are not building
- A success criteria section defining what done looks like

My project: [paste your idea and key decisions]
Write it in plain Markdown. Be specific and concrete. Avoid vague language.
```

### 2. architecture.md

**Purpose**: Defines the full technology stack, system boundaries, storage model, auth model, and invariants the codebase must never violate.

**Why it matters**: Without this file, the agent makes reasonable-looking architectural decisions that slowly corrupt the codebase. The invariants section is what separates a good architecture file from a great one — invariants are rules the system must never violate.

**AI prompt to generate**:
```
Help me write an architecture.md file for my project.
It should include:
- A stack table with each layer, technology, and its role
- System boundaries which folder owns which responsibility
- Storage model what goes in the database vs file storage vs cache
- Auth and access model how authentication and ownership work
- Any AI or background task models if relevant
- Invariants — rules the codebase must never violate

My stack and key decisions: [paste your technology choices]
Write it in plain Markdown with tables where appropriate. Be specific.
The invariants section should have at least four rules.
```

### 3. code-standards.md

**Purpose**: Defines TypeScript conventions, framework patterns, API route structure, file organization, and styling rules.

**Why it matters**: Without code standards, the agent drifts — patterns change across features, types are handled inconsistently, components are structured differently. Small inconsistencies create a codebase that is hard to read, hard to extend, and hard to hand off.

### 4. ai-workflow-rules.md

**Purpose**: Defines how the agent should behave while building — scoping rules, when to split work, how to handle missing requirements, and verification before moving on.

**Why it matters**: This file is what makes the agent disciplined. Without it, the agent goes too broad, combines unrelated concerns in a single prompt, makes assumptions about missing requirements, and skips verification.

### 5. ui-context.md

**Purpose**: Defines the visual language — color tokens, typography, border radius scale, component library conventions, layout patterns, and icon usage.

**Why it matters**: Without this file, the agent guesses every visual decision. It uses raw color values instead of tokens. It applies inconsistent border radii. It mixes component patterns across features.

This file is different from the others — you design it first, then document it. Start with a conversation:
```
I'm building [describe your app]. Help me design a color token system for it.
The aesthetic I want: [describe the feel — dark/light, technical/friendly, minimal/rich, etc.]
Generate:
- A complete color palette with semantic token names and hex values
- Typography recommendations
- Border radius scale
- Any accent color variants if relevant
```

### 6. progress-tracker.md

**Purpose**: Tracks the current phase, what's complete, what's in progress, what's coming next, open questions, architecture decisions, and session notes.

**Why it matters**: This is the only file that changes constantly throughout the build. And it's the most important file for long builds. AI agents have no memory between sessions. The progress tracker is how you restore full context in a single prompt.

**Template**:
```markdown
# Progress Tracker

Update this file after every meaningful implementation change.

## Current Phase

- [phase name]

## Current Goal

- [what you are building right now]

## Completed

- None yet.

## In Progress

- None yet.

## Next Up

- [first unit to build]

## Open Questions

- [any unresolved decisions]

## Architecture Decisions

- [decisions made that affect the system design]

## Session Notes

- [context needed to resume in the next session]
```

## Spec-Driven Development

The methodology pairs the Six-File Context System with **spec-driven development** — planning the entire build upfront, breaking it into specific, scoped, verifiable units before a single line of code is written.

### Unit Rules

- It produces one visible, verifiable result
- It stays within one system boundary — don't mix UI changes with database changes with background tasks in one unit
- It has a checklist of conditions that must be true before it's considered complete
- It can be built in a single focused session without needing to make decisions that belong in another unit

### Spec File Pattern

Each unit gets its own spec file with five sections:

1. **Goal**: One or two sentences. What does this unit produce when complete?
2. **Design**: Visual and structural decisions specific to this unit.
3. **Implementation**: Broken into sub-sections — one per component or system boundary.
4. **Dependencies**: Any packages this unit needs that aren't already installed.
5. **Verification checklist**: A list of specific conditions that must be true before this unit is complete.

### Build Plan Rules

- Dependencies first
- Security before functionality
- Backend before frontend wiring
- UI shells before real data
- Install dependencies just in time

## Entry Point: CLAUDE.md / AGENTS.md

Every major coding agent has an entry point file that tells it where to look before doing anything. Use whichever filename matches your coding agent:

- **Claude Code** reads `CLAUDE.md`
- **Codex and GitHub Copilot** use `AGENTS.md`
- **Cursor** has `.cursorrules`
- **Windsurf** has its own convention

The content and purpose are identical — one file at the root that the agent reads first, every session.

**Template**:
```markdown
## Application Building Context

Read the following files in order before implementing or making any architectural decision:

1. `context/project-overview.md` — product definition, goals, features, and scope
2. `context/architecture.md` — system structure, boundaries, storage model, and invariants
3. `context/ui-context.md` — theme, colors, typography, and component conventions
4. `context/code-standards.md` — implementation rules and conventions
5. `context/ai-workflow-rules.md` — development workflow, scoping rules, and delivery approach
6. `context/progress-tracker.md` — current phase, completed work, open questions, and next steps

Update `context/progress-tracker.md` after each meaningful implementation change.

If implementation changes the architecture, scope, or standards documented in the context files, update the relevant file before continuing.
```

## Workflow in Brief

1. Have a conversation with a planning AI to clarify the system
2. Generate the six context files using the provided prompts
3. Break the build into units following the spec-driven development rules
4. For each unit: read the spec file, implement exactly as specified, update progress-tracker
5. Update progress-tracker after every meaningful implementation change

## Template Files

The methodology includes blank templates in `templates/context/`:
- `project-overview.md`
- `architecture.md`
- `code-standards.md`
- `ai-workflow-rules.md`
- `ui-context.md`
- `progress-tracker.md`

## Key Insights

### Architectural Thinking Externalization

The methodology's core insight is that **thinking must be externalized before execution**. The developer's role shifts from "AI, figure it out" to "AI, execute what I've already figured out." This separation of concerns — architect vs implementation engine — is what enables predictable, large-scale AI-assisted development.

### Failure Mode Prevention

Two failure modes dominate AI-assisted development:

1. **Vibe coding collapse**: Code builds quickly but then contradicts itself due to missing foundational decisions
2. **Feature drift**: AI forgets architectural decisions between sessions because it has no persistent memory

Both stem from the same root cause: developers did not give the agent a system to work within before building. The Six-File Context System solves this by externalizing the thinking.

### Session Boundary Management

AI agents have no memory between sessions. The `progress-tracker.md` file is the only mechanism that restores full context in a single prompt. Without it, developers spend 15 minutes of every session re-explaining their own project to the agent.

### Spec-Driven Development is Non-Negotiable

Instead of prompting feature by feature, spec-driven development requires planning the entire build upfront, breaking it into specific, scoped, verifiable units before a single line of code is written. Each unit has a spec file that defines exactly what done looks like.

### Just-In-Time Dependency Installation

Installing dependencies just in time (not upfront) reduces context noise and prevents the agent from reaching for tools it shouldn't be using yet. The agent should only know about packages when they first unlock real behavior in a unit.

### Visual Tokenization

Without `ui-context.md`, the agent guesses every visual decision. With it, the agent never needs to invent a color, apply a border radius, or choose a component pattern — every visual decision is defined in the file.

## Relationships

| Related Page | Relationship |
|--------------|--------------|
| [[ingestion-queue]] | This source was added to the ingestion queue on 2026-05-15 |
| [[ecosystem-projects]] | The Ghost AI build is a real-world example of this methodology in practice |
| [[continuous-evolution-loop]] | The methodology supports steady, incremental progress driven by identified need |
| [[spec-driven-development]] | The spec file pattern is a concrete implementation of spec-driven development |

## See Also

- [[ingestion-queue]] — Priority-based ordering of ingestion candidates
- [[ecosystem-projects]] — Real-world examples of methodology application
- [[continuous-evolution-loop]] — The principle of steady, incremental progress
- [[source-synthesis:structured-prompt-driven-development-spdd]] — Related methodology for prompt engineering

---

<!-- project: path:/home/jfortin/devops-solutions-information-hub -->

## Backlinks

[[Six-File+Context+Methodology/templates/context/ui-context.md|Six-File Context Methodology — ui-context.md template]]
[[Six-File+Context+Methodology/templates/context/ai-workflow-rules.md|Six-File Context Methodology — ai-workflow-rules.md template]]
[[Six-File+Context+Methodology/templates/context/progress-tracker.md|Six-File Context Methodology — progress-tracker.md template]]
[[Six-File+Context+Methodology/templates/context/project-overview.md|Six-File Context Methodology — project-overview.md template]]
[[Six-File+Context+Methodology/templates/context/code-standards.md|Six-File Context Methodology — code-standards.md template]]
[[Six-File+Context+Methodology/templates/context/architecture.md|Six-File Context Methodology — architecture.md template]]
