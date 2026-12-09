---
title: "Synthesis — cavekit (JuliusBrussee, MIT-licensed, v4.0.0 2026-05-04; first public preview v3 2026-04-14): distilled spec-driven development with one durable spec file, three commands, no sub-agents; Caveman encoding (~75% token reduction), pipe-table task/bug tracking, backprop reflex that turns every test failure into spec improvement"
aliases:
  - "cavekit"
  - "JuliusBrussee/cavekit"
  - "caveman encoding"
  - "backprop protocol"
  - "SPEC.md"
type: source-synthesis
domain: cross-domain
layer: 1
status: synthesized
confidence: high
maturity: seed
created: 2026-05-04
updated: 2026-05-04
last_reviewed: 2026-05-04
sources:
  - id: juliusbrussee-cavekit
    type: documentation
    url: https://github.com/JuliusBrussee/cavekit
    file: raw/articles/juliusbrusseecavekit.md
    title: "cavekit — JuliusBrussee/cavekit GitHub repository (v4.0.0 2026-05-04)"
    description: "Authoritative source — Julius Brussee. Distilled spec-driven development framework with Caveman encoding and backprop reflex."
    ingested: 2026-05-04
  - id: spdd-synth
    type: wiki
    file: wiki/sources/wiki-methodology/src-fowler-structured-prompt-driven-development-spdd.md
    description: "Adjacent — SPDD treats prompts as version-controlled artifacts; cavekit treats SPEC.md as the version-controlled artifact, both embody 'spec first' but with different shapes"
  - id: spec-kit-synth
    type: wiki
    file: wiki/sources/src-github-spec-kit-specification-driven-development.md
    description: "Adjacent — GitHub Spec Kit implements pure spec-driven development; cavekit adds Caveman encoding, backprop reflex, and minimal CLI on top of the same core"
  - id: openspec-synth
    type: wiki
    file: wiki/sources/src-openspec-spec-driven-development-framework.md
    description: "Adjacent — OpenSpec is another spec-driven framework; cavekit's SPEC.md format is one concrete instantiation of the same abstraction"
  - id: bmad-synth
    type: wiki
    file: wiki/sources/src-bmad-method-agile-ai-development-framework.md
    description: "Adjacent — BMAD-METHOD is a full-featured AI-driven agile framework; cavekit is a minimalist spec-anchored workflow, both share spec-as-artifact but differ in scope"
  - id: aidlc-synth
    type: wiki
    file: wiki/sources/wiki-methodology/src-aidlc-aws-driven-development-lifecycle.md
    description: "Adjacent — AWS AI-DLC is a parallel methodology framing AI-driven delivery; cavekit is a concrete spec-format + command workflow implementation"
  - id: markdown-as-iac-model
    type: wiki
    file: wiki/spine/models/agent-config/model-markdown-as-iac.md
    description: "Wiki model — cavekit is a strong instantiation of Markdown-as-IaC at the single-project scale: SPEC.md is the binding configuration kept in version control"
  - id: jsmastery-six-file
    type: wiki
    file: wiki/sources/wiki-methodology/src-jsmastery-six-file-context-system-agentic-build.md
    description: "Sibling — independent practitioner's instantiation of the same core pattern at solo/freelance scale (Six-File Context System). cavekit ↔ Six-File = distilled spec + commands vs six contextual files"
tags: [source-synthesis, cavekit, juliusbrussee, spec-driven, caveman-encoding, backprop, spec-dot-md, minimal-cli, no-sub-agents, layered-token-savings, methodology, layer-1, paper-evidence, mission-2026-05-04]
---

# Synthesis — cavekit (JuliusBrussee, MIT-licensed, v4.0.0 2026-05-04)

## Summary

cavekit (Julius Brussee, MIT, GitHub 2026-04-14 v3 → 2026-05-04 v4.0.0) is a **distilled spec-driven development framework** for AI coding assistants where **SPEC.md is the single durable artifact** — a plain Markdown file at repo root that survives context resets, diffs against code, and absorbs bugs back into itself through the **backprop reflex**. The v4 rewrite cuts 4,977 lines of commands/agents/skills down to 226 lines by removing sub-agents, autonomous loops, parallel workers, and dashboards. Instead, cavekit adds only: (1) **SPEC.md format** with six addressable sections (§G §C §I §V §T §B), Caveman encoding (~75% fewer tokens), pipe tables for repeating records (tasks and bugs), and a **backprop reflex** that automatically records every test failure as a §B entry and suggests new §V invariants to prevent recurrence; (2) **three commands** (`/ck:spec` the sole spec mutator, `/ck:build` native Claude Code plan-then-execute with automatic backprop on failure, `/ck:check` read-only drift report); (3) **two skills** (`caveman` for encoding, `backprop` for the six-step protocol). Three core decisions drive this minimalism: **one file only** (no directory tree), **no sub-agents** (main Claude does the work), and **infrastructure over instructions** (the SPEC.md format and commands enforce discipline, not prose promises). Best-fit scenarios (5★): single-project development where the spec must survive multiple sessions; worst-fit (1★): highly parallel multi-agent workflows or projects requiring autonomous long-running loops. Authored by Julius Brussee after learning v3's over-bloat — v4 is the distilled version that keeps only what earns its tokens.

## Reference Card

> [!info] cavekit reference card

| Field | Value |
|---|---|
| **Author** | Julius Brussee |
| **Source** | [github.com/JuliusBrussee/cavekit](https://github.com/JuliusBrussee/cavekit) |
| **License** | MIT |
| **v4 release** | 2026-05-04 (rewrite from v3.1.0) |
| **v3 freeze** | 2026-05-04 at tag `v3.1.0` (fixes only for critical bugs) |
| **SPEC.md** | Single file at repo root; six sections (§G §C §I §V §T §B); Caveman-encoded by default |
| **Caveman encoding** | Symbols (→ ∴ ∀ ∃ ! ? ⊥ ≠ ∈ ∉ ≤ ≥ & |) + fragment prose (~75% fewer tokens) |
| **Three commands** | `/ck:spec` (sole mutator), `/ck:build` (plan-then-execute + backprop), `/ck:check` (drift report) |
| **Backprop** | Six-step protocol (trace → analyze → propose → generate test → verify → log) that turns every failure into spec improvement |
| **No sub-agents** | Main Claude does all work; no named agents, no parallel workers, no autonomous loops |
| **Install** | `npx skills add JuliusBrussee/cavekit` (5 skills) or marketplace `/plugin marketplace add juliusbrussee/cavekit` |
| **Migration** | Two-way door: v3 `context/kits/` → v4 `/ck:spec from-code` distills spec from existing code |

## Key Insights

> [!success] **SPEC.md as single durable artifact — survives context resets, diffs against code.**
>
> cavekit's core idea: keep the spec external to Claude's context so it survives session resets. Every invocation loads the same SPEC.md file, making it possible to track progress across days or weeks. The file format is designed for efficient reading: Caveman encoding removes articles and filler; symbols replace common words (→ ∴ ∀ !); tasks and bugs are pipe tables. The spec becomes the single source of truth the agent references, not memories or chat history.

> [!success] **Backprop reflex — test failure → §B entry → §V invariant suggestion.**
>
> Every time `/ck:build` fails, the backprop skill is invoked. It traces the failure, proposes a §B row (bug log) and usually a new §V invariant to catch recurrence, generates a failing test, verifies the fix, and commits. This closes the loop: every bug not only fixes the code but also hardens the spec against future regressions. The protocol has six steps: trace → analyze → propose → generate test → verify → log.

> [!info] **Six SPEC.md sections — addressable by section.id.**
>
> | Section | Purpose | Format |
> |---|---|---|
> | **§G GOAL** | One-line what the code must do | Caveman fragment |
> | **§C CONSTRAINTS** | Non-negotiable boundaries | Bullet list |
> | **§I INTERFACES** | External surfaces the world sees | `kind: name → shape` |
> | **§V INVARIANTS** | Testable rules that must always hold | Numbered `V<n>:` statements |
> | **§T TASKS** | Ordered work items | Pipe table (`id\|status\|task\|cites`) |
> | **§B BUGS** | Bug history + invariant that should catch recurrence | Pipe table (`id\|date\|cause\|fix`) |

> [!info] **Three commands — the entire surface.**
>
> | Command | Role | Writes |
> |---|---|---|
> | `/ck:spec` | **Sole spec mutator** | SPEC.md (create/amend/backprop) |
> | `/ck:build` | Plan-then-execute with automatic backprop on failure | None (calls `/ck:spec bug:` on failure) |
> | `/ck:check` | Read-only drift report | None |
>
> That is the entire CLI surface. No additional commands, no sub-agents, no dashboards.

> [!info] **Backprop six-step protocol.**
>
> 1. **TRACE** — Read failure output, find exact file:line, name root cause in one Caveman sentence.
> 2. **ANALYZE** — Ask three questions: would a new §V invariant catch recurrence? Is §I wrong? Is §T wrong?
> 3. **PROPOSE** — Draft the spec change: `§B row: B<next>\|<date>\|<root cause>\|V<N>` and `§V line: V<next>: <testable rule>`.
> 4. **GENERATE TEST** — New invariant without test = lie. Add failing test first.
> 5. **VERIFY** — Fix code, run test (must pass), run full suite (must not regress).
> 6. **LOG** — Commit spec edit + test + code fix together. Commit msg: `backprop §B.<n> + §V.<N>: <one-line cause>`.

> [!success] **v4 distilled from v3's over-bloat — what earned its tokens.**
>
> | v3 (2026-04-14) | v4 (2026-05-04) |
> |---|---|
> | 16 slash commands | 3 (`/ck:spec`, `/ck:build`, `/ck:check`) |
> | 12 named sub-agents | 0 — main Claude does the work |
> | 21 skills | 2 (`caveman`, `backprop`) |
> | `context/kits/` directory tree | single `SPEC.md` at repo root |
> | Go binary, shell hooks, TS picker | none |
> | Autonomous loop, stop-hook state machine | native Claude Code plan-then-execute |
> | Parallel wave execution | single-thread |
> | Design system, knowledge graph, Codex review | cut |
> | Dashboards | cut (`cat SPEC.md | grep §T` replaces them) |
> | **Lines of code** | **4,977 → 226** |

> [!warning] **Fitness assessment — where cavekit fits and where it doesn't.**
>
> | Rating | Scenario |
> |---|---|
> | ★★★★★ | **Single-project, multi-session development** — spec must survive multiple Claude sessions without losing context |
> | ★★★★★ | **Token-sensitive workflows** — Caveman encoding saves ~75% per invocation; useful for long projects or constrained environments |
> | ★★★★☆ | **Simple CI/CD pipelines** — three commands, no orchestration overhead |
> | ★★★☆☆ | **Team sharing of a single repo** — SPEC.md is the shared spec; backprop ensures no bug is forgotten |
> | ★★☆☆☆ | **Highly parallel multi-agent workflows** — v4 is deliberately single-thread; no parallel workers |
> | ★★☆☆☆ | **Autonomous long-running loops** — v4 uses native Claude Code plan-then-execute per invocation; no stop-hook state machine |
> | ★☆☆☆☆ | **Projects with existing `context/kits/` investment in v3** — two-way door but migration costs work |

## v3 vs v4 — The Rewrite Rationale

cavekit v3 (2026-04-14) proved spec-driven development could give AI agents enough context to stop guessing. But the implementation buried that value under ceremony:

- **Parallel agents shatter flow** — coordinate via ledger files, need a separate review agent to merge disagreements.
- **Native Claude Code plan-then-execute is already good** — v3 was often *losing* to the baseline: same work, more ceremony, more tokens.
- **Meta-philosophy loaded every invocation** — thousands of tokens of karpathy-guardrails, methodology, convergence-monitoring that Claude already knows.

v4 is the distilled version: **one file, three commands, no sub-agents**. The spec format and backprop reflex earn their tokens. Nothing else gets to.

> [!info] **v4 migration — two-way door, no automated migrator.**
>
> Recommended path for an in-flight v3 project:
>
> 1. `git checkout -b v4-migration`
> 2. Install cavekit v4 (default branch or plugin `v4.0.0`)
> 3. Run `/ck:spec from-code` — v4 walks built code and produces a `SPEC.md`
> 4. The code is the source of truth, not your old kits
> 5. Your old `context/kits/` stays in git history; if you ever need the original reasoning, `git log -- context/kits/`
>
> It is a two-way door: `SPEC.md` is plain markdown — nothing stops you from re-exporting it into `context/kits/*.md` if you decide v3 was right for your project.

## Return on Investment

> [!info] ROI per Julius Brussee's v4 launch post.

| Benefit | What you get |
|---|---|
| **Context efficiency** | ~75% fewer tokens per invocation via Caveman encoding + one file instead of directory trees |
| **Spec durability** | SPEC.md survives context resets, diffs against code, absorbs bugs back into itself |
| **Backprop discipline** | Every bug becomes a §B entry and usually a new §V invariant; no failure is forgotten |
| **Command simplicity** | Three commands replace dozens; no more "which agent should I invoke?" |
| **No orphaned state** | No `context/kits/`, no state files beyond SPEC.md itself |

| Cost | What you give up |
|---|---|
| **Autonomous loop** | v4 has no stop-hook state machine; each `/ck:build` is one plan-then-execute |
| **Parallel execution** | v4 is deliberately single-thread; big projects take linear wall-clock time |
| **Peer review via Codex** | Cut; run manually or install a separate peer-review skill |
| **Design system, knowledge graph, team mode** | Cut; separate tools if you need them |
| **Dashboards** | Cut; `cat SPEC.md | grep §T` replaces them |

## Mission Alignment

cavekit is a **strong instantiation of [Markdown-as-IaC](../../spine/models/agent-config/model-markdown-as-iac.md)** at the single-project scale. SPEC.md IS the binding configuration: version-controlled, reviewed, executed by commands, kept in sync with code through the backprop reflex.

cavekit is also the **distilled-instance** of the same core pattern that JS Mastery's [Six-File Context System](src-jsmastery-six-file-context-system-agentic-build.md) implements at solo/freelance scale — both treat Markdown specs as the artifact that survives across sessions, both prevent the "AI agent forgets every decision after a week" failure mode through external structured artifacts. The difference is in emphasis: Six-File Context System uses six contextual files for different concerns; cavekit uses one file with Caveman compression and pipe tables for repeating records.

Per [[structured-context-governs-agent-behavior-more-than-content|Principle 2 — Structured Context Governs Agent Behavior]], SPEC.md IS structured context as proto-programming — the six sections define the contract the agent must follow.

Per [[infrastructure-over-instructions-for-process-enforcement|Principle 1 — Infrastructure Over Instructions]], cavekit enforces the spec discipline via the SPEC.md format and commands, not prose promises. The backprop reflex is an infrastructure pattern: every `/ck:build` failure automatically invokes `/ck:spec bug:`.

Per [[declarations-are-aspirational-until-infrastructure-verifies-them|Principle 4 — Declarations Aspirational Until Verified]], every §V invariant is tested and verified by the backprop process before being committed.

## Open Questions

> [!question] How does SPEC.md format compose with SPDD's REASONS Canvas?
> SPDD's REASONS Canvas is a 7-part structure (Requirements · Entities · Approach · Structure · Operations · Norms · Safeguards) that forces clarity from intent through governance before code is generated. SPEC.md is a 6-section structure (Goal · Constraints · Interfaces · Invariants · Tasks · Bugs) focused on execution. They could compose: REASONS Canvas for pre-implementation design, SPEC.md for execution tracking. The operator design call.

> [!question] Does Caveman encoding work for external-facing specs?
> Caveman sacrifices readability for efficiency. For specs meant for external consumption (RFC, pitch decks), normal English is required. The skill documentation explicitly says: "User asks for prose explanation → switch to normal English. Spec documents for external review (RFC, pitch) → normal English." worth empirical test: does the 75% token saving justify the readability trade-off in team onboarding?

> [!question] Where does the backprop reflex fit in the wiki's methodology engine?
> The wiki has a five-stage methodology (inference → spec → plan → execute → validate). Backprop happens during execute → validate when a test fails. It could be one canonical pattern for the validate stage: every failure must produce a spec improvement. Worth codifying in the methodology engine.

> [!question] How does `npx skills add JuliusBrussee/cavekit` interoperate with other harness tools?
> The article documents installation via `skills` CLI (5 skills into `~/.claude/skills/`) or marketplace. Concrete integration paths with OpenCode, Codex, or other harness CLIs are not documented. Worth empirical comparison: does cavekit's minimalism reduce overhead when used alongside other tools?

## How to Apply

> [!tip] Adoption checklist (when cavekit fits the workload class)
>
> 1. **Confirm fit** — single-project, multi-session development where the spec must survive context resets, or token-sensitive workflows where Caveman encoding saves meaningful dollars
> 2. **Install** — `npx skills add JuliusBrussee/cavekit` (5 skills) or marketplace `/plugin marketplace add juliusbrussee/cavekit`
> 3. **Author SPEC.md** — use `/ck:spec new <your idea>` or `/ck:spec from-code` for an existing project
> 4. **Run the loop** — `/ck:spec` to mutate, `/ck:build` to execute (automatically backprop on failure), `/ck:check` to audit
> 5. **Audit ROI** at 30/60/90 days — context efficiency (tokens saved) · spec durability (no lost context) · backprop discipline (no forgotten bugs)

## Relationships

- BUILDS ON: [[model-markdown-as-iac|Model — Markdown as IaC]] — cavekit is the distilled instantiation at the single-project scale
- BUILDS ON: [[src-github-spec-kit-specification-driven-development|GitHub Spec Kit Synthesis]] — same starting point (spec before code); cavekit adds Caveman encoding, backprop reflex, and minimal CLI
- BUILDS ON: [[src-openspec-spec-driven-development-framework|OpenSpec Synthesis]] — adjacent spec-driven framework; SPEC.md format is one concrete instantiation
- BUILDS ON: [[src-bmad-method-agile-ai-development-framework|BMAD Synthesis]] — parallel framing of prompts as governed artifacts; cavekit is minimalist vs BMAD's full-featured approach
- BUILDS ON: [[src-aidlc-aws-driven-development-lifecycle|AWS AI-DLC Synthesis]] — parallel methodology; cavekit is a concrete spec-format + command workflow implementation
- PARALLELS: [[src-jsmastery-six-file-context-system-agentic-build|JS Mastery Six-File Context System Synthesis]] — sibling instance of the same core pattern at different scale (distilled spec + commands vs six contextual files)
- DEMONSTRATES: [[structured-context-governs-agent-behavior-more-than-content|Principle 2 — Structured Context Governs Agent Behavior]] — SPEC.md IS structured context as proto-programming
- DEMONSTRATES: [[infrastructure-over-instructions-for-process-enforcement|Principle 1 — Infrastructure Over Instructions]] — SPEC.md format and commands enforce discipline, not prose policy
- DEMONSTRATES: [[declarations-are-aspirational-until-infrastructure-verifies-them|Principle 4 — Declarations Aspirational Until Verified]] — every §V invariant is tested and verified by the backprop process
- RELATES TO: [[src-fowler-structured-prompt-driven-development-spdd|SPDD Synthesis]] — both treat structured artifacts as first-class; SPDD uses REASONS Canvas, cavekit uses SPEC.md format
- FEEDS INTO: [[methodology-framework|Methodology Framework]] — SPEC.md format is a candidate document type for design/scaffold stages of the existing methodology engine
- FEEDS INTO: [[model-methodology|Model — Methodology]] — backprop reflex could be codified as the canonical pattern for the validate stage

## Backlinks

[[Model — Markdown as IaC]]
[[GitHub Spec Kit Synthesis]]
[[OpenSpec Synthesis]]
[[BMAD Synthesis]]
[[AWS AI-DLC Synthesis]]
[[JS Mastery Six-File Context System Synthesis]]
[[structured-context-governs-agent-behavior-more-than-content|Principle 2 — Structured Context Governs Agent Behavior]]
[[infrastructure-over-instructions-for-process-enforcement|Principle 1 — Infrastructure Over Instructions]]
[[declarations-are-aspirational-until-infrastructure-verifies-them|Principle 4 — Declarations Aspirational Until Verified]]
[[SPDD Synthesis]]
[[methodology-framework|Methodology Framework]]
[[model-methodology|Model — Methodology]]
