---
title: "AI-DLC Plugin for Claude Code"
type: source-synthesis
domain: tools-and-platforms
status: draft
confidence: high
maturity: seed
created: 2026-12-06
updated: 2026-12-06
sources:
  - id: ijinaidlc-cc-plugin
    type: documentation
    url: "https://github.com/ijin/aidlc-cc-plugin"
    ingested: 2026-04-24
tags:
  - claude-code
  - plugin
  - ai-dlc
  - development-methodology
---

# AI-DLC Plugin for Claude Code

A structured, adaptive software development methodology guided by AI, adapted from AWS AI-DLC Workflows for use within Claude Code.

## Summary

The AI-DLC (AI-Driven Development Lifecycle) plugin provides a structured, adaptive workflow for software development that guides users through three phases: Inception (planning & architecture), Construction (design & implementation), and Operations (placeholder for future). The plugin extends AWS's open-source AI-DLC methodology by adapting it to Claude Code's plugin system with chat-based Q&A interaction patterns, approval gates at major transitions, and automatic progress tracking with complete audit trails. As of v0.1.8 (2026-04-20), the plugin supports greenfield and brownfield project detection, per-unit construction loops with conditional stages, session resumption, and optional security extensions (OWASP Top 10 baseline) and property-based testing extensions.

## Key Insights

### Adaptive Workflow Design

AI-DLC uses conditional stage execution based on project complexity. Simple tasks like bug fixes skip unnecessary planning stages and focus on specific issues, while complex projects like system migrations get full treatment across all stages. This adaptivity is implemented through workflow planning that decides whether to execute or skip each stage based on the user's request and project characteristics.

### Chat-Based Q&A Interaction

All user interaction happens directly in the conversation—no file editing required to answer questions. The plugin presents options as clickable buttons (Interactive UI) or accepts text responses (e.g., "1: A, 2: B"). Users can select their preference at workflow start, and this preference is respected throughout the session.

### Session Continuity and State Tracking

Workflows can be interrupted and resumed at any time. The plugin stores progress in `aidlc-docs/aidlc-state.md` with checkbox notation, logs all decisions with timestamps in `aidlc-docs/audit.md`, and stores user preferences in `aidlc-docs/aidlc-preferences.md`. Running `/aidlc:start` without arguments detects existing state and offers to resume the previous session.

### Brownfield Project Support

For existing codebases, AI-DLC performs reverse engineering to analyze the current architecture before adapting the workflow. Workspace detection determines whether the project is greenfield (new) or brownfield (existing), and the plugin only executes reverse engineering for brownfield projects.

### Security and Quality Extensions

The plugin supports opt-in extensions for security (OWASP Top 10 baseline) and property-based testing. Extensions are loaded in two phases: first lightweight opt-in prompts at workflow start, then full rules loaded on-demand after user opt-in. This context-optimized approach prevents overwhelming the model with rules upfront.

## Deep Analysis

### Architecture Overview

The plugin is organized as a Claude Code plugin with a skill-based architecture:

```
<workspace-root>/
├── [your application code]
└── aidlc-docs/                         # Generated artifacts
    ├── aidlc-state.md                 # Progress tracking (checkboxes)
    ├── audit.md                       # Complete audit trail
    ├── aidlc-preferences.md           # User preferences
    ├── inception/                     # Planning phase artifacts
    │   ├── workspace-analysis.md
    │   ├── reverse-engineering/
    │   ├── requirements/
    │   ├── user-stories/
    │   ├── application-design/
    │   └── plans/
    ├── construction/                  # Implementation phase artifacts
    │   ├── unit-01/
    │   │   ├── functional-design/
    │   │   ├── nfr-requirements/
    │   │   ├── nfr-design/
    │   │   └── infrastructure-design/
    │   └── build-and-test/
    └── operations/                    # Placeholder for future
```

### Three-Phase Workflow

**1. Inception Phase** — Planning & Architecture
- Workspace Detection (greenfield/brownfield)
- Reverse Engineering (brownfield only)
- Requirements Analysis (adaptive depth)
- User Stories (conditional, if workflow planning decides)
- Workflow Planning (user approval required)
- Application Design (conditional)
- Units Generation (conditional)

**2. Construction Phase** — Design & Implementation
- Per-unit loop: Functional Design → NFR Requirements → NFR Design → Infrastructure Design → Code Generation
- Build and Test (always executed after all units)

**3. Operations Phase** — Placeholder for future functionality

### State Management

All state is stored in the `aidlc-docs/` directory:

| File | Purpose |
|------|---------|
| `aidlc-state.md` | Progress tracking with checkboxes for each stage |
| `audit.md` | Complete audit trail with ISO timestamps |
| `aidlc-preferences.md` | User preference for Q&A style |
| `workspace-analysis.md` | Greenfield/brownfield determination |
| `requirements.md` | Requirements analysis results |
| `application-design.md` | Application architecture |
| `units.md` | Units of work breakdown |

### Approval Gates

The workflow enforces explicit user approval at major stage transitions:

1. After workflow planning (before construction begins)
2. Before building and testing
3. Before entering operations phase

This prevents the model from proceeding without user confirmation on significant decisions.

### Error Handling and Recovery

The plugin includes comprehensive error handling for common failure modes:

- **Missing artifacts during resumption**: Re-generates missing artifacts from prior stages
- **Corrupted state file**: Creates backup, asks user which stage they're on, rebuilds state
- **Contradictory user input**: Creates follow-up questions until contradictions are resolved
- **Context loading errors**: Loads artifacts incrementally, validates each stage

### Extension Framework

**Security Extensions** (opt-in):
- OWASP Top 10 baseline rules loaded on-demand
- Security baseline opt-in file for context-optimized loading
- Optional compliance directories for HIPAA, PCI-DSS, SOC2 (placeholder)

**Property-Based Testing** (opt-in):
- Property-based testing extension with opt-in mechanism
- Runs after code generation if user opts in

### Version History

- **v0.1.8** (2026-04-20): Language preservation for opt-in prompts; synced with upstream v0.1.8
- **v0.1.7** (2026-04-02): Property-based testing extension; security baseline opt-in; context-optimized extension loading
- **v0.1.6** (2026-03-05): Consolidated application-design doc; removed placeholder .gitkeep files
- **v0.1.5** (2026-02-24): Security extensions framework with OWASP Top 10 baseline (15 rules)
- **v0.1.2** (2026-02-08): Frontend components generation; automation-friendly code rules; GATE between clarifying questions and requirements generation
- **v0.1.0** (2026-02-03): Initial release with core AI-DLC methodology

### Integration with Claude Code

The plugin integrates with Claude Code through the plugin system:

```bash
# Add marketplace
/plugin marketplace add ijin/aidlc-cc-plugin

# Install plugin
/plugin install aidlc@aidlc-cc-plugin

# Start workflow
/aidlc:start Develop a recommendation engine for cross-selling products

# Resume existing workflow
/aidlc:start
```

### User Preferences

Users can choose their preferred Q&A style at workflow start:

| Option | Description |
|--------|-------------|
| Interactive UI | Clickable buttons/options (recommended for ease of use) |
| Text responses | Type answers like "1: A, 2: B" (faster for typing) |

This preference is stored in `aidlc-docs/aidlc-preferences.md` for session continuity.

## Open Questions

- How does AI-DLC compare to other structured development methodologies like TDD or敏捷 (Agile) in terms of outcomes and efficiency?
- What are the limitations of using chat-based Q&A for complex architectural decisions versus diagram-based tools?
- How does the plugin handle conflicts between user preferences and best practices defined in the methodology?

## Relationships

- BUILDS ON: [[src-awslabsaidlc-workflows|Synthesis: AWS AI-DLC Workflows]]
- RELATES TO: [[model-claude-code|Model — Claude Code]]
- EXTENDS: [[src-openspec-spec-driven-development-framework|Synthesis: OpenSpec]]
- USED BY: [[src-claude-code-hooks-reference|Synthesis: Claude Code Hooks Reference]]

## Backlinks

[[Synthesis: AWS AI-DLC Workflows]]
[[model-claude-code|Model — Claude Code]]
[[Synthesis: OpenSpec]]
[[Synthesis: Claude Code Hooks Reference]]
