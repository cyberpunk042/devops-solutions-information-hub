---
title: "Synthesis — OpenArms Vision — Security-First Roadmap, Plugin/Skill Governance, and Explicit Non-Goals"
aliases:
  - "Synthesis — OpenArms Vision"
  - "Synthesis — openarms-vision"
type: source-synthesis
domain: ai-agents
status: synthesized
confidence: high
maturity: seed
layer: 1
created: 2026-12-18
updated: 2026-12-18
sources:
  - id: openarms-vision
    type: documentation
    url: https://github.com/cyberpunk042/openarms
    file: raw/articles/openarms-vision.md
    title: "OpenArms Vision — project state and direction (VISION.md)"
    description: "OpenArms Vision document (110 lines): project history (Warelay → Clawdbot → Moltbot → OpenArms), priority stack (security/safe defaults first), contribution rules, plugin/skill/MCP governance (mcporter bridge, ClawHub), terminal-first setup rationale, TypeScript choice, and an explicit 'What We Will Not Merge (For Now)' non-goals list."
    author: cyberpunk042
    ingested: 2026-12-18
tags:
  - openarms
  - openclaw
  - roadmap
  - security
  - plugin-architecture
  - skill-registry
  - clawhub
  - mcp
  - mcporter
  - typescript
  - project-governance
  - source-synthesis
relationships:
  - verb: COMPLEMENTS
    targets:
      - "[[src-openarms-readme|Synthesis — OpenArms — Personal AI Assistant Across 25+ Channels]]"
  - verb: RELATES TO
    targets:
      - "[[openarms|OpenArms]]"
      - "[[mcp-integration-architecture|MCP Integration Architecture]]"
      - "[[src-openarms-methodology-scan|Synthesis — OpenArms Methodology]]"
---

# Synthesis — OpenArms Vision — Security-First Roadmap, Plugin/Skill Governance, and Explicit Non-Goals

## Summary

The **OpenArms Vision** document is the project's public statement of state and direction. OpenArms ("the AI that actually does things — runs on your devices, in your channels, with your rules") began as a personal playground and evolved through four names/shells: **Warelay → Clawdbot → Moltbot → OpenArms**. Its stated goal is a personal assistant that is easy to use, spans many platforms, and respects privacy and security. The document's most distinctive content is governance: a prioritized roadmap (security and safe defaults above all), contribution rules with hard PR-size limits, a lean-core plugin/skill policy routed through npm + ClawHub, MCP deliberately kept out of core behind the `mcporter` bridge, a terminal-first setup philosophy that refuses to hide security decisions, and an explicit **"What We Will Not Merge (For Now)"** list that names seven categories of rejected work — including first-class MCP runtime in core and agent-hierarchy (manager-of-managers) frameworks.

## Key Insights

**1. Security-first priority stack.**

The current focus is, in order: (1) security and safe defaults, (2) bug fixes and stability, (3) setup reliability and first-run UX. Only after that come: all major model providers, improvements to major messaging channels (plus a few high-demand ones), performance and test infrastructure, better computer-use and agent-harness capabilities, ergonomics across CLI and web frontend, and companion apps on macOS, iOS, Android, Windows, and Linux. Security is explicitly framed as "a deliberate tradeoff: strong defaults without killing capability" — stay powerful for real work, but make risky paths explicit and operator-controlled (canonical policy in `SECURITY.md`).

**2. Contribution rules as review-cost control.**

One PR = one issue/topic; no bundling unrelated fixes/features. PRs over ~5,000 changed lines are reviewed "only in exceptional circumstances." Large batches of tiny PRs are discouraged because each PR carries review cost; small *related* fixes are encouraged to be grouped into one focused PR.

**3. Lean core: plugins via npm, skills via ClawHub.**

OpenArms has an extensive plugin API; optional capability should usually ship as plugins rather than into core. The preferred plugin path is npm package distribution plus local extension loading for development, and plugin authors host/maintain plugins in their own repositories. The bar for adding optional plugins to core is intentionally high. **Memory is a special plugin slot** — only one memory plugin can be active at a time; multiple options ship today, with a planned convergence on one recommended default path. Bundled skills remain only for baseline UX: new skills should be published to **ClawHub (`clawhub.ai`)** first, and core skill additions must be rare, requiring a strong product or security reason.

**4. MCP via the mcporter bridge — not core runtime.**

MCP support is provided through `mcporter` (`github.com/steipete/mcporter`), which keeps MCP integration flexible and decoupled from the core runtime: MCP servers can be added or changed **without restarting the gateway**, the core tool/context surface stays lean, and MCP churn is kept from impacting core stability and security. The project explicitly prefers this bridge model over building first-class MCP runtime into core; gaps in mcporter should be filed as issues there. This is the same bridge-first decision recorded in the [[openarms|OpenArms]] concept page and it feeds the hub's [[mcp-integration-architecture|MCP Integration Architecture]] (the wiki MCP server's consumption path for OpenArms agents runs through exactly this bridge).

**5. Terminal-first setup is a feature, not a gap.**

OpenArms is deliberately terminal-first so setup stays explicit: users see docs, auth, permissions, and security posture up front. Easier onboarding flows are planned long term as hardening matures — but the project "do[es] not want convenience wrappers that hide critical security decisions from users."

**6. Why TypeScript.**

OpenArms is primarily an **orchestration system** — prompts, tools, protocols, integrations — not a heavy compute layer. TypeScript keeps it "hackable by default": widely known, fast to iterate in, and easy to read, modify, and extend.

**7. Explicit non-goals — a roadmap guardrail.**

"What We Will Not Merge (For Now)": (a) new core skills when they can live on ClawHub; (b) full-doc translation sets for all docs (deferred; AI-generated translations planned later); (c) commercial service integrations that don't clearly fit the model-provider category; (d) wrapper channels around already-supported channels without a clear capability or security gap; (e) first-class MCP runtime in core when mcporter already provides the integration path; (f) **agent-hierarchy frameworks (manager-of-managers / nested planner trees) as a default architecture**; (g) heavy orchestration layers that duplicate existing agent and tool infrastructure. The document stresses this is "a roadmap guardrail, not a law of physics" — strong user demand and strong technical rationale can change it.

## Analysis

The Vision document is governance-first: where [[src-openarms-readme|the README synthesis]] describes *what OpenArms is* (Gateway, 25+ channels, nodes, voice, Canvas, sandboxing), this document describes *how OpenArms grows* — the rules that decide what enters the product at all. Three decisions are strategically notable:

- **Capability gating through distribution channels.** Plugins go to npm, skills go to ClawHub, core stays lean; the acceptance bar into core is "strong product or security reason." This turns ecosystem growth into a filtering problem (ClawHub absorbs churn; core reviews rarely) rather than a merge problem.
- **Bridge-not-core for MCP.** Deferring first-class MCP runtime is a deliberate stability/security trade: MCP server churn — historically a common source of tool-surface and context bloat — is contained outside the gateway process. The single-active-memory-plugin slot applies the same containment logic to the memory dimension.
- **A named rejection of hierarchy frameworks.** Explicitly refusing manager-of-managers / nested planner trees *as a default architecture* is a direct counter-position to the multi-agent-orchestration trend of the period, and aligns with the hub's recorded preference for flat, gateway-routed multi-agent coordination (per-session routing in OpenArms) over recursive planner trees.

The "strong defaults without killing capability" framing mirrors the sandbox model documented in the README synthesis (host tools for the owner's `main` session, Docker sandbox for group sessions, pairing for unknown DMs): risk is not eliminated, it is made explicit, scoped, and operator-controlled.

## Key Takeaways

1. **Security and stability outrank features** — the priority stack puts safe defaults, bug fixes, and setup reliability above every capability item.
2. **Ecosystem via distribution, not core** — npm for plugins, ClawHub for skills, high bar for anything entering core; memory converges to one plugin slot.
3. **mcporter bridge over core MCP runtime** — no gateway restarts for MCP changes; churn contained outside core.
4. **Terminal-first is intentional** — explicit setup over convenience wrappers that hide security decisions.
5. **Explicit non-goals are governance** — the will-not-merge list (incl. MCP-in-core and hierarchy frameworks) is a published, revisable guardrail.

## Relationships

- **COMPLEMENTS** [[src-openarms-readme|Synthesis — OpenArms — Personal AI Assistant Across 25+ Channels]] — Vision covers project governance/direction; the README synthesis covers architecture and capabilities
- **RELATES TO** [[openarms|OpenArms]] — Vision document is a primary source for the OpenArms concept page's roadmap and MCP/ClawHub decisions
- **RELATES TO** [[mcp-integration-architecture|MCP Integration Architecture]] — mcporter bridge is the integration path for exposing wiki MCP tools to OpenArms agents
- **RELATES TO** [[src-openarms-methodology-scan|Synthesis — OpenArms Methodology]] — methodology page documents how OpenArms is built; Vision documents what OpenArms accepts into the product

## Backlinks

[[openarms|OpenArms]]
[[mcp-integration-architecture|MCP Integration Architecture]]