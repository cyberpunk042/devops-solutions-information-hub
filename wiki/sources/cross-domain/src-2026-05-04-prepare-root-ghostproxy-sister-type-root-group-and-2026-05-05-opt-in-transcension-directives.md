---
title: "Synthesis — Operator Directives (2026-05-04 + 2026-05-05): Prepare root-ghostproxy as Sister Project (type=root, group=operating-system-setup, SFIF Base) + Opt-In Transcension of Root Features to Individual Projects"
aliases:
  - "Synthesis — root-ghostproxy Sister-Type-Root Preparation Directive"
  - "Synthesis — Opt-In Feature Transcension Directive"
  - "Operator Directives — Type=root Taxonomy + Feature Transcension (2026-05-04/05)"
type: source-synthesis
domain: cross-domain
status: synthesized
confidence: high
maturity: seed
layer: 1
created: 2026-12-21
updated: 2026-12-21
sources:
  - id: operator-2026-05-04-root-ghostproxy-prep
    type: directive
    file: raw/notes/2026-05-04-prepare-root-ghostproxy-as-sister-type-root-group-operating-system-setup.md
    title: "Operator directive — 2026-05-04 — prepare root-ghostproxy: type=root, group=operating-system-setup, sister + SFIF base"
    description: "Verbatim operator directive (sacrosanct) preparing the root-ghostproxy project for future-session work: install it as a sister project via tools/setup.py --connect-project; register it as type=root (a NEW value of the Type identity dimension — scope, not path) and group=operating-system-setup (a NEW purpose-class dimension); build the pure SFIF project base (Scaffold → Foundation → Infrastructure → Features) plus full second-brain integration in a future session. Includes the note's decomposition table, path semantics (repo root = $HOME), and wiki-side checklist."
    ingested: 2026-05-04
  - id: operator-2026-05-05-opt-in-transcension
    type: directive
    file: raw/notes/2026-05-05-opt-in-transcension-of-root-features-to-individual-projects-directive.md
    title: "Operator directive — 2026-05-05 — opt-in transcension of root-project features to individual projects"
    description: "Verbatim operator directive (sacrosanct): find a way for features that prove interesting in the root project (root-ghostproxy) to be adopted on opt-in by individual projects — including the second brain itself ('such as now'). Enumerates the transcendable feature inventory (modes, /cycle, SessionStart /orient pair, operating principles, systemic-bugs register, blockers filter, loop-cron lifecycle, three-layer file handling, two-layer hook architecture, compound-waterfall, workblock-priority, bug-fix flow, spec-driven-evolution, verbatim-log layer), the second-brain's adopted/missing state, a five-option mechanism design space (A-E), and additive-to-loop workblock discipline."
    ingested: 2026-05-05
tags:
  - operator-directive
  - verbatim
  - sacrosanct
  - root-ghostproxy
  - sister-project
  - type-root
  - group-operating-system-setup
  - taxonomy-extension
  - sfif
  - feature-transcension
  - opt-in-mechanism
  - adoption-guide
  - second-brain
  - source-synthesis
relationships:
  - verb: FEEDS INTO
    targets:
      - "[[project-self-identification-protocol|Concept — Project Self-Identification Protocol (nine identity dimensions incl. Type=root and Group=operating-system-setup)]]"
  - verb: FEEDS INTO
    targets:
      - "[[root-ghostproxy-sfif-rollout-and-second-brain-integration-2026-05|Epic — root-ghostproxy SFIF Rollout + Second-Brain Integration (2026-05)]]"
  - verb: ENABLES
    targets:
      - "[[session-orientation-pair-sessionstart-hook-and-orient-command-with-orient-report|Pattern — Session-orientation pair (SessionStart hook + /orient command + ORIENT REPORT)]]"
  - verb: ENABLES
    targets:
      - "[[agent-modes-three-mode-pattern-with-mode-aware-loop-cycles|Pattern — Agent Modes (Three-Mode: PM / Architect / Dual) with Mode-Aware /loop Cycles]]"
  - verb: RELATES TO
    targets:
      - "[[scaffold-foundation-infrastructure-features|Pattern — Scaffold → Foundation → Infrastructure → Features (SFIF)]]"
  - verb: RELATES TO
    targets:
      - "[[second-brain-and-projects-co-evolve-never-finished-doctrine|Lesson — Second brain and projects CO-EVOLVE; neither is ever finished]]"
  - verb: DERIVED FROM
    targets:
      - "[[src-2026-05-05-loop-cron-lifecycle-and-blocker-tools|Synthesis — Operator Directive (2026-05-05): Loop/Cron Auto-Management Policy + Blocker Tools + Bulletproof MVP]]"
---

# Synthesis — Prepare root-ghostproxy as Sister Project (2026-05-04) + Opt-In Feature Transcension (2026-05-05)

## Summary

These two sacrosanct operator directives form one continuous arc about the **root-ghostproxy ↔ second-brain ecosystem topology**. The 2026-05-04 directive establishes the *structural* half: root-ghostproxy is to be installed as a **sister project** of the second brain, registered under two NEW taxonomy elements — **Type=root** (a new value of the existing Type identity dimension) and **Group=operating-system-setup** (an entirely new purpose-class dimension) — and built out in a future session through two work streams: (1) full second-brain integration (`tools/setup.py --connect-project`, gateway/view forwarders, research-wiki MCP entry, AGENTS.md "Second Brain Connection" block) and (2) the **pure SFIF project base** (Scaffold → Foundation → Infrastructure → Features) independent of the brain hookup. The 2026-05-05 directive establishes the *behavioral* half: because root-ghostproxy has been the most heavily exercised project in the arc, its structural fixes (modes, /cycle autopilot, SessionStart→/orient pair, operating principles, systemic-bugs register, blockers filter, loop-cron lifecycle, three-layer file handling, two-layer hook architecture, compound-waterfall, workblock-priority, bug-fix flow, spec-driven-evolution doctrine, verbatim-log layer) are **universal patterns** that must reach individual projects — including the second brain itself ("such as now") — through an **opt-in** channel, explicitly NOT auto-applied.

### Directive 1 (2026-05-04) — verbatim core

> *"okay now we need to prepare to work on the new root project and make sure we can install to it as a sister project and as a project of type root and group operating-system-setup. WHy root ? since it could have been jfortin install too.. since its an operating system IaC project, even in a user such as jfortin it would remain a root-type project. ... we will need to build everything inside of it so that a future session in its context can work properly. not only the full second-brain integration but just pure sfif project base. Remember SFIF and what it is part of ?"*

Key definitional content:

- **Type=root means scope, not path.** A root-type project SETS UP operating-system / system-level configuration via Infrastructure-as-Code. It remains type=root whether the install user is `root`, `jfortin`, or any unprivileged user — the TYPE describes what the project CONFIGURES (the OS), not where the `.git` lives.
- **Group is a new dimension, distinct from Domain.** Domain = technology axis (TypeScript, Python, Infrastructure, Knowledge); Group = purpose-class axis (operating-system-setup, ai-agent-platform, agent-orchestration, knowledge-curation…). A project has one domain AND one group; they answer different questions: type=scope, domain=technology, group=intent.
- **Path semantics.** root-ghostproxy's repo is structured to be `git init`'d at `$HOME` itself — the repo root IS the home directory. Canonical `sister-projects.yaml` form: `path: ~/` (expanduser resolves per user); root-type projects sit at `$HOME` directly, not `$HOME/<projectname>`.
- **SFIF recall (rhetorical check, not open question).** SFIF is part of: the Quality category of the 16 named models (`wiki/spine/models/quality/model-sfif-architecture.md`); the Methodology super-model as the `project-lifecycle` model (`wiki/config/methodology.yaml`, `composition: nested`); the 3 quality tiers (Skyscraper / Pyramid / Mountain); and it applies recursively at project / feature / component / design-system levels.
- **Future-session scope discipline.** THIS session is preparation only (wiki-side); `/root` stays off-limits. The two future work streams: Stream 1 = second-brain sister hookup (depends on the project's own AGENTS.md existing first — a Stream 2 dependency); Stream 2 = pure SFIF base, assessed as Scaffold (mostly there), Foundation (mostly there — `install.sh` works), Infrastructure (NOT there), Features (NOT there — suricata, polarproxy modules named by operator).

### Directive 2 (2026-05-05) — verbatim core

> *"continue. we are also going to find a way to opt in into feature of the root project that start to be interesting that could transcend down into the individual project when desired such as now."*

Key definitional content:

- **Direction and criterion.** Transcension = propagation of proven-valuable /root features down to individual projects; selection criterion = features that have *proven* valuable in /root; adoption is **opt-in** (operator-or-project-controlled), never auto-applied.
- **"Such as now" — the second brain is a target.** The note inventories what /opt (the second brain) lacked at the time (/cycle autopilot, modes, systemic-bugs register, governance folder, loop-cron lifecycle rule, operating-principles rule, compound-waterfall rule, SessionStart /orient hook+command, blockers-filter equivalent) versus what it had (CLAUDE.md/AGENTS.md, 8 rules, pipeline/gateway/view/stats/lint/validate tools, the ingestion layer).
- **Mechanism design space (A–E), operator decision pending.** A: pattern catalog in the second brain (partially done — the three-mode pattern was already there); B: Adoption Guide section per pattern (prerequisites, files to copy, settings, verification); C: `/transcend <feature> --target <project>` slash command in /root (boundary issue — cross-project operation); D: `tools.adopt --feature <name> --target <path>` in /opt; E: manifest-driven YAML feature manifests (most engineering, most scalable). The note's lean: combo of A + B + a tooling layer (D or E), pending operator input.
- **Workblock discipline.** The directive is ADDITIVE within the active ingestion/evolution loop, not a pivot — loop iterations now also surface transcension candidates and propose adoption mechanisms (per sidetrack-detection-and-recovery + compound-waterfall).

## Key Insights

### 1. The taxonomy extension made the ecosystem queryable

Before 2026-05-04, the identity protocol had seven questions; the directive added Type=root and the Group dimension, taking it to nine. This is why root-ghostproxy can be *sister-registered* without ambiguity: `type=root` tells any consuming session what the project configures (the OS), and `group=operating-system-setup` clusters it with future siblings (container-runtime-setup, network-edge-setup) regardless of tech stack. The distinction "type=scope, domain=technology, group=intent" is now load-bearing vocabulary for every project profile in the wiki.

### 2. Opt-in transcension is the propagation half of the co-evolution doctrine

The 2026-05-05 co-evolution directive ([[second-brain-and-projects-co-evolve-never-finished-doctrine|Lesson — Second brain and projects CO-EVOLVE]]) says learnings flow both ways; this directive supplies the *mechanism*: a proven feature in one project becomes a cataloged pattern with an Adoption Guide that other projects pull manually (or, per design options D/E, scaffold mechanically). The opt-in constraint is deliberate — auto-propagation would violate the sister-project boundary pattern (no direct cross-project file edits) and the strictness-graduation doctrine (advisory-by-default, strict only where earned).

### 3. The mechanism shipped as Adoption Guides inside the validated patterns

The design-space question (A–E) was resolved in practice by option A+B: both transcendable patterns at `wiki/patterns/03_validated/architecture/` — the [[session-orientation-pair-sessionstart-hook-and-orient-command-with-orient-report|session-orientation pair]] and the [[agent-modes-three-mode-pattern-with-mode-aware-loop-cycles|three-mode pattern]] — carry full **Adoption Guide** sections (prerequisites, per-project adaptation table, files to author, settings wiring, verification, customization checklist, per-project status table). The first real opt-in adoption: the second brain adopted the orient pair on 2026-05-05 itself (SessionStart hook + PostCompact mirror + 12-step /orient chain), logged in `wiki/log/2026-05-05-orient-pair-adoption-decision.md` — cross-project validation of the mechanism one day after the directive.

### 4. SFIF-gated readiness is the precondition for sister hookup

The 2026-05-04 directive's insistence on "pure sfif project base" (not only integration) encodes a sequencing rule: a sister project whose Infrastructure and Features tiers are empty has nothing worth orienting on, nothing for /cycle to drive, and no brain files for the second-brain connection to attach to. Stream 1 explicitly depends on Stream 2 artifacts (the project's own AGENTS.md must exist before the "Second Brain Connection" block can be added). This is the [[scaffold-foundation-infrastructure-features|SFIF pattern]] applied as an ecosystem-rollout gate, and it fed directly into the rollout epic `root-ghostproxy-sfif-rollout-and-second-brain-integration-2026-05`.

### 5. The additive-not-pivot discipline kept the arc stable

Both directives were captured with explicit no-conflate guards: "continue" clauses mean permission-not-redirection, and each note files its new content as additive context within the active loop. This is the same discipline that governed the sibling 2026-05-05 directives (loop/cron lifecycle, modes) — the arc's directives repeatedly reinforce that new operator input enriches the running workblock rather than restarting it.

## Relationships

- **FEEDS INTO** [[project-self-identification-protocol|Concept — Project Self-Identification Protocol]] — the 2026-05-04 directive is the documented origin of the Type=root value and the Group=operating-system-setup dimension now embedded in the protocol's nine identity dimensions.
- **FEEDS INTO** [[root-ghostproxy-sfif-rollout-and-second-brain-integration-2026-05|Epic — root-ghostproxy SFIF Rollout + Second-Brain Integration (2026-05)]] — the epic is the direct operationalization of the directive's two future-session work streams (sister hookup + pure SFIF base).
- **ENABLES** [[session-orientation-pair-sessionstart-hook-and-orient-command-with-orient-report|Pattern — Session-orientation pair]] and [[agent-modes-three-mode-pattern-with-mode-aware-loop-cycles|Pattern — Agent Modes]] — the 2026-05-05 transcension directive is the standing authorization under which these patterns carry Adoption Guides and are pulled by sister projects on opt-in; the second brain's orient-pair adoption (2026-05-05) is the first executed instance.
- **RELATES TO** [[scaffold-foundation-infrastructure-features|Pattern — Scaffold → Foundation → Infrastructure → Features]] — the directive applies SFIF as a rollout gate for root-ghostproxy (Infrastructure and Features tiers assessed NOT-there at directive time).
- **RELATES TO** [[second-brain-and-projects-co-evolve-never-finished-doctrine|Lesson — Second brain and projects CO-EVOLVE; neither is ever finished]] — opt-in transcension is the propagation mechanism that doctrine implies; same-day (2026-05-05) directives, complementary halves.
- **DERIVED FROM** [[src-2026-05-05-loop-cron-lifecycle-and-blocker-tools|Synthesis — Operator Directive (2026-05-05): Loop/Cron Auto-Management Policy + Blocker Tools + Bulletproof MVP]] — shares the same readiness-arc corpus and the additive-to-active-loop workblock discipline; clause I of that directive ("the second-brain is supposed to teach us to use it…") is the teaching principle this transcension mechanism implements.

---

*Synthesized 2026-12-21 from `raw/notes/2026-05-04-prepare-root-ghostproxy-as-sister-type-root-group-operating-system-setup.md` (95 lines) and `raw/notes/2026-05-05-opt-in-transcension-of-root-features-to-individual-projects-directive.md` (96 lines), both read in full. Source-synthesis only — no maturity promotion; lesson/pattern/decision promotion belongs to human review.*