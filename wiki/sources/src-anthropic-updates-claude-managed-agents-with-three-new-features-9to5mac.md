---
title: "Anthropic updates Claude Managed Agents with three new features"
type: source-synthesis
domain: ai-agents
status: synthesized
confidence: high
maturity: seed
layer: 1
created: 2026-12-06
updated: 2026-12-06
sources:
  - id: anthropic-updates-claude-managed-agents-with-three-new-features-9to5mac
    type: article
    url: "https://9to5mac.com/2026/05/07/anthropic-updates-claude-managed-agents-with-three-new-features/"
    file: raw/articles/anthropic-updates-claude-managed-agents-with-three-new-features-9to5mac.md
    description: "Anthropic updates Claude Managed Agents with three new features: dreaming, outcomes, and multiagent orchestration. Dreaming extends memory by reviewing past sessions; outcomes enable rubric-driven execution; multiagent orchestration allows lead agents to delegate to specialist subagents."
    author: Zac Hall
    published: 2026-05-07
    ingested: 2026-05-15
tags:
  - anthropic
  - claude
  - managed-agents
  - dreaming
  - outcomes
  - multiagent-orchestration
  - memory-systems
  - ai-infrastructure
---

# Synthesis — Anthropic Claude Managed Agents — Three New Features

## Summary

[[wikilink:Anthropic]] expanded [[wikilink:Claude Managed Agents]] in May 2026 with three capabilities that address core autonomous-agent challenges: self-improvement, outcome-driven execution, and coordinated multi-agent workflows. These features build on the Managed Agents platform launched the previous month and are already in production use at companies like [[wikilink:Netflix]].

## Key Insights

1. **Dreaming: Self-Improving Memory System** — Dreaming is a scheduled process that reviews agent sessions and memory stores to extract patterns and curate improved memories. It works in tandem with memory: memory captures learnings during each session; dreaming refines those learnings between sessions by pulling shared insights across agents. Users can configure automatic updates or human review before changes land.

2. **Outcomes: Rubric-Driven Execution** — Outcomes lets users define a rubric describing what success looks like; the agent works toward that goal while a separate grader evaluates output in its own context window, free from the agent's reasoning. When output doesn't meet criteria, the grader pinpoints what needs changing and the agent takes another pass automatically. Users can also trigger webhook notifications when an outcome completes.

3. **Multiagent Orchestration** — Multiagent orchestration allows a lead agent to break a job into pieces and delegate each to a specialist agent with its own model, prompt, and tools. For example, a lead agent investigating an incident can deploy subagents to scan deploy history, error logs, metrics, and support tickets in parallel on a shared filesystem. Each specialist contributes to the lead agent's context, and the lead can check back in mid-workflow because events are persistent and every agent remembers its actions.

4. **Enterprise Adoption** — [[wikilink:Netflix]] is already using multiagent orchestration for its platform team, demonstrating real-world applicability for complex operational workflows.

> [!info] Source Reference
> | Attribute | Value |
> |-----------|-------|
> | Source | Anthropic updates Claude Managed Agents with three new features - 9to5Mac |
> | Type | article |
> | URL | https://9to5mac.com/2026/05/07/anthropic-updates-claude-managed-agents-with-three-new-features/ |
> | Published | 2026-05-07 |
> | Author | Zac Hall |
> | Ingested | 2026-05-15 |

## See Also

- [[wikilink:Anthropic]] — other Claude updates
- [[wikilink:AI Agents]] — agent patterns and architectures
- [[wikilink:Memory Systems]] — memory design in autonomous agents

## Relationships

- [[wikilink:Anthropic]]
- [[wikilink:Claude Managed Agents]]
- [[wikilink:Memory Systems]]
- [[wikilink:Multiagent Orchestration]]
- [[wikilink:Netflix]]

---

**Source:** [9to5Mac - Anthropic updates Claude Managed Agents with three new features](https://9to5mac.com/2026/05/07/anthropic-updates-claude-managed-agents-with-three-new-features/)  
**Ingested:** 2026-05-15  
**Author:** Zac Hall
