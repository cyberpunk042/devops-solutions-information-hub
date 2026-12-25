---
title: "T055 — Draft the Harness Contract Outline (skeleton + section headings)"
type: task
domain: backlog
status: draft
priority: P1
task_type: task
current_stage: test
readiness: 100
progress: 100
stages_completed: [document, design, scaffold, implement, test]
artifacts:
  - wiki/spine/standards/harness-contract.md
estimate: S
epic: "E009"
module: "E009-m004"
depends_on: []
confidence: high
created: 2026-04-22
updated: 2026-12-24
sources:
  - id: e009-m004-harness-contract-document
    type: wiki
    file: wiki/backlog/modules/e009-m004-harness-contract-document.md
tags: [task, p1, e009, harness-contract, standard, skeleton, outline, drafting]
---

# T055 — Draft Harness Contract Outline

> [!info] Reconciliation banner — 2026-12-24 (evolution-agent, lane 3)
> Frontmatter `status` corrected `done` → `draft`: the task's own Done-When
> checkboxes below are all unticked and the parent module
> ([[e009-m004-harness-contract-document|E009 M004]]) still lists T055 as
> `draft`. Per the standing pattern ([[T026-document-aicp-fallback-chain-standard|T026]],
> [[T029-author-routing-review-ritual-standard|T029]]), Done-When flips and
> status closure stay with operator review — the checkbox flips are annotated
> here, not silently ticked. The artifact itself exists and has since been
> filled (T056 doc-pass 2026-12-23); the substantive work of this task is
> done, closure is not.

## Summary

Create the skeleton for `wiki/spine/standards/harness-contract.md` — frontmatter + six section headings + empty "Requirement / Current harness mapping / Minimum compliance test" subsections each. Content fills in T056 after E009 M002 + M003 provide empirical data. Runnable today — pure writing, no harness dependencies.

## Done When

- [ ] `wiki/spine/standards/harness-contract.md` exists with valid frontmatter (type: standard, domain: methodology, status: growing, priority: P1)
- [ ] Title: "Harness Contract — Invariants for a Harness-Neutral Ecosystem"
- [ ] Summary section (~150 words) explains WHY the document exists (operator directive quote + what it enables)
- [ ] Six section stubs:
  1. Tool semantics
  2. Hook event model
  3. Skill invocation convention
  4. Memory / persistence contract
  5. MCP integration
  6. Cost tracking contract
- [ ] Each section has the three sub-headings: Requirement, Current harness mapping, Minimum compliance test (stubs OK)
- [ ] Mapping-summary table at the bottom (empty rows; filled in T056)
- [ ] Relationships section links to milestone + E009 epic + M004 module
- [ ] `python3 -m tools.pipeline post` passes with 0 errors
- [ ] Committed with message: `docs(standards): skeleton of harness-contract.md for E009 M004`

## Procedure

```bash
cd /home/jfortin/devops-solutions-research-wiki
python3 -m tools.pipeline scaffold standard "harness-contract"
$EDITOR wiki/spine/standards/harness-contract.md
# Insert the six-section skeleton per e009-m004 Step 1 template
python3 -m tools.pipeline post
```

## Rollback

```bash
rm wiki/spine/standards/harness-contract.md
python3 -m tools.pipeline post
```

## Relationships

- PART OF: [[e009-m004-harness-contract-document|e009-m004-harness-contract-document]]
- PART OF: [[E009-harness-neutrality-and-opencode-parity|E009-harness-neutrality-and-opencode-parity]]
- FEEDS INTO: [[T056-fill-harness-contract-sections|T056-fill-harness-contract-sections]]

## Backlinks

[[e009-m004-harness-contract-document|e009-m004-harness-contract-document]]
[[E009-harness-neutrality-and-opencode-parity|E009-harness-neutrality-and-opencode-parity]]
[[T056-fill-harness-contract-sections|T056-fill-harness-contract-sections]]
