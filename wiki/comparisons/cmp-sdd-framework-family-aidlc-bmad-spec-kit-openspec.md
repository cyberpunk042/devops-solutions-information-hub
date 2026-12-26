---
title: "AI-DLC vs BMAD-METHOD vs Spec Kit vs OpenSpec — The Spec-Driven Development Framework Family"
aliases:
  - "SDD Framework Family Comparison"
  - "AI-DLC vs BMAD vs Spec Kit vs OpenSpec"
  - "Comparison — SDD Frameworks"
type: comparison
layer: 3
domain: wiki-methodology
status: synthesized
confidence: high
created: 2026-12-25
updated: 2026-12-25
sources:
  - id: src-aidlc-aws-driven-development-lifecycle
    type: wiki
    file: wiki/sources/wiki-methodology/src-aidlc-aws-driven-development-lifecycle.md
    title: "Synthesis — AWS AI-DLC: AI-Driven Development Lifecycle (Methodology, Not a Tool)"
  - id: src-aidlc-cc-plugin-claude-code-port
    type: wiki
    file: wiki/sources/wiki-methodology/src-aidlc-cc-plugin-claude-code-port.md
    title: "Synthesis — ijin/aidlc-cc-plugin: Community Claude Code Port of AWS AI-DLC (Grain of Salt)"
  - id: src-bmad-method-agile-ai-development-framework
    type: wiki
    file: wiki/sources/wiki-methodology/src-bmad-method-agile-ai-development-framework.md
    title: "Synthesis — BMAD-METHOD: Build More Architect Dreams"
  - id: src-github-spec-kit
    type: wiki
    file: wiki/sources/wiki-methodology/src-github-spec-kit.md
    title: "Synthesis — GitHub Spec Kit: The Reference Implementation of Spec-Driven Development"
  - id: src-fission-ai-openspec
    type: wiki
    file: wiki/sources/wiki-methodology/src-fission-ai-openspec.md
    title: "Synthesis — Fission-AI OpenSpec: Fluid Action-Based SDD with Delta Specs and the OPSX Rebuild"
  - id: spec-driven-development
    type: wiki
    file: wiki/domains/ai-agents/patterns/spec-driven-development.md
    title: "Concept — Spec-Driven Development (the convergence page this comparison refines)"
tags: [comparison, sdd, spec-driven-development, aidlc, aws, bmad, bmad-method, spec-kit, openspec, opsx, framework-family, enforcement-spectrum, brownfield, delta-specs, methodology, never-vibe-code, party-mode, constitution, progressive-rigor]
---

# AI-DLC vs BMAD-METHOD vs Spec Kit vs OpenSpec — The Spec-Driven Development Framework Family

## Summary

Four independently-built frameworks that all converge on the same core cycle — understand → spec → plan → execute — yet sit at **four different points on an enforcement spectrum**: AWS AI-DLC is pure methodology-as-markdown with zero tooling and cultural enforcement only ("Never Vibe Code"); BMAD-METHOD is a heavyweight npm-installed agile lifecycle with personas, ADRs, and a CI-validated skill catalog; GitHub Spec Kit is a Python CLI that pushes the inversion furthest — the spec *generates* the code; Fission-AI OpenSpec is the minimal-ceremony pole whose artifact DAG treats "dependencies as enablers, not gates" and whose delta specs make brownfield change the first-class unit of work. The discovered pattern: they disagree not about *whether* specs matter but about **what a spec is for** — a barrier against fabrication (AI-DLC, BMAD), a generator of code (Spec Kit), or a change ledger over living behavioral truth (OpenSpec). **Headline recommendation:** for evolving knowledge/codebases under continuous change (this wiki's own situation), OpenSpec's specs/changes delta model is the structural fit; Spec Kit's template-constraint catalogue is the most reusable transferable prompt-engineering content regardless of what tool you adopt; AI-DLC is the zero-cost entry point when installing anything is unacceptable.

## Comparison Matrix

> [!abstract] Comparison Matrix
>
> | Dimension | AI-DLC (AWS Labs) | BMAD-METHOD | Spec Kit (GitHub) | OpenSpec (Fission-AI) |
> |---|---|---|---|---|
> | **Form factor** | Markdown rules only — "methodology, not a tool" | npm installer; v6 = everything installs as agent skills | Python CLI (`specify`) + `.specify/` scaffold | npm CLI + agent skills (`.claude/skills/`) |
> | **License** | MIT-0 | MIT (code) + separate trademark | MIT | MIT |
> | **Version at 2026-04 capture** | 0.1.8 (2026-04-20) | 6.3.0 (2026-04-09) | 0.6.2 (2026-04-13) | 1.3.0 (OPSX 1.0 rebuild) |
> | **Phase model** | 3 phases: 🔵 Inception → 🟢 Construction → 🟡 Operations (placeholder) | 4 phases: Analysis → Planning → Solutioning → Implementation, scale-adaptive tracks | Fixed 7-command sequence: constitution → specify → clarify → plan → tasks → analyze → implement | Action-based DAG (`/opsx:propose → explore → apply → verify → archive`); no phase gates |
> | **Enforcement mechanism** | Cultural only — operator discipline, approval gates, no hooks | Personas + ADR-as-shared-context + 19-rule skill validator in CI | Template constraints ("unit tests for English"), constitution Phase -1 gates, read-only `/speckit.analyze` | "Dependencies are enablers, not gates" — filesystem-existence state detection |
> | **What the spec IS** | Design docs as source of truth; code-only edits forbidden | PRD + architecture as multi-agent shared memory before any code | **Executable** — code is regenerable output ("code serves specifications") | Change ledger — delta specs over living behavioral `specs/` |
> | **Q&A / clarification** | File-based question artifacts with `[Answer]:` tags (plugin port diverges to chat-based — the low-confidence variant) | Brainstorming ladder + `bmad-help` AI router | `/speckit.clarify` — hard-capped 5 questions, multiple-choice, recommendations required | `/opsx:explore` guarded thinking-partner; implementation explicitly prevented |
> | **Brownfield story** | Workspace detection + reverse-engineering stage (plugin port) | `bmad-generate-project-context` → project-context.md constraining every agent | Works via feature-branch-per-spec anywhere | **First-class** — "built for brownfield not just greenfield" is the stated philosophy |
> | **Mid-project evolution** | "Never Vibe Code": update design doc first, then regenerate | `bmad-correct-course` + per-epic context compilation | Refine/Iterate community extensions (unevaluated) | Delta specs `ADDED / MODIFIED / REMOVED / RENAMED` merged semantically at archive |
> | **Multi-agent support** | None (single adaptive flow) | Yes — 12+ personas, Party Mode, three-layer parallel code review | Via extensions (MAQA, Fleet Orchestrator, Worktree Isolation) — community, unaudited | Parallel change folders; parallel-merge corruption is a *documented open failure mode* |
> | **Platform reach** | 9+ documented rule-file locations (Kiro, Q, Cursor, Cline, Claude Code, Copilot, Codex, Antigravity, generic AGENTS.md) | 22+ IDE/agent targets from one installer | 30+ agents via integration plugin registry | 21–25+ tools via adapter drumbeat |
> | **Documented failure modes** | None declared (self-describes as complete methodology) | Candid changelog: hallucinated-finding quotas removed, infinite review loops removed, hidden-folder invisibility fix | Extension sprawl + unaudited community code; over-eager plan generation | Silent spec corruption on parallel same-requirement edits; remediation plan shipped, implementation unverified |

## Key Insights

1. **The enforcement spectrum is the real axis, not the phase lists.** All four implement the same Research/Understand → Spec → Plan → Execute cycle (as [[spec-driven-development|the convergence page]] documents), and phase naming differences are cosmetic. What genuinely differs is *how much of the enforcement is infrastructure vs. culture*: AI-DLC has zero hooks and relies on operator discipline; BMAD validates its own markdown like code (CI skill validator); Spec Kit bakes constraints into templates so "even a compliant LLM cannot skip" `[NEEDS CLARIFICATION]` markers; OpenSpec deliberately enforces almost nothing structurally and compensates with cheap iteration. This maps directly onto the vault's own "infrastructure over instructions" principle — the family spans that principle from fully-rejected (AI-DLC) to fully-accepted-as-minimal (OpenSpec).

2. **"What is a spec for?" partitions the family three ways.** Spec Kit is the only true believer in the power inversion — the spec is permanent, code is regenerable output. AI-DLC and BMAD treat the spec as a *barrier*: the corruption boundary between understanding and execution (BMAD's ADR-as-shared-context is the strongest published statement of architecture-as-multi-agent-memory). OpenSpec treats the spec as a *ledger*: stable behavioral truth in `specs/`, ephemeral intent in `changes/`, archive as semantic merge. These three stances predict which framework fails how — the barrier gets stale when code drifts, the generator desyncs when regeneration is skipped, the ledger corrupts when parallel edits hit the same requirement.

3. **Every mature member independently discovered progressive rigor.** OpenSpec names the bureaucracy trap explicitly (Lite vs Full specs, "use the lightest level that still makes the change verifiable"); BMAD implements it as track selection (Quick Flow skips solutioning entirely, Complex/Enterprise mandates it); Spec Kit encodes it as constitutional articles (Simplicity ≤3 projects, Anti-Abstraction); AI-DLC has depth levels (minimal/standard/comprehensive). No member ships a one-size-fits-all ceremony level — a framework that did would be adopted by nobody.

4. **The honest-failure-mode signal separates the trustworthy sources.** BMAD's changelog documents removing its own hallucination-inducing quotas ("Edge Case Hunter zero-findings halt... pressuring the LLM to hallucinate findings"); OpenSpec dogfoods and publishes a silent data-loss failure mode in its own parallel-merge path with a remediation plan; Spec Kit disclaims every community extension. AI-DLC declares no failure modes at all — consistent with it being a methodology document rather than running software, but it means there is no empirical surface to audit. This comparison draws its evidence accordingly: structural claims are high-confidence for all four; operational claims are strongest where the project ships code.

5. **The plugin-port divergence is a natural experiment in methodology fidelity.** The `ijin/aidlc-cc-plugin` (operator-framed "grain of salt", 2026-04-24 verbatim) swaps AI-DLC's defining file-based Q&A for chat-based Q&A — losing durable, reviewable, version-controllable decision artifacts for ergonomics. Whatever enforcement model you pick, the family's consensus is that decision points must land in durable artifacts; a port that moves them back into chat is measuring exactly the wrong variable.

## Deep Analysis

### AWS AI-DLC — the zero-install pole

AI-DLC is the only member that is not software: markdown rule files, an approval-gate protocol, and a directory contract (`aidlc-docs/` with append-only `audit.md`). Its unique contributions are the "Never Vibe Code" rule (never edit generated code directly — update the design doc, then regenerate), the file-based `[Answer]:` question protocol, the Vision/TechEnv pre-input documents (with the prohibited-libraries-with-reason table as a standout), and the context philosophy "decline compaction; clear at every gate."

> [!tip] When to choose this
> When you cannot install anything (locked-down environments, cross-team evaluation, methodology pilots), or when the methodology itself is the deliverable. It is also the best *source of patterns* to steal even if you adopt a tool: the question-file protocol and standing-rules pattern cost nothing to copy.

> [!warning] When this fails
> With no hooks or validators, the spec boundary lives entirely in operator discipline — the weakest enforcement the family offers. The Operations phase is a placeholder, so anything post-deployment is out of scope by design.

### BMAD-METHOD — the governance-heavyweight

BMAD is the most complete *process*: four phases, scale-adaptive tracks, 12+ personas, Party Mode, PRFAQ/Working-Backwards instruments, sidecar agent memory, and a five-module ecosystem. Its deepest contribution is conflict prevention in parallel-agent development — architecture + ADRs as the shared memory that keeps independently spawned implementers consistent, with the docs' own cost claim ("catching alignment problems in solutioning is 10× faster than discovering them during implementation").

> [!tip] When to choose this
> Multi-agent or multi-epic development where different agents implement in parallel and implicit decisions would collide; teams wanting a full agile lifecycle (epics, stories, sprint status, retrospectives) rather than a spec pipeline.

> [!warning] When this fails
> Solo or small tasks — the ceremony only pays off at scale (BMAD's own history is largely a story of *removing* structure: −67,793 net lines, personas consolidated, time estimates banned). The npm/marketplace distribution adds a supply-chain surface (it even skipped version 5.0.0 to an NPX registry corruption).

### GitHub Spec Kit — the tooling maximalist

Spec Kit pushes the SDD thesis to its limit: specifications *generate* code, debugging means fixing specs, and the feature branch is the spec switch. Its most transferable content is not the CLI but the published catalogue of template constraints — WHAT/WHY-not-HOW specs, `[NEEDS CLARIFICATION]` markers, checklists as "unit tests for English" with a prohibited-vocabulary list, Phase -1 forced-justification gates, and read-only analysis as a separate phase from remediation.

> [!tip] When to choose this
> Greenfield features with a stable toolchain and a team that will actually maintain the constitution; or as the reference library for prompt-constraint techniques you can lift into *any* other workflow.

> [!warning] When this fails
> Brownfield and fast-moving domains — the fixed 7-command pipeline and heavyweight documentation overhead fight iteration, and the 60+ extension ecosystem is explicitly unaudited community code. The "12 hours → 15 minutes" payoff figure is the project's own framing with no independent measurement.

### Fission-AI OpenSpec — the minimal-ceremony ledger

OpenSpec's bet: most real work is 1→N change, not 0→1 build, so the durable unit is the *delta* over living behavioral specs, and the workflow should be an editable artifact DAG rather than a fixed pipeline. Schemas, templates, and rules are all externalized to version-controlled project files — teams can experiment without a release cycle. Its candid parallel-merge failure-mode document (silent scenario loss when two changes modify the same requirement from divergent bases) is among the clearest published treatments of concurrent-edit integrity in markdown-as-truth systems.

> [!tip] When to choose this
> Continuously evolving codebases and knowledge bases where requirements legitimately emerge during implementation — including this vault's own methodology-evolution loop. The specs/changes split is the closest published structure to how a second brain actually grows.

> [!warning] When this fails
> When parallel work streams touch the same requirements before fingerprint-guarding ships (the remediation plan is documented; implementation was unverified at capture — do not assume Phase 0/1 landed). And "dependencies are enablers, not gates" means nothing *blocks* premature implementation — the guardrail is philosophy, not infrastructure.

### Recommendation

> [!success] For this vault's context (evolving second-brain + sovereign-os iteration)
> **Structural fit: OpenSpec's delta model** — a knowledge system is precisely a living `specs/` under continuous `changes/`, and its progressive-rigor heuristic matches the vault's own model-selection doctrine ("use the lightest level that still makes the change verifiable" ≈ hotfix/documentation models bypassing full stage-gates). **Transferable regardless: Spec Kit's template-constraint catalogue** — `[NEEDS CLARIFICATION]` markers and prohibited-vocabulary checklists are directly reusable prompt patterns for the hub's own synthesis and backlog pages. **Zero-cost adoption: AI-DLC's question-file protocol** for multi-session epics where decisions must survive context resets. BMAD's full lifecycle is the right reference but the wrong import for solo knowledge work — borrow its ADR-as-shared-context trio if multi-agent epic development ever lands here.

## Relationships

- COMPARES TO: [[src-aidlc-aws-driven-development-lifecycle|Synthesis — AWS AI-DLC]] (primary source; methodology-only pole of the spectrum)
- COMPARES TO: [[src-bmad-method-agile-ai-development-framework|Synthesis — BMAD-METHOD]] (primary source; governance-heavyweight)
- COMPARES TO: [[src-github-spec-kit|Synthesis — GitHub Spec Kit]] (primary source; spec-as-generator pole)
- COMPARES TO: [[src-fission-ai-openspec|Synthesis — Fission-AI OpenSpec]] (primary source; minimal-ceremony delta-ledger pole)
- COMPARES TO: [[src-aidlc-cc-plugin-claude-code-port|Synthesis — AI-DLC Claude Code Port]] (the fidelity-divergence natural experiment)
- REFINES: [[spec-driven-development|Spec-Driven Development]] (the convergence page; this comparison supplies the enforcement-spectrum axis it references)
- RELATES TO: [[methodology-framework|Methodology Framework]] (the wiki's own peer methodology; AI-DLC synthesis's central comparison axis)

## Backlinks

[[Synthesis — AWS AI-DLC]]
[[Synthesis — BMAD-METHOD]]
[[src-github-spec-kit|Synthesis — GitHub Spec Kit]]
[[src-fission-ai-openspec|Synthesis — Fission-AI OpenSpec]]
[[Synthesis — AI-DLC Claude Code Port]]
[[spec-driven-development|Spec-Driven Development]]
[[methodology-framework|Methodology Framework]]
