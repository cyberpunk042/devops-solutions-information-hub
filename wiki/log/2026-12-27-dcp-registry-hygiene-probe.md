---
title: "Ground-truth probe 2026-12-27 (hub-evolve) — sister-projects.yaml devops-control-plane registry-hygiene resolution: remote is PUBLIC + ACTIVE on GitHub (pushed 2026-12-27T19:08Z), local clone absent from ai-workstation; annotation layered WITHOUT a deprecation status (retirement not operator-declared; deprecation remains operator-unclear, per the 2026-12-27 adapters probe)"
type: note
domain: log
status: synthesized
confidence: high
created: 2026-12-27
updated: 2026-12-27
authorship_note: "agent-authored evidence log by unattended evolution agent (lane 5 registry hygiene)"
sources:
  - id: probe-dcp-github-public-active-2026-12-27
    type: observation
    file: "GitHub API — https://api.github.com/repos/cyberpunk042/devops-control-plane (fetched 2026-12-27 ~19:08-19:10 UTC)"
    description: "GitHub API direct: devops-control-plane is public (private: false), NOT archived (archived: false), default branch main, created 2026-02-10, repo size ~12.6 MB, pushed_at 2026-12-27T19:08:17Z — i.e. pushed to within ~1 minute of this probe (likely CI or automation on the remote side; recorded as observed, not interpreted). Root contents include .agent/, CLAUDE.md, Makefile, devops_control_plane/, docs/, k8s/, manage.sh, project.yml, pyproject.toml — consistent with the profile's TUI/CLI/vault description. Unlike OpenArms (private repo, 404 without auth) and OpenFleet/AICP (absent everywhere), this remote resolves WITHOUT auth and shows recent activity."
  - id: probe-dcp-local-absent-2026-12-27
    type: observation
    file: "direct ls + find on ai-workstation, 2026-12-27"
    description: "~/devops-control-plane ABSENT (ls: No such file or directory); find /home/jfortin -maxdepth 2 -iname '*devops-control*' outside the hub returns nothing. Corroborates the 2026-12-26/27 probes (2026-12-26-three-lines-defense-live-carrier-probe.md, 2026-12-26-markdown-as-iac-live-companion-file-probe.md, 2026-12-27-adapters-never-raise-carrier-probe.md) that recorded the same absence. So: project alive upstream, no local checkout on this box — the registry's `auto_connect: false` (PENDING operator authorization) note is now the only live mechanism; local-backend tools can never resolve the path."
  - id: prior-question-adapters-probe-2026-12-27
    type: observation
    file: "wiki/log/2026-12-27-adapters-never-raise-carrier-probe.md"
    description: "This run's sibling hub-evolve run surfaced the operator question verbatim: 'sister-projects.yaml devops-control-plane entry lacks the status: deprecated annotation its absent siblings carry.' This probe answers the ground-truth half: the question was raised because openarms/openfleet/aicp carry status: deprecated while this entry does not. The new evidence shows WHY the asymmetry may be correct — this is the only absent sister whose remote is public, active, and not operator-declared. Deprecation status itself remains an operator decision (rule: no auto-promotion / no operator-words invention); this run adds the verified facts as a dated annotation and leaves the decision open."
tags: [probe, ground-truth, registry-hygiene, sister-projects, devops-control-plane, evolution-agent]
---

# Ground-truth probe 2026-12-27 — devops-control-plane registry hygiene

## Summary

Resolved the evidence half of the open question from the same-day adapters probe:
the `devops-control-plane` registry entry lacks a deprecation annotation, unlike
its absent siblings. Ground truth (GitHub API + direct host inspection,
2026-12-27 ~19:10 UTC):

| Fact | Value | Source |
|---|---|---|
| Local path `~/devops-control-plane` | ABSENT | direct ls + find |
| GitHub repo | PUBLIC, not archived, `main` | api.github.com/repos/cyberpunk042/devops-control-plane |
| `pushed_at` | 2026-12-27T19:08:17Z (~1 min before probe) | GitHub API |
| Created | 2026-02-10 | GitHub API |
| Root contents | matches profile (manage.sh TUI, devops_control_plane/, docs/, .agent/, CLAUDE.md) | GitHub contents API |
| Deprecation declared by operator? | NO — none found in directives, sibling entries, or repo | hub + API |

**Interpretation (evidence-bounded):** the asymmetry between this entry and
openarms/openfleet/aicp is grounded, not drift — those three are deprecated
(operator directive / ecosystem refresh) and/or unreachable; this one is an
actively pushed public repo that simply has no local checkout on ai-workstation.
The entry's `auto_connect: false # PENDING operator authorization` annotation is
the correct live state. **No status: deprecated was added** — that would fabricate
a retirement the operator never declared. Registry annotation (layered, dated)
added to `wiki/config/sister-projects.yaml`; the operator question is closed as
"unresolved by design — needs operator only if they want it retired."

Method: read-only probes, system python3, no venv, 2026-12-27.