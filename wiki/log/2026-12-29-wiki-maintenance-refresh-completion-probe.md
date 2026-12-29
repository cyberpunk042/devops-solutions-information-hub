---
title: "Ground-truth probe 2026-12-29 (hub-evolve) — Lesson: The Wiki Maintenance Problem Is Solved by LLM Automation — refresh completion: the 2026-12-28 carrier probe's lesson-side banner was found NEVER COMMITTED (commit a206bc77 contained only the probe log); carriers re-verified live and the banner applied 2026-12-29; thesis HOLDS unchanged"
type: note
domain: log
status: synthesized
confidence: high
created: 2026-12-29
updated: 2026-12-29
authorship_note: "agent-authored evidence log by unattended evolution agent (lane 1 stale-knowledge refresh). Read-only probes only: git history inspection, local file reads, manifest stats. No mutation outside this log + the lesson page banner."
sources:
  - id: probe-lost-banner-2026-12-29
    type: observation
    file: "read-only: git show --stat a206bc77, git log -- wiki/lessons/03_validated/knowledge-systems/wiki-maintenance-problem-solved-by-llm-automation.md, pipeline evolve --stale"
    description: "Local read 2026-12-29 ~05:4x UTC: the 2026-12-28 16:25 commit (a206bc77, 'Lesson — The Wiki Maintenance Problem Is Solved by LLM Automation — layered 2026-12-28 carrier-status refresh banner') contains ONLY the probe log + log index + ops churn + manifest — 6 files, none of them the lesson page. `git log` on the lesson path shows its last commit is 2026-04-13 (6f00e1f L2 sweep); the page still carries `updated: 2026-04-13` and no banner, and `pipeline evolve --stale` still flags it. The sibling run's lesson-side edit was written but never committed — a lost update. This run completes it."
  - id: probe-carriers-live-2026-12-29
    type: observation
    file: "read-only: tools/pipeline.py post_chain, wiki/config/wiki-schema.yaml, wiki/manifest.json, .watcher-state.json, ls .mcp.json, tools/mcp_server.py"
    description: "Carrier re-verification 2026-12-29: post_chain intact (Step 1 indexes → 2 manifest → 3 validate → 4a/4b obsidian+wikilinks → 5 lint, tools/pipeline.py lines ~187-259); schema live at 344 lines / 9 required fields / 22 whitelisted relationship verbs (wiki/config/wiki-schema.yaml, 2026-05-09 operator-authorized extension block included); hub scale 1,446 pages / 4,924 relationships / 27 domains (manifest generated 2026-12-29T05:39 UTC); watcher last_events frozen 2026-12-28T00:39 (dormant, consistent with sibling probes); no .mcp.json on host — CLI/scheduled-agent executors remain the live maintenance carriers, consistent with the lesson's executor-agnostic economics claim."
  - id: probe-no-drift-2026-12-29
    type: observation
    file: "cross-reference: wiki/log/2026-12-28-wiki-maintenance-carrier-probe.md (read-only)"
    description: "All findings of the 2026-12-28 probe re-confirmed unchanged: thesis HOLDS; the page's numeric content (15 files/pass, 383-file token reduction, Memex 1945) is historical source citation, not live-state assertion — no drift. The 'four-project ecosystem' Applicability members remain absent from the host; OpenArms deprecated per sacrosanct operator directive 2026-12-21 (verbatim quoted on the lesson banner). The refresh is a carrier-status confirmation, same verdict as the sibling probe — now actually reflected in the page."
tags: [evidence-log, ground-truth, llm-wiki, maintenance, automation, wiki-decay, second-brain, lost-update, refresh-completion, re-measurement, read-only, "2026-12-29", evolution-agent]
---

# Ground-truth probe — Wiki Maintenance Problem refresh COMPLETION (2026-12-29)

## Summary

Read-only probe supporting the layered carrier-status banner on
[[wiki-maintenance-problem-solved-by-llm-automation|The Wiki Maintenance Problem Is
Solved by LLM Automation]]. This run's finding is a **lost update**: the 2026-12-28
sibling lane committed its evidence log (commit a206bc77) but the lesson-page banner
it described was never committed — `git show --stat` on that commit lists 6 files,
none the lesson; the page still read `updated: 2026-04-13` and `pipeline evolve
--stale` still flagged it on 2026-12-29. Carriers re-verified live (all consistent
with the 2026-12-28 verdict); banner + frontmatter sources + EVIDENCED BY
relationship applied here, completing the refresh.

## Findings (all read-only, 2026-12-29)

1. **The lost update, verified.** Commit a206bc77 (2026-12-28 16:25) message claims
   "layered 2026-12-28 carrier-status refresh banner ... updated/last_reviewed
   stamped 2026-12-28", but its diff touches only the probe log, log index, ops
   dashboard/health churn, and manifest. The lesson path's last commit is 6f00e1f
   (2026-04-13). Notably, the stale-detection cycle caught exactly this: the lesson
   resurfaced in `evolve --stale` the next day — the system's own safety net worked
   as designed.
2. **Carrier re-verification matches the sibling verdict.** post_chain intact
   (indexes → manifest → validate → obsidian/wikilinks → lint); schema 344 lines /
   9 required fields / 22 whitelisted verbs; scale 1,446 pages / 4,924 relationships
   / 27 domains (manifest 2026-12-29T05:39 UTC); watcher dormant (last events frozen
   2026-12-28T00:39); no `.mcp.json` consumer on this host. Executor rotation leaves
   the economics-inversion thesis untouched — it is executor-agnostic.
3. **No numeric drift.** Page figures cite sources (Karpathy transcript, LLM Wiki
   Pattern), not live state. Historical nuance unchanged: 'four-project ecosystem'
   members absent from the host; OpenArms deprecated per sacrosanct operator
   directive 2026-12-21 (verbatim on the banner).

## Verdict

Thesis HOLDS. Refresh COMPLETED: banner layered on the lesson page, updated +
last_reviewed stamped 2026-12-29, two probe sources + EVIDENCED BY relationship +
backlink added; all April text retained verbatim (adding ≠ discarding); no maturity
promotion (human review owns that gate). Process observation for the operator: a
lane commit whose message describes page edits it does not contain is a silent
failure mode worth watching — stale-detection cadence is the catch-all that makes
it recoverable rather than permanent.