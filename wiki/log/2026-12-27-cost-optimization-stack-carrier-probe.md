---
title: "Ground-truth probe 2026-12-27 (hub-evolve) — Pattern: Agent Execution Cost Optimization Stack — 1st-order layer LIVE via hotfix-override config encoding; evidence base frozen on deprecated OpenArms; 3rd-order Claude model names two generations stale"
type: note
domain: log
status: synthesized
confidence: high
created: 2026-12-27
updated: 2026-12-27
authorship_note: "agent-authored evidence log by unattended evolution agent (lane 1 stale-knowledge refresh)"
sources:
  - id: probe-methodology-yaml-2026-12-27
    type: observation
    file: "wiki/config/methodology.yaml (hotfix model, model_selection.overrides, by_task_type)"
    description: "Live read 2026-12-27: the pattern's 1st-order mechanism (right-size the methodology model) is config-encoded and LIVE in the hub — `hotfix` model = 'Emergency fix. Problem and solution already understood.', stages [implement, test], readiness_cap 100, 'No documentation required upfront' — and `model_selection.overrides` maps the exact decision the pattern teaches: `task_type == task AND scale == small AND solution_known == true → model: hotfix`. The integration model (stages without document/design — 'No document/design needed — modules exist') remains selectable via by_task_type. But no live task exercises it: all 36 backlog tasks carry task_type: task with zero scale/solution_known frontmatter, so the override has never fired (declarations-aspirational pattern — same shape as the 2026-12-27 sibling probes)."
  - id: probe-openarms-retired-2026-12-27
    type: observation
    file: "wiki/config/sister-projects.yaml + host probes (read-only)"
    description: "Read-only probes 2026-12-27: ~/openarms absent (direct ls); github.com/cyberpunk042/openarms HTTP 404 via GitHub API; sister-projects.yaml already carries the OpenArms DEPRECATED annotation (deprecated 2026-12-21). Every measured instance on the pattern page (T116 vs T117 86.8% saving, T118-T120 2.6x multi-task premium) is a frozen April measurement from a retired project — historically accurate, no live carrier. The pattern's structural claims (stage-count cost dominance, multi-task context accumulation) are transferable methodology knowledge, not stale facts."
  - id: probe-claude-lineup-2026-12-27
    type: observation
    file: "https://platform.claude.com/docs/en/models/overview"
    description: "web_fetch 2026-12-27 ~16:54 UTC (HTTP 200): current Anthropic lineup is Claude Opus 5.6 ($4 in / $20 out MTok, 'long-running agentic coding and knowledge work', default effort medium), Claude Fable 5.2 ($8/$40, 'demanding reasoning and long-horizon agentic work', adaptive thinking, default effort high), Claude Sonnet 5.6 ($2/$10), Claude Haiku 5.5 (from $0.10/$0.50). Opus 4.6 and 4.7 (the pattern's 3rd-order names) are not in the current lineup. Local cross-check: ~/.claude/settings.json modelSettings carries claude-opus-5-5, claude-sonnet-5-5, claude-fable-5-2, claude-haiku-5-5 — 4.6/4.7 generation fully superseded. The 3rd-order principle (right-size the model; effort level is a cost lever — still present today as default-effort per-model) survives interpretively; its named carriers do not. No local carrier for the pattern's 2nd-order 'effort' vocabulary either (no effort keys in methodology.yaml); OpenRouter live cross-check: anthropic/claude-opus-5.6 $4/$20 @1M ctx (per 2026-12-27-ollama-cloud-pricing-structure-probe, same day)."
tags: [evidence-log, ground-truth, cost-optimization, pattern, methodology, openarms-deprecated, claude-lineup, read-only, "2026-12-27", evolution-agent]
---

# Ground-truth probe — Agent Execution Cost Optimization Stack (2026-12-27)

## Summary

Read-only probe (evolution-agent, 2026-12-27 ~16:5x UTC) supporting the layered
2026-12-27 staleness banner on
[[agent-execution-cost-optimization-stack|Agent Execution Cost Optimization
Stack]] (last stale [pattern] per `pipeline evolve --stale` this run).

**Headline: the pattern's first-order lever is the one layer that is
fully LIVE** — the hub's own `wiki/config/methodology.yaml` config-encodes the
exact right-sizing decision the pattern teaches
(`scale == small AND solution_known == true → hotfix`, stages [implement,
test], no documentation upfront), and the `integration` model carries the
same stage-economics insight. But the override has **never fired** on a live
task (all 36 backlog tasks are `task_type: task`, no scale/solution_known
frontmatter) — declarations-aspirational, matching the 2026-12-27 sibling
probes.

**The evidence base is frozen on a retired project.** OpenArms is deprecated
(2026-12-21): repo absent, GitHub 404. Every measured number on the page
($9.07→$1.20, 2.6x multi-task premium) is an April measurement from a dead
project — accurate history, zero live carrier. The structural claims
(stage-count cost dominance; multi-task context accumulation) remain sound
methodology knowledge and transfer to any harness.

**3rd-order model names are two generations stale.** Pattern names Opus 4.6
/ 4.7 with the "4.7 tokenizer costs 35% more" claim; the live Anthropic
lineup (fetched 2026-12-27) is Opus 5.6 / Fable 5.2 / Sonnet 5.6 / Haiku 5.5,
and this host's own `~/.claude/settings.json` already carries the 5.5/5.2
generation. The interpretive principle (right-size the model per task; effort
level is a cost lever — today's `default effort` per model) survives; the
named carriers are history. 2nd-order effort vocabulary has no local carrier
(no effort keys in methodology.yaml) — the live analog is OpenRouter/
gateway model selection, which is where the fleet actually routes cost today
(local BitNet conductor on :8081, gpu-logic on :8082).

No mutation outside the hub vault; no decision or maturity tier touched
(promotion stays with human review).