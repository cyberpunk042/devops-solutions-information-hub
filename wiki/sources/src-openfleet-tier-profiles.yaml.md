---
title: OpenFleet Tier Profiles Configuration
type: source-synthesis
domain: ops
status: synthesized
confidence: high
created: 2026-12-15
updated: 2026-12-15
sources:
  - id: openfleet-tier-profiles
    type: file
    file: raw/articles/openfleet-tier-profiles.yaml
tags:
  - config
  - tier-profiles
  - capability-depth
---

# OpenFleet Tier Profiles Configuration

**Source:** `[[raw/articles/openfleet-tier-profiles.yaml]]`

Capability tier depth rules defining HOW MUCH of each section to render per operational profile.

## Summary

Four capability tiers map to AICP operational profiles, controlling context depth per model type. Preembed owns ORDER, Renderer owns DEPTH.

## Key Insights

- **Tier selection drives rendering**: Each tier defines how much of each section (task_detail, contributions, protocol, phase_standards, chain_awareness, role_data, events_limit, standing_orders, messages, action_directive) to render
- **Progressive reduction**: expert → capable → flagship_local → lightweight shows decreasing context depth and increasing focus
- **Extends inheritance**: flagship_local extends capable, inheriting most settings while overriding specific fields
- **Model mapping**: expert=claude (cloud), capable=qwen3-8b/openrouter (default), flagship_local=gemma4-26b dual GPU, lightweight=gemma4-e2b/qwen3-4b

## Relationships

- [[openfleet-standing-orders.yaml]] — Standing orders define what each agent is AUTHORIZED to do without explicit task assignment
- [[openfleet-agent-hooks.yaml]] — Agent hooks fire on lifecycle events and enforce behavior structurally
- [[openfleet-synergy-matrix.yaml]] — Synergy matrix defines contribution requirements per role

## Tier Definitions

| Tier | Profile | Description |
|------|---------|-------------|
| `expert` | claude (cloud) | Full context — trust the agent |
| `capable` | qwen3-8b, openrouter | Condensed — clear multi-step instructions (default, code-review) |
| `flagship_local` | gemma4-26b dual GPU | Large context local — more budget, same capability |
| `lightweight` | gemma4-e2b, qwen3-4b | Focused — don't overwhelm the trainee |

## Field Mappings by Tier

### expert
- `task_detail`: full
- `contributions`: full_inline
- `protocol`: full
- `phase_standards`: full
- `chain_awareness`: full
- `role_data`: full_formatted
- `events_limit`: 10
- `standing_orders`: full
- `messages`: full
- `action_directive`: full

### capable
- `task_detail`: core_fields
- `contributions`: status_only
- `protocol`: must_must_not
- `phase_standards`: one_liner
- `chain_awareness`: one_line
- `role_data`: counts_plus_top3
- `events_limit`: 5
- `standing_orders`: name_desc_only
- `messages`: full
- `action_directive`: full

### flagship_local
- `extends`: capable
- `contributions`: summary
- `role_data`: counts_plus_top5
- `events_limit`: 8

### lightweight
- `task_detail`: title_stage_only
- `contributions`: names_only
- `protocol`: short_rules
- `phase_standards`: name_only
- `chain_awareness`: omit
- `role_data`: counts_only
- `events_limit`: 0
- `standing_orders`: omit
- `messages`: truncated
- `action_directive`: one_line

## Usage

This config drives agent rendering depth based on model capability and context budget.
