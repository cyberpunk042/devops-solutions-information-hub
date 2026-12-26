---
title: Model — Markdown as IaC — Design.md and Agent Configuration
aliases:
  - "Model — Markdown as IaC — Design.md and Agent Configuration"
  - "Model: Markdown as IaC — Design.md and Agent Configuration"
type: concept
domain: cross-domain
layer: spine
status: synthesized
confidence: high
maturity: growing
created: 2026-04-09
updated: 2026-12-26
authorship_note: "agent-authored; 2026-12-26 ecosystem-membership banner added by unattended evolution agent (historical text retained verbatim)"
sources:
  - id: src-awesome-design-md
    type: documentation
    url: https://github.com/VoltAgent/awesome-design-md
    file: raw/articles/voltagentawesome-design-md.md
    title: VoltAgent/awesome-design-md — 58 Design Systems
  - id: operator-directive-openarms-deprecated
    type: note
    file: raw/notes/2026-12-21-operator-directive-info-hub-outdated-openarms-deprecated.md
    title: "Operator directive 2026-12-21 (verbatim, sacrosanct) — hub outdated; OpenArms deprecated"
  - id: live-ground-truth-companion-file-probe-2026-12-26
    type: note
    file: wiki/log/2026-12-26-markdown-as-iac-live-companion-file-probe.md
    title: "Ground-truth probe 2026-12-26 — live companion-file evidence (DESIGN.md at repo root; OpenClaw workspace SOUL/IDENTITY/AGENTS)"
tags: [model, spine, design-md, iac, markdown-config, claude-md, agents-md, soul-md, ai-configuration, infrastructure-as-code]
---

# Model — Markdown as IaC — Design.md and Agent Configuration

> [!warning] Ecosystem-membership note — 2026-12-26 (evolution-agent sweep; completes the spine-model refresh after model-skills-commands-hooks 2026-12-26 + model-automation-pipelines 2026-12-26)
> The ecosystem citations below (SOUL.md/IDENTITY.md attributed to **OpenArms**
> personas, `SOUL.md → OpenFleet` in the IaC-spectrum table) are **historical
> evidence**, not live state. Per operator directive 2026-12-21 (verbatim,
> sacrosanct — `raw/notes/2026-12-21-operator-directive-info-hub-outdated-openarms-deprecated.md`):
> *"the second-brain / devops-information-hub is outdated, it still talk about
> openarms but that is deprecated, an old idea no longer needed"*. Ground truth
> re-probed 2026-12-26: `~/OpenFleet`, `~/openfleet`, `~/OpenArms`, `~/openarms`,
> `~/AICP`, `~/devops-control-plane` all absent from ai-workstation. The **pattern
> itself stands and is now in live internal practice** — evidence gathered
> read-only 2026-12-26 (evidence log
> [[2026-12-26-markdown-as-iac-live-companion-file-probe|Ground-truth probe]]):
> - **DESIGN.md exists in this ecosystem** — 355 lines at the hub repo root, read
>   by agents as binding page-structure constraints (the page's own
>   "no DESIGN.md exists in this ecosystem yet" thin-coverage item is superseded).
> - **The OpenClaw workspace is a live companion-file executor**:
>   `~/.openclaw/workspace/` carries SOUL.md, IDENTITY.md, AGENTS.md, USER.md,
>   MEMORY.md, HEARTBEAT.md — identity/behavior/memory split across markdown
>   files, the same four-dimension pattern, injected as project context every
>   session (the live successor to the OpenArms-personas row).
> - **Both sister repos ship the convention**: sovereign-os root has CLAUDE.md
>   (50 lines) + AGENTS.md (62); hub root has CLAUDE.md (119) + AGENTS.md (178)
>   + DESIGN.md (355) + CONTEXT.md.
> All project-specific text below is retained verbatim per adding≠discarding;
> read the OpenArms/OpenFleet rows as architecture evidence, not current
> deployment state. The live plane is sovereign-os + OpenClaw.

## Summary

The Design.md and IaC model describes the convergence of Infrastructure as Code with AI agent configuration: markdown files at the project root serve as binding specifications that AI agents read and execute. ==This pattern generalizes from traditional IaC (Terraform, Ansible) into the AI domain== — producing a companion file ecosystem: CLAUDE.md (behavioral constraints), DESIGN.md (visual design system), AGENTS.md (architecture), and SOUL.md (agent identity). The 9-section DESIGN.md standard, documented in 58+ production implementations including Claude (Anthropic)'s 312-line specification, is the most complete instance. While DESIGN.md is the deepest example, the IaC principle applies to every markdown file an agent reads — CLAUDE.md, .cursorrules, README.md, and more.

## Key Insights

- **Markdown files at the project root are now IaC.** CLAUDE.md is configuration, not documentation. DESIGN.md is a constraint set, not a style guide. The executor is an LLM instead of Terraform, but the principle is identical: human writes spec, machine reads it as binding.

- **The companion file ecosystem is four files.** CLAUDE.md (behavior), DESIGN.md (visual), AGENTS.md (architecture), SOUL.md (identity). Together they give any AI agent complete project context across four dimensions.

- **Semantic color naming is an AI vocabulary decision.** Colors get NAME + HEX + ROLE + RATIONALE. "Use Parchment" survives refactors that "use #f5f4ed" does not. The name becomes the agent's working vocabulary.

- **Do's and Don'ts is the guardrail layer.** Without explicit prohibitions, AI agents revert to training-data averages. 10 concrete Don'ts counteract specific AI tendencies toward generic UI.

- **58+ production implementations exist now.** VoltAgent/awesome-design-md covers Claude, Stripe, Vercel, Linear, Figma, Spotify, Tesla. Immediately usable as templates.

## Deep Analysis

### The 9-Section DESIGN.md Standard

> [!info] **Based on Claude (Anthropic)'s 312-line implementation**
> | Section | What it defines | Why it matters |
> |---------|----------------|----------------|
> | **1. Visual Theme** | Atmospheric prose + 4-6 adjectives | Gives the AI a holistic "feel" as a prior |
> | **2. Color Palette** | NAME → HEX → ROLE → WHY | Semantic names survive refactors |
> | **3. Typography** | 16-role hierarchy table | Lookup structure, not inference |
> | **4. Component Styles** | Named button variants with exact CSS | Zero ambiguity in generation |
> | **5. Layout Principles** | 8px base, grid, whitespace, border-radius scale | Structural rules governing component relationships |
> | **6. Depth & Elevation** | 5-level shadow system | Which interactions warrant visual weight |
> | **7. Do's and Don'ts** | 10 concrete rules each | Guardrails against training-data defaults |
> | **8. Responsive Behavior** | 5 breakpoints with collapse strategy | Cannot be inferred from color palette |
> | **9. Agent Prompt Guide** | Ready-to-paste component prompts + usage rules | Built-in manual for AI consumption |

> [!tip] **Section 9 is unique to DESIGN.md**
> No other design spec format (Figma tokens, Storybook, design tokens JSON) includes a built-in usage manual for AI. Claude's DESIGN.md has 5 complete component prompts baked in — the file teaches the AI how to use itself.

See [[design-md-pattern|Design.md Pattern]] for full depth and the 312-line Claude example.

---

### The Do's and Don'ts as Constraint Engineering

> [!warning] **Without explicit prohibitions, AI agents generate generic UI**
> Training-data averages look like: subtle gradients, bold serifs, cool grays, drop shadows everywhere, blue for all interactive elements. Not wrong — generic. The statistical consensus from millions of web pages, not your design language.

The Do's reinforce explicit choices. The Don'ts prohibit the defaults that fill gaps. Each Don't is a documented failure mode — a specific visual decision the AI WILL make if unconstrained.

> [!example]- **Claude's Don'ts (from the 312-line DESIGN.md)**
> - No gradients in backgrounds
> - No mixing Anthropic Serif with system fonts in the same element
> - No literal hex values in prompts (use semantic names)
> - No ring shadows where drop shadows were specified
> - No cool grays where warm grays are defined
>
> Each prohibits a specific AI tendency. The Don'ts section is not pessimistic — it is precise.

> [!tip] **How to author Don'ts for a new project**
> Generate UI with a blank context (no DESIGN.md). Audit the output against your design language. The 10 differences are your Don'ts. This identifies the exact AI defaults your design system contradicts.

---

### The Broader IaC Spectrum — Beyond DESIGN.md

Markdown as IaC is not limited to one file format. Every markdown file that an AI agent reads and uses to change behavior IS infrastructure-as-code:

> [!abstract] Markdown IaC Files Across Agent Runtimes
>
> | File | What It Configures | Runtime |
> |------|-------------------|---------|
> | CLAUDE.md | Project rules, methodology, tools | Claude Code |
> | AGENTS.md | Multi-agent configuration | Claude Code, Codex |
> | .cursorrules | Coding patterns, project context | Cursor |
> | .windsurf/rules/*.md | Flow rules, context management (12k char/file) | Windsurf |
> | DESIGN.md | System architecture, decisions | Any (proposed standard) |
> | SOUL.md | Agent personality, communication style | OpenArms personas |
> | IDENTITY.md | Agent role, capabilities, boundaries | OpenArms personas |
> | .github/copilot-instructions.md | Copilot behavior rules | GitHub Copilot |
> | README.md | Project context (read by all agents) | Universal |
>
> **The principle:** Any structured markdown file that changes AI agent behavior is infrastructure. The FILE NAME doesn't matter — the STRUCTURE and CONSISTENCY matter. Headers = scope. Tables = decisions. Lists = constraints. Callouts = priority.

> [!info] **Companion files also sit on a continuous spectrum with traditional IaC**
> | Spec file | Executor | Domain |
> |-----------|----------|--------|
> | `main.tf` | Terraform | Cloud infrastructure |
> | `docker-compose.yml` | Docker | Container orchestration |
> | `CLAUDE.md` | Claude Code | AI agent behavior |
> | `DESIGN.md` | Claude / Cursor / Stitch | Visual design system |
> | `AGENTS.md` | Claude Code | Architecture conventions |
> | `SOUL.md` | OpenFleet | Agent identity |
> | `config/schema.yaml` | tools/validate.py | Wiki page schema |
> | `.env.example` | setup.py | Environment configuration |
> | `services/*.conf` | systemd | Daemon configuration |
>
> The common pattern: human writes spec at a standard location; executor reads it as binding constraints. The executor type doesn't change the pattern.

---

### The Companion File Ecosystem

> [!info] **Four files, four non-overlapping scopes**
> | File | Question it answers | Scope |
> |------|-------------------|-------|
> | **CLAUDE.md** | "How should this agent behave?" | Commands, conventions, quality gates, prohibited actions |
> | **DESIGN.md** | "How should this project look?" | Colors, typography, spacing, components, responsive behavior |
> | **AGENTS.md** | "How should this project be built?" | Architecture decisions, module structure, dependency patterns |
> | **SOUL.md** | "Who is this agent?" | Identity, values, expertise, decision-making principles |

Separated by scope deliberately — no single file handles behavior AND visual AND architecture AND identity. Each stays readable and at a size appropriate for always-loaded context.

> [!abstract] **Context budget math**
> CLAUDE.md ~200 lines + DESIGN.md ~300 lines + AGENTS.md ~100 lines + SOUL.md ~150 lines = ~750 lines = ~4,000 tokens = <3% of 190K context. Worthwhile for sessions that need all four.

---

### The Two-Tier Configuration Model

Maps to [[context-aware-tool-loading|Context-Aware Tool Loading]]:

> [!info] **Tier 1 vs Tier 2**
> | Tier | Loading | Cost | Contents |
> |------|---------|------|----------|
> | **Tier 1 — Static** | Always loaded | Permanent (every message) | CLAUDE.md, DESIGN.md, schema.yaml |
> | **Tier 2 — Dynamic** | On invocation | Zero until needed | Skills, detailed workflows, domain-specific instructions |

> [!warning] **DESIGN.md loaded into every session has a real cost even when not generating UI**
> Correct model: load DESIGN.md only in UI-focused sessions — either as a skill or by accepting the overhead as worthwhile when UI generation is dominant.

---

### Key Pages

| Page | Layer | Role in the model |
|------|-------|-------------------|
| [[design-md-pattern|Design.md Pattern]] | L2 | The foundational concept — 9-section standard, Claude example, Do's/Don'ts |
| [[infrastructure-as-code-patterns|Infrastructure as Code Patterns]] | L2 | The IaC spectrum — traditional and AI-agent configuration as one pattern |
| [[context-aware-tool-loading|Context-Aware Tool Loading]] | L5 | Loading pattern — eager vs deferred, governs Tier 1 vs Tier 2 decision |
| [[claude-code-best-practices|Claude Code Best Practices]] | L2 | CLAUDE.md structure guidance — under 200 lines, routing table pattern |
| [[src-awesome-design-md|Synthesis — awesome-design-md — 58 Design Systems for AI Agents]] | L1 | Source: 58+ production DESIGN.md implementations |

---

### Lessons Learned

| Lesson | What was learned |
|--------|-----------------|
| [[infrastructure-must-be-reproducible-not-manual|Infrastructure Must Be Reproducible, Not Manual]] | Companion files ARE IaC. Manual agent configuration that isn't in CLAUDE.md/DESIGN.md is invisible, unrepeatable config. |
| [[the-agent-must-practice-what-it-documents|The Agent Must Practice What It Documents]] | CLAUDE.md must contain the rules the agent follows, not just rules it documents. Config files are operational, not aspirational. |
| [[never-synthesize-from-descriptions-alone|Never Synthesize from Descriptions Alone]] | Reading awesome-design-md (a catalog of DESIGN.md files) ≠ reading a DESIGN.md file. We read the actual 312-line Claude example. |

---

### State of Knowledge

> [!success] **Well-covered**
> - 9-section DESIGN.md standard with Claude's 312-line reference
> - Do's and Don'ts as constraint engineering (with authoring methodology)
> - Companion file ecosystem (CLAUDE.md, DESIGN.md, AGENTS.md, SOUL.md)
> - IaC spectrum (traditional → AI agent configuration)
> - 58+ production implementations as evidence base
> - Two-tier configuration model (static vs dynamic context)

> [!warning] **Thin or unverified**
> - ~~No DESIGN.md exists in this ecosystem yet — the model is based on external research, not internal practice~~ — **SUPERSEDED 2026-12-26**: the hub repo root carries a 355-line DESIGN.md (`DESIGN.md`, "Wiki Visual Design System") that agents read as binding page-structure constraints; see the evidence log [[2026-12-26-markdown-as-iac-live-companion-file-probe|Ground-truth probe 2026-12-26]]
> - ~~SOUL.md / IDENTITY.md attributed to OpenArms personas~~ — **SUPERSEDED 2026-12-26**: OpenArms is deprecated (operator directive 2026-12-21); the live SOUL.md/IDENTITY.md instance is the OpenClaw workspace (`~/.openclaw/workspace/`)
> - AGENTS.md and SOUL.md are newer conventions — less ecosystem evidence than CLAUDE.md/DESIGN.md (still true as of 2026-12-26, though both sister repos now ship AGENTS.md)
> - Interaction behavior spec (animations, state transitions) — not captured in current 9-section structure
> - Context overhead measurement — the "4,000 tokens = 3%" math is estimated, not measured
> - DESIGN.md value as LLMs improve — does constraint engineering remain valuable when models get better at visual design?
> - No DESIGN.md exists in this ecosystem yet — the model is based on external research, not internal practice

---

### How to Adopt

> [!info] **Adding the companion file ecosystem to a project**
> 1. **CLAUDE.md** — start here. Project structure, conventions, commands, quality gates. Under 200 lines.
> 2. **DESIGN.md** — if the project has UI. Copy from awesome-design-md for a known design system, or author from scratch following the 9-section standard.
> 3. **AGENTS.md** — if the project has multi-agent or complex build conventions. Architecture decisions, module structure.
> 4. **SOUL.md** — if the project uses fleet agents. Identity, values, expertise domain.

> [!warning] **INVARIANT — never change these**
> - Config files are at the project root (standard location for all executors)
> - CLAUDE.md under 200 lines (always-loaded = always-costing)
> - Do's and Don'ts section is mandatory in DESIGN.md (without it, the file is preferences, not constraints)
> - Semantic naming for colors and components (literal values break on refactor)
> - Companion files have non-overlapping scopes (behavior ≠ visual ≠ architecture ≠ identity)

> [!tip] **PER-PROJECT — always adapt these**
> - Which companion files exist (not every project needs all four)
> - DESIGN.md section depth (a simple project may skip Responsive Behavior and Depth & Elevation)
> - Whether DESIGN.md is always-loaded or skill-loaded (depends on how often UI is generated)
> - The specific Do's and Don'ts (derived from auditing AI output against YOUR design language)
> - AGENTS.md scope (simple projects may put architecture notes in CLAUDE.md)

### Structured Context as Proto-Programming (NEW)

The Design.md pattern extends beyond visual design into BEHAVIORAL design. CLAUDE.md structures program agent behavior through form (tables, numbered lists, callouts), not just content. The [[structured-context-governs-agent-behavior-more-than-content|Principle — Structured Context Governs Agent Behavior More Than Content]] formalizes this. Five cognitive contexts reading one CLAUDE.md means the structure must DECLARE which context it addresses.

### CLAUDE.md as Identity Declaration — The Goldilocks Connection (NEW)

The Goldilocks identity profile is the most concrete instance of CLAUDE.md-as-IaC in the ecosystem. Each project declares 7 dimensions (type, execution mode, domain, phase, scale, PM level, trust tier) as a YAML-style table in CLAUDE.md. This table is not documentation — it is a programmatic declaration that determines SDLC profile selection, methodology depth, and artifact requirements. The wiki's own identity profile (`wiki/ecosystem/project_profiles/research-wiki/identity-profile.md`) serves as the worked example. See [[goldilocks-flow|Goldilocks Flow — From Identity to Action]] for how identity drives the entire decision chain.

### Empirical Convergence — 8+ Independent Practitioners Instantiate This Model (added 2026-05-04)

> [!success] **Markdown-as-IaC is the underlying substrate of the [[spec-driven-agentic-build-is-the-2026-convergent-pattern-prompts-are-first-class-artifacts|2026 Spec-Driven Agentic Build Convergence]] — paper-evidenced at 7+ independent instances.**
>
> | Instance | Markdown-as-IaC artifact |
> |---|---|
> | [Fowler/Thoughtworks SPDD](../../../sources/wiki-methodology/src-fowler-structured-prompt-driven-development-spdd.md) | REASONS Canvas (.md) — version-controlled prompt artifact with 7 dimensions (R · E · A · S · O · N · S) read by `openspdd` CLI |
> | [JS Mastery Six-File Context System](../../../sources/wiki-methodology/src-jsmastery-six-file-context-system-agentic-build.md) | 6 context files in `context/` folder + per-feature `NN-feature.md` specs + `AGENTS.md` wiring file |
> | [BMAD-METHOD](../../../sources/src-bmad-method-agile-ai-development-framework.md) | Story-spec markdown files + persona configuration files |
> | [OpenSpec](../../../sources/src-openspec-spec-driven-development-framework.md) | Lightweight spec-driven framework — markdown specs as the persisted artifact |
> | [GitHub Spec Kit](../../../sources/src-github-spec-kit-specification-driven-development.md) | Specification-Driven Development toolkit — markdown specs operationalized |
> | [AWS AI-DLC](../../../sources/wiki-methodology/src-aidlc-aws-driven-development-lifecycle.md) | Lifecycle artifacts as markdown methodology documents |
> | [Karpathy's LLM Wiki Pattern](../../../sources/wiki-methodology/src-karpathy-llm-wiki-idea-file.md) | Schema/agent-config IS the durable product — content generated from it |
> | [Cavekit v4 (Julius Brussee)](../../../sources/tools-integration/src-cavekit-spec-driven-development-claude-code-julius-brussee.md) | **Most distilled instance**: SPEC.md + 3 commands + 2 skills · §-addressable sections · backprop reflex turns bugs into permanent §V invariants |
> | **+ this wiki itself** | CLAUDE.md + AGENTS.md + .claude/rules/ + wiki/backlog/modules/ — the 9th instance and the substrate this model formalizes |
>
> Empirical convergence at this density (7+ independent practitioners, multiple scales, multiple vocabularies) is the strongest empirical anchor for Markdown-as-IaC's mission claim. Per [[spec-driven-agentic-build-is-the-2026-convergent-pattern-prompts-are-first-class-artifacts|the convergence lesson]]: the question is not *whether* to instantiate Markdown-as-IaC for production-grade AI-assisted builds, but *which instance* fits the workload class.

## Open Questions

> [!question] ~~****When does the companion file ecosystem tip into context overhead?****~~
> **RESOLVED:** When total injected context exceeds ~10% of context window for routine tasks. ~5+ simultaneous companion files or >20k tokens of config.
> Four files at ~750 lines total = ~4,000 tokens. At what point does this overhead measurably degrade accuracy? Is there a project-specific threshold? (Requires: measuring accuracy with and without companion files loaded)

> [!question] ~~****Is there a DESIGN.md equivalent for interaction behavior?****~~
> **RESOLVED:** INTERACTIONS.md for UI projects. Wiki doesn't need it. A 10th section in DESIGN.md or separate file for interaction specs.
> Animations, state transitions, loading patterns, micro-interactions — the current 9-section structure doesn't capture these. Should it be a 10th section or a separate INTERACTIONS.md? (Requires: surveying how AI agents handle interaction specs)

> [!question] ~~****Does DESIGN.md value decrease as LLMs improve at visual design?****~~
> **RESOLVED:** No. DESIGN.md is system architecture (components, data flow, invariants), not visual design. Better models need BETTER architectural constraints.
> If models get better at generating consistent UI without constraints, does DESIGN.md become unnecessary? Or does the "design reasoning capture" (WHY columns) remain durable? (Requires: longitudinal comparison)

### How This Connects — Navigate From Here

> [!abstract] From This Page → Related Knowledge
>
> | Direction | Go To |
> |-----------|-------|
> | **Claude Code runtime** | [[model-claude-code|Model — Claude Code]] |
> | **Extension system** | [[model-skills-commands-hooks|Model — Skills, Commands, and Hooks]] |
> | **Design.md pattern** | [[design-md-pattern|Design.md Pattern]] |
> | **Context engineering** | [[model-context-engineering|Model — Context Engineering]] |
> | **Super-model (all models)** | [[super-model|Super-Model]] |

## Relationships

- BUILDS ON: [[design-md-pattern|Design.md Pattern]]
- BUILDS ON: [[infrastructure-as-code-patterns|Infrastructure as Code Patterns]]
- BUILDS ON: [[context-aware-tool-loading|Context-Aware Tool Loading]]
- RELATES TO: [[model-claude-code|Model — Claude Code]]
- RELATES TO: [[model-skills-commands-hooks|Model — Skills, Commands, and Hooks]]
- RELATES TO: [[model-sfif-architecture|Model — SFIF and Architecture]]
- RELATES TO: [[model-quality-failure-prevention|Model — Quality and Failure Prevention]]
- ENABLES: [[claude-code-best-practices|Claude Code Best Practices]]

## Backlinks

[[design-md-pattern|Design.md Pattern]]
[[infrastructure-as-code-patterns|Infrastructure as Code Patterns]]
[[context-aware-tool-loading|Context-Aware Tool Loading]]
[[model-claude-code|Model — Claude Code]]
[[model-skills-commands-hooks|Model — Skills, Commands, and Hooks]]
[[model-sfif-architecture|Model — SFIF and Architecture]]
[[model-quality-failure-prevention|Model — Quality and Failure Prevention]]
[[claude-code-best-practices|Claude Code Best Practices]]
[[model-context-engineering|Model — Context Engineering]]
[[structured-context-governs-agent-behavior-more-than-content|Principle — Structured Context Governs Agent Behavior More Than Content]]
[[root-documentation-map|Root Documentation Map — Repository-Level Files]]
[[specs-as-code-source-inverts-hierarchy|Specs-as-Code-Source Inverts the Traditional Hierarchy]]
[[structured-context-is-proto-programming-for-ai-agents|Structured Context Is Proto-Programming for AI Agents]]
[[src-2026-04-30-directive-secure-tamper-proof-model-cypher-decypher|Synthesis — Operator Directive (2026-04-30): Secure Tamper-Proof Model on Shared GPU — the Cypher + Decypher + Compression concept that commissioned the Trust-Layer epic (80–90% space saved on large context)]]
[[src-skillmd-claudemd-agentsmd-three-layer-context|Synthesis — SKILL.md vs CLAUDE.md vs AGENTS.md — Three-Layer Agent Context Architecture]]
[[three-layer-agent-context-architecture|Three-Layer Agent Context Architecture]]
