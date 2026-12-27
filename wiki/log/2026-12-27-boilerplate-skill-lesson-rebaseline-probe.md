---
title: "Evidence log — Boilerplate-skill lesson rebaseline probe (GitHub API, 2026-12-27)"
type: note
domain: log
status: synthesized
confidence: high
created: 2026-12-27
updated: 2026-12-27
sources: []
tags: [probe, evidence-log, skills-audit, rebaseline, aicp, devops-expert-local-ai]
---

# Evidence log — Boilerplate-skill lesson rebaseline probe (2026-12-27)

## Summary

Rebaseline check of the hub's stalest evolved lesson ("47% of AICP's 78 skills
are boilerplate", last updated 2026-04-22) against the live upstream repo
`cyberpunk042/devops-expert-local-ai` (local carrier absent from ai-workstation).
Verdict: the audit was **discharged upstream 2026-04-27** — 0/84 skills carry the
boilerplate block now (was 37/78), 69/84 have the gold-standard structure. The
lesson page got a dated rebaseline banner; diagnosis and method remain valid.

Context: hub-evolve run, top stale evolved page per `pipeline evolve --stale` —
`[lesson] Boilerplate skill anti-pattern at scale: 47% of AICP's 78 skills are
identical instruction dumps` (updated 2026-04-22). Its carrier project
(`/home/jfortin/devops-expert-local-ai`, "AICP") is absent from ai-workstation,
same pattern as the 2026-12-26/27 sibling probes (openarms/AICP/fleet all
confirmed absent locally). Search-before-hedging rule applied: the lesson's
claims were checked against the **upstream remote** instead of hedging on
local absence.

## Method (read-only)

- GitHub API `repos/cyberpunk042/devops-expert-local-ai`: PUBLIC, not archived,
  `pushed_at 2026-05-19T04:52:01Z`, default branch `main`. (HTTP 200 on
  github.com, probed 2026-12-27 ~19:0x UTC.)
- `main` tarball fetched to /tmp and audited with grep (system python3 host, no
  venv; no local clone created).

## Findings

1. **Skill count moved 78 → 84.** The 6 additions are the `aicp-*` namespace
   (aicp-lora, aicp-model-mgmt, aicp-ops-dlq, aicp-ops-metrics, aicp-ops-runtime,
   aicp-ops-tasks) — matching the upstream audit doc's own note ("78 skills inventory
   at audit time; 84 at discharge (6 AICP-namespace skills authored fresh during
   MCP Phase 2a)").
2. **The 47% boilerplate figure is fully resolved upstream.** Grep for the exact
   boilerplate Process block (`1. Read the project context: architecture, current
   state, relevant code`) returns **0/84** (was 37/78). Structural headings:
   **69/84** carry `## Trigger phrases`, `## Operations`, and `## Gotchas`
   (was 0/78 on all five elements). Quality bars now exist per-operation inside
   `## Operations` as bold `**Quality bar (Operation N done when)**:` lines —
   which is why a `^## Quality` heading grep shows 0; the elements are present,
   restructured. Example: `config-deploy/SKILL.md` has Trigger phrases,
   Operations (with per-op quality bars), Gotchas, Reference exemplars, Domain
   context, Related skills — the gold-standard pattern the audit demanded.
3. **The upstream audit decision doc (`wiki/decisions/00_inbox/skills-audit-2026-04-17.md`)
   is marked `status: discharged`, `discharged: 2026-04-27`**, with discharge
   artifacts present in-repo (`docs/HANDOFF-SKILLS-PHASE-2-2026-04-27.md`,
   `docs/retros/RETRO-post-anthropic-2026-04-27.md`). Its discharge banner states:
   the 4-phase rewrite completed; two lessons were contributed back to the brain
   (`sunk-cost-in-technical-paths-prefer-root-switching`,
   `audit-numbers-age-fast-rebaseline-before-execute`).
4. **The hub already holds the rebaseline lesson** at
   `wiki/lessons/01_drafts/audit-numbers-age-fast-rebaseline-before-execute.md`
   (contributed 2026-04-27, updated 2026-05-09) — but the parent 47% lesson page
   was never stamped with the discharge outcome, so it still reads as an open
   anti-pattern finding.

## Verdict

The 47% lesson's **diagnosis and method remain valid** (the audit was correct at
T, the grep heuristic works, the anti-pattern is real where it occurs), but its
**"current state" framing is 8 months stale**: the specific AICP instance was
fully rewritten and the audit discharged on 2026-04-27, eight months before this
probe. This is itself a live instance of the hub's own
[[audit-numbers-age-fast-rebaseline-before-execute|Audit-numbers-age-fast]]
lesson — the numbers aged exactly as that lesson predicts.

Layered a dated banner on the lesson page (adding≠discarding; no maturity
promotion — that stays with human review). No content deleted.