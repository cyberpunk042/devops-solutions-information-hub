---
title: Ecosystem Integration Interfaces
aliases:
  - "Ecosystem Integration Interfaces"
type: epic
domain: backlog
status: draft
priority: P2
task_type: epic
current_stage: document
readiness: 15
stages_completed:
  - "document"
artifacts:
  - "wiki/domains/devops/four-project-ecosystem.md"
  - [[adoption-guide|Adoption Guide — How to Use This Wiki's Standards]]
confidence: high
created: 2026-04-09
updated: 2026-12-24
sources: []
tags: [ecosystem, integration, openfleet, openarms, aicp, export]
---

# Ecosystem Integration Interfaces

> [!warning] Membership update — 2026-12-24
> OpenArms was **deprecated** (operator directive 2026-12-21 — "an old idea no
> longer needed"; see [[openarms — Identity Profile]]). OpenArms must not be
> treated as a live integration target. The export-profile / methodology-transfer
> goals below that name OpenArms are retained verbatim as historical record, but
> are no longer actionable; live consumer candidates are OpenFleet, AICP, and
> devops-control-plane. Epic scope (readiness 15, stage `document`) needs human
> review before any re-scoping — no maturity promotion here.

## Summary

Make the wiki's knowledge and methodology consumable by each sister project through their preferred interface. OpenFleet needs LightRAG-compatible exports. AICP needs routing profiles. OpenArms needs the methodology.yaml model. devops-control-plane needs the immune system rules in a shareable format.

## Goals

- Export profiles for each project (openfleet, AICP, OpenArms, devops-control-plane)
- OpenArms methodology transfer (validated — they already adopted it)
- OpenFleet immune system rules as a shared YAML module
- Wiki MCP tools accessible from sister projects via mcporter
- LightRAG activation path when wiki reaches 200 pages

## Done When

- [ ] `tools/export.py openfleet` produces LightRAG-compatible output
- [ ] `tools/export.py openarms` produces methodology.yaml + agent-directive
- [ ] OpenFleet immune system rules extracted as standalone module
- [ ] At least 1 sister project consuming wiki knowledge via MCP or export
- [ ] Integration documented as wiki pages

### How This Connects — Navigate From Here

> [!abstract] From This Epic → Related Knowledge
>
> | Direction | Go To |
> |-----------|-------|
> | **Goldilocks** | [[project-self-identification-protocol|Project Self-Identification Protocol — The Goldilocks Framework]] |
> | **System map** | [[methodology-system-map|Methodology System Map]] |

## Relationships

- BUILDS ON: [[four-project-ecosystem|Four-Project Ecosystem]]
- ENABLES: OpenFleet, AICP, OpenArms, devops-control-plane
- RELATES TO: [[adoption-guide|Adoption Guide — How to Use This Wiki's Standards]]
- RELATES TO: [[wiki-first-with-lightrag-upgrade-path|Decision — Wiki-First with LightRAG Upgrade Path]]

## Backlinks

[[four-project-ecosystem|Four-Project Ecosystem]]
[[openfleet|OpenFleet]]
[[aicp|AICP]]
[[openarms|OpenArms]]
[[devops-control-plane|devops-control-plane]]
[[adoption-guide|Adoption Guide — How to Use This Wiki's Standards]]
[[wiki-first-with-lightrag-upgrade-path|Decision — Wiki-First with LightRAG Upgrade Path]]
