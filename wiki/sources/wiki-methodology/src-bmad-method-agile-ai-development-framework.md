---
title: "Synthesis — BMAD-METHOD: Build More Architect Dreams — The Scale-Adaptive Agile AI-Driven Development Framework (v6 skills architecture, 4-phase workflow, 12+ agent personas, Party Mode, module ecosystem)"
aliases:
  - "Synthesis: BMAD-METHOD"
  - "BMAD-METHOD"
  - "BMad Method v6"
  - "bmad-code-org/BMAD-METHOD"
type: source-synthesis
domain: wiki-methodology
layer: 1
status: synthesized
confidence: high
maturity: seed
created: 2026-12-18
updated: 2026-12-25
last_reviewed: 2026-12-18
sources:
  - id: src-bmad-code-orgbmad-method
    type: documentation
    url: https://github.com/bmad-code-org/BMAD-METHOD
    file: raw/articles/bmad-code-orgbmad-method.md
    title: "bmad-code-org/BMAD-METHOD — GitHub repository capture (README + 30 key files: AGENTS.md, CHANGELOG v1→v6.3, CONTRIBUTING, TRADEMARK, SECURITY, docs/_STYLE_GUIDE, explanation + how-to docs)"
    ingested: 2026-04-14
tags: [synthesis, bmad, bmad-method, agile-ai-development, scale-adaptive, agent-personas, party-mode, skills-architecture, four-phase-workflow, analysis-planning-solutioning-implementation, prd, prfaq, working-backwards, brainstorming, architecture-decision-records, brownfield, project-context, module-ecosystem, bmm, bmb, tea, sdet, bmgd, cis, npx, marketplace-registry, sidecar-memory, bmad-help, quick-dev, code-review, spec-driven-development, sdd-convergence, mit-license]
---

# Synthesis — BMAD-METHOD: Build More Architect Dreams

## Summary

**BMAD-METHOD** ("Build More Architect Dreams") is BMad Code LLC's open-source (MIT), npm-distributed (`npx bmad-method install`) **agile AI-driven development framework** — the most feature-complete member of the spec-driven/agile-AI convergence this wiki already tracks conceptually. Now in its **v6 skills-architecture era** (v6.0.0 stable Feb 2026, v6.3.0 Apr 2026 at capture), it ships 34+ workflows, 12+ specialized agent personas (PM, Analyst, Architect, Developer "Amelia", UX, Tech Writer, Scrum Master, Test Architect…), a **scale-adaptive** planning depth that stretches from bug fixes to enterprise systems, **Party Mode** (multiple personas collaborating in one session), persistent **sidecar agent memory**, and a five-module ecosystem (BMM core, BMB Builder, TEA/SDET Test Architect, BMGD Game Dev Studio, CIS Creative Intelligence Suite) installed from a remote marketplace registry. Its core philosophy — **"Human Amplification, Not Replacement"** — positions agents as expert collaborators who guide structured thinking rather than tools that "do the thinking for you, producing average results." The four-phase workflow (Analysis → Planning → Solutioning → Implementation) with the Solutioning phase's ADR-driven "prevent agent conflicts" doctrine is the framework's most transferable idea for multi-agent development.

> [!info] Source Reference
> | Attribute | Value |
> |---|---|
> | Source | github.com/bmad-code-org/BMAD-METHOD (repo capture, README + 30 fetched files) |
> | Type | documentation / repository |
> | Owner | BMad Code, LLC (trademark held separately from MIT code license) |
> | License | MIT (code) + explicit trademark policy ("BMad", "BMAD-METHOD" not licensed) |
> | Version at capture | 6.3.0 (2026-04-09); `@next` prerelease channel available |
> | Install | `npx bmad-method install` (prereqs: Node.js v20+, Python 3.10+, uv) |
> | CI/CD | Non-interactive: `--directory --modules bmm --tools claude-code --yes` |
> | Platforms | 22+ IDE/agent targets (Claude Code, Cursor, Codex, Gemini, Copilot, Kiro, Junie, OpenCode, Pi, Rovo Dev, and more) |
> | Community | Discord-first contribution model; docs at docs.bmad-method.org (en/cs/vi translations) |

## Key Insights

### 1. Philosophy: amplification, not replacement — and AI-generated code requires human curation

> [!tip] **The framing sentence that separates BMAD from "vibe" tooling:**
>
> "Traditional AI tools do the thinking for you, producing average results. BMad agents and facilitated workflows act as expert collaborators who guide you through a structured process to bring out your best thinking in partnership with the AI."

The CONTRIBUTING policy makes this operational in a way most frameworks don't: AI-assisted contributions are expected and fine, but **"heavy human curation"** is required — the submitter must understand every line, and PRs that "read like raw LLM output" (bulk unrequested refactors, unsolicited cross-file "improvements") are rejected. "Using AI to write code is normal here; using AI as a substitute for thinking is not." This mirrors this wiki's own operator-curation stance on generated artifacts and lessons.

### 2. The four-phase workflow and the Solutioning insight

> [!abstract] **Phase model (scale-adaptive — Quick Flow skips phases entirely):**
>
> | Phase | Question | Output | Primary agent |
> |---|---|---|---|
> | 1 — Analysis | What might we build, and for whom? | Brainstorm reports, market/domain/technical research, product brief or PRFAQ (all optional) | Analyst |
> | 2 — Planning | What and why? | PRD (FR/NFR), UX design | PM |
> | 3 — Solutioning | How? Then what work units? | Architecture + ADRs, epics/stories | Architect → PM |
> | 4 — Implementation | Build it | Story specs, code, reviews, sprint status | Dev (Amelia), Code review layers |

The **Solutioning phase is BMAD's signature contribution**: when multiple agents implement different epics in parallel, they will make conflicting technical decisions (Agent A picks REST, Agent B picks GraphQL; snake_case vs camelCase; Redux vs Context) unless architecture decisions are made **explicit and documented as ADRs before implementation starts**. The docs' cost multiplier claim: "Catching alignment problems in solutioning is 10× faster than discovering them during implementation." Rule of thumb given: *if you have more than one epic that could be implemented by different agents, you need solutioning.* Solutioning is mandatory on Complex/Enterprise tracks, optional on Simple, skipped entirely on Quick Flow — the scale-adaptive design in action.

### 3. Analysis-phase tool ladder: brainstorming → research → brief → PRFAQ

Phase 1 offers four optional instruments with a deliberate rigor gradient. **Brainstorming** is AI-as-facilitator (the AI coaches ideas out of you with structured exercises; the alpha.23 overhaul added research-backed rigor: 100+ idea goal, domain-pivot-every-10-ideas anti-bias protocol, chain-of-thought requirements). **Research** splits into market / domain / technical tracks. **Product Brief** is a collaborative 1–2 page discovery document for already-convicted concepts. **PRFAQ** (added v6.3.0, #2157) adapts Amazon's Working Backwards as "the glove thrown down": write the launch press release before any code exists, then answer the hardest stakeholder questions — "If you can't write a convincing press release, the product isn't ready." The decision table maps situations to instruments; both Brief and PRFAQ feed the PRD workflow, which "synthesizes everything into structured requirements." The anti-pattern the docs name: feeding a PRD "vague thinking" yields a vague PRD, and "every downstream document inherits that vagueness."

### 4. v6 skills-architecture: everything became a native skill, then was validated like code

> [!info] **The v6 migration arc (from the CHANGELOG, a primary record of framework evolution):**
> - **alpha.13–.17 (Nov–Dec 2025):** step-file sharding of workflows; `.bmad` → **`_bmad`** migration because "dot folders are commonly filtered out by AI systems" — LLMs literally could not see hidden-folder content; sidecar agent memory standardized at `_bmad/_memory`.
> - **alpha.20–.23 (Dec 2025):** path segregation (`planning_artifacts` vs long-term docs); 2-letter compound menu codes across all 22 agents; Docusaurus → Astro/Starlight docs on Diátaxis; llms.txt generation for agent discoverability.
> - **Beta.1 (Jan 2026):** `bmad-help` AI guidance system replaces static workflow tracking; net **−67,793 lines** cleanup; modules split to separate repos.
> - **6.0.0 stable (Feb 2026):** "Everything now installs as a skill — all workflows, agents, and tasks converted to markdown with SKILL.md entrypoints"; legacy YAML/XML workflow engine plumbing removed.
> - **6.1–6.3 (Mar–Apr 2026):** deterministic **skill validator (19 rules across 6 categories) in CI**; three-layer parallel code review (Blind Hunter, Edge Case Hunter, Acceptance Auditor); marketplace-registry module source-of-truth with 5-strategy PluginResolver cascade (GitHub/GitLab/Bitbucket/self-hosted/local); quick-dev writes parallel-session-safe `spec-{slug}.md` files; three agent personas consolidated into one Developer agent (Amelia).

The validator investment is the standout governance pattern: BMAD hit ~59 known broken-reference bugs (about 25% of its historical issues), so it built a cross-file reference validator (~483 references across ~217 files) and a rule-catalog validator (`tools/skill-validator.md` as single source of truth), then wired both into CI — treating markdown skill files as code with tests. This is the same "infrastructure over instructions" lesson this wiki drew from its own lint law.

### 5. Party Mode and agent-conflict prevention as multi-agent primitives

> [!example]- **Party Mode (`bmad-party-mode`):** the user summons the whole agent team into one conversation; BMad Master orchestrates and selects relevant personas per message; agents "respond in character, agree, disagree, and build on each other's ideas." Documented uses: trade-off decisions ("monolith or microservices for MVP?"), brainstorming sessions, post-mortems ("the auth service fell over three times — who broke it?" — with Architect, Dev, PM, and TEA each taking their slice of causation), retrospectives. v6.3 refactored it into a single SKILL.md with real subagent spawning via the Agent tool, replacing the multi-file workflow.
>
> **Preventing agent conflicts** (explanation doc): the architecture doc is "shared context that all agents read before implementing" — `PRD: what to build → Architecture: how to build → Agents A/B/C read it → consistent implementation`. Anti-patterns named: implicit decisions ("we'll figure out the API style along the way"), over-documentation (paralysis by analysis), and stale architecture (agents faithfully following outdated patterns — use `bmad-correct-course` for significant changes).

### 6. Brownfield support via generated project context

For existing codebases the workflow is: (1) clean completed planning artifacts out of the tree, (2) run `bmad-generate-project-context`, which scans the codebase and captures tech stack/versions, code organization patterns, naming conventions, testing approaches, and framework-specific patterns into `_bmad-output/project-context.md` for human review, (3) keep `docs/` concise and current (`bmad-document-project` for deep scans). The project-context file then constrains every implementing agent to established conventions — BMAD's answer to "the agent wrote code that doesn't match our house style," and directly analogous to this wiki's CLAUDE.md/AGENTS.md-as-environment-memory pattern.

### 7. Honest negative results in the changelog

> [!warning] **Failures BMAD documents and fixed (useful as anti-patterns for any agent framework):**
> - **Edge Case Hunter zero-findings halt removed** (#1797): forcing a minimum-findings quota "was pressuring the LLM to hallucinate findings when none legitimately exist."
> - **Code-review minimum-issue-count removed**: it "caused infinite review loops."
> - **Time-based estimates prohibited** across 33 workflows (alpha.10): "acknowledging AI's impact on development speed."
> - **Brainstorming overwrite bug** (#1914): sessions silently destroyed prior work; now prompts to continue or start fresh.
> - **`_bmad` vs `.bmad`**: the single most consequential visibility fix — hidden folders are filtered by agent tooling, so memory/config content there was invisible to the very LLMs it served.
> - **Version 5.0.0 skipped entirely** due to an NPX registry corruption — a supply-chain footnote worth remembering for npm-distributed agent frameworks.

## Deep Analysis

### Where BMAD sits in the SDD convergence

The wiki's [[spec-driven-development|Spec-Driven Development]] concept page already documents the cross-framework convergence (BMAD, Superpowers, Spec Kit, OpenFleet, OpenSpec); community roundups peg BMAD-METHOD at ~44k stars with its own skill entry point (`bmad-create-prd`). This synthesis is the deep source for the **BMAD member** of that convergence — previously referenced only in passing by [[src-aidlc-aws-driven-development-lifecycle|AWS AI-DLC]], [[src-github-spec-kit|GitHub Spec Kit]], and [[src-fission-ai-openspec|OpenSpec]] pages.

Positioning against the peers this wiki has synthesized:

- **vs [[src-github-spec-kit|Spec Kit]]:** Spec Kit is a fixed 7-command sequence with a constitution and template constraints ("unit tests for English"); BMAD is a *guided facilitated process* with personas, optional analysis instruments, and scale-adaptive depth. Spec Kit's `/speckit.clarify` ≈ BMAD's advanced-elicitation/brainstorming; both converge on mark-don't-guess clarification, but BMAD wraps it in a fuller agile lifecycle (epics, stories, sprint status, retrospectives) that Spec Kit lacks.
- **vs [[src-aidlc-aws-driven-development-lifecycle|AI-DLC]]:** AI-DLC is explicitly "methodology, not a tool" (markdown rules only); BMAD is the tooling opposite at the other end — an npm installer that generates per-IDE command/skill files across 22+ platforms. Both independently discovered the questions-in-artifacts and design-before-code disciplines ("Never Vibe Code" ≈ BMAD's architecture-before-stories ADR flow).
- **vs [[src-fission-ai-openspec|OpenSpec]]:** OpenSpec's delta specs handle mid-project spec evolution; BMAD's answer is `bmad-correct-course` plus epic-context compilation (v6.3 caches `epic-{N}-context.md` per epic). Different mechanisms for the same problem BMAD itself acknowledges.

### Architecture-as-shared-context is the multi-agent contribution

The deepest reusable idea is not the phase list but the **conflict-prevention doctrine**: in parallel-agent development, the architecture document + ADRs function as the shared memory that keeps independently spawned implementers consistent. The docs enumerate the concrete conflict classes (API style, database schema conventions, state management, naming, security approach) and the ADR fields that neutralize them (context / options considered / decision / rationale / consequences). For this wiki's own OpenFleet/OpenArms-style fleet orchestration, "epic context compilation + ADR-as-shared-context + parallel-session-safe spec files" is a directly borrowable trio.

### Scale-adaptivity as the anti-bloat mechanism

BMAD's history is largely a story of *removing* structure: 5 tracks → 3 tracks (alpha.9), personas consolidated 22 → fewer (v6.3 merged Barry/Quinn/Bob into Amelia), −67,793 net lines in Beta.1, time estimates banned, "brownfield" renamed "established projects" for accessibility. The scale-adaptive claim ("adjusts from bug fixes to enterprise systems") is implemented as track selection: Quick Flow (no solutioning), Simple (optional), Complex/Enterprise (mandatory) — with `bmad-help` as the AI-guided router deciding which the user is in. That a framework whose on-ramp is itself an LLM skill (`bmad-help` with full context awareness of installed modules) rather than static docs is a notable pattern for agent-native tooling design.

### Limits of this capture

The raw capture's explanatory docs are Czech translations (en originals exist upstream); substance was reconstructed from those plus the CHANGELOG, README (en/cn/vn), CONTRIBUTING, SECURITY, TRADEMARK, and style guide. Per-workflow internals (34+ workflows' step files) are not in the capture — the phase/track model, skill architecture, and governance patterns above are well-evidenced, but per-skill step details would need a deeper fetch.

## Open Questions

> [!question] Unresolved from this source (Requires: deeper upstream fetch or operator use)
> - How does BMAD's `bmad-checkpoint-preview` (v6.3) compare to this wiki's gate/approval model in practice?
> - Does the marketplace registry's "unverified source warning" tier create a real supply-chain governance difference vs Spec Kit's extension priority stack?
> - RLM-style recursive sub-calling vs BMAD's Party Mode subagent spawning: which decomposition strategy wins on information-dense tasks? (Requires: empirical comparison; see [[src-rlm-paper-deep-dive-table-1-training-recipe-six-observations|RLM deep dive]])

## Relationships

- COMPARES TO: [[cmp-sdd-framework-family-aidlc-bmad-spec-kit-openspec|Comparison — SDD Framework Family: AI-DLC vs BMAD vs Spec Kit vs OpenSpec]] (2026-12-25 four-framework enforcement-spectrum comparison; BMAD = governance-heavyweight)
- COMPARES TO: [[src-github-spec-kit|Synthesis — GitHub Spec Kit]] (tooling peer; constitution vs persona-guided process)
- COMPARES TO: [[src-aidlc-aws-driven-development-lifecycle|Synthesis — AWS AI-DLC]] (methodology-only opposite; ADRs ≈ "Never Vibe Code")
- COMPARES TO: [[src-fission-ai-openspec|Synthesis — Fission-AI OpenSpec]] (delta specs vs correct-course for spec evolution)
- RELATES TO: [[spec-driven-development|Spec-Driven Development]] (BMAD is a documented member of the SDD convergence)
- EXTENDS: [[src-sdlc-frameworks-research|Synthesis — SDLC Frameworks Research]] (agile-AI-development lineage: v1→v6 as a case study)
- RELATES TO: [[src-shanraisshan-claude-code-best-practice|Synthesis — Claude Code Best Practices]] (BMAD listed among 10 major workflow frameworks, ~44k stars)

## Backlinks

[[Comparison — SDD Framework Family: AI-DLC vs BMAD vs Spec Kit vs OpenSpec]]
[[src-github-spec-kit|Synthesis — GitHub Spec Kit]]
[[Synthesis — AWS AI-DLC]]
[[src-fission-ai-openspec|Synthesis — Fission-AI OpenSpec]]
[[spec-driven-development|Spec-Driven Development]]
[[Synthesis — SDLC Frameworks Research]]
[[Synthesis — Claude Code Best Practices]]
