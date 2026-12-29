---
title: "Evidence Log — The Agent Must Practice What It Documents — Carrier Probe (2026-12-29)"
aliases:
  - "Practice What It Documents Carrier Probe"
type: note
domain: log
status: synthesized
confidence: high
created: 2026-12-29
updated: 2026-12-29
sources:
  - id: pipeline-evolve-stale
    type: tool
    file: tools/pipeline.py
    title: "pipeline evolve --stale (lesson flagged: sources Methodology Framework updated 2026-12-22 + Stage-Gate Methodology updated 2026-12-22; lesson still updated 2026-04-13)"
  - id: methodology-framework-page
    type: wiki
    file: wiki/domains/cross-domain/methodology-framework/methodology-framework.md
    title: "DERIVED-FROM source page (updated 2026-12-22, carries OpenArms-deprecation provenance banner)"
  - id: stage-gate-page
    type: wiki
    file: wiki/domains/devops/stage-gate-methodology.md
    title: "DERIVED-FROM source page (updated 2026-12-22, same provenance banner)"
  - id: claude-md-template
    type: file
    file: scripts/claude-code-env/templates/CLAUDE.md
    title: "This hub's GENERATED operator-template CLAUDE.md (180 lines) — operational carrier of methodology rules"
  - id: sfif-charter
    type: file
    file: ~/sovereign-os/docs/sdd/000-charter.md
    title: "External carrier: sovereign-os charter 'every stage specified before built (SDD) and tested before run on real hardware (TDD)' (HEAD d9872b29, read-only)"
  - id: claude-md-structural-patterns-probe
    type: wiki
    file: wiki/log/2026-12-29-claude-md-structural-patterns-carrier-probe.md
    title: "Sibling probe (2026-12-29) — the harness re-assertion mechanism verified live"
tags: [evidence, probe, methodology, self-enforcement, claude-md, carrier-status, read-only, 2026-12-29, evolution-agent]
---

# Evidence Log — The Agent Must Practice What It Documents — Carrier Probe (2026-12-29)

## Summary

Read-only probe backing the 2026-12-29 layered carrier-status banner on
`wiki/lessons/03_validated/methodology-process/the-agent-must-practice-what-it-documents.md`.
Flagged by `python3 -m tools.pipeline evolve --stale` (DERIVED-FROM sources
moved: Methodology Framework 2026-12-22, Stage-Gate Methodology 2026-12-22;
lesson frozen at `updated: 2026-04-13`).

## Probes and findings (all read-only, 2026-12-29)

1. **Thesis status: HOLDS — and the fix it demanded is now the mechanism.**
   The April incident (agent documented stage gates it then skipped) was
   fixed by propagating rules upward into operational instructions. Verified
   live carrier: this hub's own GENERATED
   `scripts/claude-code-env/templates/CLAUDE.md` (180 lines) carries the
   methodology as OPERATIONAL rules, not documentation — an "SDD + TDD as
   standing methodology" section with a hard rule table ("Spec before code
   … No speculative implementation", "Tests before implementation", "Layer 0
   = operator words verbatim … logged verbatim to `raw/notes/` BEFORE
   acting. Sacrosanct."). The exact knowledge-flow-upward hierarchy the
   lesson's Insight table prescribes (tribal → documented → operational).
2. **The re-assertion mechanism works — rules survive compaction and restart.**
   Per the sibling probe
   [[2026-12-29-claude-md-structural-patterns-carrier-probe|CLAUDE.md
   Structural Patterns Carrier Probe]], the template is idempotently
   re-applied by `~/.claude/env-bootstrap/apply.sh` at every SessionStart
   hook and re-injected post-compaction by
   `~/.claude/post-compact-reorient.sh`. A documented rule that is
   mechanically re-loaded into every session is the structural end-state the
   lesson argued for: enforcement by harness, not by agent discipline.
3. **External carrier: sovereign-os charter.** At HEAD d9872b29,
   `docs/sdd/000-charter.md` states the mission pipeline covers "every stage
   **specified before built** (SDD) and **tested before run on real hardware**
   (TDD)" — a project whose own operating constitution encodes the same
   practice-what-it-documents discipline; the sovereign-os AGENTS.md additionally
   routes methodology-respect questions to verbatim standing directives.
4. **Host caveat (surfaced, not lane-fixed):** `~/.claude/env-bootstrap/` is
   ABSENT on this host at probe time — the apply.sh mirror the template
   describes has not been (re)installed here. The carrier is the template +
   harness design (generated artifact, verified in-repo), not a live mirror on
   THIS box. Flagged for the operator; installing the mirror is outside the
   wiki lane.
5. **Historical caveat carried forward.** Both DERIVED-FROM sources carry
   OpenArms-deprecation provenance banners (2026-12-22) per sacrosanct
   operator directive 2026-12-21 (verbatim: *"it still talk about openarms
   but that is deprecated, an old idea no longer needed"*). This lesson's
   April evidence quotes the operator directive about following its own rules
   — retained verbatim as historical citation; the lesson itself is undeprecated.
6. **No maturity promotion** (write-lane rule); promotion stays with human review.

## Verdict

Thesis holds; the April fix (propagate rules upward) is verified as live
structure — this hub's generated CLAUDE.md template + re-assertion hooks
operationalize the methodology, and sovereign-os's charter encodes it
externally. Banner layered on the lesson page with updated/last_reviewed
stamped 2026-12-29. Adding ≠ discarding; no content deleted.
