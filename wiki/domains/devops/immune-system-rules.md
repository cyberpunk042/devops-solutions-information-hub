---
title: Immune System Rules
aliases:
  - "Immune System Rules"
type: concept
layer: 2
maturity: growing
domain: devops
status: synthesized
confidence: high
created: 2026-04-08
updated: 2026-12-24
sources:
  - id: src-devops-control-plane-local
    type: documentation
    project: devops-control-plane
    path: README.md
    title: devops-control-plane — Local Project Documentation
    ingested: 2026-04-08
  - id: src-openfleet-local
    type: documentation
    project: openfleet
    path: CLAUDE.md
    title: OpenFleet — Local Project Documentation
    ingested: 2026-04-08
  - id: openfleet-immune-system-doc
    type: documentation
    project: openfleet
    path: docs/immune-system.md
    title: "OpenFleet — Immune System: Disease Detection, Prevention, and Response (ingested 2026-04-18; 566-line primary doc of doctor.py + behavioral_security.py + self_healing.py)"
    description: "Primary source already in raw/ since 2026-04-18 but never reflected on this page. Ground truth for the 2026-12-24 layered refresh: doctor cycle position, detection inventory, disease catalogue, escalation ladder."
    ingested: 2026-04-18
  - id: note-ground-truth-refresh-2026-12-24
    type: observation
    project: openfleet
    path: /home/jfortin/openfleet (absent — probe 2026-12-24)
    description: "Filesystem probe 2026-12-24: /home/jfortin/openfleet absent (alongside openarms/aicp/devops-control-plane — see deployment-closure-monitoring-artifacts.md banner 2026-12-24). Live-repo verification of doctor.py impossible; refresh rests on ingested raw docs (raw/articles/openfleet-immune-system.md) only."
tags: [devops, immune-system, post-mortem, doctor.py, operational-rules, behavioral-security, 3-strike, anomaly-detection, agent-safety, openfleet, disease-catalogue, escalation-ladder]
---

# Immune System Rules

> [!warning] Ground-truth refresh — 2026-12-24 (layered, nothing deleted)
> This page was frozen at 2026-04-13 while a primary doc —
> `raw/articles/openfleet-immune-system.md` (OpenFleet's own 566-line immune-system
> documentation, ingested 2026-04-18) — sat unreflected in raw/. Verified corrections:
> **(1) Doctor cycle position**: the doc places `run_doctor_cycle()` at orchestrator
> **Step 2** (Step 0 refresh contexts → Step 1 security scan → **Step 2 doctor** → …
> → Step 5 dispatch), corroborated by `openfleet-claude.md` ("9-step execution").
> This page's earlier claim ("step 6 of the 9-step cycle") matches neither raw source
> and is superseded; the answered-open-question block referencing a "12-step cycle"
> is retained verbatim as historical record. **(2) Detection inventory**: only **4 of
> 11** disease detections were implemented as of the doc
> (`detect_protocol_violation`, `detect_laziness`, `detect_stuck`,
> `detect_correction_threshold`); **7 remain unimplemented** (abstraction,
> code_without_reading, scope_creep, cascading_fix, context_contamination,
> not_listening, compression) plus 2 contribution-flow-dependent patterns
> (contribution_avoidance, synergy_bypass). **(3) Escalation ladder** is explicit:
> NONE → MONITOR → FORCE_COMPACT → TRIGGER_TEACHING → PRUNE → ESCALATE_TO_PO, with
> the 3-strike rule implemented as `detect_correction_threshold` (3+ corrections on
> same task → PRUNE). **(4) Framing**: OpenFleet documents the system in "disease"
> terms — agents "sick by default" (LLMs trained for plausible, not correct,
> output); doctor is hidden from agents; three lines of defense (structural
> prevention → detection → correction/teaching). **(5) Host status**: /home/jfortin/openfleet
> no longer exists on this host (probe 2026-12-24) — all OpenFleet claims below are
> historical record of a real-but-now-absent project; the transferable-pattern
> thesis is unaffected. The "24 rules from 16 post-mortems" count traces to the
> control-plane provenance chain (page's original sources) and does not appear in
> the OpenFleet immune-system doc; both framings are kept — see Annotated Reconciliation below.

## Summary

The Immune System Rules are 24 operational governance rules derived from 16 post-mortems and agent death analyses, codified in OpenFleet's doctor.py. They implement the 3-strike rule, task state anomaly detection, and behavioral security — turning hard-won failure modes into automated, deterministic guardrails that run on every 30-second orchestrator cycle. These rules are a transferable devops pattern: any agent harness or orchestration system benefits from a codified set of operational invariants enforced at the infrastructure level rather than the model level.

## Key Insights

- **Origin: 16 post-mortems, not intuition**: The 24 rules were extracted from real incident analysis in the devops-control-plane project. Each rule has a known failure mode behind it. This provenance makes them high-confidence operational knowledge, not theoretical best practices.

- **3-strike rule as the core enforcement mechanism**: An agent or task that violates an operational invariant is not immediately killed. Three violations within a window trigger escalation. This tolerates transient anomalies (network blips, brief loop spikes) while catching persistent failures. The strike window prevents both false positives and silent degradation.

- **Task state anomaly detection**: doctor.py monitors the multi-dimensional state of every task across 6 axes (lifecycle, execution, progress, readiness, validation, context). Impossible state combinations (e.g., task marked "complete" but children still pending, or task in execution for more than N cycles) trigger anomaly flags.

- **Behavioral security as a rule category**: Beyond health checks, a subset of the rules covers behavioral violations — agents acquiring permissions beyond their role, tasks writing to paths they should not access, cost spikes from runaway loops. These rules treat agent behavior like network traffic: expected patterns are allowed, anomalies are flagged and rate-limited.

- **Deterministic, not LLM-driven**: doctor.py runs with zero LLM calls. Rules are pure Python: state comparisons, threshold checks, counter increments. This makes the immune system fast (microseconds per check), cheap (no token cost), and auditable (no inference variability). An LLM immune system would be unreliable by design.

- **Integrated into the orchestrator cycle**: doctor.py runs at step 6 of the 9-step orchestration cycle, after security scan and before review approvals. This ensures every dispatch decision is preceded by a health sweep — no task is dispatched to an agent currently in violation.

- **Transferable beyond OpenFleet**: The same rule categories apply to any orchestration system managing long-running agents: runaway loop detection, stale state reads, permission drift, cost spike detection, heartbeat timeouts. The specific thresholds vary per system; the rule categories are universal.

## Deep Analysis

### Rule Categories (Synthesized from Post-Mortem Analysis)

24 rules cluster into 5 categories. Each category catches a different failure class:

> [!info] **The 5 categories**
> | Category | What it detects | Example rules |
> |----------|----------------|---------------|
> | **1. Liveness** | Agents alive in state, dead in practice | Heartbeat timeout, stuck execution, stale session ID |
> | **2. Loop detection** | Runaway cycles and retry storms | Retry count exceeded, dispatch-without-completion, circular dependencies |
> | **3. State integrity** | Impossible state combinations | Parent complete + children pending, review with no reviewer, blocked with no blocker |
> | **4. Behavioral security** | Permission and scope violations | Out-of-scope path writes, cost spikes, capability acquisition beyond spec |
> | **5. Resource exhaustion** | Degraded conditions | Circuit breaker open, external service down, disk/memory pressure |

### Integration Point: doctor.py in the Orchestrator Cycle

```
Orchestrator 30-second cycle:
  1. Storm monitor evaluation
  2. Gateway duplication check
  3. Fleet mode gate
  4. Refresh agent contexts
  5. Security scan (behavioral security on new/changed tasks)
  6. Doctor run ← immune system sweep HERE
  7. Ensure review approvals
  8. Wake drivers
  9. Dispatch ready tasks
 10. Process directives
 11. Evaluate parents
 12. Health check
```

The placement matters: doctor.py runs after the security scan has flagged behavioral anomalies (step 5) and before any dispatch (step 9). A task flagged by the doctor accumulates a strike; at 3 strikes it is quarantined before ever reaching dispatch. This is a preemptive immune response, not a reactive one.

### Why Post-Mortem-Derived Rules Are Superior

> [!warning] **Why prompt-level guardrails fail**
> 1. LLMs can be distracted out of prompt constraints under adversarial inputs
> 2. Prompt guardrails apply per-call, not per-session — state drift accumulates across calls
> 3. No audit trail — a bypassed constraint leaves no record

> [!success] **Why code-level rules work**
> 1. Infrastructure-level enforcement — cannot be bypassed by any model
> 2. Session-level tracking — counters persist across the entire task lifecycle
> 3. Full audit trail — every rule check writes to the append-only ledger

### Annotated Reconciliation — the "24 rules" vs the disease catalogue (2026-12-24)

> [!info] Two framings of one system, from two provenance chains
> This page's original framing (2026-04-08/13, sourced from devops-control-plane
> README + OpenFleet CLAUDE.md): **24 rules from 16 post-mortems**, clustering into
> the 5 categories above. OpenFleet's own immune-system doc (ingested 2026-04-18):
> **11 disease categories** in `teaching.py`, **4 implemented detections** in
> `doctor.py` (417 lines), regex-only `behavioral_security.py` (196 lines),
> `self_healing.py` (133 lines) — 746 lines total, 50+ tests. The two framings are
> compatible: the rule *categories* (liveness, loop detection, state integrity,
> behavioral security, resource exhaustion) map onto the disease catalogue
> (deviation/laziness/confident_but_wrong ≈ behavioral + state; stuck ≈ liveness;
> retry storms ≈ loop detection), and `self_healing.py`'s issue→action table
> (stale in_progress, stale review, unassigned inbox, offline agent, stale
> dependency) is exactly the resource/liveness category made concrete. The "24
> rules" count remains the control-plane provenance claim; the doc counts were
> never contradicted by it. Full disease catalogue + per-detection line references:
> `raw/articles/openfleet-immune-system.md` §8 (catalogue) and §4 (per-file docs).

### What the doctor actually detects (per OpenFleet doc, 2026-04-18)

> [!example] Implemented detections (4 of 11) and their default responses
> | Detection function | Disease | Signal | Severity | Default action |
> |---|---|---|---|---|
> | `detect_protocol_violation` | protocol_violation | fleet_commit in non-work stage | MEDIUM | TRIGGER_TEACHING |
> | `detect_laziness` | laziness | fast completion (<2min/SP for SP≥3) OR <80% acceptance criteria met | MEDIUM/HIGH | TRIGGER_TEACHING |
> | `detect_stuck` | deviation (closest match) | no activity ≥60 min | LOW | FORCE_COMPACT |
> | `detect_correction_threshold` | confident_but_wrong | 3+ corrections on same task (**the 3-strike rule**) | HIGH | PRUNE |
>
> Response escalation ladder: **NONE → MONITOR → FORCE_COMPACT → TRIGGER_TEACHING →
> PRUNE → ESCALATE_TO_PO**. Decision logic skips agents already in a lesson (don't
> pile on), prunes critical severity and repeat offenders (high + 2 prior lessons)
> directly, and force-compacts stuck agents ("not sick, just overloaded"). Health
> profiles (`AgentHealth`) persist across cycles per agent: correction_count,
> total_lessons, total_prunes, is_in_lesson, is_pruned.

### From devops-control-plane to OpenFleet

The transfer path is documented: devops-control-plane is where operational incidents were analyzed and rules were written. OpenFleet adopted them via doctor.py. This represents the ecosystem's knowledge transfer mechanism for operational wisdom: the control-plane serves as an incident laboratory; OpenFleet operationalizes the resulting rules at scale.

This is a model for how operational knowledge should flow in any multi-project ecosystem: centralize incident analysis in one place, extract transferable rules, implement them as shared infrastructure code.

## Open Questions

- What is the full text of all 24 rules? The number is documented but the specific rule definitions are not yet in the wiki. (Requires: direct inspection of openfleet/doctor.py source; not yet ingested into wiki)
  - **2026-12-24 update (partially answered):** `raw/articles/openfleet-immune-system.md` (ingested 2026-04-18, previously unreflected on this page) documents the doctor's actual detection functions, response ladder, disease catalogue (11 diseases, 4 detections implemented), data shapes, and 50+ test coverage — see *Annotated Reconciliation* and *What the doctor actually detects* above. The literal "24 rules" list remains unlocated (the doc counts in disease/detection terms, not 24 numbered rules), and live verification is now impossible: /home/jfortin/openfleet is absent from this host (probe 2026-12-24). The question narrows to: does a numbered 24-rule artifact exist in control-plane provenance, or was "24" a summary count that OpenFleet's own implementation re-expressed as 11 diseases + security patterns + healing actions?
- What is the median time-to-detection for each rule category? This would quantify the operational value. (Requires: empirical data from OpenFleet production operation; not available in existing wiki pages)

### Answered Open Questions

> [!success] **3-strike window scaling with cycle speed (turbo=5s vs economic=60s)**
> Cross-referencing `OpenFleet` and `Agent Orchestration Patterns`: the `OpenFleet` page documents three cycle speeds: turbo=5s, standard=30s, economic=60s. The `Agent Orchestration Patterns` page documents the 12-step cycle and confirms the doctor runs at step 6 on every cycle. The 3-strike window is defined as a number of violations within a window — if the window is time-based (e.g., 3 violations in 90 seconds), turbo mode (5s cycles) would detect violations ~6x faster than standard mode but may also trigger more false positives from transient blips that resolve quickly. If the window is cycle-count-based (e.g., 3 violations in 3 consecutive cycles), turbo mode accumulates strikes 6x faster than standard mode in wall-clock time, while economic mode takes 3 minutes. The `Immune System Rules` page documents that the strike window "prevents both false positives and silent degradation" — implying the window is tuned for the standard 30s cycle. At turbo speed, the window likely requires recalibration to avoid false escalation on transient anomalies that resolve within a few seconds. This remains a noted design concern without a canonical answer in the wiki.

> [!success] **Shared library for OpenFleet + AICP — feasible via YAML rule definitions**
> Cross-referencing `AICP` and `devops-control-plane`: the `AICP` page documents that AICP implements a circuit breaker (CLOSED → OPEN → HALF_OPEN) per backend, and that OpenFleet's doctor.py already applies the AICP circuit breaker pattern at fleet level: "LLM backend circuit breaker open (AICP pattern applied at fleet level)" is listed as a Resource Rule. The `devops-control-plane` page confirms the immune system rules "originated from control-plane incident analysis" and were transferred to OpenFleet. The architectural pattern for sharing already exists — the control-plane is the "incident laboratory," OpenFleet is the consumer. A shared library would require extracting the rule-checking logic from doctor.py into a Python package that both OpenFleet and AICP could import. The `Infrastructure as Code Patterns` page raises this directly: "Should the 24 immune system rules be expressed as a YAML rule file (machine-executable) rather than Python logic in doctor.py?" — suggesting that YAML rule definitions would be the more shareable format. The answer: technically feasible, architecturally aligned with the ecosystem's IaC philosophy, but not yet implemented.

> [!success] **Static human maintenance, not ML evolution — determinism is the point**
> Cross-referencing `devops-control-plane` and `Agent Orchestration Patterns`: the `Immune System Rules` page's own analysis provides the core answer: "Post-mortem-derived rules codified in Python provide: (1) Infrastructure-level enforcement — cannot be bypassed by any model; (2) Session-level tracking — counters persist across the entire task lifecycle; (3) Full audit trail — every rule check writes to the append-only ledger." The `devops-control-plane` page confirms the append-only audit ledger as the definitive record. Automatic ML evolution would make the rules non-deterministic — exactly the property the immune system was designed to avoid. The `Agent Orchestration Patterns` page reinforces: "A deterministic security scan cannot be social-engineered via a crafted task description. An LLM-based security layer can be prompted around." Applying this principle to rule evolution: ML-driven rule mutation introduces the same reliability risks as LLM-based enforcement. The answer from existing wiki knowledge: rules should remain statically maintained via human post-mortem review. The human review gate in the knowledge evolution pipeline (`--review` flag) is the same principle applied to wiki pages — automation handles bookkeeping, humans handle high-stakes decisions. ML could assist by surfacing anomaly candidates for human review, but should not auto-modify rule thresholds.

### How This Connects — Navigate From Here

> [!abstract] From This Page → Related Knowledge
>
> | Direction | Go To |
> |-----------|-------|
> | **What principle applies?** | [[right-process-for-right-context-the-goldilocks-imperative|Principle — Right Process for Right Context — The Goldilocks Imperative]] |
> | **What is my identity?** | [[project-self-identification-protocol|Project Self-Identification Protocol — The Goldilocks Framework]] |
> | **System map** | [[methodology-system-map|Methodology System Map]] |

## Relationships

- DERIVED FROM: [[devops-control-plane|devops-control-plane]]
- IMPLEMENTS: [[openfleet|OpenFleet]]
- RELATES TO: [[harness-engineering|Harness Engineering]]
- RELATES TO: [[aicp|AICP]]
- ENABLES: [[plan-execute-review-cycle|Plan Execute Review Cycle]]
- RELATES TO: [[always-plan-before-executing|Always Plan Before Executing]]
- BUILDS ON: [[rework-prevention|Rework Prevention]]

## Backlinks

[[devops-control-plane|devops-control-plane]]
[[openfleet|OpenFleet]]
[[harness-engineering|Harness Engineering]]
[[aicp|AICP]]
[[plan-execute-review-cycle|Plan Execute Review Cycle]]
[[always-plan-before-executing|Always Plan Before Executing]]
[[rework-prevention|Rework Prevention]]
[[backlog-hierarchy-rules|Backlog Hierarchy Rules]]
[[quality-tier-operational-decisions|Decision — Quality Tier Operational Decisions]]
[[deterministic-shell-llm-core|Deterministic Shell, LLM Core]]
[[execution-modes-and-end-conditions|Execution Modes and End Conditions]]
[[four-project-ecosystem|Four-Project Ecosystem]]
[[infrastructure-must-be-reproducible-not-manual|Infrastructure Must Be Reproducible, Not Manual]]
[[infrastructure-as-code-patterns|Infrastructure as Code Patterns]]
[[model-ecosystem|Model — Ecosystem Architecture]]
[[model-quality-failure-prevention|Model — Quality and Failure Prevention]]
[[never-skip-stages-even-when-told-to-continue|Never Skip Stages Even When Told to Continue]]
[[never-synthesize-from-descriptions-alone|Never Synthesize from Descriptions Alone]]
[[identity-profile|OpenFleet — Identity Profile]]
[[shallow-ingestion-is-systemic-not-isolated|Shallow Ingestion Is Systemic, Not Isolated]]
[[stage-gate-methodology|Stage-Gate Methodology]]
[[src-devops-control-plane-architecture|Synthesis — devops-control-plane docs/ARCHITECTURE.md: Layer Model, Three-Layer Touch Rule, Receipt Adapters, and Invariant Infrastructure]]
[[task-lifecycle-stage-gating|Task Lifecycle Stage-Gating]]
[[task-type-artifact-matrix|Task Type Artifact Matrix]]
[[the-agent-must-practice-what-it-documents|The Agent Must Practice What It Documents]]
[[identity-profile|devops-control-plane — Identity Profile]]
