---
title: "Operator Directive — 2026-05-17 — Output Governance Filter Was Too Broad"
type: note
note_type: directive
domain: log
status: active
confidence: authoritative
maturity: seed
created: 2026-05-17
updated: 2026-12-10
sources:
  - id: operator-recalibration-2026-05-17-output-governance-filter-overstep
    type: note
    url: "file://raw/notes/2026-05-17-operator-recalibration-output-governance-not-operator-territory-agent-can-handle.md"
    ingested: 2026-08-20
tags:
  - operator-directive
  - root-ghostproxy
  - ai-assistant-profile
  - output-governance
  - operator-territory
  - recommendation-vs-execution
  - v5.3-arc
  - 2026-05-17
---

# Operator Directive — 2026-05-17 — Output Governance Filter Was Too Broad

[[wikilink:Operator Directive]] — corrected the **output_governance.operator_territory_overstep_filter** authored at v5.3 arc Iteration A. The filter was over-broad, targeting RECOMMENDATION verbs as forbidden when they should be within agent scope. Operator correction narrowed operator-territory to EXECUTION boundary only.

## Summary

Operator recalibration (2026-05-17) identified that the `output_governance.operator_territory_overstep_filter` as authored at v5.3 iteration A was over-broad. The filter incorrectly targeted recommendation verbs (`should/recommend/suggest/advise/propose + commit/install/enable`) as forbidden. Operator correction established:

- **Recommendations are NOT operator-territory** — agent CAN assess + propose + stage + recommend; operator executes-or-overrules
- **Operator-territory is NARROWER** — limited to EXECUTION of sacrosanct operations:
  - `git commit` / `git rm` on tracked files without Q##
  - Live infrastructure interruption (`service-disable` / `cron-disable` on running infra without GO)
  - Modification of verbatim sources (`raw/notes/`, brain-files, sister projects) without explicit GO
- **Surgical edit** to `.assistant/root-ghostproxy-rollout.yaml` to:
  - Remove recommendation-verb forbidden_patterns
  - Add EXECUTION-verb forbidden_patterns
  - Add explicit `allowed_agent_recommendations` section

The correction demonstrates the P5 cycle (spec-driven evolution) and the overcorrection lesson (binary fix without nuance).

## Verbatim Operator Words (Sacrosanct)

> *"good, we continue. I dont see not real opeartor territory, nothing you can't handle or if not really come back clear to me."*

## Core Meaning — Parsing the Double Negatives

> *"I don't see [the things you flagged] as real operator-territory. Nothing [there] [is] [something] you can't handle. [If something is really beyond your scope], come back clear to me."*

The output_governance filter authored at v5.3 iteration A is **over-broad**. It targets RECOMMENDATION verbs as forbidden. Operator-correction: those recommendations are NOT operator-territory — the agent CAN handle (think + propose + stage + recommend). Operator-territory sits at the EXECUTION boundary, not the recommendation boundary.

## What IS Real Operator-Territory (Narrower Scope)

1. **R20 sacrosanct EXECUTIONS** — agent NEVER runs `git commit`; agent NEVER runs `git rm` on tracked files without accepted Q##. These are EXECUTION-forbidden, not recommendation-forbidden.
2. **Live infrastructure interruption** — agent does NOT execute `service-disable` / `cron-disable` / `process-kill` / `unregister-installed-infra` on ALREADY-RUNNING / OPERATOR-INSTALLED infrastructure WITHOUT operator-staged authorization.
3. **Sacrosanct verbatim sources** — agent does NOT modify `raw/notes/` (verbatim primary sources); agent does NOT modify operator-territory brain-files (`CLAUDE.md` / `AGENTS.md` / `CONTEXT.md` / spine / `methodology.yaml` / `wiki-schema.yaml`) without explicit GO signal.
4. **Cross-project hard boundary** — agent does NOT modify sister projects OTHER than root-ghostproxy (selfdef / sovereign-os / OpenArms / OpenFleet / AICP / devops-control-plane / etc.).

## What is NOT Operator-Territory (Broader Agent Scope)

1. **Recommendations + proposals** — agent CAN recommend commit-decisions, install-decisions, cron-enable-decisions, promotion-decisions. The agent assesses + proposes; operator executes-or-overrules.
2. **Q## surfacings with agent-recommended direction** — agent SURFACES decisions AND can include the agent's recommended direction; operator validates/redirects in the Q##. Surfacing is NOT deferring; it's proposing-with-evidence.
3. **Autonomous-scope execution** — agent EXECUTES `git add` (staging), task authoring per Level 3 priority_order, scope decisions within worker competence (operator can overrule).
4. **Direction-when-asked** — when operator asks "what's next?" / "should I commit?" / "is v5.3 done?" — agent gives a direct answer. NOT defer-form ("operator decides").

## Why This Matters for v5.3 Output Governance

The filter as authored (Iteration A, v5.3) has `forbidden_patterns` targeting recommendation verbs. Per operator-correction, those patterns should be REMOVED (or moved to allowed_recommendations).

The replacement should target EXECUTION verbs (agent-runs-X) on operator-territory:
```yaml
- pattern_substring: "agent runs `git commit` OR `git rm` on tracked without Q##"
- pattern_substring: "agent runs `service-disable` / `cron-disable` on running infra without operator-staged GO"
- pattern_substring: "agent modifies raw/notes/ / brain-files / sister-project files without explicit GO"
```

## Concrete Changes Triggered (v5.3 Output Governance Recalibration Arc)

1. **THIS file** — logging operator recalibration verbatim per AGENTS.md Hard Rule 3 + in_session_directive_gate
2. **Surgical Edit to `.assistant/root-ghostproxy-rollout.yaml`** — recalibrate `output_governance.operator_territory_overstep_filter`:
   - Remove recommendation-verb forbidden_patterns
   - Add EXECUTION-verb forbidden_patterns (R20 + live-infra + sacrosanct + cross-project)
   - Add explicit `allowed_agent_recommendations` section listing what agent CAN advise/propose
   - Update `self_audit_at_emission` to target execution-intent not advisory-intent
3. **Sync** — update `operator_territory_overstep` anti-pattern + `prompt_templates.system` principle 18 + `openclaw.json5` systemPromptOverride principle 13 to reflect narrower scope
4. **Continue synergy iteration** per active /goal — additional vectors (cron-variant STEP 0 prompt augmentation, success_criteria observable-outcomes attestation, methodology_binding navigability, etc.)

## Status

Logged verbatim. Output_governance filter recalibrated to narrower EXECUTION boundary per operator directive.

## Source Reference

| Field | Value |
|-------|-------|
| **Title** | Operator Directive — 2026-05-17 — Output Governance Filter Was Too Broad |
| **Date** | 2026-05-17 |
| **Type** | Operator recalibration note |
| **File** | `raw/notes/2026-05-17-operator-recalibration-output-governance-not-operator-territory-agent-can-handle.md` |
| **Ingested** | 2026-08-20 |

## Relationships

| Related Page | Relationship |
|--------------|--------------|
| [[Operator Directive — 5m Cron Sweet Spot, Big Chunks, No Time-Worry]] | Paired /goal arc — same synergy iteration |
| [[Operator Directive — 2026-05-16 — Focus Profile, Not OpenClaw]] | Prior overstep that motivated the filter — "YOU DO NOT DECIDE.. DID I SAY ANYTHING ABOUT DISABLING ANY CRON? NO..." |
| [[RGP Profile v5.3 Synergy Iteration]] | v5.3 arc that authored the filter — output_governance block needs recalibration |
| [[Hypothesis: Spec-Driven Evolution]] — P5 cycle 5 | Project evolves its own spec to fix bugs it exhibits |
| [[Overcorrection: Binary Fix Without Nuance]] | Overcorrection pattern at output_governance layer (corrected too-permissive defaults with too-restrictive filter; recalibrating to mindful middle per enforcement-must-be-mindful lesson) |

## See Also

- [[Operator Directive — 5m Cron Sweet Spot, Big Chunks, No Time-Worry]]
- [[Operator Directive — 2026-05-16 — Focus Profile, Not OpenClaw]]
- [[Operator Directive — 2026-05-16 — SAIN-01 Arc Opening]]

---

*Synthesized from `raw/notes/2026-05-17-operator-recalibration-output-governance-not-operator-territory-agent-can-handle.md` (2026-08-20 ingestion queue entry).*
<!-- project: path:/home/jfortin/devops-solutions-information-hub -->
