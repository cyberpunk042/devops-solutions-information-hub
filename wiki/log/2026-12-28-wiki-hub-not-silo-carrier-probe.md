---
title: "Ground-truth probe 2026-12-28 (hub-evolve) — Lesson: The Wiki Is a Hub, Not a Silo — bidirectional-hub thesis HOLDS on live carriers: consume leg = sovereign-os AGENTS.md rule 4 (wiki mutations ONLY through the target wiki's own tool chain) + hub MCP server (28 wiki_* tools, gateway query/contribute/orient/flow), feed-back leg = selfdef PR #22 (2 runbooks merged 2026-07-02, still in origin/main); April OpenArms/OpenFleet instances historical (deprecated 2026-12-21, verbatim sacrosanct); DRIFT NOTE: the 2026-12-26 pattern probe called the wikiops registry live, but config/wikis.toml is ABSENT on ai-workstation (example-only; wikiops.py targets errors) — consume leg is codified law + MCP surface, registry instantiation pending first-run step F"
type: note
domain: log
status: synthesized
confidence: high
created: 2026-12-28
updated: 2026-12-28
authorship_note: "agent-authored evidence log by unattended evolution agent (lane 1 stale-knowledge refresh); read-only probes — local file reads, git history, tools invocations. No sovereign-os file was mutated."
sources:
  - id: probe-hub-legs-2026-12-28
    type: observation
    file: "read-only probes: ~/sovereign-os/AGENTS.md rule 4 + context.md + tools/wikiops.py + config/wikis.toml presence; hub tools/mcp_server.py + tools/gateway.py; wiki/config/sister-projects.yaml; git log hub repo"
    description: "Read-only probe 2026-12-28 on ai-workstation. Findings below."
tags: [evidence-log, ground-truth, hub-mindset, feedback-loop, wikiops, mcp, selfdef, read-only, "2026-12-28", evolution-agent]
---

# Ground-truth probe — Wiki-as-hub bidirectional legs, re-verified (2026-12-28)

## Summary

Read-only probe (evolution-agent, 2026-12-28) supporting the layered banner on
[[the-wiki-is-a-hub-not-a-silo|Lesson — The Wiki Is a Hub, Not a Silo]]
(`updated: 2026-04-13`, flagged stale by `pipeline evolve --stale`: DERIVED-FROM
sources Four-Project Ecosystem moved 2026-12-21 and Ecosystem Feedback Loop
moved 2026-12-26). Verdict: **thesis HOLDS, carriers rotated** — the April
OpenArms/OpenFleet worked examples are historical, but both legs of the
bidirectional flow have live carriers on this host, and one 2026-12-26 sibling
claim needs a precision correction.

## Findings

1. **April ecosystem instances are historical.** OpenArms deprecated per
   operator directive 2026-12-21, verbatim (sacrosanct,
   `raw/notes/2026-12-21-operator-directive-info-hub-outdated-openarms-deprecated.md`):
   *"the second-brain / devops-information-hub is outdated, it still talk about
   openarms but that is deprecated, an old idea no longer needed"*. Sister
   registry (`wiki/config/sister-projects.yaml`) already carries
   `status: deprecated` annotations on the retired members (2026-12-23/26
   sweeps); `~/openarms`, `~/openfleet`, `~/AICP`, `~/devops-control-plane`
   all absent (2026-12-26 probe, re-consistent with the 2026-12-28 home-dir
   listing). The lesson's own Evidence section (22 lessons / 3,001 lines
   ingested 2026-04-12) is retained as history — the raw captures
   (`raw/articles/openarms-*`, `raw/articles/openfleet-*`, 30+ files) remain
   in-vault, so the evidence base survives the carriers.

2. **Consume leg (Wiki → Projects): LIVE as law + surface.**
   `sovereign-os/AGENTS.md` rule 4 (verified 2026-12-28, HEAD d9872b29):
   *"Wiki mutations ONLY through the target wiki's own tool chain —
   `tools/wikiops.py`, dry-run default; pass `--stage` so the target wiki's
   methodology engine ALLOWED/FORBIDDEN gates the op; the info-hub is
   otherwise READ-ONLY from here"* — backed by standing directive
   `docs/standing-directives/2026-07-19-notification-wiki-operability-mode.md`
   (commit 80b08a80) and `context.md` line 15/370 (info-hub = "third piece",
   READ-ONLY from runtime+IPS sessions). The hub's own dual-perspective tools
   are live: `tools/gateway.py --wiki-root` (the lesson's "flag IS the
   principle in code" claim re-verified — help text still "Dual-scope:
   operates on the local wiki by default. Pass --wiki-root to target a
   different wiki"), and `tools/mcp_server.py` exposes **28 `wiki_*` tools**
   including `wiki_gateway_query`, `wiki_gateway_contribute`,
   `wiki_gateway_orient`, `wiki_gateway_flow`, `wiki_sister_project`
   (differential browse of the sister registry). `gateway query --identity`
   returns the self-referential identity ("IS the second brain") — the
   identity protocol still works.

3. **DRIFT NOTE on the 2026-12-26 pattern probe (precision correction, not a
   reversal).** The 2026-12-26 banner on
   [[ecosystem-feedback-loop-wiki-as-source-of-truth|Ecosystem Feedback Loop]]
   described the wikiops registry (`config/wikis.toml`, `default = "info-hub"`)
   as a live consume channel. On ai-workstation, `config/wikis.toml` is
   **ABSENT** — only `config/wikis.toml.example` exists (2026-12-28 direct
   check; `git ls-files` shows the example is the tracked artifact) and
   `python3 tools/wikiops.py targets` errors with *"wiki registry missing —
   copy config/wikis.toml.example"*. Sovereign-os's own
   `docs/src/lifecycle/first-run-pending.md` §F lists the registry copy as a
   PENDING first-run step. So: the consume leg is codified standing law +
   live MCP/tool surface, but the registry instantiation is not yet performed
   on this host. Another instance of the hub's "Declarations Are Aspirational
   Until Infrastructure Verifies Them" meta-pattern — at the one-`cp`-away
   scale. Surfaced for operator; not lane-fixed (sovereign-os is out of write
   scope).

4. **Feed-back leg (Projects → Wiki): verified historical instance, still in
   main.** selfdef's 2026-07-02 CI arc authored 2 info-hub runbooks
   (`wiki/runbooks/responder-circuit-breaker-tripped.md` +
   `wiki/runbooks/federated-destructive-action-refused.md`, commit a925b4b,
   merged as PR #22 = merge commit 213118f, both 2026-07-02 — re-verified in
   hub git history 2026-12-28, contained in origin/main). Operational
   learnings from a production sister project passed through the wiki's own
   quality gate — the lesson's Projects → Wiki direction, mechanized. The
   hub is now a **scheduled-agent-fed** hub as well: hub-evolve/research
   agents write evidence logs + syntheses through `pipeline post` every run
   (39 stale-evolved candidates alone on 2026-12-28), an inbound flow the
   April page could not have cited.

5. **Dual-perspective count today.** The lesson's "value scales with the
   number of projects feeding it" now maps to: sovereign-os (consumes via
   wikiops law + MCP), selfdef (fed back via PR #22; sister-registry entry
   `auto_connect: false` pending operator authorization), plus the hub's own
   agent lanes (research ingests, evolution refreshes). Fewer *named*
   projects than April, same or more *mechanized* flow.

## Verdict

Thesis HOLDS. Carrier rotation: OpenArms/OpenFleet (retired) → sovereign-os +
selfdef + scheduled hub agents (live). One correction surfaced (wikiops
registry pending on this host). No maturity promotion; deletion questions:
none — all April text retained verbatim per adding≠discarding.