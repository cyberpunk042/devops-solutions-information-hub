---
title: "Six-File Context System — A Complete Workflow for AI-Driven Development"
type: source-synthesis
domain: tooling
status: synthesized
confidence: high
created: 2026-12-11
updated: 2026-12-11
sources:
  - id: raw/dumps/Six-File+Context+Methodology
    type: dump
    file: raw/dumps/Six-File+Context+Methodology/README.md
    ingested: 2026-08-20
    description: "Complete guide (999 lines) on the Six-File Context System by JavaScript Mastery, August 2026."
tags:
  - six-file-system
  - ai-driven-development
  - context-management
  - ai-agent-workflow
  - spec-driven-development
---

# Six-File Context System — A Complete Workflow for AI-Driven Development

**Author:** JavaScript Mastery  
**Date:** 2026  
**File:** `raw/dumps/Six-File+Context+Methodology/README.md`  
**Lines:** 999  
**Ingested:** 2026-08-20  

---

## Summary

The Six-File Context System is a structured methodology for AI-assisted software development that prevents "vibe coding collapse" and "feature drift" by establishing six persistent context files that travel with the project throughout its lifetime. These files give the AI coding agent everything it needs to understand intent, architecture, rules, and current state before executing any code.

The system consists of:

1. **project-overview.md** — Product definition, goals, features, scope boundaries, and success criteria
2. **architecture.md** — Technology stack, system boundaries, storage model, auth model, and invariants
3. **code-standards.md** — TypeScript conventions, framework patterns, API structure, and styling rules
4. **ai-workflow-rules.md** — How the agent should behave during development (scoping, verification, handling ambiguity)
5. **ui-context.md** — Visual language (color tokens, typography, border radius, component conventions)
6. **progress-tracker.md** — Current phase, completed work, open questions, and session notes

An additional **CLAUDE.md** (or AGENTS.md/.cursorrules) entry point file at the project root tells the agent to read all six context files in order before implementing anything.

---

## Key Insights

### Root Cause of AI Project Failure

Most AI-assisted projects fail due to one root cause: **the developer didn't give the agent a system to work within**. Without documented context, the agent guesses, leading to:

- **Vibe coding collapse** — Code looks impressive initially but falls apart when adding new features because every decision was a guess
- **Feature drift** — Agent forgets architectural decisions between sessions, contradicts earlier decisions, or overwrites intentional patterns

The solution is to build the system before writing any code — externalizing thinking with a planning AI, then documenting the output in the six context files.

### The Mindset Shift

You are the **architect**; the AI is the **implementation engine**. The thinking — what you're building, how it fits together, what the rules are — stays with you. The AI executes that thinking at speed.

---

## Key Concepts

### The Six Context Files

#### 1. project-overview.md

Defines what you are building and why. Includes:
- One-paragraph overview
- Numbered goals (measurable, not aspirational)
- Step-by-step core user flow
- Features broken down by category
- Explicit in-scope and out-of-scope sections
- Verifiable success criteria

**AI Prompt to Generate:**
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
```

#### 2. architecture.md

Defines the full technology stack, system boundaries, storage model, auth model, and **invariants** (rules the system must never violate). The invariants section is critical — it makes violations visible rather than silent.

**Key requirement:** At least four invariants stated as rules, not guidelines.

#### 3. code-standards.md

Defines TypeScript conventions, framework patterns, API route structure, file organization, and styling rules. Prevents pattern drift across features.

#### 4. ai-workflow-rules.md

Defines how the agent should behave while building — scoping rules, when to split work, how to handle missing requirements, and verification before moving on. Written as direct instructions (imperative language), not suggestions.

#### 5. ui-context.md

Defines visual language — color tokens, typography, border radius scale, component library conventions, layout patterns, and icon usage. Prevents visual inconsistency by ensuring the agent never invents a color decision.

#### 6. progress-tracker.md

Tracks the current phase, completed work, open questions, architecture decisions, and session notes. This is the only file that changes constantly throughout the build and enables the agent to resume context in a single prompt.

### The CLAUDE.md Entry Point

At the project root, this file tells the agent which context files to read in order:

```markdown
## Application Building Context

Read the following files in order before implementing
or making any architectural decision:

1. `context/project-overview.md`
2. `context/architecture.md`
3. `context/ui-context.md`
4. `context/code-standards.md`
5. `context/ai-workflow-rules.md`
6. `context/progress-tracker.md`
```

---

## Development Workflow

### Phase 1: Thinking Before Coding

1. Have a planning conversation with an AI (Claude, ChatGPT, etc.)
2. Answer detailed questions about product, technical stack, design, and process
3. Clarify scope, out-of-scope, and success criteria
4. Pressure-test assumptions until the system becomes clear

### Phase 2: Building the Foundation

1. Use the six file templates in `templates/`
2. Generate each file using the provided AI prompts
3. Review and refine until each file accurately represents the system
4. Add `CLAUDE.md` at the project root

### Phase 3: Spec-Driven Development

1. Break the build into units (each produces one visible, verifiable result)
2. For each unit, generate a spec file with Goal, Design, Implementation, Dependencies, and Verification checklist
3. Build in order, ensuring dependencies exist before dependent units
4. Follow the cycle: Read spec → Implement exactly as specified → Update progress-tracker → Close unit

**Spec File Template:**
```markdown
# Unit NN: [Feature Name]

## Goal
One or two sentences describing the concrete output.

## Design
Visual and structural decisions specific to this unit.

## Implementation
### [Component or Sub-section Name]
Detailed description of what to build.

## Dependencies
- package-name (reason)

## Verify when done
- [ ] Condition one
- [ ] Condition two
- [ ] No TypeScript errors
- [ ] No console errors
- [ ] Responsive at mobile and desktop
- [ ] npm run build passes
```

### Build Order Rules

1. Dependencies first — never build on top of something that doesn't exist
2. Security before functionality — auth always comes before features
3. Backend before frontend wiring
4. UI shells before real data
5. Install dependencies just in time

---

## Templates and Resources

- **Templates folder** contains blank versions of all six context files ready to fill in
- **Ghost AI context files** included in the free video kit demonstrate production-grade examples
- **YouTube video**: Complete Ghost AI build demonstration

---

## Relationships

- [[wikilink:src-claude-code-token-hacks-in-18-minutes.md]] — Complementary focus on token management for AI sessions; this Six-File system establishes the persistent context that makes token usage predictable and efficient
- [[wikilink:src-2026-04-08-user-directive-context-mode-source.md]] — User directive establishing the ingestion of the context-mode repository; Six-File system is a practical application of context management patterns
- [[wikilink:src-recursive-language-models.md]] — While RLMs solve long-context scaling at the model level, Six-File system solves context consistency at the workflow level for existing models

---

## Implementation Checklist

When adopting this system for a new project:

- [ ] Create the `context/` directory with all six template files
- [ ] Fill in `project-overview.md` with clear goals and scope boundaries
- [ ] Define at least four invariant rules in `architecture.md`
- [ ] Write `ai-workflow-rules.md` as direct commands, not suggestions
- [ ] Document color tokens and component conventions in `ui-context.md`
- [ ] Set up empty `progress-tracker.md` template with all required sections
- [ ] Add `CLAUDE.md` entry point at project root
- [ ] Break the build into units following the ordering rules
- [ ] Generate spec files for each unit before implementation

---

*Synthesis created 2026-12-11 from `raw/dumps/Six-File+Context+Methodology/README.md` (999 lines), ingested 2026-08-20.*
