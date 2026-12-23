---
title: "Synthesis — Claude Help Center Release Notes (support.claude.com article 12138966): the authoritative Aug-2025→Apr-2026 Claude product timeline — model cadence (Opus 4.1→4.5→4.6→4.7, Sonnet 4.5→4.6, Haiku 4.5), the Cowork arc from research preview to GA, Claude in Chrome maturation, memory/compaction rollout, Excel/PowerPoint add-ins, Enterprise self-serve + HIPAA, and the Agent Skills open standard"
aliases:
  - "Synthesis — Claude Release Notes Timeline"
  - "Claude Help Center Release Notes"
type: source-synthesis
domain: tools-and-platforms
status: synthesized
confidence: high
maturity: seed
layer: 1
created: 2026-12-23
updated: 2026-12-23
sources:
  - id: claude-help-center-release-notes-12138966
    type: article
    url: https://support.claude.com/en/articles/12138966-release-notes
    file: raw/articles/httpssupportclaudecomenarticles12138966-release-notes.md
    description: "Anthropic's own Claude Help Center release-notes page as captured 2026-05-15 — the complete dated changelog from August 2025 (Opus 4.1) through April 2026 (Claude Design), covering model launches, Cowork, Claude in Chrome, Claude Code security reviews, memory, context compaction, office add-ins, Analytics API, Enterprise/HIPAA plans, admin controls, and the Agent Skills open standard."
tags: [anthropic, claude, release-notes, product-timeline, claude-models, opus-4-5, opus-4-6, opus-4-7, sonnet-4-5, sonnet-4-6, haiku-4-5, cowork, claude-in-chrome, claude-code, claude-design, agent-skills-open-standard, memory, context-compaction, computer-use, enterprise-plans, hipaa, analytics-api, excel-addin, powerpoint-addin, claude-for-excel, source-synthesis, timeline]
---

# Synthesis — Claude Help Center Release Notes: the Aug-2025 → Apr-2026 Product Timeline

> [!info] Source Reference
>
> | Attribute | Value |
> |-----------|-------|
> | Title | Release notes — Claude Help Center (article 12138966) |
> | Publisher | Anthropic (support.claude.com) |
> | URL | https://support.claude.com/en/articles/12138966-release-notes |
> | File | raw/articles/httpssupportclaudecomenarticles12138966-release-notes.md |
> | Type | Help-center changelog capture |
> | Ingested | 2026-05-15 |
> | Coverage | August 2025 → April 2026, month-broken, ~20 KB of dated entries |

## Summary

This capture is Anthropic's **own canonical product changelog** — the single densest
primary source in the corpus for *how fast the Claude product surface moved* across nine
months. It is not a single-event announcement (like the Opus 4.7 launch page) but a
month-by-month timeline that lets the release cadence itself be measured. Three arcs
dominate:

**1. Model cadence (~one frontier generation per 6–10 weeks).** Opus 4.1 (2025-08-05) →
Haiku 4.5 (2025-10-15, "matches Sonnet 4 on coding, computer use, and agent tasks") →
Sonnet 4.5 (2025-09-29, "best model in the world for real-world agents") → Opus 4.5
(2025-11-24) → Opus 4.6 (2026-02-05) + Sonnet 4.6 (2026-02-17, with a **1M-token context
window in beta**) → Opus 4.7 (2026-04-16). Opus 4 and 4.1 were **removed from the model
selector** by mid-January 2026 — a roughly 5-month model lifetime, with deprecation
guidance ("Adapting to new model personas after deprecations") treated as a first-class
migration concern.

**2. The Cowork arc: research preview → GA in ~10 weeks.** Cowork (Claude Code's agentic
capabilities for knowledge work, running locally "in an isolated VM, enabling direct access
to local files and MCP integrations") hit Max-plan research preview 2026-01-12, Pro plans
2026-01-16, then shipped at a pace of roughly one enterprise capability per week: persistent
mobile threads (03-17), computer-use research preview on Pro/Max (03-23), and **GA on macOS
and Windows 2026-04-09** with Analytics API integration, usage analytics, OpenTelemetry
support, and Enterprise role-based access controls. Scheduled tasks (02-25), a plugin
marketplace with admin controls (02-24), and a Customize section grouping skills/plugins/
connectors round out the desktop product.

**3. Context, memory, and the office surface.** Three infrastructural changes matter to any
harness built on Claude: **context-window compaction** (2025-11-24 — summarize earlier
messages near the limit to enable effectively infinite-length conversations), **chat-search +
memory** rolled out plan-tier by plan-tier (Enterprise 2025-09-18 → Team/Pro/Max Oct →
**free users 2026-03-02**), with import/export and incognito-chat exclusion throughout; and
the **Excel/PowerPoint add-ins** (Excel beta 2025-11-24 → PowerPoint 2026-02-05 → shared
cross-application context + skills support + Bedrock/Vertex/Foundry LLM-gateway connectivity
2026-03-11). The **Agent Skills open standard** (2025-12-18) — org-wide skill management, a
partner-built skills directory, and an open spec so "skills work across AI platforms" — is
the ecosystem-level item with the longest tail.

Supporting surfaces: **Claude in Chrome** matured from an August-2025 experiment to a
full browser agent (multi-tab work, scheduled tasks, "follow a plan" autonomous execution
within approved boundaries, /slash commands, console-error reading, org-level admin
allowlists/blocklists, and Claude Code hand-off). **Claude Code security** gained
`/security-review` + GitHub Actions automated reviews (2025-08-06). **Enterprise posture**
shifted hard: self-serve purchase with no sales call (2026-02-12), HIPAA-ready plans with PHI
processing (2026-01), the Enterprise Analytics API (2026-02-13), and SCIM/group-based custom
roles.

## Key Insights

> [!abstract] The changelog is the strategy document
> Read together, the entries show Anthropic converting Claude Code's agentic machinery into
> a general knowledge-work product (Cowork) and a browser product (Claude in Chrome) on a
> ~quarterly clock, while keeping frontier-model releases on a ~2-month clock. Every launch
> ships with its admin/governance counterpart in the same or adjacent entry (plugin
> marketplace + admin controls; computer use + role-based access; skills + org-wide
> management; Chrome extension + allowlists). Capability-first, governance-immediately-
> behind is the consistent pattern.

1. **Model lifetime is now a planning constraint, not a curiosity.** Opus 4/4.1 were removed
   from selector and CLI within ~5 months of 4.1's arrival, and Anthropic publishes explicit
   migration guidance. Any pinned-model integration (including the operator's tier-0 routing
   decisions) should assume a 2-quarter replacement horizon.

2. **Compaction + memory are the substrate for long-running agents.** The 2025-11-24
   compaction change ("infinite-length conversations (with some exceptions)") and the
   memory rollout are what make multi-session Cowork/Dispatch workflows viable — the same
   problem OpenClaw/agent harnesses solve with file-system memory; Anthropic productized it.

3. **The Agent Skills open standard is the interop lever.** Skills deployed org-wide, a
   partner directory, and a cross-platform open standard (Dec 2025) prefigure the
   skills/plugins/connectors convergence visible in the Desktop "Customize" section — and
   it is the standard the operator's skill-chaining work already rides.

4. **Enterprise self-serve + HIPAA-ready + Analytics API (Jan–Feb 2026) mark the moment
   Claude became procurement-ready** without sales involvement — relevant context for the
   "buy vs build" side of the agent-platform decisions in this hub.

5. **Claude in Chrome is the reference implementation of the supervised browser agent** —
   "Approve Claude's plan, then let it execute the entire workflow independently within those
   approved boundaries, without asking for permission until it's done" (2025-11-24) is the
   clearest published statement of the plan-approve-then-execute autonomy contract.

## Relationships

- CORROBORATES: [[src-claude-opus-4-7-anthropic-frontier-2026-04-16|Synthesis — Claude Opus 4.7 (Anthropic, 2026-04-16 GA)]] — this timeline is the changelog-level confirmation of the 2026-04-16 GA date, the 2026-04-17 Claude Design launch, and the generational cadence the Opus 4.7 page cites as a supporting source
- RELATES TO: [[src-anthropic-mythos-preview-frontier-restricted-2026-04-16|Synthesis — Claude Mythos Preview (restricted, Project Glasswing)]] — the release-notes page shows what Anthropic *shipped* publicly in the same window Mythos Preview was withheld
- COMPLEMENTS: [[src-claude-design-anthropic-labs-2026-04|Synthesis — Claude Design (Anthropic Labs, 2026-04)]] — the 2026-04-17 changelog entry is the timeline anchor for the Claude Design launch
- RELATES TO: [[src-anthropic-programmatic-credit-pool-policy-change-2026-06-15|Synthesis — Anthropic Programmatic Credit Pool (effective 2026-06-15)]] — the billing-metering arc continues the governance-first product pattern visible throughout this timeline
- CONTEXT FOR: [[src-openclaw-billing-proxy-zacdcook|Synthesis — openclaw-billing-proxy (zacdcook)]] — Cowork GA and the Computer-use/Dispatch capabilities define the subscription-surface that programmatic metering later split off

## Backlinks

[[Synthesis — Claude Opus 4.7 (Anthropic, 2026-04-16 GA)]]
[[Synthesis — Claude Mythos Preview (restricted, Project Glasswing)]]
[[Synthesis — Claude Design (Anthropic Labs, 2026-04)]]
[[Synthesis — Anthropic Programmatic Credit Pool (effective 2026-06-15)]]
[[Synthesis — openclaw-billing-proxy (zacdcook)]]
