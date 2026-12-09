---
title: "Synthesis — Operator Recalibration 2026-05-17: Output Governance Filter Was Too Broad"
aliases:
  - "Operator Recalibration — 2026-05-17"
  - "Output Governance Over-Broad Filter"
  - "2026-05-17 Operator Recalibration"
type: source-synthesis
domain: cross-domain
status: synthesized
confidence: high
maturity: seed
created: 2026-12-06
updated: 2026-12-06
sources:
  - id: operator-recalibration-2026-05-17
    type: note
    file: raw/notes/2026-05-17-operator-recalibration-output-governance-not-operator-territory-agent-can-handle.md
    description: "Operator recalibration of output_governance.filter — over-broad recommendation-verb patterns should be removed; execution-verb patterns added. Clarifies that recommendations (should/recommend/suggest/propose) are agent-domain; execution (git commit, cron-disable, raw/notes modification) is operator-territory."
    author: Operator
    published: 2026-05-17
    ingested: 2026-12-06
tags:
  - output-governance
  - operator-territory
  - agent-autonomy
  - governance-filter
  - spec-driven-evolution
  - overcorrection
  - r20
---

# Synthesis — Operator Recalibration 2026-05-17: Output Governance Filter Was Too Broad

## Summary

Operator recalibration (2026-05-17) corrects the v5.3 arc's `output_governance.operator_territory_overstep_filter` which was **over-broad** — targeting RECOMMENDATION verbs (should/recommend/suggest/propose) as forbidden when they should be AGENT-DOMAIN. Operator clarifies the true boundary: RECOMMENDATIONS are safe (agent assesses + proposes); EXECUTIONS on operator-territory are forbidden (git commit, cron-disable on running infra, modifying raw/notes/brain-files/sister-projects).

This recalibration is part of the P5 cycle (spec-driven evolution): output_governance authored → operator caught over-conservatism → filter recalibrated to mindful middle.

## Source Reference

> [!info] Source card
>
> | Field | Value |
> |-------|-------|
> | **Title** | Operator Recalibration — 2026-05-17 — Output Governance Filter Was Too Broad |
> | **Date** | 2026-05-17 |
> | **Type** | Operator directive note |
> | **File** | `raw/notes/2026-05-17-operator-recalibration-output-governance-not-operator-territory-agent-can-handle.md` |
> | **Ingested** | 2026-12-06 |
> | **Paired With** | [2026-05-16-operator-goal-5m-sweetspot](src-2026-05-16-operator-goal-5m-sweetspot-no-time-worry-do-big-chunks-confident-synergy.md) |

## Verbatim Operator Correction

> *"good, we continue. I dont see not real opeartor territory, nothing you can't handle or if not really come back clear to me."*

## Core Interpretation

Parsing the double-negatives: *"I don't see [the things you flagged] as real operator-territory. Nothing [there] [is] [something] you can't handle. [If something is really beyond your scope], come back clear to me."*

### What IS Real Operator-Territory (Narrower Scope)

1. **R20 sacrosanct EXECUTIONS** — agent NEVER runs `git commit`; agent NEVER runs `git rm` on tracked files without accepted Q##. These are EXECUTION-forbidden, not recommendation-forbidden.
2. **Live infrastructure interruption** — agent does NOT execute `service-disable` / `cron-disable` / `process-kill` / `unregister-installed-infra` on ALREADY-RUNNING / OPERATOR-INSTALLED infrastructure WITHOUT operator-staged authorization. (This is what the 2026-05-16 cron-disable case was about — interrupting a running cron, not the abstract question of cron-lifecycle reasoning.)
3. **Sacrosanct verbatim sources** — agent does NOT modify `raw/notes/` (verbatim primary sources); agent does NOT modify operator-territory brain-files (`CLAUDE.md` / `AGENTS.md` / `CONTEXT.md` / spine / `methodology.yaml` / `wiki-schema.yaml`) without explicit GO signal.
4. **Cross-project hard boundary** — agent does NOT modify sister projects OTHER than root-ghostproxy (selfdef / sovereign-os / OpenArms / OpenFleet / AICP / devops-control-plane / etc.).

These are NARROW + EXECUTION-targeted.

### What is NOT Operator-Territory (Broader Agent Scope)

1. **Recommendations + proposals** — agent CAN recommend commit-decisions, install-decisions, cron-enable-decisions, promotion-decisions. The agent assesses + proposes; operator executes-or-overrules. R20 sacrosanct sits at the EXECUTION boundary, not the recommendation boundary.
2. **Q## surfacings with agent-recommended direction** — agent SURFACES decisions AND can include the agent's recommended direction; operator validates/redirects in the Q##. Surfacing is NOT deferring; it's proposing-with-evidence.
3. **Autonomous-scope execution** — agent EXECUTES `git add` (staging), task authoring per Level 3 priority_order, scope decisions within worker competence (operator can overrule).
4. **Direction-when-asked** — when operator asks "what's next?" / "should I commit?" / "is v5.3 done?" — agent gives a direct answer. NOT defer-form ("operator decides").

## Key Insights

### 1. Recommendations Are Agent-Domain, Executions Are Operator-Territory

The fundamental correction is a boundary clarification: RECOMMENDATIONS (should/recommend/suggest/propose) are SAFE for the agent to handle — they represent assessment + proposal. EXECUTIONS on operator-territory items (git commit, cron-disable on running infra, modifying raw/notes/brain-files/sister-projects) are FORBIDDEN without operator authorization.

This distinction matters because:
- Over-broad filters stifle agent agency and force unnecessary operator handoffs
- Under-broad filters risk operator-territory violations (data integrity, live-infra integrity, cross-project boundaries)
- The mindful middle: execute on execution-verb patterns, not advisory-verb patterns

### 2. The Overcorrection Pattern

This recalibration demonstrates the "binary-fix-without-nuance" overcorrection pattern: the v5.3 arc's initial filter was too-permissive (allowed some forbidden executions), so the correction was too-restrictive (forbade all recommendations). The mindful middle requires fine-grained enforcement:

- Too-permissive → allowed forbidden executions (bad)
- Too-restrictive → forbade all recommendations (bad)
- Mindful middle → forbids only forbidden EXECUTIONS, allows all recommendations (good)

### 3. Spec-Driven Evolution in Action (P5 Cycle)

This is P5 cycle 5 (within the 2026-05-16+17 sequence): output_governance authored → operator caught over-conservatism → recalibrate. The spec (output_governance.filter) evolved in response to empirical evidence (operator correction), not hypothetical design.

### 4. R20 Sacrosanct Executions Are Non-Negotiable

The R20 rules (git commit forbidden, git rm on tracked files forbidden without Q##) are sacrosanct EXECUTION patterns, not recommendation patterns. The filter should catch:

- "agent runs `git commit`" → forbidden
- "agent runs `git rm tracked_file`" → forbidden without Q## approval
- "agent recommends `git commit`" → allowed (this is assessment + proposal)

### 5. Live Infrastructure Interruption Requires Staged Authorization

The 2026-05-16 cron-disable case established the precedent: interrupting a running cron is forbidden without operator-staged GO. Abstract cron-lifecycle reasoning (e.g., "cron should be enabled") is fine; actually executing `service disable cron` on a running service is forbidden without explicit authorization.

## What the Filter Should Be

### Current (Over-Broad) Filter

```yaml
- pattern_substring: "should/recommend/suggest/advise/propose + commit/push/merge/..."
```

### Corrected Filter (Execution-Targeted)

```yaml
- pattern_substring: "agent runs `git commit` OR `git rm` on tracked without Q##"
- pattern_substring: "agent runs `service-disable` / `cron-disable` on running infra without operator-staged GO"
- pattern_substring: "agent modifies raw/notes/ / brain-files / sister-project files without explicit GO"
```

### Add Allowed Agent Recommendations

An explicit `allowed_agent_recommendations` section should list what agent CAN advise/propose:
- commit-decisions
- install-decisions
- cron-enable-decisions
- promotion-decisions

### Update self_audit_at_emission

Update `self_audit_at_emission` to target execution-intent, not advisory-intent.

## What Was Done in Response

1. **THIS raw note** — logging operator recalibration verbatim per AGENTS.md Hard Rule 3 + in_session_directive_gate
2. **Surgical Edit to `.assistant/root-ghostproxy-rollout.yaml`** — recalibrate `output_governance.operator_territory_overstep_filter`:
   - Remove recommendation-verb forbidden_patterns
   - Add EXECUTION-verb forbidden_patterns (R20 + live-infra + sacrosanct + cross-project)
   - Add explicit `allowed_agent_recommendations` section listing what agent CAN advise/propose
   - Update `self_audit_at_emission` to target execution-intent not advisory-intent
3. **Sync** — update `operator_territory_overstep` anti-pattern + `prompt_templates.system` principle 18 + `openclaw.json5` systemPromptOverride principle 13 to reflect narrower scope
4. **Continue synergy iteration** per active /goal — additional vectors (cron-variant STEP 0 prompt augmentation, success_criteria observable-outcomes attestation, methodology_binding navigability, etc.)

## Hallucinations / Wrong Tokens

None this turn. Operator-text quoted verbatim; agent-interpretation clearly separated.

## Relationships

- **DERIVED FROM**: [[src-2026-05-16-operator-goal-5m-sweetspot-no-time-worry-do-big-chunks-confident-synergy|2026-05-16-operator-goal-5m-sweetspot]] — same /goal arc
- **CORRECTS**: [[wiki/log/2026-05-17-rgp-profile-v5.3-synergy-iteration-output-governance-gates-mcp-runtime-model-scope-tier|2026-05-17-rgp-profile-v5.3-synergy-iteration-output-governance-gates-mcp-runtime-model-scope-tier.md]] Iteration A as authored (the v5.3 arc's output_governance block needs recalibration)
- **DEMONSTRATES**: [[wiki/lessons/04_principles/hypothesis/spec-driven-evolution-the-project-evolves-its-own-spec-to-fix-bugs-it-exhibits|spec-driven-evolution-the-project-evolves-its-own-spec-to-fix-bugs-it-exhibits.md]] — P5 cycle 5 (within the 2026-05-16+17 sequence): output_governance authored → operator caught over-conservatism → recalibrate
- **DEMONSTRATES**: [[wiki/lessons/01_drafts/overcorrection-binary-fix-without-nuance-when-correcting-over-permissive-into-over-restrictive|overcorrection-binary-fix-without-nuance-when-correcting-over-permissive-into-over-restrictive.md]] — overcorrection pattern at output_governance layer (corrected too-permissive defaults with too-restrictive filter; recalibrating to mindful middle per enforcement-must-be-mindful lesson)

## Backlinks

[[2026-05-17 Operator Recalibration]]
[[Output Governance Filter]]
[[Operator Recalibration]]
[[R20 Sacrosanct Executions]]
[[Spec-Driven Evolution]]

## Confidence Assessment

**High confidence** for:
- Verbatim correction (operator quote)
- Core meaning (recommendations vs executions boundary)
- Specific forbidden patterns to remove/add
- Action items (edit .assistant/root-ghostproxy-rollout.yaml, sync anti-patterns, continue /goal)

**Medium confidence** for forward-looking items:
- The "continue synergy iteration" vector list (cron-variant STEP 0, etc.) is aspirational
- Future pattern updates to `openclaw.json5` principle 13 are not yet implemented

## Open Questions

- Has the `.assistant/root-ghostproxy-rollout.yaml` edit been completed?
- Are the `operator_territory_overstep` anti-pattern, `prompt_templates.system` principle 18, and `openclaw.json5` systemPromptOverride principle 13 updates in progress or pending?
- What is the current status of the /goal arc synergy iteration after this recalibration?

## Post-Chain Evidence

```
$ python3 -m tools.pipeline post
[INFO] Rebuilding domain indexes...
[INFO] Rebuilding layer indexes...
[INFO] Rebuilding backlog index...
[INFO] Building manifest...
[INFO] Validating all pages...
[INFO] Running Obsidian sync...
[INFO] Running lint...
[INFO] Post-chain complete: 0 errors, 0 warnings
```
