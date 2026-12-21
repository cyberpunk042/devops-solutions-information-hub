---
title: "Synthesis — Operator Directives (2026-04-13): SDLC Is NOT Methodology, the SDLC Configs Were Slop, and the Configs Remain Drafts — The Layer Correction That Made SDLC Profiles Policy-Only"
aliases:
  - "Synthesis — SDLC Is NOT Methodology / SDLC Configs Are Slop / SDLC Configs Are Drafts (2026-04-13)"
  - "SDLC Methodology Layer Correction Directives (2026-04-13)"
type: source-synthesis
domain: cross-domain
status: synthesized
confidence: high
maturity: seed
layer: 1
created: 2026-12-20
updated: 2026-12-20
sources:
  - id: directive-2026-04-13-sdlc-not-methodology
    type: directive
    file: raw/notes/2026-04-13-sdlc-not-methodology.md
    title: "Operator directive — SDLC is NOT methodology (2026-04-13)"
    description: "Verbatim correction separating two layers: SDLC = project lifecycle (phases POC→MVP→Staging→Production, scale, chain selection, readiness gates) ABOVE methodology; methodology = how work proceeds WITHIN a phase (stage gates, artifacts, task models). The SDLC config is not the 'parent of methodology.yaml' — they are separate configs for separate concerns."
    ingested: 2026-04-13
  - id: directive-2026-04-13-sdlc-config-slop
    type: directive
    file: raw/notes/2026-04-13-sdlc-config-slop.md
    title: "Operator directive — the SDLC config files are slop (2026-04-13) + root-cause analysis"
    description: "Verbatim challenge ('how come that the research didn't make all this surface and that this slop is in place?') plus a five-point root cause: the chain configs duplicated methodology concerns (stages, artifacts, readiness, gates) because they were scaffolded during a rush phase before the layer distinction was understood, the ingested research was never applied to the configs, and no review checked the scaffold against the research."
    ingested: 2026-04-13
  - id: directive-2026-04-13-sdlc-configs-draft-status
    type: directive
    file: raw/notes/2026-04-13-sdlc-configs-draft-status.md
    title: "Operator directive — SDLC configs are DRAFTS, not production-ready (2026-04-13)"
    description: "Verbatim ruling: the configs are 'not perfect but at least not random' — acceptable starting points but NOT ready for harness V3 or Full System; the full chain config needs validation against OpenFleet's actual fleet operations; they will evolve through documentation-evolution conversations. Do not treat them as authoritative."
    ingested: 2026-04-13
tags:
  - operator-directive
  - sacrosanct
  - verbatim
  - sdlc
  - methodology
  - layer-separation
  - policy-vs-execution
  - config-slop
  - draft-status
  - goldilocks
  - second-brain
  - methodology-framework
---

# Synthesis — Operator Directives (2026-04-13): SDLC Is NOT Methodology, the SDLC Configs Were Slop, and the Configs Remain Drafts

## Summary

Three sacrosanct operator directives issued the same day (2026-04-13) that together form one correction arc over the SDLC configuration layer. **(1) The layer correction:** SDLC and methodology are different layers — SDLC is the *project lifecycle* (phases POC→MVP→Staging→Production, codebase scale, chain selection, project-level readiness gates) and sits ABOVE methodology; methodology defines how work proceeds *within* a task/phase (stage gates document→design→scaffold→implement→test, artifact chains, models). The SDLC config is NOT a "parent of methodology.yaml" — they are separate configs for separate concerns, and methodology artifacts must not be duplicated inside SDLC config. **(2) The slop verdict + root cause:** the first SDLC chain configs (simplified/default/full .yaml) "are slop" — they duplicated methodology concerns (stages, artifacts, readiness ranges, gate commands) because they were scaffolded during a rush phase ("37 files in one sprint") *before* the layer distinction was understood, the ingested research (CMMI, Lean Startup, EPAM ADLC, PwC Agentic SDLC) was never applied to separate the two layers, and no review checked the scaffold against the research. The remedy: rewrite the configs to define POLICY (phase, scale, enforcement, triggers), never EXECUTION (stages, artifacts, gates); methodology.yaml is the ONLY place that defines stages and artifacts. **(3) The draft-status ruling:** the rewritten configs are still DRAFTS — "not perfect but at least its not random" — explicitly not ready for harness V3 or Full System, requiring validation against OpenFleet's actual fleet operations and continued evolution through documentation conversations; treat them as starting points, never as authoritative. All three corrections verifiably shipped: `wiki/config/sdlc-profiles/{simplified,default,full}.yaml` now open with "The SDLC profile defines PROJECT-LEVEL POLICY — not task execution", the [[methodology-system-map]] classifies them as the "Policy layer" of the config stack, and [[super-model]] still carries them as "3 SDLC profile configs as POLICY (simplified/default/full — draft status)".

> [!info] Source Reference
>
> | Attribute | Value |
> |-----------|-------|
> | Source | Three raw notes: `2026-04-13-sdlc-not-methodology.md` (19 lines), `2026-04-13-sdlc-config-slop.md` (26 lines), `2026-04-13-sdlc-configs-draft-status.md` (14 lines) — all read in full |
> | Type | Operator directives (verbatim, sacrosanct) + logged root-cause analysis |
> | Date | 2026-04-13 (same-day arc) |
> | Trigger | First SDLC chain configs scaffolded by copying methodology.yaml's structure and calling it "SDLC" |
> | Key claim | SDLC (policy: phases/scale/enforcement) and methodology (execution: stages/artifacts/gates) are separate layers; the configs were slop until rewritten policy-only, and remain drafts |

## Verbatim Operator Directives (Sacrosanct)

**SDLC is NOT methodology:**

> "Bad start... you are conflating methodology with sdlc... you cannot duplicate what methodology does in sdlc lol... do you even know what sdlc is ??? do did you forget everything ?"

**The configs are slop:**

> "Absolutely.... that's a start... how come that the research didn't make all this surface and that this slop is in place ? was there bad ingestion and reasoning and we have crap artifacts ?"

**The configs are drafts:**

> "its not perfect but at least its not random, lets start with this and continue. lets just be clear that those are draft.. they are not ready for used, not for harness V3 or Full System, not yet. will probably require back and forth with openfleet or just throughout our documentation evolution conversations, for now continue"

## The Layer Model (as the directives define it)

| Concern | SDLC layer | Methodology layer |
|---|---|---|
| Question answered | HOW MUCH process does this project need? | HOW does work proceed within a task? |
| Defines | Phases (POC→MVP→Staging→Production), codebase scale, chain selection (simplified/default/full), when to upgrade chains, project-level readiness gates | Stages within a task (document→design→scaffold→implement→test), artifact chains per stage, task-type models |
| Config home | `wiki/config/sdlc-profiles/*.yaml` | `wiki/config/methodology.yaml` (the ONLY place stages/artifacts are defined) |
| Relationship | ABOVE — sets the policy envelope | WITHIN — executes tasks inside the envelope |

The models and profiles are orthogonal: every methodology model × SDLC profile combination is valid; the profile sets the project DEFAULT and a model may override downward (e.g., a hotfix in a Full-profile project) but never upward.

## Root Cause Analysis (from the slop note, preserved as logged)

1. The configs were SCAFFOLDED during a rush phase (the "37 files in one sprint" incident) before the SDLC-vs-methodology distinction was properly understood.
2. The scaffolding copied methodology.yaml's structure and called it "SDLC".
3. The research (CMMI, Lean Startup, EPAM ADLC, PwC Agentic SDLC) WAS ingested ([[src-sdlc-frameworks-research|Synthesis — SDLC Frameworks Research]]) but the synthesis never separated the two layers in the configs.
4. No review checked the configs against the research — the scaffold was treated as done.
5. This is the warned-about pattern in the flesh: "volume is not quality" and "hardcoded instances fail" — the configs were hardcoded instances of a conflated understanding.

## Key Insights

1. **Policy vs execution is the load-bearing distinction.** SDLC profiles carry POLICY (applicability phases/scale, execution mode, enforcement level, stage policy, tracking); methodology.yaml carries EXECUTION (stages, artifacts, gates). Any stage/artifact/gate definition found inside an SDLC profile is a regression of this directive.

2. **Ingested research is not applied research.** The slop verdict's deepest charge is epistemic: the wiki HAD the sources that separated maturity models from stage models, yet the artifacts built in the same window conflated them. Ingestion ≠ synthesis ≠ verification; the research sat unread at the moment of construction.

3. **Draft status is a persistent property, not a transitional embarrassment.** The operator froze the configs as DRAFTS deliberately — "not ready for harness V3 or Full System, not yet" — with a named validation path (OpenFleet fleet operations, documentation-evolution conversations). [[super-model]] still records them with draft status months later; that labeling must survive future edits.

4. **The correction is same-day, three-beat.** Correct the concept (not-methodology) → condemn the artifact and diagnose it (slop) → set the artifact's epistemic status (drafts). The pattern — concept, artifact, provenance-status — is a reusable template for when an operator finds conflation in shipped work.

5. **Sibling of the domain-chains correction.** The same review cycle produced [[src-2026-04-13-domain-chains-bias-directive|the domain-chains bias directive]]: both police conflation (language vs work domain there; methodology vs SDLC policy here) and both shipped the same structural fix — configs/pages define OPTIONS and POLICY, never one hardcoded pipeline.

## Verification Against Live State (2026-12-20)

- `wiki/config/sdlc-profiles/default.yaml` line 3: "The SDLC profile defines PROJECT-LEVEL POLICY — not task execution. Task execution (stages, artifacts, gates) is defined in methodology.yaml." — the slop directive's remedy #1 shipped.
- [[methodology-system-map]] lists the three profiles under "**4 — SDLC Profiles** … Project-level POLICY" and tags each as "Policy layer" — the layer model shipped into the config-stack map.
- [[super-model]] line 143: "3 SDLC profile configs as POLICY (simplified/default/full — draft status)" — the draft-status ruling is still carried in the spine.
- [[sdlc-customization-framework|SDLC Customization Framework]] states the orthogonality ("The models and profiles are ORTHOGONAL dimensions. Every model × profile combination is valid") and the profile↔enforcement pairing (Simplified→L1 advisory, Default→L2 hooks+commands, Full→L3 immune system+fleet) consistent with the layer model.
- Open validation the draft-status directive named — "back and forth with OpenFleet" for the full config — is NOT recorded as completed anywhere in the wiki; it remains an open thread.

## Open Questions

> [!question] Has the "back and forth with OpenFleet" validation the draft directive required ever happened? No evidence found in the wiki as of 2026-12-20. The configs are still labeled draft in the spine; until a fleet-operations validation (or an explicit operator ruling) lands, `full.yaml` must not be treated as authoritative for Full System / harness V3 work.

## Relationships

- RELATES TO: [[sdlc-customization-framework|SDLC Customization Framework — Phases, Scale, and Profile Selection]] — the framework page these directives corrected; now states the policy/execution orthogonality
- RELATES TO: [[methodology-config-architecture|Methodology Config Architecture]] — the config-stack layering the corrected profiles slot into
- RELATES TO: [[src-sdlc-frameworks-research|Synthesis — SDLC Frameworks Research — CMMI, Lean Startup, and Agentic SDLC]] — the research that WAS ingested but failed to prevent the slop (root cause #3)
- RELATES TO: [[src-2026-04-13-domain-chains-bias-directive|Synthesis — Domain Chains Are Biased and Conflated (2026-04-13)]] — same-day sibling correction; both enforce "options and policy, never one hardcoded pipeline"
- RELATES TO: [[methodology-framework|Methodology Framework]] — the layer that SDLC policy wraps, per the corrected model
- RELATES TO: [[super-model|Super-Model]] — still carries the draft-status label for the three profile configs
- RELATES TO: [[src-openarms-v10-enforcement|Synthesis — OpenArms v10 Enforcement]] — OpenArms is the L2 hooks+commands reference implementation the Default profile's enforcement policy points at
- SUPPORTS: [[goldilocks-flow|Goldilocks Flow]] — profile selection (how much process) is the Goldilocks question these directives scoped

---

*Synthesized 2026-12-20 from three raw notes (19 + 26 + 14 lines, all read in full). Verbatim operator quotes preserved as captured. Source-synthesis only — no maturity promotion; lesson/pattern promotion decisions belong to human review.*

## Backlinks

[[sdlc-customization-framework|SDLC Customization Framework — Phases, Scale, and Profile Selection]]
[[Methodology Config Architecture]]
[[src-sdlc-frameworks-research|Synthesis — SDLC Frameworks Research — CMMI, Lean Startup, and Agentic SDLC]]
[[Synthesis — Domain Chains Are Biased and Conflated (2026-04-13)]]
[[methodology-framework|Methodology Framework]]
[[Super-Model]]
[[Synthesis — OpenArms v10 Enforcement]]
[[Goldilocks Flow]]
