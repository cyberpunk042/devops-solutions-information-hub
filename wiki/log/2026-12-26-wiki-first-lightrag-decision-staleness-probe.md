---
title: Ground-truth probe — wiki-first-with-lightrag-upgrade-path decision page staleness (2026-12-26)
type: note
domain: log
status: synthesized
confidence: high
created: 2026-12-26
updated: 2026-12-26
sources:
  - id: hub-manifest-probe-2026-12-26
    type: observation
    file: wiki/manifest.json
    description: "Read-only probe 2026-12-26/27: manifest stats (1,372 pages), pgrep lightrag (none), ss -ltn :9621 (nothing listening), ls ~/OpenFleet ~/openfleet (absent), tools/mcp_server.py tool listing, sovereign-os AGENTS.md rule 4 / config/wikis.toml consumer check. Nothing mutated."
tags: [ground-truth, lightrag, knowledge-systems, evolution-agent, probe, decision-staleness]
---

# Ground-truth probe — wiki-first-with-lightrag-upgrade-path decision page staleness (2026-12-26)

## Summary

Read-only probe establishing that the Wiki-First-with-LightRAG-upgrade-path decision's activation triggers (175 pages, 50-page domain indexes) were crossed ~8x over and never taken, no LightRAG runs anywhere on ai-workstation, and the hub instead operates a native structured-navigation query layer (MCP server + wikiops) — evidence for the layered 2026-12-26 staleness banner on the decision page.

Evidence log for the hub-evolve lane-1 refresh of
`wiki/decisions/02_validated/knowledge/wiki-first-with-lightrag-upgrade-path.md`
(decision page frozen 2026-04-13; still the top non-metadata-only stale evolved page
flagged by `python3 -m tools.evolve stale --analyze` this run). Read-only probes; no
mutation outside the hub vault.

## Probe 1 — hub scale vs the decision's own activation triggers (2026-12-27 ~00:3x UTC)

- `wiki/manifest.json`: `stats.pages = 1,372`.
- Decision's activation trigger #1: "Total wiki pages exceeds 175" — crossed ~7.8x over.
- Decision's trigger #2: "any domain has more than 50 pages in its `_index.md`" — crossed
  (e.g. `wiki/domains/cross-domain/` alone carries 45 pages + sub-dirs; knowledge-systems
  23; ai-agents 20+).
- Trigger #3 (queries needing 5+ domain indexes) is situational; the first two are
  sufficient — by the decision's own criteria the hub sits deep in activation territory.
- Activation status: **none**. LightRAG was never deployed here:
  - `pgrep -af lightrag` → no server process.
  - `ss -ltn | grep 9621` → nothing listening (OpenFleet's LightRAG port).
  - The OpenFleet LightRAG production instance the decision cited as shared-backend
    candidate does not exist on this box (see Probe 2).

## Probe 2 — LightRAG / OpenFleet absence (re-confirmed)

- `ls ~/OpenFleet ~/openfleet` → both "No such file or directory".
- Consistent with the 2026-12-25/26 probes recorded on `[[llm-wiki-vs-rag]]` (1,346-page
  banner, commit 518969c) and the ecosystem sweeps (operator directive 2026-12-21,
  verbatim, sacrosanct: *"it still talk about openarms but that is deprecated, an old
  idea no longer needed"*).

## Probe 3 — what the hub actually runs as the query layer (read-only)

- `tools/mcp_server.py` (FastMCP, stdio) exposes ~20+ wiki_* tools
  (wiki_status/search/read_page/list_pages/post/fetch/scan_project/gaps/crossref/sync/
  gateway_query/gateway_template/gateway_contribute/backlog/log/distill/checkin/…).
- sovereign-os consumes the hub via `tools/wikiops.py` + `config/wikis.toml`
  (default target info-hub), dry-run default, stage gates
  (sovereign-os AGENTS.md rule 4, standing directive 2026-07-19).
- Net architectural fact: the hub already operates a **structured-navigation + typed-edge
  traversal query layer** (manifest.json inventory, hierarchical `_index.md`, relationship
  edges, gateway search) — functionally the graph-traversal leg the decision reserved for
  LightRAG, implemented natively. No vector/embedding infrastructure exists or was needed.

## Verdict carried into the page

The decision's *direction* (wiki-first, no premature RAG infrastructure) is vindicated by
the live carrier — the hub runs at 1,372 pages with zero RAG stack and no observed
navigation failure. But its *mechanism* (activate LightRAG via kb_sync.py at 175 pages)
is a dead letter twice over: the trigger fired ~8x ago and was never taken, and the
mechanism's only production reference (OpenFleet port 9621) is off this box. Layered
2026-12-26 banner added; historical text retained verbatim (adding ≠ discarding);
activation/reversal stays with operator review — this lane does not reverse decisions.