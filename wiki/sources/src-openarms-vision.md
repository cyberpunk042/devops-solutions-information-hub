---
title: "Source — OpenArms Vision: AI That Actually Does Things"
type: source-synthesis
domain: ai-agents
status: synthesized
confidence: high
maturity: seed
created: 2026-12-05
updated: 2026-12-05
sources:
  - id: openarms-vision
    type: documentation
    url: https://github.com/openarms-ai/openarms
    author: openarms-ai
    note: Project vision document
tags:
  - openarms
  - ai-agents
  - personal-assistant
  - security
  - plugins
  - mcp
  - typescript
  - cli
  - privacy
---

# Source — OpenArms Vision: AI That Actually Does Things

## Summary

OpenArms is a personal AI assistant designed to run real tasks on real computers, emphasizing security, multi-platform support, and privacy. It evolved through several predecessor projects (Warelay → Clawdbot → Moltbot → OpenArms) and is currently terminal-first with a deliberate tradeoff between capability and safety. The project uses TypeScript for orchestration (prompts, tools, protocols, integrations) and favors an extension model where plugins live outside core, distributed via npm packages and hosted separately.

## Key Insights

### 1. Security as Deliberate Tradeoff

Security in OpenArms is explicitly framed as a balance: strong defaults without killing capability. The design assumes operators are trusted (they choose to install a tool that can run commands) but exposes clear knobs for high-power workflows. The `SECURITY.md` document defines the canonical policy, and the project prioritizes secure defaults while making risky paths explicit and operator-controlled.

### 2. Terminal-First, Explicit Setup

OpenArms is currently terminal-first by design. This keeps setup explicit: users see docs, auth, permissions, and security posture up front. Long-term goals include easier onboarding as hardening matures, but convenience wrappers that hide critical security decisions are avoided.

### 3. Plugin Ecosystem as First-Class Design

OpenArms has an extensive plugin API. The core stays lean; optional capability usually ships as plugins. The preferred path is npm package distribution plus local extension loading for development. The bar for adding optional plugins to core is intentionally high. Plugins can be community-hosted and maintained; the project provides a community listing (https://docs.openarms.ai/plugins) with a review bar.

Memory is a special plugin slot where only one memory plugin can be active at a time, suggesting a deliberate single-source-of-truth design for long-term state.

### 4. MCP Integration via `mcporter` Bridge

OpenArms supports MCP (Model Context Protocol) through `mcporter` (https://github.com/steipete/mcporter). This bridge model keeps MCP integration flexible and decoupled from the core runtime:

- Add or change MCP servers without restarting the gateway
- Keep core tool/context surface lean
- Reduce MCP churn impact on core stability and security

The project explicitly prefers this bridge model over building first-class MCP runtime into core, reflecting a principled architectural choice to avoid coupling.

### 5. TypeScript for Orchestration

TypeScript was chosen because OpenArms is primarily an orchestration system: prompts, tools, protocols, and integrations. TypeScript is widely known, fast to iterate in, and easy to read, modify, and extend — making the project hackable by default.

### 6. What Won't Be Merged (Roadmap Guardrail)

The project explicitly documents what it won't merge for now, serving as a roadmap guardrail:

- New core skills (use ClawHub instead)
- Full-doc translation sets (deferred; plan AI-generated translations later)
- Commercial service integrations without clear fit to model-provider category
- Wrapper channels around already-supported channels without a capability/security gap
- First-class MCP runtime in core (when `mcporter` provides the integration path)
- Agent-hierarchy frameworks (manager-of-managers / nested planner trees) as default
- Heavy orchestration layers that duplicate existing agent and tool infrastructure

This list is not immutable — strong user demand and strong technical rationale can change it — but it prevents scope creep and ensures alignment with the core mission.

### 7. Evolutionary History

The project evolved through several names and shells: Warelay → Clawdbot → Moltbot → OpenArms. This suggests an iterative, research-driven development process where each iteration learned from the previous and evolved the design.

### 8. Multi-Platform Companion Apps as Future Priority

The future priorities list includes companion apps on macOS, iOS, Android, Windows, and Linux. This indicates a long-term vision of ubiquitous presence across devices, not just a CLI tool.

### 9. PR Process and Review Bar

The project enforces a disciplined PR process:

- One PR = one issue/topic. Do not bundle multiple unrelated fixes/features.
- PRs over ~5,000 changed lines are reviewed only in exceptional circumstances.
- Do not open large batches of tiny PRs at once; each PR has review cost.
- For very small related fixes, grouping into one focused PR is encouraged.

This reflects a mature, sustainability-focused development process.

### 10. Current vs. Next Priorities

The current focus is explicitly ordered: Security and safe defaults > Bug fixes and stability > Setup reliability and first-run UX. Next priorities (model provider support, channel support, performance, computer-use, ergonomics, companion apps) are clearly separated, suggesting the project is in an early but stable phase where foundational work must precede feature expansion.

## Deep Analysis

### The Security Posture in Context

OpenArms' security model assumes the operator is a trusted human who has chosen to install a powerful tool. The risk is not unauthorized access (like a server breach) but operator error (e.g., commanding the assistant to delete files). The project addresses this by:

1. **Strong defaults** — Safe behaviors are the default
2. **Explicit knobs** — High-power workflows require deliberate enabling
3. **Transparency** — Operators see what's happening (terminal-first)

This contrasts with models that assume a malicious actor is present (e.g., server sandboxing) or models that assume complete operator vigilance (e.g., "read the docs"). OpenArms' approach is pragmatic: it assumes operator goodwill but not perfect foresight.

### Plugin Architecture as System Boundary

The plugin system serves as a clear system boundary: the core provides orchestration, tooling, and protocol support, while plugins provide domain-specific capability (memory, skills, integrations). This separation has several benefits:

- **Isolation**: A buggy plugin doesn't crash the core
- **Versioning**: Plugins can evolve independently
- **Trust**: Operators can audit plugins separately from core
- **Maintenance**: The core team focuses on shared infrastructure

The `mcporter` MCP bridge follows the same principle: it isolates MCP server lifecycle from the core runtime.

### Orchestration Over Execution

OpenArms is described as "orchestration": prompts, tools, protocols, and integrations. This suggests the project doesn't aim to be a general-purpose programming language or execution engine but rather a coordinator that glues existing tools and models together. This is a common and pragmatic pattern for AI agents: the agent's intelligence comes from prompting and orchestration, not from writing code from scratch.

### Why Not Agent Hierarchies?

The project explicitly rejects agent-hierarchy frameworks (manager-of-managers / nested planner trees) as a default architecture. This likely reflects a tradeoff:

- **Complexity**: Hierarchical systems are hard to debug
- **Latency**: Multiple agent calls increase end-to-end latency
- **Token budget**: Hierarchies multiply token consumption
- **Control**: Operator visibility decreases with delegation depth

Instead, OpenArms seems to favor flat, transparent workflows where the operator understands what's happening at each step.

### The ClawHub Reference

The document mentions ClawHub (`clawhub.ai`) as the destination for new skills, not core. This suggests a curated marketplace or registry model for skills, similar to npm for packages. This is a scalable approach: the core team maintains the runtime, while the community contributes and maintains skills.

## Open Questions

- How does OpenArms handle authentication for multiple model providers? Is there a unified auth abstraction, or does each provider require its own configuration?
- What is the upgrade story? When a new version of OpenArms is released, how do operators migrate their configurations, plugins, and memory state?
- How does the plugin system handle version conflicts? If plugin A requires MCP version 1.0 and plugin B requires version 2.0, how does the system resolve this?
- What is the long-term plan for the memory plugin? The document mentions "converge on one recommended default path" — what does that path look like?
- Does OpenArms support offline or air-gapped operation? Given the emphasis on privacy, this seems like a relevant consideration.

## Relationships

- RELATES TO: [[model-context-engineering|Model — Context Engineering]] (orchestration of prompts, tools, protocols aligns with context engineering principles)
- RELATES TO: [[openfleet|OpenFleet]] (multi-platform, privacy-focused assistant; plugin architecture similar to fleet extension model)
- RELATES TO: [[model-skills-commands-hooks|Model — Skills, Commands, and Hooks]] (OpenArms uses skills as a plugin type; hooks system likely similar)
- RELATES TO: [[mcp-bridge-model|MCP Bridge Model]] (`mcporter` is the canonical example of the bridge model, not first-class runtime)
- RELATES TO: [[security-first-design|Security-First Design]] (deliberate tradeoff between capability and safety, strong defaults with explicit knobs)

## Backlinks

[[model-context-engineering|Model — Context Engineering]]
[[openfleet|OpenFleet]]
[[model-skills-commands-hooks|Model — Skills, Commands, and Hooks]]
[[MCP Bridge Model]]
[[Security-First Design]]
