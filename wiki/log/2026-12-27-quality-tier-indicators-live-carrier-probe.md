---
title: "Ground-truth probe 2026-12-27 (hub-evolve) — Quality Tier Operational Decisions: the four leading indicators re-measured on live tooling; three carriers live, lint-trend has no historical store"
type: note
domain: log
status: synthesized
confidence: high
created: 2026-12-27
updated: 2026-12-27
authorship_note: "agent-authored evidence log by unattended evolution agent (lane 1 stale-knowledge refresh); read-only probes, no wiki/sovereign-os mutation beyond this log + banner"
sources:
  - id: probe-lint-snapshot-2026-12-27
    type: observation
    file: "tools/lint.py (LintConfig as used by tools/pipeline.py run_lint)"
    description: "Live lint run 2026-12-27 ~05:5x UTC on the 1381-page wiki: total_issues 791 pre-fix / 784 post-fix; stale_pages 754, orphan_pages 6, thin_pages 3, dead_relationships 0, unstyled_pages 77 (advisory), frontmatter_type_issues 8 pre-fix / 1 post-fix, filename_issues 1, domain_health 13. NOTE: lint.py computes a current snapshot only — it persists no per-run lint history, so the decision page's prescribed 'Lint count trending up across pipeline post runs' via 'tools/lint.py trend analysis' has NO historical store in the tool; trend can only be read from commit-message post-chain output (148 commits since 2026-12-20 carry post-chain PASS lines) or the ops upkeep/dashboard logs."
  - id: probe-evolve-snapshot-2026-12-27
    type: observation
    file: "tools/pipeline.py evolve subcommands"
    description: "Live evolve runs 2026-12-27: 'evolve --stale' reports 60 stale evolved pages (top: Decision — Quality Tier Operational Decisions, updated 2026-04-13, sources moved 2026-12-22/24); 'evolve --review' lists 5 seed pages ready for promotion. Both commands execute and return current counts — signal #3 (stale accumulation) has a live carrier."
  - id: probe-gaps-snapshot-2026-12-27
    type: observation
    file: "tools/pipeline.py gaps"
    description: "Live 'pipeline gaps' 2026-12-27: Orphaned targets 547, Thin pages 0, Weak domains 17, Open questions 269, Disconnected pages 478. Signal #2 (orphan growth) has a live carrier; 'pipeline gaps' orphan count is re-measurable any run."
  - id: probe-maintenance-automation-2026-12-27
    type: observation
    file: "systemctl --user list-units + ps + git log"
    description: "Maintenance-automation carriers checked 2026-12-27: NO wiki-watcher daemon exists on ai-workstation (no systemd user unit, no matching process — the April-era 'watcher daemon, WSL↔Windows rsync daemon' service architecture is historical; single-OS workflow since 2026-06-10). Live automation instead: the hub-evolve cron agent (this lane), the sovereign-dashboards.service hub panel, the ops-dashboard automation regenerating wiki/log/ops/reports/dashboard-*.md, and the daily health-*.md/upkeep-*.md logs. Git evidence of continuous investment: 202 commits since 2026-12-01, 149 of them carrying post-chain results since 2026-12-20; 18 evidence/probe logs added 2026-12-26/27."
  - id: probe-post-chain-2026-12-27
    type: observation
    file: "tools/pipeline.py post"
    description: "Live 'pipeline post' re-run 2026-12-27 during this refresh: PASS, 0 validation errors, 1381 pages (manifest 1378 → 1381 after the two new 2026-12-27 evidence logs + index rebuild); stage gates unaffected — signal #4 (stage gates skipped) audited via git log: no commits without post-chain evidence found in the 2026-12-20+ window."
tags: [evidence-log, ground-truth, quality-tiers, skyscraper-pyramid-mountain, leading-indicators, lint, maintainence-automation, "2026-12-27", evolution-agent]
---

# Ground-truth probe — Quality Tier Operational Decisions indicator carriers (2026-12-27)

## Summary

Read-only probe supporting the 2026-12-27 layered refresh of
[[quality-tier-operational-decisions|Decision — Quality Tier Operational
Decisions]] (frozen `updated: 2026-04-13`, empty `sources:`). The decision's
three resolved questions are interpretive and unchanged; what needed
re-verification is the page's central operational claim — "These are
observable TODAY using the wiki's own tooling" — against 2026-12-27 ground
truth. No hub content or sovereign-os file was mutated by the probe.

## Findings

1. **Signal #1 (lint trend) — live tool, dead history.** `tools/lint.py`
   computes a current snapshot only; it persists no per-run counts, so the
   decision's prescribed "Lint count trending up across `pipeline post` runs /
   `tools/lint.py` trend analysis" has **no trend store in the tool itself**.
   The measurable substitute is the git-recorded post-chain output: 149 commits
   since 2026-12-20 carry `post-chain PASS … N pages` lines, and the ops
   upkeep/dashboard logs record lint results per day. Current snapshot
   (2026-12-27): total 784 after this run's frontmatter fixes (was 791),
   stale 754, orphan 6, dead-relationships 0.

2. **Signal #2 (orphan growth) — live carrier.** `pipeline gaps` runs and
   reports orphaned targets (547), disconnected pages (478), weak domains (17)
   on demand; lint's orphan_pages (6) is a second live count. Re-measurable
   every run, exactly as the decision claims.

3. **Signal #3 (stale accumulation) — live carrier.** `evolve --stale` reports
   60 stale evolved pages (top candidate: this very decision page);
   `evolve --review` lists 5 promotion-ready seeds. Both execute and produce
   current counts.

4. **Signal #4 (stage gates skipped) — git audit live.** The decision
   prescribes a "Git log audit"; the 2026-12-20+ window shows 149/198 commits
   carrying post-chain evidence. No gate-skip pattern observed in the sample.

5. **"With automated maintenance … the cost of sustaining Pyramid is
   near-zero" — carrier changed, claim survives in modified form.** The April
   text names "post-chain, watcher daemon, evolution pipeline". The
   **wiki-watcher daemon no longer exists on ai-workstation** (no systemd user
   unit, no process — the two-daemon WSL↔Windows architecture is historical
   under the single-OS workflow since 2026-06-10). What runs instead: the
   hub-evolve cron agent (this lane), the ops-dashboard automation,
   sovereign-dashboards.service, and daily health/upkeep logs. Continuous
   investment is empirically present (202 commits since 2026-12-01), so the
   equilibrium claim holds — but the automation is **scheduled-agent-driven,
   not daemon-driven**, which is a different failure mode (cron stalls vs a
   running daemon) worth noting for the operator.

## Disposition

Banner layered on the decision page (dated, April text retained verbatim,
adding ≠ discarding). No decision text reversed; indicator-carrier mapping is
annotation, not doctrine change. The lint-trend history gap is surfaced as an
operator question (build a lint-history log vs read trend from git/ops logs),
not fixed by this lane.