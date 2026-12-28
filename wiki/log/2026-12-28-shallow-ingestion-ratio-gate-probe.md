---
title: "Ground-truth probe 2026-12-28 (hub-evolve) — Shallow Ingestion Is Systemic lesson: systemic fix LANDED (Hard Rule 4 ratio gate in instructions) but ratio declared in artifact-types.yaml is NOT enforced by any validator; 66/325 src pages currently below declared ratio"
type: note
domain: log
status: synthesized
confidence: high
created: 2026-12-28
updated: 2026-12-28
authorship_note: "agent-authored evidence log by unattended evolution agent (lane 1 stale-knowledge refresh support)"
sources:
  - id: live-probe-hub-tools-2026-12-28
    type: observation
    file: tools/validate.py
    description: "Read-only probes 2026-12-28 ~11:0x UTC on ai-workstation: grep of tools/ + .claude/ for source-ratio-check / source_ratio (0 hits outside the YAML declaration), artifact-types.yaml source-synthesis thresholds, full-corpus ratio audit over 325 src- pages with resolvable raw/ sources."
tags: [evidence-log, ground-truth, shallow-ingestion, source-ratio, artifact-types, "2026-12-28", evolution-agent]
---

# Ground-truth probe — Shallow Ingestion Is Systemic carrier re-verification (2026-12-28)

## Summary

Read-only probe supporting the layered carrier-status banner on
[[shallow-ingestion-is-systemic-not-isolated|Lesson — Shallow Ingestion Is
Systemic, Not Isolated]] (updated 2026-04-10, oldest stale lesson flagged by
`pipeline evolve --stale`: its DERIVED-FROM sources Knowledge Evolution
Pipeline (2026-12-26) and Wiki Ingestion Pipeline (2026-12-25) have both moved
since). Verdict: the thesis HOLDS, the fix PARTIALLY LANDED, and the
lesson's own warning ("verify the fix prevents recurrence") fires on a new
instance today.

## Findings

### 1. The systemic fix landed — at the instruction layer, not the code layer

The April incident's prescribed fix was "systemic (methodology rule + tool
instruction), not per-instance." The methodology-rule half is live and
verbatim in the hub's own brain:

- `AGENTS.md` Hard Rule 4 (current text): **"ALWAYS read full files before
  synthesizing. `wc -l` first. Offset reads for >200 lines. Page ≥0.25×
  source length."** — the exact remediation the lesson prescribes, promoted
  into the numbered no-exceptions hard-rules list.
- `.claude/rules/ingestion.md` (live, last touched 2026-04-25 `aef937a`):
  step 3 repeats the rule ("Read raws IN FULL … Required ratio: page
  line-count ≥ 0.25 × raw line-count") and links the sibling lesson
  [[never-synthesize-from-descriptions-alone]] under "Depth Verification".
- CLAUDE.md Hard Rule 5 carries the depth-verification twin.

### 2. The declared ratio gate has NO code carrier

`wiki/config/artifact-types.yaml` (`source-synthesis` type) declares:

```yaml
content_thresholds:
  source_ratio: 0.25
verification:
  gate: pipeline-post
  custom: source-ratio-check
```

Direct grep 2026-12-28: **zero** references to `source_ratio` or
`source-ratio-check` anywhere in `tools/` (validate.py, pipeline.py, lint.py,
gateway.py, evolve.py, assistant.py — all checked). `tools/validate.py` reads
`content_thresholds` but implements only `summary_min_words`,
`deep_analysis_min_words`, `min_relationships`, `insight_min_words`,
`rationale_min_words`, `pattern_description_min_words`. The `custom:
source-ratio-check` verifier is a **declaration with no implementation** —
exactly the hub's own meta-pattern, "Declarations Are Aspirational Until
Infrastructure Verifies Them" (tools/gateway.py principle 4, 5 validated
instances before this one; this is now a sixth, on the hub's own quality
gate).

### 3. Recurrence measure — the unenforced gate lets thin pages through

Full-corpus audit (system python3, this probe, 2026-12-28): of **325**
`wiki/sources/**/src-*.md` pages with a resolvable `raw/` source file,
**66** sit below the declared 0.25 page:raw line ratio (20%). Breakdown by
raw size: <400 lines raw: 12 · 400–2k: 30 · 2k–10k: 20 · >10k: 4. Median
violator ratio 0.118. Worst offenders are 10k–23k-line raw captures
synthesized to ~75–250 lines (ratio ≈0.01): e.g. `src-multica-managed-agents-platform`
(23,363-line raw → 250-line page), `src-clinecline-repository-capture-v3-78`
(21,920 → 173), `src-2026-05-18-ultimate-exploitation-avx-deterministic-cortex-runtime`
(18,341 → 94). Additionally **21** src- pages carry no resolvable `raw/`
source at all (ratio unmeasurable by construction).

Caveats (honest negatives): a low line-ratio is not proof of shallow
knowledge — some raws are concatenated multi-repo captures or transcript
dumps whose signal density varies, and some pages may be deliberately
terse. But the declared gate exists precisely to force a human/agent look
at each such page, and nothing forces that look today. That is the finding,
not a rewrite queue.

### 4. The lesson's own audit prescription is still the right move

The lesson says: fix the mechanism, then verify the fix prevents recurrence.
The mechanism fix (Hard Rule 4) is instruction-layer only; the April-era
Read-tool truncation trigger has partly rotated (current agents' read
surfaces vary by harness), but the failure MODE it named — structure-valid
pages that pass validation while covering a fraction of their source — is
measurably present in 20% of the corpus. The verification step the lesson
demands has never been run at corpus scale until this probe.

## Method

Read-only: `grep -rn` over tools/ + .claude/; direct read of
wiki/config/artifact-types.yaml, AGENTS.md, CLAUDE.md, .claude/rules/ingestion.md;
one-off python3 audit script (parse frontmatter via tools.common, resolve
sources[].file against raw/, compare body line counts). No files mutated
beyond this evidence log. No venv; system python3, per host convention.

## Navigate

- Lesson under review: [[shallow-ingestion-is-systemic-not-isolated]]
- Sibling lesson (same depth-verification family): [[never-synthesize-from-descriptions-alone]]
- Meta-pattern (sixth instance per this probe): [[declarations-are-aspirational-until-infrastructure-verifies-them|Lesson — Declarations Are Aspirational Until Infrastructure Verifies Them]]
- Pipeline pages that flagged staleness: [[knowledge-evolution-pipeline]], [[wiki-ingestion-pipeline]]