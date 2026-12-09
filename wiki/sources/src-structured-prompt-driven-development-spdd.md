---
title: "Structured-Prompt-Driven Development (SPDD)"
aliases:
  - "SPDD"
  - "Structured Prompt-Driven Development"
type: source-synthesis
domain: ai-agents
subdomain: development-methodologies
status: synthesized
confidence: high
maturity: seed
priority: P3
created: 2026-12-07
updated: 2026-12-07
last_reviewed: 2026-12-07
sources:
  - id: spdd-2026
    type: article
    url: https://martinfowler.com/articles/structured-prompt-driven/
    author: Wei Zhang, Jessie Jie Xia
    published: 2026-04-28
    ingested: 2026-05-04
    file: raw/articles/structured-prompt-driven-development-spdd.md
    description: "Thoughtworks internal IT article introducing Structured Prompt-Driven Development"
tags: [structured-prompt-driven-development, spdd, ai-assisted-development, prompt-engineering, workflow, governance,Thoughtworks]
---

# Structured-Prompt-Driven Development (SPDD)

Source: https://martinfowler.com/articles/structured-prompt-driven/

---

## Summary

Structured-Prompt-Driven Development (SPDD) is an engineering method developed by Thoughtworks' internal IT organization that treats prompts as first-class delivery artifacts. Instead of relying on ad hoc LLM chats, SPDD turns prompts into governed, reusable, versioned team assets that evolve alongside the code.

### Core Goal

Turn AI assistance from personal efficiency into an organization-level capability that scales without trading away quality.

---

## The REASONS Canvas

A seven-part structure that guides a prompt from intent → design → execution → governance:

| Dimension | Content |
|-----------|---------|
| **R** (Requirements) | What problem are we solving, and what is DoD? |
| **E** (Entities) | Domain entities and relationships |
| **A** (Approach) | The strategy of how we'll meet the requirements |
| **S** (Structure) | Where the change fits in the system; components and dependencies |
| **O** (Operations) | Concrete, testable implementation steps |
| **N** (Norms) | Cross-cutting engineering norms (naming, observability, defensive coding, etc.) |
| **S** (Safeguards) | Non-negotiable boundaries (invariants, performance limits, security rules, etc.) |

The canvas aligns intent and boundaries before code is generated, moving uncertainty to the left.

---

## The SPDD Workflow

The workflow brings prompts into the same discipline as code: commit history, review, and quality gates. Enforces a simple but powerful rule: **When reality diverges, fix the prompt first — then update the code.**

| Command | Type | Purpose |
|---------|------|---------|
| `/spdd-story` | Optional | Breaks large requirements into independent, deliverable user stories |
| `/spdd-analysis` | Core | Extracts domain keywords, scans code, produces strategic analysis |
| `/spdd-reasons-canvas` | Core | Generates the full REASONS Canvas (executable blueprint) |
| `/spdd-generate` | Core | Reads Canvas and generates code task by task |
| `/spdd-api-test` | Optional | Generates cURL-based API test script |
| `/spdd-prompt-update` | Core | Incrementally updates the Canvas when requirements change |
| `/spdd-sync` | Core | Synchronizes code-side changes back into the Canvas |

---

## Three Core Skills

1. **Abstraction first** — design before you generate; avoid rushing into implementation details
2. **Alignment** — lock "what we will do / what we won't do" explicit before writing code
3. **Iterative Review** — turn output into a controlled loop, not a one-shot draft

---

## Where SPDD Fits

| Rating | Scenario | Notes |
|--------|----------|-------|
| ⭐⭐⭐⭐⭐ | Scaled, standardized delivery | High-repeat business logic needing long-term maintainability |
| ⭐⭐⭐⭐⭐ | High compliance and hard constraints | Environments requiring regulations, security, strict architecture |
| ⭐⭐⭐⭐ | Team collaboration and auditability | Multi-person delivery where changes must be traceable |
| ⭐⭐⭐⭐ | Cross-cutting consistency work | Complex refactors needing synchronization across microservices |
| ⭐⭐⭐ | Firefighting hotfixes | "Stop the bleeding" fixes where speed matters more than discipline |
| ⭐⭐⭐ | Exploratory spikes | Validating ideas quickly rather than shipping production quality |
| ⭐⭐ | One-off scripts | Temporary scripts where SPDD overhead is too high |
| ⭐ | Context black holes | Poorly defined domains with unclear business rules |
| ⭐ | Creative/visual work | Tasks driven by aesthetics rather than logic |

---

## Key Benefits

| Benefit | Impact |
|---------|--------|
| **Determinism** | High — encode logic in precise spec, reduce hallucination |
| **Traceability** | High — every change traceable back to structured prompt |
| **Faster reviews** | Short-term — code arrives closer to team standards |
| **Explainability** | Medium-High — intent visible at natural-language level |
| **Safer evolution** | Long-term — well-defined boundaries enable targeted changes |

---

## Trade-offs

| Area | Barrier | Nature |
|------|---------|--------|
| Mindset shift | High | Ongoing training required |
| Senior expertise | Medium-High | Per-feature engineer time |
| Automation tooling | Medium | Infrastructure setup needed |

---

## Project Links

- **Article:** https://martinfowler.com/articles/structured-prompt-driven/
- **Tooling:** `openspdd` command-line tool

---

## Key Insights

1. **Prompt-as-artifact** — Structured prompts become maintained, versioned assets, not one-off chat logs
2. **Intent-implementation sync** — Changes on either side reflect back, so intent and implementation do not drift apart
3. **Repeatable team control** — Consistent way for teams to govern AI output and carry decisions forward
4. **Closed-loop delivery** — Requirements → abstraction → execution → validation → release becomes a loop where feedback flows both within iterations and across them
5. **Compounding expertise** — Domain knowledge and design decisions accumulate in prompts, reducing variability and building team capability over time

---

## Relationships

- RELATES TO: [[spec-driven-development|spec-driven-development]]
- RELATES TO: [[devops-control-plane-docs-architecture|DevOps Control Plane Documentation]]
- RELATES TO: [[devops-control-plane-readme|DevOps Control Plane README]]
- RELATES TO: [[devops-control-plane-claude|DevOps Control Plane Claude]]

---

## Backlinks

[[spec-driven-development|spec-driven-development]]
[[DevOps Control Plane Documentation]]
[[DevOps Control Plane README]]
[[DevOps Control Plane Claude]]
