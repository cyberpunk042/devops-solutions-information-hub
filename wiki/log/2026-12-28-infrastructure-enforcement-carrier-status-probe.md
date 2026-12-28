---
title: "Ground-truth probe 2026-12-28 (hub-evolve) — Lesson: Infrastructure Enforcement Proves Instructions Fail — remote-carrier correction: OpenArms GitHub 404 (deleted/private) but OpenFleet's GitHub repo is PUBLIC and resolvable (last push 2026-04-22, not archived) — the MCP stage-gating (tools_blocked) and per-role hook enforcement are re-verifiable from raw.githubusercontent.com, not gone; local absence of ~/openfleet stands (sibling probes); lesson thesis itself carried today by the hub's own live PreToolUse handler set"
type: note
domain: log
status: synthesized
confidence: high
created: 2026-12-28
updated: 2026-12-28
authorship_note: "agent-authored evidence log by unattended evolution agent (lane 1 stale-knowledge refresh); read-only probes — GitHub REST/raw API against cyberpunk042/openfleet, filesystem ls, hub settings.json read. No mutation."
sources:
  - id: probe-openfleet-github-2026-12-28
    type: observation
    file: "https://api.github.com/repos/cyberpunk042/openfleet (read-only)"
    description: "GitHub API 2026-12-28 ~02:4x UTC: cyberpunk042/openfleet is PUBLIC (private: false), archived: false, default branch main, created 2026-03-26, pushed_at 2026-04-22T22:25:21Z — dormant since April, NOT deleted. Recent commits: WSL→Ubuntu migration guide (2026-04-22), tier-rendering rationale, validation-matrix templates. Root tree includes config/ (agent-hooks.yaml, methodology.yaml, fleet.yaml, tier-profiles.yaml, skill-assignments.yaml, …), agents/, gateway/, fleet/, scripts/, wiki/. CONTRAST: cyberpunk042/openarms returns 404 (Not Found) — deleted or made private; sibling probes' 'GitHub 404' claim was only ever verified for openarms in some cases and extended to openfleet by analogy in others (e.g. wiki/log/2026-12-28-harness-ownership-convergence-carrier-probe.md frontmatter). This probe corrects the record: the openfleet 404 claim is FALSE at the remote level."
  - id: probe-openfleet-enforcement-remote-2026-12-28
    type: observation
    file: "https://raw.githubusercontent.com/cyberpunk042/openfleet/main/config/agent-hooks.yaml + config/methodology.yaml (read-only)"
    description: "Remote fetch 2026-12-28: the two enforcement artifacts this wiki's pattern page cites are LIVE and verifiable upstream. (1) config/methodology.yaml carries per-stage `tools_blocked` lists (CONVERSATION blocks fleet_commit/fleet_task_complete/fleet_task_accept; ANALYSIS + INVESTIGATION block fleet_task_complete) with the header comment 'The MCP server enforces this — blocked tools return an error' — exactly the MCP tool-blocking enforcement tier the Enforcement Hook Patterns page documents as Level 5. (2) config/agent-hooks.yaml carries the per-role hook config: defaults PreToolUse conventional-commit-format enforcement on fleet_commit (regex ^(feat|fix|refactor|test|docs|chore|ci|style|perf)\\(.+\\): .+ \\[task:[a-f0-9]{8}\\]$, exit 2 = block) and completion-without-progress-trail check on fleet_task_complete reading .fleet-trail.log; header documents the security-guidance (9 PreToolUse patterns) / safety-net (destructive-command detection) plugins. The April 'declarative YAML enforcement, not shell scripts' design claim is confirmed against the artifact, not just the April scan notes."
  - id: probe-openarms-404-2026-12-28
    type: observation
    file: "https://api.github.com/repos/cyberpunk042/openarms (read-only)"
    description: "GitHub API 2026-12-28: openarms → 'Not Found'. Consistent with all sibling probes (deprecated per operator directive 2026-12-21, sacrosanct). Note the ambiguity retained: 404 cannot distinguish deleted from made-private; hub doctrine already treats it as retired-ecosystem history."
  - id: probe-local-absence-2026-12-28
    type: observation
    file: "ls ~/OpenArms ~/openarms ~/openfleet (read-only, ai-workstation)"
    description: "All three paths absent 2026-12-28 — local absence of the OpenFleet checkout stands. The correction is remote-only: the repo exists on GitHub."
  - id: probe-hub-hooks-live-2026-12-28
    type: observation
    file: ".claude/settings.json + .claude/hooks/ (read-only)"
    description: "The lesson's thesis carrier, restated for this page: the hub's own live enforcement surface is 3 PreToolUse handlers (Bash truncation guard, WebFetch corpus guard, Write/Edit blockers) + SessionStart/PostCompact/Stop lifecycle hooks wired in .claude/settings.json (6 events, 8 handler files). Scope check: the hub handlers enforce OUTPUT HYGIENE and source scope — NOT stage boundaries or git ownership. So the lesson's specific measured claim (stage-boundary 75%→0% via pre-bash git-blocking) has NO live in-hub carrier; its live carriers are (a) the upstream OpenFleet config (remote, dormant) and (b) sovereign-os daemon-side control (read-only tool catalog, SDD-712 agentic path — sibling probe 2026-12-28-harness-ownership-convergence). The hierarchy claim (instructions are soft, infrastructure is hard) is mechanism-level and carrier-agnostic; the percentages remain April OpenArms history."
tags: [evidence-log, ground-truth, openfleet, openarms, enforcement, infrastructure, github-verification, correction, read-only, "2026-12-28", evolution-agent]
---

# Ground-truth probe — Infrastructure Enforcement: carrier status correction (2026-12-28)

## Summary

Read-only probe (evolution-agent, 2026-12-28 ~02:4x UTC) supporting the layered
banner on `wiki/lessons/03_validated/enforcement-compliance/infrastructure-enforcement-proves-instructions-fail.md`
(updated 2026-04-12; DERIVED-FROM source 'Enforcement Hook Patterns' moved
2026-12-22). Method: GitHub REST + raw.githubusercontent.com fetches, `ls`, and
hub `.claude/settings.json` read. No mutation. System python3, no venv.

## Findings

1. **Record correction — OpenFleet's GitHub repo is PUBLIC and resolvable.**
   `api.github.com/repos/cyberpunk042/openfleet` returns the full repo object:
   public, not archived, default branch main, created 2026-03-26,
   pushed_at 2026-04-22T22:25:21Z (dormant ~8 months, alive). Some sibling
   probe logs generalized "GitHub 404" from openarms to openfleet; that
   generalization is wrong at the remote level. Local absence
   (`~/OpenFleet`, `~/openfleet`, `~/openarms` all absent — re-verified) is
   unaffected.

2. **OpenArms 404 stands.** `api.github.com/repos/cyberpunk042/openarms` →
   Not Found (deleted or private — indistinguishable; treated as retired
   ecosystem history per the sacrosanct 2026-12-21 operator directive).

3. **The lesson's cited enforcement artifacts are re-verifiable upstream.**
   Fetched from raw.githubusercontent.com/cyberpunk042/openfleet/main:
   - `config/methodology.yaml` — per-stage `tools_blocked` lists with
     "The MCP server enforces this — blocked tools return an error". This is
     the Level-5 MCP tool-blocking tier, confirmed against the artifact.
   - `config/agent-hooks.yaml` — per-role PreToolUse hooks: conventional-commit
     format enforcement on `fleet_commit` (exit 2 blocks), completion-without-
     progress-trail check on `fleet_task_complete` reading `.fleet-trail.log`;
     security-guidance (9 patterns) and safety-net (destructive-command
     detection) plugins documented in the header. Matches the pattern page's
     OpenFleet instance row.

4. **What carries the lesson TODAY on this box.** The hub's live hooks enforce
   output hygiene + source scope, NOT stage boundaries or git ownership — so the
   measured 75%→0% stage-boundary claim keeps its April OpenArms provenance and
   gains a dormant-but-intact upstream carrier (openfleet config). The live
   mechanism-level carrier of "instructions are soft, infrastructure is hard" is
   the hub's own handler set (3 PreToolUse + lifecycle hooks, all wired in
   `.claude/settings.json`) plus sovereign-os daemon-side control (read-only
   agentic tool catalog; see sibling probe
   `wiki/log/2026-12-28-harness-ownership-convergence-carrier-probe.md`).

## Conclusion

The lesson's hierarchy and mechanism stand; its evidence base rotates as
"OpenArms+OpenFleet retired" → "OpenArms retired (404); OpenFleet repo public
and dormant upstream, enforcement artifacts verifiable; local checkouts absent".
All April text retained verbatim (adding ≠ discarding); no maturity promotion.