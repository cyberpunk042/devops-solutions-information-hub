---
title: "Synthesis — AWS AI-DLC (AI-Driven Development Life Cycle) Workflows"
aliases:
  - "Synthesis — awslabs/aidlc-workflows"
  - "AWS AI-DLC methodology"
type: source-synthesis
domain: devops
status: synthesized
confidence: high
maturity: seed
created: 2026-12-30
updated: 2026-12-30
sources:
  - id: awslabsaidlc-workflows
    type: documentation
    title: "awslabs/aidlc-workflows — GitHub repository (README + 30 key files: AGENTS.md, docs/WORKING-WITH-AIDLC, ADMINISTRATIVE_GUIDE, DEVELOPERS_GUIDE, GENERATED_DOCS_REFERENCE, writing-inputs guides/examples)"
    author: Amazon Web Services (awslabs)
    url: https://github.com/awslabs/aidlc-workflows
    file: raw/articles/awslabsaidlc-workflows.md
    ingested: 2026-04-24
tags:
  - ai-dlc
  - spec-driven-development
  - agentic-coding
  - devops
  - methodology
  - workflow
relationships:
  - verb: relates to
    targets:
      - "[[stage-gate-methodology|Stage-Gate Methodology]]"
      - "[[four-project-ecosystem|Four-Project Ecosystem]]"
---
# Synthesis — AWS AI-DLC (AI-Driven Development Life Cycle)

## Summary

AI-DLC is AWS's open-sourced (MIT-0) **methodology** — not a tool — for guiding AI coding agents through structured software development. The distributable product is a zip of markdown rule files (`aidlc-rules/`, published via GitHub Releases): a single `aws-aidlc-rules/core-workflow.md` entry point plus `aws-aidlc-rule-details/` (common, inception, construction, extensions, operations) that the core rules reference conditionally. It installs into any coding agent that supports project rules or steering files — Kiro, Amazon Q Developer, Cursor, Cline, Claude Code, GitHub Copilot, OpenAI Codex (via AGENTS.md), and "any other agent" — by copying the core workflow into the platform's convention location (`.kiro/steering/`, `.amazonq/rules/`, `.cursor/rules/*.mdc`, `.clinerules/`, `CLAUDE.md`, `.github/copilot-instructions.md`, or `AGENTS.md`) and keeping `.aidlc-rule-details/` as a sibling. Users start a project by saying **"Using AI-DLC, …"**; the workflow then adapts its depth to project complexity.

The methodology is a **three-phase adaptive workflow**: 🔵 INCEPTION (WHAT/WHY — requirements analysis, optional user stories, application design, units of work for parallel development, risk assessment), 🟢 CONSTRUCTION (HOW — per-unit functional design, NFR requirements/design, infrastructure design, code generation, then build-and-test), and 🟡 OPERATIONS (deployment/monitoring, marked future/placeholder). All artifacts land in a generated `aidlc-docs/` directory: `aidlc-state.md` (stage tracker), append-only `audit.md` (every interaction with ISO 8601 timestamps), inception artifacts (requirements, verification questions with `[Answer]:` tags, user stories, application design, reverse-engineering docs for brownfield projects), construction artifacts (per-unit design dirs, code-generation summaries), and build-and-test instructions. Application code never goes inside `aidlc-docs/`.

Key mechanics worth reusing: **question files instead of inline chat** (the AI writes multiple-choice questions to a markdown file, the human fills the `[Answer]:` tags, then the AI is told to re-read and proceed); **approval gates** at every stage (Request Changes vs Approve and Continue); **adaptive intelligence** (only stages that add value execute — simple changes stay efficient, complex ones get comprehensive treatment); **risk-based depth** (users can request "minimal depth" or "comprehensive depth"); and an **extension system** where cross-cutting rules (e.g. `security/baseline`, `testing/property-based`) ship as a rules file plus a `<name>.opt-in.md` multiple-choice prompt presented during Requirements Analysis — opted-in extension rules become blocking constraints verified at each stage, while extensions without an opt-in file are always enforced.

Stated tenets: **no duplication** (source of truth in one place; platform-specific files are generated from the core rules, never hand-maintained), **methodology first** (nothing to install), **reproducible** (rules explicit enough that different models produce similar outcomes), **agnostic** (any IDE/agent/model), **human in the loop** (agent proposes, human approves). The repo itself is dogfooded: AGENTS.md-style project docs, six security scanners (Bandit, Semgrep, Grype, Gitleaks, Checkov, ClamAV) with a deferred-failure SARIF pattern, changelog-first releases (git-cliff updates CHANGELOG before the tag is created), and a Python evaluator framework (`scripts/aidlc-evaluator/`, uv-managed, with per-model configs for Nova, Mistral, Claude Opus/Sonnet, Devstral) that grades workflow runs.

## Key Insights

- **Rules-as-product distribution.** AI-DLC is a pure-markdown deliverable zipped and shipped via GitHub Releases, then adapted per platform by a documented copy step (or an experimental "AI-assisted setup" prompt where the agent downloads the release itself and wires the right rules file for its IDE). This is a lightweight, vendor-neutral pattern for shipping any agent methodology: one canonical core-workflow file + a details directory referenced by relative path, generated platform adapters instead of hand-maintained duplicates.
- **File-mediated interaction beats chat-mediated interaction.** All clarifying questions live in markdown files with `[Answer]:` tags and checkboxes; the chat is only for approval and direction. This keeps a durable decision record, enables team contribution, and survives context resets — the state file (`aidlc-docs/aidlc-state.md`) plus unchecked plan items is the resume protocol. This mirrors and validates the sovereign-os CLAUDE.md interactive-clarification mandate and the info-hub's own file-based Q&A patterns.
- **Context management is a first-class workflow feature.** The user guide's core rule: **clear context at every natural decision point (gate)**, because work is already saved to files; explicitly **decline "compact context" prompts** mid-workflow (compaction ≠ clean reset); and inject tool-specific instructions just-in-time at the phase where they're needed rather than at project start, because early instructions get compressed away. This is directly relevant to any long-running agent harness on the sovereign host.
- **"Never vibe code" as a drift-control rule.** Direct edits to generated code desynchronize the design documents that are the source of truth for all later generations. The prescribed flow is: describe the issue without touching files → update the design document → regenerate affected code. Two standing rules ("back-propagate every update to requirements/stories"; "design-first on every code decision") prevent drift automatically. Even one-line fixes should route through the design doc.
- **Input documents front-load the workflow.** Preparing a Vision Document (executive summary, problem statement, target users, success metrics, full scope vs MVP IN/OUT tables, risks/open questions) and a Technical Environment Document (languages/frameworks/cloud allow-and-disallow lists, security, testing, prohibited-libraries table with *reason and alternative*, example code patterns) dramatically reduces clarifying questions. The prohibited-libraries-with-reason table and canonical example code are called out as the highest-leverage inputs — both transferable to any spec-driven workflow.
- **Brownfield support is explicit.** Existing codebases trigger a reverse-engineering stage (business overview, architecture, code structure, API docs, component inventory, tech stack, dependencies, code quality) before requirements; code generation modifies files in place, and `ClassName_modified.java`-style duplicates are flagged as a failure mode to catch. Backlogging (rather than deleting) a feature preserves it for future iterations without polluting the current build.
- **CI/CD details worth noting for this repo's own ops.** The release pipeline is changelog-first with three human touchpoints (merge release PR → approve protected CodeBuild environment → publish draft release); because `GITHUB_TOKEN`-created tags don't trigger `on: push: tags`, downstream workflows are explicitly dispatched via `gh workflow run --ref vX.Y.Z` and watched sequentially. The six-scanner suite with deferred-failure (always upload SARIF, then fail on threshold) and inline-suppression conventions (`# nosec`, `# nosemgrep`, `checkov:skip=CKV_ID`) is a reasonable template for repo security gates.
- **Operator relevance.** AI-DLC is one of several competing spec-driven development frameworks (compare OpenSpec, GitHub Spec Kit) but the most complete *methodology* write-up found in the corpus: phase structure, artifact taxonomy, interaction protocols, context hygiene, and anti-drift rules. Its extension/opt-in mechanism is a clean model for layering sovereign-org rules (security baseline, compatibility-module constraints) on top of a core workflow without forking it.

## Relationships

- relates to: [[stage-gate-methodology|Stage-Gate Methodology]] — AI-DLC is a concrete, agent-oriented implementation of stage-gate thinking: every phase ends in an explicit human approval gate, and scope adapts to complexity.
- relates to: [[four-project-ecosystem|Four-Project Ecosystem]] — AI-DLC's units-of-work decomposition and per-unit artifact directories parallel the project-ecosystem patterns for structuring parallel AI development.
- SITS_WITH: spec-driven development material in devops (OpenSpec, Spec Kit, AI workflow rules); the context-management and gate-resume patterns also relate to long-running agent harness material.

## Backlinks

[[stage-gate-methodology|Stage-Gate Methodology]]