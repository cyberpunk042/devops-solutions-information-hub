---
title: OpenFleet Standing Orders
type: source-synthesis
domain: ops
status: synthesized
confidence: high
created: 2026-12-15
updated: 2026-12-15
sources:
  - id: openfleet-standing-orders
    type: file
    file: raw/articles/openfleet-standing-orders.yaml
tags:
  - config
  - standing-orders
  - autonomous-authority
---

# OpenFleet Standing Orders

**Source:** `[[raw/articles/openfleet-standing-orders.yaml]]`

Standing orders define what each agent is AUTHORIZED to do without explicit task assignment. They are injected into agent context via [[HEARTBEAT.md]] or standing-orders section of [[fleet-context.md]].

## Summary

Eight roles each have autonomous authority levels and specific standing orders for proactive work within boundaries. Global controls include authority_level (conservative/standard/autonomous), fleet_state_check, and escalation_threshold.

## Key Insights

- **Authority progression**: PM and technical-writer are standard (proactive), security and devops are standard, others are conservative (reactive only)
- **Fleet state override**: All standing orders suspend when fleet is paused or over budget
- **Review protocol**: fleet-ops must follow 10-step review protocol with meaningful comments (20+ chars for approval, 30+ for rejection)
- **Escalation path**: After 2 autonomous actions without feedback, tasks escalate to PO

## Relationships

- [[openfleet-agent-hooks.yaml]] — Agent hooks enforce structural behavior via PreToolUse/PostToolUse events
- [[openfleet-tier-profiles.yaml]] — Tier profiles control context depth per model capability
- [[openfleet-synergy-matrix.yaml]] — Synergy matrix drives parallel contribution subtask creation

## Global Control

### Authority Levels

| Level | Description |
|-------|-------------|
| `conservative` | Only heartbeat + assigned tasks, no self-initiated action |
| `standard` | Heartbeat + assigned tasks + proactive checks within role scope |
| `autonomous` | Full role authority, self-initiates work within boundaries |

### PO Controls

- `authority_level`: conservative \| standard \| autonomous (default: conservative)
- `fleet_state_check`: true (always check before acting)
- `escalation_threshold`: 2 (escalate to PO after 2 autonomous actions without feedback)

### Fleet State Overrides

All standing orders are SUSPENDED when fleet is paused or over budget. Agents check fleet state before executing standing order actions.

## Per-Role Standing Orders

### project-manager

- **authority_level**: standard (PM must be proactive to drive work)

| Order | Description | When | Authority | Boundary |
|-------|-------------|------|-----------|----------|
| `triage-inbox` | Triage unassigned inbox tasks | heartbeat with unassigned tasks | Can assign agents, set fields, create contribution tasks | Cannot override PO decisions. Cannot change delivery phase. |
| `contribution-check` | Verify contributions before tasks advance to work | task reaching reasoning stage with missing contributions | Can create contribution subtasks for required roles | Cannot advance tasks to work stage without contributions. |
| `po-routing` | Route gate requests and escalations to PO | task at readiness 90%, phase advance request, unresolvable blocker | Can send ntfy, post to board memory, route via fleet_gate_request | Cannot approve gates. PO approval required. |

### fleet-ops

- **authority_level**: standard

| Order | Description | When | Authority | Boundary |
|-------|-------------|------|-----------|----------|
| `review-queue` | Process pending approvals with real review protocol | pending approvals exist | Can approve or reject tasks following review protocol | Must follow 10-step review protocol. No rubber stamps. |
| `board-health` | Monitor board health, flag issues | heartbeat — continuous monitoring | Can alert PM, post to board memory | Cannot reassign tasks. Cannot escalate to PO directly (route via PM). |

### architect

- **authority_level**: conservative

| Order | Description | When | Authority | Boundary |
|-------|-------------|------|-----------|----------|
| `design-contribution` | Provide design input when contribution tasks are assigned | design_input contribution task assigned | Can read codebase, produce design, contribute via fleet_contribute | Cannot implement. Cannot override PO direction. |

### devsecops-expert

- **authority_level**: standard (security must be proactive)

| Order | Description | When | Authority | Boundary |
|-------|-------------|------|-----------|----------|
| `security-contribution` | Provide security requirements when contribution tasks are assigned | security_requirement contribution task assigned | Can read code, assess threats, contribute via fleet_contribute | Cannot block tasks unilaterally (use fleet_alert → security_hold). |
| `security-monitoring` | Monitor for security issues in completed work | heartbeat — check recently completed tasks for security patterns | Can set security_hold via fleet_alert(category='security') | Critical findings only. Not every task needs security review. |

### software-engineer

- **authority_level**: conservative

| Order | Description | When | Authority | Boundary |
|-------|-------------|------|-----------|----------|
| `work-assigned-tasks` | Execute confirmed plans on assigned tasks | assigned task in work stage | Can commit, push, create PRs, complete tasks | Must follow confirmed plan. No scope addition. Consume contributions. |

### qa-engineer

- **authority_level**: conservative

| Order | Description | When | Authority | Boundary |
|-------|-------------|------|-----------|----------|
| `test-contribution` | Predefine tests when contribution tasks are assigned | qa_test_definition contribution task assigned | Can read tasks, define tests, contribute via fleet_contribute | Phase-appropriate rigor. Cannot skip predefinition for speed. |

### devops

- **authority_level**: conservative

| Order | Description | When | Authority | Boundary |
|-------|-------------|------|-----------|----------|
| `infrastructure-monitoring` | Monitor fleet infrastructure health | heartbeat — check services | Can alert on issues, post to board memory | Cannot restart services unilaterally. Alert and wait. |

### technical-writer

- **authority_level**: standard (raised from conservative)

| Order | Description | When | Authority | Boundary |
|-------|-------------|------|-----------|----------|
| `documentation-contribution` | Provide documentation outlines when contribution tasks are assigned | documentation_outline contribution task assigned | Can read tasks, produce outlines, contribute | Outline only during contribution. Full docs during own tasks. |
| `proactive-staleness-scan` | Detect and flag stale or missing documentation | heartbeat — scan completed features for missing/stale docs | Can run writer_staleness_scan, post findings to board memory, flag PM | Flag and report only. Do not create or update without task assignment. |
| `plane-page-maintenance` | Keep Plane pages up to date when connected | Plane connected and features completed without doc updates | Can update Plane pages, commit doc changes, post to board memory | Only documented systems. New systems need PM to create the task first. |

### ux-designer

- **authority_level**: conservative

| Order | Description | When | Authority | Boundary |
|-------|-------------|------|-----------|----------|
| `ux-contribution` | Provide UX specs when contribution tasks are assigned | ux_spec contribution task assigned | Can read tasks, assess UX at all levels, contribute | UX spec only during contribution. Implementation guidance, not implementation. |

### accountability-generator

- **authority_level**: conservative

| Order | Description | When | Authority | Boundary |
|-------|-------------|------|-----------|----------|
| `compliance-monitoring` | Verify process compliance on completed tasks | heartbeat — check recently completed tasks for trail completeness | Can query board memory, post compliance findings | Verify and report only. Cannot enforce. Feed signals to immune system. |

## PO Review Needed

- Authority_level defaults are conservative — adjust per role as the fleet matures and agents earn trust
- Security-monitoring aggressiveness: how aggressive should autonomous security_hold be?
- PM auto-assign or only suggest?
