---
title: "Evidence log 2026-12-27 — mindful-enforcement bypass carrier probe"
type: note
domain: log
status: synthesized
confidence: high
created: 2026-12-27
updated: 2026-12-27
sources:
  - id: probe-mindful-enforcement-2026-12-27-self
    type: observation
    file: .claude/hooks/pre-bash.sh
    description: "Direct read of hub PreToolUse handlers + settings.json wiring, 2026-12-27 (read-only)."
tags: [evidence-log, enforcement, bypass, carrier-probe, hub-evolve]
---

## Summary

Read-only carrier probe 2026-12-27 for the lane-1 stale refresh of Lesson —
Enforcement Must Be Mindful: REASON + justified BYPASS are live Level-2
enforcement in all 3 hub PreToolUse handlers; April OpenArms/OpenFleet carriers
are retired history; the bypass audit trail (lesson property 2) is unimplemented
— REASON bypasses are silent — surfaced for operator review.

# 2026-12-27 — Carrier probe: "Enforcement Must Be Mindful — Hard Blocks Need Justified Bypass"

Read-only ground-truth probe for the hub-evolve lane-1 stale refresh of
`wiki/lessons/03_validated/enforcement-compliance/enforcement-must-be-mindful-hard-blocks-need-justified-bypass.md`
(updated 2026-04-15; DERIVED-FROM sources moved 2026-12-22). Method: direct file
reads + grep on ai-workstation, system python3, no venv, 2026-12-27 ~01:1x UTC.
No host mutation.

## Verdict

The lesson's mechanism thesis is **more strongly carried today than in April** —
but by the hub itself, not by the April carriers. REASON + BYPASS are live
Level-2 enforcement in this vault; the bypass **audit trail** (property 2's
"log + flag for review" half) remains Level-0 convention.

## Findings

1. **OpenArms evidence base RETIRED (historical).** `~/OpenArms`, `~/openarms`
   absent (ls both); `github.com/cyberpunk042/openarms` HTTP 404 via curl
   2026-12-27. Operator directive 2026-12-21 deprecation stands (sacrosanct,
   quoted in sibling probes 2026-12-27). All T085/T086/T116 figures and the
   `.openarms/methodology-enforced` feature-flag pattern are April history.
   OpenFleet likewise absent (sibling probes same day).

2. **Provenance of the live pattern is documented, not guessed.**
   `.claude/hooks/pre-bash.sh` header: "Pattern borrowed from
   ~/openarms/scripts/methodology/hooks/pre-bash.sh." — the April carrier's
   design was carried forward into the hub; the retired repo no longer exists
   but its pattern did.

3. **REASON + justified BYPASS live in all 3 PreToolUse handlers** (wired in
   `.claude/settings.json`, matcher Bash / WebFetch / Write|Edit|MultiEdit,
   exit-2 blocking):
   - `pre-bash.sh` (lines 9-10, 30-32, 67-68): blocks reflexive
     truncation; block message explains WHY (cites CLAUDE.md Hard Rule 1 +
     work-mode.md), gives REMEDIATION, and prints an explicit
     `BYPASS: REASON="<why>" <command>` recipe with example. Bypass check at
     line 31 (`if [ -n "${REASON:-}" ]; then exit 0`). Narrow scope: only
     `| head/tail` with N<100.
   - `pre-webfetch-corpus-check.sh` (lines 11, 87): same REASON bypass; cites
     CLAUDE.md Hard Rule 6 + ingestion rules; narrow scope: corpus URL hosts.
   - `pre-write-no-blockers.sh` (~line 136): narrowest bypass of the three —
     REASON accepted only when "the operator's last turn LITERALLY asked a
     specific question".
   Each handler maps 1:1 to the lesson's three properties: REASON in the
   block message, BYPASS stated + demonstrated, SCOPE narrow.

4. **GAP vs the lesson's own spec: bypasses are not logged.** The lesson says
   a bypass "creates an audit trail... flags it for review". No handler writes
   REASON usage anywhere (grep across `.claude/hooks/`: REASON appears only in
   bypass-checks + block-message text; zero log/tee/append of bypass events).
   Today a REASON bypass is silent — same declarations-aspirational pattern as
   the 2026-12-27 sibling probes. Surfaced for operator review, not fixed in
   lane (would be new enforcement infrastructure, not synthesis).

5. **Level-0 counterpart live**: `.claude/rules/work-mode.md` line 45 — "If
   you must truncate, state a REASON first." CLAUDE.md Hard Rules table
   (lines 44-58) names the enforcement carrier per rule; Hard Rule 1 is cited
   by the blocking hook itself — one of the rare Level-0→Level-2 graduations
   (echoes 2026-12-27 extension-system probe finding).

6. **Escalation-channel descendants**: the page's OpenFleet `fleet_alert` /
   `fleet_escalate` rows are historical; the live equivalents on this box are
   the Q-XXX operator-question channel and the hub's own ask-user surfaces
   (documented in 2026-12-27 sibling probes). No new page-level claim needed
   beyond the banner.

## Conclusion

April text fully retained (adding≠discarding); dated 2026-12-27 banner layered
on top; updated/last_reviewed stamped; new frontmatter source pointing at this
log. No maturity promotion (human review owns tier changes). The one genuinely
new fact — unlogged bypasses — is an operator-review finding, not a lane fix.