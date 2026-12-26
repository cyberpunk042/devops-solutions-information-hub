---
title: "T056 — Fill Harness Contract Sections with Concrete Requirements + Current-Harness Mapping"
type: task
domain: backlog
status: draft
priority: P1
task_type: task
current_stage: test
readiness: 85
progress: 50
stages_completed: [document, design, scaffold, implement]
artifacts:
  - wiki/spine/standards/harness-contract.md
estimate: M
epic: "E009"
module: "e009-m004"
depends_on:
  - "T045"
  - "T051"
  - "T055"
confidence: high
created: 2026-12-24
updated: 2026-12-26
sources:
  - id: e009-m004-harness-contract-document
    type: wiki
    file: wiki/backlog/modules/e009-m004-harness-contract-document.md
    title: "Parent module — E009 M004 Harness Contract Document (task table rows T055/T056/T057)"
  - id: harness-contract-page
    type: wiki
    file: wiki/spine/standards/harness-contract.md
    title: "The contract page this task fills"
  - id: t051-opencode-skill-format-audit
    type: wiki
    file: wiki/log/2026-12-23-opencode-skill-format.md
    title: "T051 audit — empirical input already folded into the contract (2026-12-23)"
  - id: t056-fill-pass-log
    type: wiki
    file: wiki/log/2026-12-26-harness-contract-compliance-suite.md
    title: "T056 fill pass — 12-test compliance suite enumerated + §2/§3/§6 doc refresh (2026-12-26)"
tags: [task, p1, e009, harness-contract, standard, mapping, compliance-suite, backlog-advancement]
---

# T056 — Fill Harness Contract Sections

> [!info] Registration banner — 2026-12-24 (evolution-agent, lane 3 backlog advancement)
> This task page was referenced by the [[e009-m004-harness-contract-document|E009 M004]]
> module task table and by [[T055-draft-harness-contract-outline|T055]]'s
> FEEDS-INTO link (`T056-fill-harness-contract-sections`), but no task page ever
> existed — an orphaned link target. Registered here with layered (not silent)
> progress state.

## Summary

Fill each Harness Contract section (§1 tool semantics, §2 hook event model,
§3 skill invocation, §4 memory/persistence, §5 MCP, §6 cost tracking) with
concrete requirements + current-harness mapping rows, and finish the 12-test
compliance suite so a candidate harness can be scored.

## Progress state (layered, not silent)

- **Compliance-suite enumeration + doc refresh executed 2026-12-26** (lane 3,
  evolution-agent): the contract's 12-test suite is enumerated (2 per section,
  each naming its artifact); §6's rollup gap narrowed against the V2 API
  reference (per-session `Money.USD`+tokens docs-verified; experimental stats
  route named); §3 gains the commands surface; §2's SessionStart hedge
  superseded by the plugin `setup` lifecycle. Evidence log:
  `wiki/log/2026-12-26-harness-contract-compliance-suite.md`. Still no
  run-verification (T045 binary absent) and no checkbox ticked — closure stays
  operator-owned (rule 4).

- **Doc-pass executed 2026-12-23** (commit `01912e3`): OpenCode mapping rows for
  §1/§2/§3/§5 fully mapped and §4/§6 partially mapped, all docs-verified from the
  T051 audit + canonical opencode.ai V2 docs (URLs cited in the contract's
  frontmatter sources). §4 auto-memory and §6 cost-rollup remain openly
  gap-marked in-section.
- **Compliance test suite stub only**: the 12-test suite is still a stub heading
  in the contract — enumerating the 12 concrete pass/fail tests (2 per section)
  is remaining doc-lane work.
- **Run-verification blocked**: the OpenCode binary is not installed on this
  host ([[T045-install-opencode-binary|T045]] draft), so no mapped cell is
  run-verified and the suite is unexecuted. Per the contract's own warning,
  docs-mapped rows do not become scored rows until the suite runs against a
  live binary.
- The 2026-12-23 pass deliberately ticked **no Done-When checkboxes and left
  status draft** — closure stays with the operator + live-binary verification.

## Done When

- [ ] All six contract sections carry concrete requirement prose + a populated Current-harness mapping table (Claude Code / OpenCode / Gemini CLI rows)
- [ ] §4 memory and §6 cost OpenCode gaps either closed with verified evidence or explicitly named as target-vs-met
- [ ] Compliance test suite expanded from stub to the 12 enumerated pass/fail tests (2 per section), each naming its artifact
- [ ] After [[T045-install-opencode-binary|T045]] lands: suite executed against the live OpenCode binary; compliance summary rows carry run-verified scores
- [ ] `python3 -m tools.pipeline post` passes with 0 errors
- [ ] Parent module [[e009-m004-harness-contract-document|E009 M004]] Done-When checkbox for the fill pass ticked by operator review

## Procedure

```bash
cd /home/jfortin/devops-solutions-information-hub
$EDITOR wiki/spine/standards/harness-contract.md   # fill sections + enumerate 12 tests
python3 -m tools.pipeline post
```

## Rollback

```bash
git revert <commit-of-fill-pass>   # the 2026-12-23 doc-pass is one revertable commit (01912e3)
python3 -m tools.pipeline post
```

## Relationships

- PART OF: [[e009-m004-harness-contract-document|e009-m004-harness-contract-document]]
- PART OF: [[E009-harness-neutrality-and-opencode-parity|E009-harness-neutrality-and-opencode-parity]]
- DEPENDS ON: [[T045-install-opencode-binary|T045-install-opencode-binary]]
- DEPENDS ON: [[T051-audit-opencode-skill-and-agent-format|T051-audit-opencode-skill-and-agent-format]]
- DEPENDS ON: [[T055-draft-harness-contract-outline|T055-draft-harness-contract-outline]]
- FEEDS INTO: [[T057-harness-neutrality-proof-log|T057-harness-neutrality-proof-log]]

## Backlinks

[[e009-m004-harness-contract-document|e009-m004-harness-contract-document]]
[[E009-harness-neutrality-and-opencode-parity|E009-harness-neutrality-and-opencode-parity]]
[[T045-install-opencode-binary|T045-install-opencode-binary]]
[[T051-audit-opencode-skill-and-agent-format|T051-audit-opencode-skill-and-agent-format]]
[[T055-draft-harness-contract-outline|T055-draft-harness-contract-outline]]
[[T057-harness-neutrality-proof-log]]
