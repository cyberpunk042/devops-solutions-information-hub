---
title: "User Directive — MCP Cost Analysis"
type: note
domain: cross-domain
note_type: directive
status: synthesized
confidence: high
created: 2026-04-08
updated: 2026-12-11
sources:
  - id: raw-jontsaiopenclaw-command-center
    type: documentation
    url: https://github.com/jontsai/openclaw-command-center
    file: raw/articles/jontsaiopenclaw-command-center.md
    description: "Repository documentation — minimal (no README)"
    ingested: 2026-05-15
  - id: mcp-cost-youtube-D5bRTv6GhXk
    type: video
    url: https://www.youtube.com/watch?v=D5bRTv6GhXk
    description: "MCP vs Skills cost analysis — 12x cost, lower accuracy finding"
    ingested: 2026-04-08
  - id: mcp-cost-youtube-nN5R9DFYsXY
    type: video
    url: https://www.youtube.com/watch?v=nN5R9DFYsXY
    description: "Proof video part 1 — MCP cost demonstration"
    ingested: 2026-04-08
  - id: mcp-cost-youtube-NjOqPbUecC4
    type: video
    url: https://www.youtube.com/watch?v=NjOqPbUecC4
    description: "Proof video part 2 — MCP cost demonstration"
    ingested: 2026-04-08
  - id: youtube-fV17ZkPBlAc
    type: video
    url: https://www.youtube.com/watch?v=fV17ZkPBlAc
    description: "Unknown topic — candidate for ingestion"
    ingested: 2026-04-08
  - id: youtube-TX91PdBn_IA
    type: video
    url: https://www.youtube.com/watch?v=TX91PdBn_IA
    description: "Unknown topic — candidate for ingestion"
    ingested: 2026-04-08
tags:
  - directive
  - mcp
  - cost-analysis
  - cli-vs-mcp
  - skills
---

# User Directive — MCP Cost Analysis

> new sources with an intriging point about cli + skills vs mcp... I usually explore the 3 but I never though about the fact mcp was so costly... in his example we are talking 12X more cost with less accuracy thant skills + cli....
> https://www.youtube.com/watch?v=D5bRTv6GhXk
> he even says he has a proof video.
> So mcp would probably be better mostly for aggregated / group calls / operations. not that you can develop individual ones first but that you should probably not mindlessly add them to the agents config but only the relevants and the rest is via skills and cli somehow.
> here is the said video (first of two at least):
> https://www.youtube.com/watch?v=nN5R9DFYsXY
> that's the part 2: https://www.youtube.com/watch?v=NjOqPbUecC4&list=PLm7xfhMOszqy3BElDBeGJ9RQbutJiVmoK&index=2
>
> There is also a new concept of Design.md files that could be explored. as a broad topic to start injesting and exploring and retrieving informations
>
> There is also this one if we dont already have it:
> https://www.youtube.com/watch?v=fV17ZkPBlAc
>
> And this look interesting too:
> https://www.youtube.com/watch?v=TX91PdBn_IA
>
> also can you make things executable in sub-agents and everything doable with skills I guess ?

## Interpretation

### MCP Cost Discovery (12x more expensive, less accurate)
Key insight the user had NOT previously considered: MCP is not just less token-efficient — it's 12x more costly with LOWER accuracy than CLI+Skills. This dramatically strengthens the existing wiki lesson [[CLI Tools Beat MCP for Token Efficiency]] and the decision page [[MCP vs CLI for Tool Integration]].

MCP's best use case: aggregated/grouped operations, not individual tool calls. Don't add all MCP servers to agent config — only the relevant ones. The rest should be skills+CLI.

### New Sources to Ingest
- [[https://www.youtube.com/watch?v=D5bRTv6GhXk]] — MCP vs Skills cost analysis (12x finding)
- [[https://www.youtube.com/watch?v=nN5R9DFYsXY]] — Proof video part 1 (MCP cost demonstration)
- [[https://www.youtube.com/watch?v=NjOqPbUecC4]] — Proof video part 2
- [[https://www.youtube.com/watch?v=fV17ZkPBlAc]] — Unknown topic (check if already ingested)
- [[https://www.youtube.com/watch?v=TX91PdBn_IA]] — Unknown topic (looks interesting)

### Design.md Concept
New concept to explore: Design.md files as a pattern for project-level design documentation. Similar to CLAUDE.md but for design decisions and architecture. Broad topic — ingest and explore.

### Sub-agent Executability + Skills
User wants the evolution pipeline and other operations to be executable via sub-agents and exposed as skills. Make the system self-operating.

## Action Items

1. Update `wiki/decisions/02_validated/tools/mcp-vs-cli.md` to incorporate the 12x cost finding with evidence from the linked videos
2. Create `wiki/domains/cross-domain/design-md-pattern.md` page to explore the Design.md concept
3. Queue the five YouTube links in the backlog for future synthesis (videos D5bRTv6GhXk, nN5R9DFYsXY, NjOqPbUecC4, fV17ZkPBlAc, TX91PdBn_IA)
4. Log this directive in `MEMORY.md` for cross-session persistence under the cross-domain domain

## Relationships

- RELATES TO: [[cli-tools-beat-mcp-for-token-efficiency|CLI Tools Beat MCP for Token Efficiency]]
- RELATES TO: [[MCP vs CLI for Tool Integration]]
- RELATES TO: [[Design.md pattern]]

## Summary

Operator discovered MCP costs 12x more than CLI+Skills while delivering lower accuracy, shifting MCP use-cases to aggregated/group operations only. Created action items to update decision docs, explore Design.md pattern, and queue five YouTube sources for synthesis.

## Backlinks

[[cli-tools-beat-mcp-for-token-efficiency|CLI Tools Beat MCP for Token Efficiency]]
[[MCP vs CLI for Tool Integration]]
[[Design.md pattern]]
