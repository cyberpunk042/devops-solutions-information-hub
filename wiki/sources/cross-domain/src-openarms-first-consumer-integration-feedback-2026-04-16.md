---
title: "Synthesis — OpenArms First Consumer Integration Feedback — Three OFV Rounds That Forged the Second-Brain Adoption Chain"
aliases:
  - "Synthesis — OpenArms First Consumer Integration Feedback"
  - "Synthesis — 2026-04-16 OpenArms First Consumer Integration"
type: source-synthesis
domain: cross-domain
status: synthesized
confidence: high
maturity: seed
layer: 1
created: 2026-12-18
updated: 2026-12-18
sources:
  - id: openarms-first-consumer-integration-feedback
    type: note
    file: raw/notes/2026-04-16-openarms-first-consumer-integration-feedback.md
    title: "Second Brain Integration Notes — First Consumer Integration (2026-04-16)"
    description: "871-line feedback document written by operator-Claude (OpenArms Context A) during the second brain's first live consumer integration: absorption experience, 9 feedback items (F1-F9), three real-time OFV rounds of fixes, a full 16-model survey, the 17-step E016 chain walkthrough (10 done / 4 partial / 3 not done), a 5-milestone / ~23-epic / ~125-185-task integration roadmap, and a frontmatter schema gap analysis (readiness vs progress, typed impediments)."
    ingested: 2026-04-16
tags:
  - openarms
  - second-brain
  - integration
  - gateway
  - consumer-property
  - ofv-loop
  - adoption-tiers
  - schema-aspirationalism
  - artifact-chains
  - e016
  - source-synthesis
relationships:
  - verb: EVIDENCES
    targets:
      - "[[second-brain-integration-chain|Second Brain Integration Chain]]"
      - "[[e016-integration-chain-proof-end-to-end-with-openarms|E016 — Integration Chain Proof — End to End with OpenArms]]"
  - verb: RELATES TO
    targets:
      - "[[consumer-integration-roadmap-exemplar|Consumer Integration Roadmap Exemplar]]"
      - "[[second-brain-integration-requirements|Second Brain Integration System — Full Chain Requirements]]"
      - "[[src-openarms-methodology-scan|Synthesis — OpenArms Methodology Scan]]"
      - "[[src-openarms-lesson-harness-turncount-misnamed|Synthesis — OpenArms Lesson — Harness Turncount Misnamed]]"
  - verb: INFORMS
    targets:
      - "[[first-consumer-integration-reveals-systematic-gaps-between-k|First Consumer Integration Reveals Systematic Gaps Between Knowledge and Tooling]]"
      - "[[schema-aspirationalism-defining-required-sections-you-neve|Schema Aspirationalism — Defining Required Sections You Never Validate]]"
---

# Synthesis — OpenArms First Consumer Integration Feedback — Three OFV Rounds That Forged the Second-Brain Adoption Chain

## Summary

This 871-line note is the primary evidence document of the second brain's **first live consumer integration** (2026-04-16): OpenArms ("Context A", the operator-Claude project) connecting to the second brain as a real consumer for the first time. Written as feedback *for* the second brain, it records the whole session arc: an absorption pass of ~60-80k tokens across all 16 models, standards, lessons, patterns, and gateway commands; **nine friction findings (F1-F9)**; **three real-time Observe-Fix-Verify (OFV) rounds** in which the operator carried the feedback back and the second brain fixed most items within minutes (compliance checker functional-equivalence, identity-conflation split, orient scale disclosure, standards-first reading order, contribute format bridge); a structured **survey of all 16 models** mapped against OpenArms' integration status; a **5-milestone integration roadmap (~23 epics, ~125-185 tasks)**; the **17-step E016 chain walkthrough scoring 10 done / 4 partial / 3 not done**; and a frontmatter **schema gap analysis** whose headline is that OpenArms' own wiki schema is "aspirational, not operational" — 333 of its pages violate its own `required_sections`. The deepest conceptual payoff is the **"adopt, not depend"** reframe: the second brain is a knowledge source for *evolving local infrastructure*, not a runtime service; and the **"consumer property"** lesson vindicated in practice — execution mode, SDLC profile, and methodology model vary per consumer/session and must never be hardcoded into CLAUDE.md.

## Reference Card

> [!info] Reference Card
>
> | Attribute | Value |
> |-----------|-------|
> | Source | OpenArms operator-Claude feedback note, 2026-04-16 (871 lines, 12 parts) |
> | Raw file | `raw/notes/2026-04-16-openarms-first-consumer-integration-feedback.md` |
> | Event | First live consumer integration in the second brain's history |
> | Scale absorbed | ~60-80k tokens; all 16 models, 3+ standards, identity profile, E022 epic |
> | Feedback items | F1-F9 (F2 partially open at note's end) |
> | OFV cycles | 3 in one session (observe → operator relays → brain fixes → verify) |
> | E016 chain score | 10/17 fully done, 4/17 partial, 3/17 not done |
> | Roadmap scale | 5 milestones, ~23 epics, ~125-185 tasks (~800-1200 hours) |
> | Self-revealed debt | 333 OpenArms pages violate its own schema; CLAUDE.md 700+ lines vs <200 standard |

## Key Insights

**1. The absorption order recommendation inverts the adoption guide.**

Reading standards *before* models proved correct for an integration consumer: standards define "what good looks like" (specifications to implement against), while models define "what the system is" (descriptions). The second brain's adoption guide says "models first" — right for learning consumers, wrong for consumers who already have methodology infrastructure and need to gap-assess. The brain subsequently adopted this (F6 fixed): orient now prescribes standards → spine → model-methodology → lessons → patterns.

**2. The compliance/health tooling initially measured path conformance, not functional equivalence — and the fix validated the critique.**

OpenArms was told it was at Tier 0 ("not yet adopted") with a health score of 54/100 (F) because its schema lived at `wiki/config/schema.yaml`, not the expected `wiki/config/wiki-schema.yaml`. After F1/F2 were raised, the checker found the project's schema by function ("1 file away from Tier 1, functionally Tier 2"). But the health re-run exposed the *uncomfortable truth*: with the project's own schema applied, the score stayed ~54 and 333 errors remained — they were genuine violations of OpenArms' own `required_sections`. The schema was written aspirationally at scaffold time and never enforced. This became the contributed lesson "Schema Aspirationalism" and mirrors the brain's own "Systemic Incompleteness Is Invisible to Validation."

**3. The gateway contradicted its own evolved lesson — until the lesson forced the fix.**

`gateway status` demanded a static Identity Profile table in CLAUDE.md, while the brain's own `execution-mode-is-consumer-property` lesson says execution mode / SDLC profile / methodology model are *consumer* properties that vary per session. The operator caught it: "the identity depends on the System, or Harness vs solo session... its not hardcoded by projects." The fix (F4) split identity into **Project Identity** (stable: type, domain, second-brain relationship — CLAUDE.md) vs **Consumer Context** (dynamic, declared per connection). Three consumers — operator-Claude, harness-spawned v2-loop agent, research sub-agent — can consume the same project in the same session window; one static table cannot serve all three.

**4. "Adopt, not depend" is the correct integration framing.**

The revised orient output's opening line — "Your goal is NOT to depend on it at runtime... it's to ADOPT what fits your identity and evolve your own brain until it's strong on its own" — resolves the runtime-vs-evolution ambiguity. The harness should *not* call `gateway query` at execution time; instead, query outputs (e.g., structured artifact chains) are baked into local `methodology.yaml`, hooks, skills, and validators as one-time adoption artifacts. The gateway is a navigation aid and contribution channel, not a service dependency.

**5. Knowledge in prose is not knowledge in config — then it became.**

Mid-session, `gateway query --model feature-development --full-chain` returned `chain: {}` — all the rich per-stage ALLOWED/FORBIDDEN artifact data lived only in 800-line model pages ("the gateway is a table of contents, not an encyclopedia"). After a second feedback round, artifact chains and SDLC profiles became fully structured and queryable (all 9 chains `has_chain: True`; simplified/default/full profiles returned), changing Milestone 1 from "read pages and hand-extract" to "query chains and diff against local config" — an automatable adoption path.

**6. Three OFV cycles in one session is the loop working as designed.**

Round 1: nine problems documented. Round 2: six fixed within minutes, verified, plus `contribute` proven with a real lesson landing in `00_inbox` as `pending-review` (format bridge works — the brain normalizes consumer formats on intake). Round 3: deeper gaps (chains, profiles) fixed and verified. E022 (Context-Aware Gateway Orientation) went from 15% → 95% readiness in the same day, driven by this feedback. The note is also a live demonstration that the bidirectional loop (operate → observe → contribute → evolve → flow back) closes.

**7. The E016 walkthrough scored 10/17 with three concrete blockers.**

Fully done: discovery (first contact, auto-detect, navigate), SDLC profile selection (OpenArms is `default` trending `full`), model/chain queries, standards review, templates, lesson contribution, local mode. Not done: **Step 4** (identity profile in CLAUDE.md — blocked by the 700-line CLAUDE.md needing restructure first), **Step 12** (executing a real task using the brain's chain output as source of truth — needs harness prompt-baking), **Step 16** (`pipeline scan` of the project — trivial, just unrun). Partial: stage queries lack ALLOWED/FORBIDDEN (data lives in chain queries), field queries unwired ("Unknown field"), readiness conflates the brain's two dimensions, impediments untyped (8-type system unused).

**8. The schema gap analysis names two HIGH-impact missing fields.**

`progress` (int 0-100, execution completeness — independent of `readiness` = definition completeness) is the #1 change: OpenArms conflates them into one field, and separating them "enables honest tracking" but touches every task file and three scripts. `impediment_type` (8 values: technical, dependency, decision, environment, clarification, scope, external, quality) enables self-diagnosis and escalation rules where OpenArms has an untyped `/concern`. Medium-impact: `layer` (1-6), `derived_from`, `aliases`.

**9. Six OpenArms lessons became cross-project contributions.**

The note lists six lessons from T088-T120 operations contributed via `gateway contribute` (harness-turncount-misnamed, multi-task-cost-growth, methodology-model-right-sizing, hook-protects-operator-during-runs, epic-readiness-sparse-children, clean-win-scope-expansion). All six landed in the brain's `00_inbox` for maturity review — none auto-promoted, honoring the governance rule. The brain had also independently ingested five of them, visible in `gateway timeline`.

**10. The full model survey sorts 16 models into three adoption buckets.**

*Already integrated* (OpenArms is the primary evidence source): Methodology, SFIF/Architecture, Quality & Failure Prevention. *Partially integrated*: Claude Code, Skills/Commands/Hooks, Context Engineering, Markdown-as-IaC, Ecosystem Architecture. *Not integrated* (genuinely new capability): Knowledge Evolution (Tier 3 — scorer, maturity lifecycle, promotion), LLM Wiki, Wiki Design, Automation/Pipelines, Second Brain (PKM), Local AI $0, MCP/CLI, NotebookLM (skipped). Eight standards prioritized P0-P2, led by Methodology Standards and Claude Code Standards (the latter because OpenArms' CLAUDE.md is ~700 lines against a <200-line bar).

## What Was Fixed Across the Three Rounds

> [!success] Verified fixes (rounds 2-3)
>
> | Item | Before | After |
> |------|--------|-------|
> | F1 compliance checker | exact-path lookup → Tier 0 verdict | finds schema by function → "functionally Tier 2" |
> | F4 identity | static Identity Profile demanded in CLAUDE.md | stable-vs-consumer field split, "do NOT hardcode" |
> | F5/F8 orient | one-liner "You have prior context" | full landscape + 4 adoption tiers + scale ("15-25 epics, 80-150+ tasks") |
> | F6 reading order | unspecified | standards → spine → methodology → lessons → patterns |
> | F7 contribute format | ambiguous | "Your format is accepted — normalized on intake" (proven live) |
> | artifact chains | `chain: {}`, all models `has_chain: False` | all 9 chains structured with required/forbidden/gate per stage |
> | SDLC profiles | "No sdlc-profiles directory found" | 3 profiles queryable (simplified/default/full) |

> [!warning] Still open at the note's end
>
> - F2 health detail: 336 errors with no `--verbose` — cannot see *which* pages fail and *why*.
> - Stage queries (`--stage implement --domain typescript`) still return empty ALLOWED/FORBIDDEN; the data now lives in chain queries (minor, alternate path exists).
> - OpenArms' 333 self-schema violations and 700-line CLAUDE.md — no external fix possible; Milestone 0 work.
> - Freshness detection may have overcorrected: full orientation now shown even to returning consumers.

## Open Questions

> [!question] Schema convergence strategy (Requires: architectural decision)
> Migrate OpenArms' wiki to the brain's schema (touches 400+ files, 14 scripts), extend its own schema as a superset, or keep both and bridge via tooling? Flagged as the blocking decision before deep integration.

> [!question] Runtime chain consumption (Requires: harness design)
> Step 12 needs a real task whose methodology source is the brain's chain output. The note's proposed pattern — bake `gateway query --full-chain` results into agent prompts as committed adoption artifacts — is unproven.

## Relationships

- **EVIDENCES** [[second-brain-integration-chain|Second Brain Integration Chain]] — this note *is* the "Full evidence" citation in the chain's First Consumer Walkthrough section (10/17 score).
- **EVIDENCES** [[e016-integration-chain-proof-end-to-end-with-openarms|E016 — Integration Chain Proof — End to End with OpenArms]] — OpenArms was designated the proof-of-chain; this is the recorded proof.
- **RELATES TO** [[consumer-integration-roadmap-exemplar|Consumer Integration Roadmap Exemplar]] — the 5-milestone roadmap here is the exemplar's source material.
- **RELATES TO** [[second-brain-integration-requirements|Second Brain Integration System — Full Chain Requirements]] — the 44-requirement spec this integration session stress-tested.
- **RELATES TO** [[src-openarms-methodology-scan|Synthesis — OpenArms Methodology Scan]] — same project's methodology baseline; the 9 models matching 1:1 is the scan's finding.
- **RELATES TO** [[src-openarms-lesson-harness-turncount-misnamed|Synthesis — OpenArms Lesson — Harness Turncount Misnamed]] — first lesson successfully contributed through the `gateway contribute` loop proven in this session.
- **INFORMS** [[schema-aspirationalism-defining-required-sections-you-neve|Schema Aspirationalism — Defining Required Sections You Never Validate]] — the "aspirational schema, 333 self-violations" discovery is that contributed lesson's evidence.
- **INFORMS** [[first-consumer-integration-reveals-systematic-gaps-between-k|First Consumer Integration Reveals Systematic Gaps Between Knowledge and Tooling]] — the meta-lesson distilled from this session's nine findings; the prose-vs-config gap (chains unqueryable until fixed) is its core evidence.

---

*Synthesized 2026-12-18 from `raw/notes/2026-04-16-openarms-first-consumer-integration-feedback.md` (871 lines, read in full). Source-synthesis only — no maturity promotion; lesson promotion decisions belong to human review.*