---
title: "Synthesis — Opt-in Transcension of Root-Project Features to Individual Projects (Directive 2026-05-05)"
aliases:
  - "Opt-in Feature Transcension Directive"
  - "Root-to-Project Feature Propagation"
type: source-synthesis
domain: methodology
status: synthesized
confidence: high
maturity: seed
layer: 1
created: 2026-12-15
updated: 2026-12-15
sources:
  - id: note-2026-05-05-opt-in-transcension-of-root-features-to-individual-projects-directive
    type: note
    file: raw/notes/2026-05-05-opt-in-transcension-of-root-features-to-individual-projects-directive.md
    description: "Operator directive establishing an opt-in channel for propagating validated root-project features to individual projects. The second brain is a target for immediate feature adoption."
    author: "Operator (jfm.devops.expert@gmail.com)"
    published: 2026-05-05
    ingested: 2026-05-05
    institutions:
      - Second Brain project
      - Root-ghostproxy project
tags:
  - opt-in
  - feature-transcension
  - root-project
  - project-propagation
  - second-brain
  - operator-directive
  - 2026-05-05
  - source-synthesis
---

# Synthesis — Opt-in Transcension of Root-Project Features to Individual Projects (Directive 2026-05-05)

## Summary

This synthesis documents an operator directive establishing an opt-in mechanism for propagating validated root-project features (from `/root` / root-ghostproxy) to individual projects when desired. The directive identifies features already proven valuable in root-ghostproxy—Modes, /cycle autopilot, SessionStart /orient hook, operating principles, systemic-bugs governance register, tools.blockers, loop-cron-lifecycle, file-handling patterns, hook architecture, compound-waterfall, workblock-priority, bug-fix flow, spec-driven-evolution, and verbatim-log layer—that individual projects can adopt via an opt-in channel. The second brain (/opt) is explicitly identified as a target for immediate adoption. Five design options (A–E) are proposed for the opt-in mechanism, with operator input desired before implementation.

## Source Reference

> [!info] Source card
>
> | Field | Value |
> |-------|-------|
> | **Title** | Opt-in Transcension of Root-Project Features to Individual Projects |
> | **Type** | Directive (operator instruction) |
> | **Author** | Operator (jfm.devops.expert@gmail.com) |
> | **Date** | 2026-05-05 |
> | **Institution** | Second Brain / root-ghostproxy projects |
> | **Scope** | Feature propagation mechanism design, opt-in channel, target projects |

## Key Insights

### 1. Feature Transcension = Propagation from Root to Projects

- **Source**: Root-ghostproxy (`/root`) — the most heavily exercised project in the conversation arc
- **Direction**: `/root` → individual projects (e.g., `/opt` second brain)
- **Selection criterion**: Features that have proven valuable in root-ghostproxy
- **Control mechanism**: Opt-in (operator- or project-controlled), NOT auto-applied
- **Rationale**: Many root-ghostproxy fixes are universal patterns applicable to any agent-driven project

### 2. Transcendable Features (13 items)

| Feature | Description |
|---------|-------------|
| Modes | PM Scrum Master / DevOps Architect / Dual (via `/mode-*` commands) |
| /cycle autopilot | Mode-aware deterministic cycle dispatch |
| SessionStart /orient | Active orientation on cold start |
| Operating principles | 12 numbered principles |
| systemic-bugs.md | Governance register integrated with /cycle |
| tools.blockers --filter | Blocker SRP discipline |
| loop-cron-lifecycle | 7 scenarios + autonomous-cancellation grant + trigger refinement |
| Three-layer file-handling | `.gitignore` + `.claudeignore` + `permissions.deny` |
| Two-layer hook architecture | With cross-firing lesson |
| Compound-waterfall | Input retention rule |
| Workblock-priority | Systemic fix interrupts feature work |
| Bug-fix flow | Log → analyze → identify → fix → verify → confirm |
| Spec-driven-evolution | 5th governing principle |
| Verbatim-log layer | `/root/wiki/log/` |

### 3. Second Brain (/opt) Current State

| Has | Does NOT have |
|-----|----------------|
| CLAUDE.md, AGENTS.md, .claude/rules/*.md (8 rules), .claude/commands/ | `/cycle` command or autopilot infrastructure |
| Pipeline / gateway / view / stats / lint / validate tools | Modes (PM / Architect / Dual) |
| Wiki content, methodology engine, source syntheses, lessons, patterns, principles | `systemic-bugs.md` governance register |
| Ingestion layer (raw → synthesis → post → crossref) | `governance/` folder with blockers / decisions / progress / future-work |
| | `loop-cron-lifecycle` rule |
| | `operating-principles.md` rule with 12 principles |
| | `compound-waterfall` rule |
| | SessionStart `/orient` command + hook |

### 4. Opt-in Mechanism Design Space (5 Options)

| Option | What | Pros | Cons |
|--------|------|------|------|
| **A: Pattern in second brain** | Each transcendable feature lives as a pattern in `/opt/.../wiki/patterns/03_validated/`; consuming projects pull when they opt in | Already partially done (three-mode-pattern is there); reuses existing infrastructure | Pattern → adoption gap is currently manual |
| **B: Adoption Guide section** | Each pattern has an "Adoption" subsection: prerequisites, files to copy, settings to add, verification | Concrete checklist per feature | Verbose; per-pattern maintenance |
| **C: Slash command in /root** | `/transcend <feature> --target <project>` writes the pattern's files into the target | Mechanical; reproducible | Requires /root agent to operate cross-project (boundary issue) |
| **D: tools.adopt at /opt** | `tools.adopt --feature <name> --target <path>` reads the pattern + scaffolds the target | /opt is the second brain — feature catalog lives here naturally | Per-feature implementation needed |
| **E: Manifest-driven** | Each transcendable feature has a YAML manifest (`feature-manifests/<feature>.yaml`); a tool reads + applies | Declarative; testable; per-target customization via yaml overrides | Most engineering up-front but most scalable |

**Recommended approach**: Combo of A (pattern catalog) + B (Adoption Guide subsection) + D/E (tooling layer for mechanical scaffolding).

### 5. Action Queue (Directive Execution)

1. **Capture this directive verbatim** — DONE (this file)
2. **Identify most-immediately-transcendable features** — Highest leverage for second brain
3. **Surface to operator**: List of transcendable features + opt-in mechanism options
4. **Operator decides**: Which mechanism + which features to adopt first
5. **Continue loop iteration**

## Workblock Discipline

Per compound-waterfall: This directive is **additive within active loop** — loop iterations now also surface transcension candidates and propose adoption mechanisms. NOT a pivot; the loop continues with this added context.

## Relationships

- **RELATES TO** [[opt-in-transcension-of-root-features-to-individual-projects-directive]] — This directive (same source)
- **RELATES TO** [[loop-cron-lifecycle]] — Loop lifecycle with 7 scenarios and autonomous-cancellation
- **RELATES TO** [[compound-waterfall]] — Input retention rule
- **RELATES TO** [[spec-driven-evolution]] — 5th governing principle
- **RELATES TO** [[systemic-bugs.md]] — Governance register pattern

## What This Doesn't Cover

- **Specific implementation of opt-in mechanism** — Design space identified; operator decision pending
- **Feature-by-feature adoption checklist** — Needs to be populated per option A+B
- **Cross-project boundary handling** — Option C vs D/E tradeoff

---

*Synthesis completed 2026-12-15 per research-agent protocol.*
