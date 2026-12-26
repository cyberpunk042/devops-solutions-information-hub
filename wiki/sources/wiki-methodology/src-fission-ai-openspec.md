---
title: "Synthesis — Fission-AI OpenSpec: Fluid Action-Based SDD with Delta Specs and the OPSX Rebuild (spec/changes split, schema DAG, semantic spec syncing)"
aliases:
  - "Synthesis — Fission-AI OpenSpec"
  - "OpenSpec"
  - "Fission-AI/OpenSpec"
  - "OPSX Workflow"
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
  - id: src-fission-ai-openspec
    type: documentation
    url: https://github.com/Fission-AI/OpenSpec
    file: raw/articles/fission-aiopenspec.md
    title: "Fission-AI/OpenSpec — repo capture (README + 30 key files: CHANGELOG, docs/opsx.md, docs/concepts.md, docs/workflows.md, docs/cli.md, docs/customization.md, openspec-parallel-merge-plan.md, in-repo change specs)"
    ingested: 2026-04-14
tags: [synthesis, openspec, opsx, spec-driven-development, sdd, delta-specs, brownfield, artifact-graph, dag, schemas, spec-kit-comparison, change-management, semantic-sync, spec-conflicts, parallel-changes, npm, mit-license, ai-coding-agents, slash-commands, agent-skills, methodology-tooling, merge-conflict-remediation]
---

# Synthesis — Fission-AI OpenSpec: Fluid Action-Based SDD with Delta Specs and the OPSX Rebuild

## Summary

**OpenSpec** (Fission-AI, MIT, `@fission-ai/openspec` on npm, Node.js ≥ 20.19) is a lightweight **spec-driven-development toolkit** whose stated philosophy is the exact inverse of GitHub Spec Kit: "fluid not rigid, iterative not waterfall, easy not complex, built for brownfield not just greenfield." It creates a single `openspec/` directory with two zones — `specs/` (the source of truth: how the system *currently* behaves, as requirements + Given/When/Then scenarios) and `changes/` (proposed modifications, each a self-contained folder with `proposal.md`, `design.md`, `tasks.md`, and **delta specs** using `## ADDED / ## MODIFIED / ## REMOVED / ## RENAMED Requirements` markers). Its flagship redesign, **OPSX (v1.0, "The OPSX Release")**, replaced the legacy phase-locked `/openspec:*` commands with an action-based system: slash commands (`/opsx:propose`, `/opsx:explore`, `/opsx:apply`, `/opsx:verify`, `/opsx:archive`, plus expanded `new/continue/ff/sync/bulk-archive/onboard`) operate on an **artifact dependency DAG** where "dependencies are enablers, not gates," and instructions are assembled dynamically at runtime from three layers — project **Context** (`openspec/config.yaml`), per-artifact **Rules**, and editable **schema templates**. OpenSpec ships as agent *skills* (`.claude/skills/` YAML-fronted markdown, cross-editor compatible) rather than 8+ root config files, supports 21–25+ AI coding tools, and — remarkably — captures its own dogfooded design plans in the repo (`openspec-parallel-merge-plan.md`), which candidly documents a **silent spec-corruption failure mode** when parallel changes modify the same requirement and a plain-text, requirement-replace-only archive overwrites one change's scenarios with the other's.

> [!info] Source Reference
> | Attribute | Value |
> |---|---|
> | Source | Fission-AI/OpenSpec (repo capture, README + 30 fetched files) |
> | Type | documentation / repository |
> | License | MIT; npm `@fission-ai/openspec` |
> | Version at capture | 1.3.0 (changelog spans 0.9.x → 1.3.0; 1.0.0 = OPSX rebuild) |
> | Runtime | Node.js 20.19.0+; also pnpm/yarn/bun/nix |
> | Model guidance | "Works best with high-reasoning models" — recommends Opus 4.5 and GPT 5.2 for planning *and* implementation; clean context window advised |
> | Telemetry | Opt-out anonymous stats (command names + version only; `OPENSPEC_TELEMETRY=0` / `DO_NOT_TRACK=1`) |
> | Maintainer | @Tabish (0xTab) + community; teams channel at teams@openspec.dev |

## Key Insights

1. **The specs/changes separation is the core architecture.** `openspec/specs/` is the agreed current behavior ("source of truth"); each change lives in `openspec/changes/<name>/` until archived. This lets multiple changes proceed in parallel without conflicts, keeps review surfaces small (a change folder is self-contained and review-friendly), and produces a chronological audit trail: archived changes move to `changes/archive/YYYY-MM-DD-<name>/` with full context intact. The virtuous cycle: specs describe behavior → changes propose deltas → implementation makes it real → archive merges deltas into specs → specs now describe the new behavior.

2. **Delta specs make brownfield work first-class.** Instead of restating a whole spec, a change's delta declares only `ADDED / MODIFIED / REMOVED / RENAMED Requirements`. Archive parses these **at the requirement level** ("semantic markers that AI understands," not brittle header matching), so two changes can touch the same spec file as long as they modify different requirements. The stated benefits: clarity (reviewers see the change, not the unchanged context), conflict avoidance, review efficiency. REMOVED requires a reason + migration notes; MODIFIED can be partial ("add a scenario without copying existing ones").

3. **OPSX turns phases into actions, and hardcodes nothing.** The legacy workflow embedded templates in TypeScript ("buried in TypeScript, you can't change them… wait for a new release, hope it's better"). OPSX externalizes everything into `openspec/schemas/<name>/schema.yaml` + `templates/*.md`: an artifact DAG (default `spec-driven`: proposal → {specs, design} → tasks), topological ordering, filesystem-existence state detection (`BLOCKED → READY → DONE`), and a CLI (`openspec status --change X --json`, `openspec instructions specs --change X --json`) that the skill queries for real-time state. The agent then creates *one* artifact and reports what got unlocked. Editing a template takes effect instantly — the documented point is that teams can experiment with prompts without a release cycle.

4. **Progressive rigor guards against spec bureaucracy.** OpenSpec explicitly warns against ceremony: most changes use a **Lite spec** (short behavior-first requirements, scope/non-goals, a few acceptance checks); **Full specs** are reserved for cross-team/cross-repo changes, API/contract changes, migrations, security/privacy concerns. Specs are *behavior contracts, not implementation plans* — the quick test: "if implementation can change without changing externally visible behavior, it likely does not belong in the spec." The human+agent collaboration loop is prescribed: human gives intent/constraints → agent drafts behavior-first requirements → implementation detail stays in design.md/tasks.md.

5. **The parallel-merge failure mode is candidly documented — and it is data loss.** `openspec-parallel-merge-plan.md` (a dogfooded OpenSpec change plan in the capture) describes a real defect: when Change A and Change B both `MODIFIED` the same requirement from different bases, `buildUpdatedSpec` does hash-map substitution of whole requirement blocks — the second archive silently drops the first change's scenarios, **with no warning, diff, or conflict indicator**. Root causes: replace-only semantics, no base fingerprint per change, requirement-level-only granularity, no conflict UX. The four-phase remediation (Phase 0: persist SHA-256 requirement fingerprints in `meta.json` + abort archive on divergence; Phase 1: `openspec change sync` with 3-way diff3 merge and git-style conflict markers; Phase 2: scenario-level delta directives with stable scenario IDs; Phase 3: spec AST with operational-transform/CRDT merge and optional Git integration) is one of the clearest published treatments of *why text-merge spec tooling corrupts under parallelism* — the same class of problem the wiki documents for knowledge bases under concurrent edits.

6. **Update-vs-start-fresh is given an explicit heuristic.** A decision table: same intent + same problem + >50% scope overlap + original can't be "done" without the changes → **UPDATE**; intent fundamentally changed / scope exploded / original is completable standalone → **NEW CHANGE**. Principle: "Update preserves context. New change provides clarity" — explicitly analogized to git branches (keep committing on the same feature; branch when it's genuinely new work).

7. **Bulk archive attempts conflict detection by inspecting reality.** `/opsx:bulk-archive` batches completed changes, detects when two touch the same specs ("⚠ add-dark-mode and update-footer both touch specs/ui/"), and resolves by "inspecting the codebase to resolve… Will apply in chronological order" — a pragmatic (non-merge) strategy that acknowledges the ordering problem the merge plan wants to solve properly.

8. **Tooling posture: skills, not config sprawl.** Pre-1.0, OpenSpec generated 8+ root config files (`CLAUDE.md`, `.cursorrules`, `AGENTS.md`, `project.md`) scattered across 21 tool-specific locations. OPSX 1.0 removed them all in favor of a single `.claude/skills/` directory of YAML-fronted markdown auto-detected by Claude Code/Cursor/Windsurf — with `openspec init` scanning for existing tool directories (`.claude/`, `.cursor/`) to pre-select adapters. The changelog is essentially a steady drumbeat of new adapter support (Junie, Lingma, IBM Bob, Pi, Kiro, Gemini CLI TOML commands, Cline workflows, Qwen TOML, Amazon Q @-syntax…), i.e., the adapter tax is the project's main maintenance surface.

## Notable Details

- **Core vs expanded profiles**: default `core` profile installs only 4 commands (`propose`, `explore`, `apply`, `archive`); `openspec config profile` + `openspec update` adds the expanded set (`new`, `continue`, `ff`, `verify`, `sync`, `bulk-archive`, `onboard`). Schema precedence: CLI flag > change `.openspec.yaml` > project `config.yaml` > default `spec-driven`. Project context is injected wrapped in `<context>…</context>` (50KB limit), rules in `<rules>…</rules>` per artifact ID.
- **`/opsx:verify` checks three dimensions** — Completeness (tasks done, requirements implemented, scenarios covered), Correctness (intent match, edge cases), Coherence (design decisions reflected in code) — and reports Critical/Warning counts but never blocks archive.
- **`/opsx:explore` is a guarded thinking-partner mode** (0.21.0 changelog: "explicitly prevents implementation") used before committing to a change.
- **Spec format**: `### Requirement:` blocks with RFC 2119 keywords (SHALL/MUST/SHOULD/MAY) and `#### Scenario:` Given/When/Then examples; specs organized by domain (feature area, component, or bounded context).
- **Contribution policy mirrors its own methodology**: large changes require an OpenSpec change proposal first; AI-generated PRs must disclose the coding agent and model used.
- **Custom schemas** (`openspec schema init|fork|validate|which`) let teams define artifact workflows (e.g., `research-first`: research → proposal → tasks, skipping specs/design) in version-controlled `openspec/schemas/`.

## Relations to Other Knowledge

- The [[spec-driven-development|Spec-Driven Development]] concept page already positions OPSX as the "dependency-graph" counterpoint to phase-gate SDD; this synthesis is the **primary-source deep dive for the OpenSpec member** of that convergence (until now the wiki cited OpenSpec only in passing on that page and in the SDLC frameworks survey).
- Direct comparison, both documented in-repo: OpenSpec vs [[src-github-spec-kit|Spec Kit]] — "thorough but heavyweight. Rigid phase gates, lots of Markdown, Python setup. OpenSpec is lighter and lets you iterate freely." The two captures together are the cleanest A/B of the SDD design space: fixed 9-command pipeline + constitution + clarify loop (Spec Kit) vs fluid DAG actions + editable schemas + delta merges (OpenSpec).
- Contrast with [[src-aidlc-aws-driven-development-lifecycle|AWS AI-DLC]] (gate-locked questions-in-files) and [[src-fowler-structured-prompt-driven-development-spdd|Thoughtworks SPDD]] (organizational workflow governance): OpenSpec is the minimal-ceremony pole — closest to "no methodology, just a spec folder and slash commands."
- The parallel-merge remediation plan connects to the vault's broader theme of concurrent-edit integrity in text-as-truth artifacts (knowledge bases, spec vaults): fingerprints + rebase-before-merge is the git model applied to markdown requirements.

## Open Questions

> [!question] Does fingerprint-based archive guarding (Phase 0) actually ship?
> The capture includes the merge *plan* document; the CHANGELOG through 1.3.0 shows no `change sync` command or fingerprint validation. Whether the remediation landed post-capture is unverified — do not assume Phase 0/1 are implemented.

> [!question] Bulk-archive chronological resolution correctness
> "Apply in chronological order" after inspecting the codebase is heuristic; for same-requirement edits authored from divergent bases the plan's own failure analysis says scenarios can still be dropped. No empirical data on how often this bites.

> [!question] Model recommendations currency
> "Recommend Opus 4.5 and GPT 5.2" is pinned to the capture date (2026-04); the underlying claim (high-reasoning models for both planning and implementation) may hold while the specific models age out.

## Relationships

- COMPARES TO: [[cmp-sdd-framework-family-aidlc-bmad-spec-kit-openspec|Comparison — SDD Framework Family: AI-DLC vs BMAD vs Spec Kit vs OpenSpec]] (2026-12-25 four-framework enforcement-spectrum comparison)
- RELATES TO: [[spec-driven-development|Spec-Driven Development]]
- COMPARES TO: [[src-github-spec-kit|Synthesis — GitHub Spec Kit]]
- COMPARES TO: [[src-aidlc-aws-driven-development-lifecycle|Synthesis — AWS AI-DLC]]
- RELATES TO: [[src-fowler-structured-prompt-driven-development-spdd|Synthesis — Thoughtworks SPDD]]
- EXTENDS: [[src-sdlc-frameworks-research|Synthesis — SDLC Frameworks Research]]
- RELATES TO: [[src-aidlc-cc-plugin-claude-code-port|Synthesis — AI-DLC Claude Code Port]]

## Backlinks

[[Comparison — SDD Framework Family: AI-DLC vs BMAD vs Spec Kit vs OpenSpec]]
[[spec-driven-development|Spec-Driven Development]]
[[src-github-spec-kit|Synthesis — GitHub Spec Kit]]
[[Synthesis — AWS AI-DLC]]
[[Synthesis — Thoughtworks SPDD]]
[[Synthesis — SDLC Frameworks Research]]
[[Synthesis — AI-DLC Claude Code Port]]
