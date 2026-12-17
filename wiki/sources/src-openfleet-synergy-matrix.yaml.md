---
title: OpenFleet Synergy Matrix
type: source-synthesis
domain: ops
status: synthesized
confidence: high
created: 2026-12-15
updated: 2026-12-15
sources:
  - id: openfleet-synergy-matrix
    type: file
    file: raw/articles/openfleet-synergy-matrix.yaml
tags:
  - config
  - synergy-matrix
  - contributions
---

# OpenFleet Synergy Matrix

**Source:** `[[raw/articles/openfleet-synergy-matrix.yaml]]`

**Used by:** `fleet/core/contributions.py` (brain module)

When a task enters REASONING stage, the brain creates parallel contribution subtasks based on this matrix.

## Summary

Contribution matrix defines who contributes what to whom. Three priority levels (required/recommended/conditional) control subtask creation. Eight roles each specify contribution requirements for their own tasks.

## Key Insights

- **Task type matters**: subtask/blocker/concern/spike skip contributions entirely
- **Epic and story get all required contributions**: architectural scope needs all perspectives
- **Conditional contributions**: security-related tasks trigger security_requirement from devsecops-expert
- **Self-referential**: software-engineer needs implementation_context from others to do implementation

## Relationships

- [[openfleet-standing-orders.yaml]] — Standing orders define autonomous authority per role
- [[openfleet-agent-hooks.yaml]] — Agent hooks enforce structural behavior via PreToolUse/PostToolUse events
- [[openfleet-tier-profiles.yaml]] — Tier profiles control context depth per model capability

## Contribution Priorities

| Priority | Description |
|----------|-------------|
| `required` | Always created for this role's tasks |
| `recommended` | Created unless PO opts out |
| `conditional` | Only when specific conditions met |

## Contribution Matrix

### To software-engineer work

| From Role | Type | Priority | Condition | Description |
|-----------|------|----------|-----------|-------------|
| architect | design_input | required | - | Architecture constraints, patterns, integration points |
| devsecops-expert | security_requirement | conditional | security-relevant task | Threat model, required controls, compliance needs |
| qa-engineer | qa_test_definition | required | - | Test scenarios, edge cases, acceptance tests |

### To architect work

| From Role | Type | Priority | Condition | Description |
|-----------|------|----------|-----------|-------------|
| software-engineer | feasibility_assessment | recommended | - | Can we build this? Implementation constraints |
| devsecops-expert | security_review | conditional | architecture involves auth, data flow, or external systems | Architecture security assessment |

### To devops work

| From Role | Type | Priority | Condition | Description |
|-----------|------|----------|-----------|-------------|
| architect | infrastructure_design | required | - | Deployment architecture, scaling strategy |
| devsecops-expert | security_requirement | conditional | infrastructure involves secrets, network, or access control | Infrastructure security requirements |
| software-engineer | application_requirements | recommended | - | What the application needs from infrastructure |

### To qa-engineer work

| From Role | Type | Priority | Condition | Description |
|-----------|------|----------|-----------|-------------|
| software-engineer | implementation_context | required | - | How the implementation works, key decisions |
| architect | design_context | recommended | - | Why it works that way, architecture rationale |

### To technical-writer work

| From Role | Type | Priority | Condition | Description |
|-----------|------|----------|-----------|-------------|
| software-engineer | technical_accuracy | required | - | Verify facts, API signatures, behavior descriptions |
| architect | architecture_context | recommended | - | System design context for documentation |

### To devsecops-expert work

| From Role | Type | Priority | Condition | Description |
|-----------|------|----------|-----------|-------------|
| architect | architecture_context | required | - | What systems to assess, architecture overview |
| software-engineer | implementation_context | recommended | - | How the code works, key implementation details |

## Task Types That Skip Contributions

- `subtask` — too small, direct work
- `blocker` — urgent, no time for contributions
- `concern` — investigation only, no implementation
- `spike` — research only, no implementation

## Task Types That Get ALL Required Contributions

- `epic` — architectural scope, needs all perspectives
- `story` — feature scope, needs design + QA + security
