---
title: "Synthesis — GitHub Spec Kit: The Reference Implementation of Spec-Driven Development (specify CLI, constitution, 9-command workflow, 60+ extensions)"
aliases:
  - "Synthesis — GitHub Spec Kit"
  - "Spec Kit"
  - "github/spec-kit"
  - "Specify CLI"
  - "Spec-Driven Development toolkit"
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
  - id: src-github-spec-kit
    type: documentation
    url: https://github.com/github/spec-kit
    file: raw/articles/githubspec-kit.md
    title: "github/spec-kit — Spec Kit repository capture (README + 30 key files: AGENTS.md, spec-driven.md, command templates, CHANGELOG, TESTING.md)"
    ingested: 2026-04-14
tags: [synthesis, spec-kit, github, sdd, spec-driven-development, specify-cli, constitution, slash-commands, extensions, presets, template-constraints, clarification-loop, tdd-gates, agent-integrations, ai-driven-engineering, methodology-tooling, mit-license]
---

# Synthesis — GitHub Spec Kit: The Reference Implementation of Spec-Driven Development

## Summary

**Spec Kit** is GitHub's open-source (MIT) toolkit for **Spec-Driven Development (SDD)** — the methodology in which specifications do not merely guide code but *generate* it: "specifications don't serve code — code serves specifications." It ships as the `specify` CLI (Python 3.11+, installed via `uv tool`/`uvx`) that bootstraps a project with a `.specify/` directory, templates, scripts, and slash-command integrations for **30+ AI coding agents** (Claude Code, Copilot, Codex, Gemini, Cursor, Windsurf, Goose, opencode, and a `--ai generic` escape hatch). The workflow is a fixed command sequence — `/speckit.constitution` → `/speckit.specify` → `/speckit.clarify` → `/speckit.plan` → `/speckit.tasks` → `/speckit.analyze` → `/speckit.implement` — with a growing ecosystem of **60+ community extensions** (new capabilities) and **presets** (template overrides) resolved through a priority stack. For this wiki, Spec Kit is the most complete *tooling* expression of the SDD convergence the wiki already documents conceptually, and its template-constraint techniques ("unit tests for English", `[NEEDS CLARIFICATION]` markers, Phase -1 gates) are directly reusable prompt-engineering patterns.

> [!info] Source Reference
> | Attribute | Value |
> |---|---|
> | Source | github/spec-kit (repo capture, README + 30 fetched files) |
> | Type | documentation / repository |
> | Owner | GitHub (maintained by GitHub staff + community; influenced by John Lam's research) |
> | License | MIT |
> | Version at capture | 0.6.2 (2026-04-13); changelog runs from 0.0.x (2025-09) — fast release cadence |
> | Install | `uv tool install specify-cli --from git+https://github.com/github/spec-kit.git@vX.Y.Z` |
> | Prereqs | Linux/macOS/Windows, Python 3.11+, uv, Git, one supported AI coding agent |
> | Key claim | SDD "eliminates the gap" between spec and implementation by making specs executable — code is regenerated output, not source of truth |

## Key Insights

1. **The power inversion is the whole thesis.** `spec-driven.md` argues that for decades code was the source of truth and specs were discarded scaffolding; SDD inverts this so that "maintaining software means evolving specifications," debugging means fixing specs, and refactoring means restructuring specs. Code becomes "the last-mile approach." This is a stronger claim than the wiki's existing SDD concept page ("spec as corruption barrier") — Spec Kit's framing makes the spec the *permanent* artifact and code the *regenerable* one.

2. **Feature-branch-per-spec is the mechanical backbone.** `/speckit.specify` auto-numbers features (001, 002, …, expanding beyond 3 digits), creates a semantic git branch (`001-create-taskify`), and scaffolds `specs/<branch>/spec.md`. All subsequent commands detect the active feature *from the current git branch* — switching specs is literally `git checkout`. A `SPECIFY_FEATURE` env var overrides this for non-git contexts. Versioned, branched, team-reviewable specs are a first-class feature, not an afterthought.

3. **Templates are prompt constraints, and Spec Kit documents exactly which constraints work.** The methodology doc enumerates seven template-driven LLM-constraining techniques: (a) forbid premature implementation detail in specs ("✅ WHAT/WHY, ❌ HOW — no tech stack"); (b) mandate `[NEEDS CLARIFICATION: specific question]` markers so the LLM never guesses ("don't guess — mark it"); (c) checklists as "unit tests for the specification" forcing self-review; (d) constitutional compliance gates ("Phase -1") that make the LLM explicitly justify complexity; (e) hierarchical detail management (complexity pushed to `implementation-details/` files, plan stays high-level); (f) test-first file-creation ordering (contracts → contract tests → integration → e2e → unit → source); (g) explicit prohibition of speculative "might need" features. This is the clearest published catalogue of *how templates steer LLM behavior* the wiki has captured.

4. **`/speckit.checklist` = "unit tests for English."** Checklists validate the *requirements text*, never the implementation. Items must be questions about written requirements ("Is 'prominent display' quantified with sizing/positioning? [Clarity]") and items starting with "Verify/Test/Confirm/Check" + implementation behavior are **ABSOLUTELY PROHIBITED**. ≥80% of items must carry a traceability reference (`[Spec §X.Y]`, `[Gap]`, `[Ambiguity]`, `[Conflict]`, `[Assumption]`). Scenario classes (Primary / Alternate / Exception / Recovery / Non-Functional) must each be covered or explicitly flagged as gaps.

5. **`/speckit.clarify` is a hard-budgeted interactive loop.** Max **5 questions per session** (a changelog fix reduced the limit from 10), one question at a time, each answerable by 2–5-option multiple choice or ≤5 words. The agent must state a **recommended option with reasoning** before the table. Answers are written back into the spec immediately (atomic save after each integration) under a `## Clarifications` / `### Session YYYY-MM-DD` section, and the spec is edited in place — obsolete contradictory statements are replaced, not appended. It runs *before* `/speckit.plan` by design; skipping it requires explicit user intent and produces a rework-risk warning.

6. **`/speckit.analyze` is strictly read-only cross-artifact consistency analysis.** After tasks exist, it scans spec.md/plan.md/tasks.md/constitution for duplication, ambiguity, underspecification, coverage gaps, and inconsistency, with a severity heuristic (CRITICAL/HIGH/MEDIUM/LOW — constitution MUST violations are automatically CRITICAL) and capped at 50 findings with an overflow summary. It outputs a coverage table (Requirement Key → Has Task? → Task IDs) and metrics (Coverage %, Ambiguity Count, Critical Issues Count) but never modifies files; remediation must be explicitly offered and user-approved.

7. **The constitution is treated as immutable architectural DNA.** `memory/constitution.md` holds nine articles; the captured default enforces Library-First (every feature starts as a standalone library), CLI Interface Mandate (text in/out, JSON exchange), Test-First Imperative ("NON-NEGOTIABLE… tests confirmed to FAIL (Red phase) before implementation code"), Simplicity (≤3 projects, no future-proofing), Anti-Abstraction (use the framework directly), and Integration-First testing (real databases over mocks, contract tests mandatory). Amendment requires documented rationale, maintainer approval, and backwards-compatibility assessment — principles evolve through an explicit process, not by drift.

8. **Extensions vs presets is a clean capability/customization split with a 4-level resolution stack.** Extensions *add* commands/templates (Jira sync, V-Model traceability, bugfix workflows); presets *override* how core and extension templates behave (compliance formats, domain terminology, even a pirate-speak preset that turns specs into "Voyage Manifests"). Resolution priority: project-local overrides (`.specify/templates/overrides/`) > presets > extensions > core; templates resolve at runtime (first match wins), while extension/preset *commands* are written into agent directories at install time. Removing the top-priority provider automatically restores the next one.

9. **The extension ecosystem is de-facto standardized on lifecycle gaps.** The 60+ community extensions cluster around: quality gates post-implementation (Verify, Review, Cleanup, Staff Review, QA), spec-drift detection and reconciliation (Spec Sync, Reconcile, DocGuard), phantom-task detection (Verify Tasks — "tasks marked [X] with no real implementation"), parallel-agent isolation (Worktree Isolation, Worktrees default-on), PM-tool integration (Jira, Azure DevOps, Linear, Trello, GitHub Issues), and multi-agent orchestration (MAQA suite, Fleet Orchestrator, Conduct — sub-agent delegation to reduce context pollution). This maps almost one-to-one onto failure modes the wiki has independently logged (spec drift, phantom completion, context pollution).

10. **Agent integrations are a plugin registry, not per-agent forks.** Each supported agent is a self-contained subpackage under `src/specify_cli/integrations/<key>/` subclassing `MarkdownIntegration` / `TomlIntegration` / `YamlIntegration` / `SkillsIntegration` / `IntegrationBase`, registered in `INTEGRATION_REGISTRY`. Required fields: `key` (must equal the CLI executable name for `requires_cli: True` agents so `shutil.which(key)` works), `config`, `registrar_config` (dir/format/args placeholder/extension), `context_file`. Argument placeholders differ per agent (`$ARGUMENTS` markdown, `{{args}}` TOML/YAML, `{{parameters}}` Forge); Codex and Antigravity use native **skills** (`--ai-skills`, `$speckit-<command>`) instead of slash commands. Known wart: the shared `update-agent-context.sh`/`.ps1` dispatchers still maintain their own agent lists until migrated to registry-based dispatch.

11. **Extension hooks are a formal lifecycle-event system.** Command templates check `.specify/extensions.yml` for `hooks.before_<command>` / `hooks.after_<command>` entries; mandatory hooks execute automatically (`EXECUTE_COMMAND:`) while optional hooks are surfaced for user invocation. Hook `condition` expressions are deliberately *not* interpreted by the template — evaluation is delegated to a HookExecutor. This gives third parties pre/post interception of every phase without forking core prompts.

12. **Version velocity and community-governance signals.** The changelog shows releases roughly weekly from 0.0.x (2025-09) to 0.6.2 (2026-04), with big architectural stages (integration plugin architecture stages 1–4, pluggable presets 0.3.0, skills workflow for Codex/agy 0.4.0, embedded core pack for air-gapped installs). CONTRIBUTING.md contains an unusually explicit **AI-contribution policy**: undisclosed AI-generated PRs are rude and unreviewable; contributions must disclose AI use, show human testing, rationale, and concrete evidence; "bulk submissions that show no human review" get closed and repeat offenders restricted. Community extensions/presets carry disclaimers that GitHub does not audit or endorse the code.

## Deep Analysis

### The workflow, end to end (as actually specified)

The canonical flow after `specify init <project> --ai claude`:

1. **`/speckit.constitution`** — establishes `.specify/memory/constitution.md`, the governing principles every later phase must satisfy. Verification that init worked: the `/speckit.*` commands appear in the agent.
2. **`/speckit.specify`** — WHAT/WHY only. Creates branch + `specs/NNN-slug/spec.md` with user stories, functional requirements, success criteria, and a Review & Acceptance Checklist. The README's Taskify example prompt is a masterclass in explicit non-technical specification (users predefined, Kanban columns named, comment edit/delete permissions per author) — specificity without stack choices.
3. **`/speckit.clarify`** — required before planning; ≤5 questions, recommendations shown, answers written into the spec immediately. Skipping is allowed but must be explicit (spike/prototype) and raises rework risk.
4. **`/speckit.plan`** — now the tech stack enters. Produces `plan.md` plus `research.md` (tech-stack validation — the doc suggests having the agent check *locally installed* framework versions and spawn *parallel, targeted* research tasks rather than "research .NET Aspire in general"), `data-model.md`, `contracts/` (api-spec.json, signalr-spec.md), `quickstart.md`. Two warnings: the agent may be **over-eager and add unrequested components** (ask for rationale), and research can go untargeted (nudge by listing unknowns first, then one research task per unknown).
5. **Plan validation pass** — audit the plan for missing task sequencing; check for over-engineering against the constitution; optionally open a PR to `main` for tracking.
6. **`/speckit.tasks`** — `tasks.md` with per-user-story phases, dependency ordering (models → services → endpoints), `[P]` parallel markers, exact file paths per task, TDD ordering (tests before implementation), and per-phase checkpoints validating independent functionality.
7. **`/speckit.analyze`** (optional) then **`/speckit.implement`** — implement validates prerequisites (constitution, spec, plan, tasks), parses tasks, executes in dependency order, and runs local CLIs (`dotnet`, `npm`) — so the operator's machine must have the toolchain. Post-implementation, runtime errors invisible to CLI logs (browser console) must be pasted back to the agent.

The claimed payoff: ~12 hours of traditional documentation work compressed to ~15 minutes of commands (specify 5 min + plan 5 min + tasks 5 min) with everything versioned in a feature branch. The doc is careful to say the value is not just speed: "No Forgotten Details" (templates), "Traceable Decisions" (every choice links to a requirement), "Living Documentation" (specs stay in sync *because they generate the code*), "Rapid Iteration" (regenerate in minutes).

### Why "executable specifications" is the load-bearing claim

`spec-driven.md`'s central argument: attempts to narrow the spec–implementation gap with better documentation fail because they *accept the gap as inevitable*; SDD "eliminates the gap by making specifications and their concrete implementation plans executable." When code is generated output, pivots become "systematic regenerations rather than manual rewrites," production incidents "update specifications for the next regeneration," and test scenarios are "part of the specification that generates both implementation and tests." Three enabling trends are cited: AI has crossed the threshold where NL specs reliably generate working code; software complexity grows exponentially (manual alignment fails); and requirement churn is now the norm rather than the exception. The honest caveat in the same document: "Today, practicing SDD requires assembling existing tools and maintaining discipline" — Spec Kit is the assembly.

### Template constraints as a transferable pattern

The most reusable content for this wiki's own agent workflows is the constraint catalogue in Key Insight 3, especially:

- **Mark, don't guess**: `[NEEDS CLARIFICATION: auth method not specified — email/password, SSO, OAuth?]` converts a hallucination into a tracked question. This is the same corruption-barrier principle the wiki's SDD concept page documents from BMAD/Superpowers/OpenFleet, but Spec Kit implements it *inside the template* so even a compliant LLM cannot skip it.
- **Gates with forced justification**: Phase -1 gates (Simplicity ≤3 projects / Anti-Abstraction / Integration-First) don't just check boxes — a failed gate requires a written entry in "Complexity Tracking." Accountability is the mechanism, not the check itself.
- **Prohibited-verb lists**: the checklist command's "ABSOLUTELY PROHIBITED" list (no "Verify/Test/Confirm/Check" + behavior; no "displays correctly / works properly / functions as expected") is a concrete negative-space prompt technique — telling the model what its failure mode looks like in vocabulary.
- **Read-only analysis as a phase**: separating `/speckit.analyze` (never writes) from remediation (user-approved) prevents the analyzer from "fixing" artifacts into something that silently diverges from the spec.

### Ecosystem and governance observations

The extension catalog is effectively a map of SDD's unresolved problems: ~10 extensions target spec↔code drift (Sync, Reconcile, DocGuard, Iterate, Refine), ~6 target verification integrity (Verify, Verify Tasks' phantom-`[X]` detection, QA, Review, Cleanup, Staff Review), several target parallelism safety (Worktree Isolation ×2, Conduct's sub-agent delegation "to reduce context pollution"), and a MAQA suite of 7 provides a full coordinator→feature→QA multi-agent workflow with board integrations. The community "Friends" (cc-spex, Spec Kit Assistant, SpecKit Companion VS Code extensions) show demand for visual orchestration and Superpowers-style quality gates on top. Governance is notably cautious: every community section repeats that GitHub does not review/audit/endorse the code, and the AI-contribution policy in CONTRIBUTING.md is one of the clearest maintainer statements on undisclosed AI PRs currently published.

### Relation to the wiki's existing knowledge

- The wiki's [[spec-driven-development|Spec-Driven Development]] concept page already documents the cross-framework convergence (BMAD, Superpowers, Spec Kit, OpenFleet, OpenSpec). This synthesis is the **deep source for the Spec Kit member** of that convergence — previously the wiki referenced Spec Kit only in passing (e.g., the Fowler SPDD synthesis cites a `src-github-spec-kit-…` page that does not exist in this vault; this page is that synthesis under its schema-conformant name).
- Compared to [[src-aidlc-aws-driven-development-lifecycle|AWS AI-DLC]] (methodology-only, markdown rules, questions-in-files, context-clears-at-gates), Spec Kit is its tooling opposite: a Python CLI with scripts, branch automation, and a plugin registry. AI-DLC forbids regenerating code before updating design docs ("Never Vibe Code"); Spec Kit achieves the same by making the docs the generator.
- Compared to [[src-fowler-structured-prompt-driven-development-spdd|Thoughtworks SPDD]] (REASONS canvas + workflow + sync discipline layered on a spec-driven starting point), Spec Kit is the "starting point" SPDD builds on — SPDD adds organizational workflow governance that Spec Kit's constitution + gates only partially cover.

## Open Questions

> [!question] Constitution article coverage (Requires: the spec template / constitution template file, which was beyond the 30 fetched files)
> `spec-driven.md` names Articles I, II, III, VII, VIII, IX in detail; Articles IV–VI are referenced only by the "Nine Articles" heading. The exact text of the missing articles is not in the capture.

> [!question] `/speckit.specify`, `/speckit.plan`, `/speckit.tasks`, `/speckit.implement` template internals (Requires: templates/commands/ for those four)
> The capture fetched the analyze, checklist, and clarify command templates in full but not specify/plan/tasks/implement. Their internal step structure is inferred from the README/quickstart/methodology descriptions only.

> [!question] Empirical outcomes (Requires: external benchmarking or field reports)
> The "12 hours → 15 minutes" figure is the project's own framing with no independent measurement. How often the Phase -1 gates actually catch over-engineering in practice — and whether the 5-question clarify cap is too few for genuinely underspecified domains — is undocumented.

> [!question] Sovereign-host relevance
> Spec Kit's `uv tool install` path assumes network access to PyPI/GitHub; the repo documents an air-gapped `pip download` wheel-bundle procedure and an embedded core pack (`--offline`) since 0.4.0. Whether the embedded-pack route works fully offline on this host is untested — and per run guardrails, no environment bootstrapping was attempted.

## Relationships

- COMPARES TO: [[cmp-sdd-framework-family-aidlc-bmad-spec-kit-openspec|Comparison — SDD Framework Family: AI-DLC vs BMAD vs Spec Kit vs OpenSpec]] (2026-12-25 four-framework enforcement-spectrum comparison; Spec Kit = spec-as-generator pole)
- RELATES TO: [[spec-driven-development|Spec-Driven Development]]
- COMPARES TO: [[src-aidlc-aws-driven-development-lifecycle|Synthesis — AWS AI-DLC]]
- RELATES TO: [[src-fowler-structured-prompt-driven-development-spdd|Synthesis — Thoughtworks SPDD]]
- RELATES TO: [[src-aidlc-cc-plugin-claude-code-port|Synthesis — AI-DLC Claude Code Port]]
- EXTENDS: [[src-sdlc-frameworks-research|Synthesis — SDLC Frameworks Research]]
- RELATES TO: [[src-context-mode|Synthesis — Context Mode]]

## Backlinks

[[Comparison — SDD Framework Family: AI-DLC vs BMAD vs Spec Kit vs OpenSpec]]
[[spec-driven-development|Spec-Driven Development]]
[[Synthesis — AWS AI-DLC]]
[[Synthesis — Thoughtworks SPDD]]
[[Synthesis — AI-DLC Claude Code Port]]
[[Synthesis — SDLC Frameworks Research]]
[[Synthesis — Context Mode]]
