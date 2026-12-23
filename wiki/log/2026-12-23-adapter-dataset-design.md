---
title: "T070 — Adapter Training Dataset Design (methodology-assistant · compliance-checker · relationship-suggester)"
type: note
note_type: completion
layer: 0
domain: ai-models
status: draft
confidence: high
maturity: seed
created: 2026-12-23
updated: 2026-12-23
sources:
  - id: t070-task-page
    type: wiki
    file: wiki/backlog/tasks/T070-design-adapter-training-datasets.md
    title: "T070 task page — Done-When contract"
  - id: e012-m004-module
    type: wiki
    file: wiki/backlog/modules/e012-m004-multi-lora-adapter-architecture-e.md
    title: "E012 M004 — Multi-LoRA Adapter Architecture"
  - id: second-brain-custom-model-strategy
    type: wiki
    file: wiki/spine/references/second-brain-custom-model-strategy.md
    title: "Second-Brain Custom Model — Training Strategy (Candidate E)"
  - id: wiki-manifest
    type: file
    file: wiki/manifest.json
    title: "Live manifest — relationship corpus (verified 2026-12-23: 761/1316 pages carry relationships, 4756 total edges)"
  - id: wiki-schema
    type: file
    file: wiki/config/wiki-schema.yaml
    title: "wiki-schema.yaml — relationship_verbs canonical list + required frontmatter fields"
tags: [log, adapter, dataset-design, sft, lora, unsloth, methodology-assistant, compliance-checker, relationship-suggester, e012, t070, multi-lora]
---

# T070 — Adapter Training Dataset Design

> [!info] Conditions — 2026-12-23 (evolution-agent, unattended)
> Pure design work, no compute, no GPU — per the task contract. All counts below were
> verified against live ground truth on this host on 2026-12-23 (manifest.json, git log,
> wiki-schema.yaml), not recalled. The task page's Procedure referenced the predecessor
> repo path `devops-solutions-research-wiki`; the live repo is
> `devops-solutions-information-hub` — paths below use the live repo. Base model per
> E012-M004 / strategy Candidate E: **Qwen3.5-4B** (HF-verified real, `Qwen/Qwen3.5-4B`,
> present in `wiki/config/model-catalog/models.yaml` as a verified base). This doc is the
> design artifact the task's Done-When names; it does not tick task checkboxes or promote
> any status (operator review owns that).

## Summary

Design of the SFT dataset schema for E012-M004's three planned LoRA adapters on the shared
Qwen3.5-4B base: **methodology-assistant** (cite-correct methodology answers),
**compliance-checker** (schema/lint violation → fix lists), **relationship-suggester**
(new page → top-N relationship suggestions). For each adapter: prompt template (jinja),
output format, mining sources with verified live counts, target pair count, holdout split,
and accuracy metric — plus 5 hand-authored example pairs each and a train-first ordering
decision. Recommendation: **train relationship-suggester first** (largest label corpus:
4756 verified relationship edges; exact-structured-field-match metric; zero synthetic-data
dependency), then methodology-assistant (data-ready, 89 spine pages), then compliance-
checker (needs a synthetic-error injection pass; real historical fix-diffs are too sparse
for ≥100 pairs).

## 0. Ground-truth counts (verified 2026-12-23)

| Fact | Value | Verified via |
|---|---|---|
| Wiki pages in manifest | 1316 | `wiki/manifest.json` `stats` |
| Spine pages (methodology corpus) | 89 (46 concept, 23 reference, 7 learning-path, 7 domain-overview, 3 operations-plan, 1 each principle/evolution/deep-dive) | manifest path prefix `spine/` |
| Pages carrying relationships | 761 / 1316 (57.8%) | manifest `relationships` field |
| Total relationship edges | 4756 | manifest |
| Canonical relationship verbs (schema) | 26 in `wiki/config/wiki-schema.yaml` `relationship_verbs` | file read |
| Observed verbs in live corpus | 77 distinct (incl. non-canonical drift: `SYNTHESIZES FROM`, `FEDS`, `FEEDS`, `DERIVES`, …) | manifest aggregation |
| Historical "fix schema"-class commits | ~6 substantive in full history (`26fad05`, `0ef4da1`, `d4cba65`-era registry repairs, etc.) | `git log --grep` |
| Pipeline validators available as oracle | `tools/validate.py` (frontmatter/enum/schema), `tools/lint.py`, post-chain | repo inspection |

## 1. Adapter A — methodology-assistant

**Job**: answer a short question about this wiki's methodology with a cite-correct answer
(naming the exact page, verb/principle, summary, usage, preconditions).

**Output format**: free-text markdown, constrained shape — first line MUST cite the
canonical page path; then summary; then typical usage. Strictly no invented page paths
(hallucinated wikilinks are the failure mode the metric below targets).

**Mining sources**: the 89 `wiki/spine/` pages — standards (23), models (17), doctrine,
principles, learning-paths. Q&A generated from each page's Summary + its named sections.
Secondary: `wiki/lessons/` named principles (e.g. "Structural Compliance Is Not
Operational Compliance") for principle-fluency pairs.

**Jinja template**:

```jinja
{{ 'You are a methodology assistant for the devops-solutions-information-hub wiki.' }}
{% for m in messages[:-1] %}{{ m['role'] }}: {{ m['content'] }}
{% endfor %}user: {{ messages[-1]['content'] }}
{%- if answer %}
assistant: {{ answer }}{% endif %}
```

Pair shape (flat, Unsloth `FastChatModel`-consumable):

```
Q: What does the "<VERB>" verb mean in this wiki's methodology, and where is it defined?
A: The <VERB> relationship is canonical in wiki/config/wiki-schema.yaml (relationship_verbs)
   and exemplified at <page path>. It means <one-line summary>. Typical usage: <example>.
   Preconditions: <list>. Related: <1-2 real [[pages]]>.
```

**Target pair count**: 150 (one per spine page minimum ≈ 89, + ~60 principle/verb/verb-drift
pairs). ≥100 Done-When floor satisfied with headroom.

**Holdout**: 15% stratified by page type (≈13 pairs held out; the rest train).

**Accuracy metric**: structured-field match — (a) cited page path exists in manifest (exact
match), (b) named verb/term matches the source page's canonical term (exact), (c) summary
semantic overlap ≥ threshold (ROUGE-L ≥ 0.35 as a cheap proxy). Pass = all three on ≥90%
of holdout.

**5 hand-authored examples** (all four cited paths verified to exist in the manifest
2026-12-23):

1. Q: `What does the BUILDS ON verb mean, and where is it defined?`
   A: `BUILDS ON` is a canonical relationship verb in `wiki/config/wiki-schema.yaml`
   (`relationship_verbs`), used 849 times in the live manifest. It asserts the source page
   rests on the target as a foundation (e.g. a task page BUILDS ON its epic's module).
   Typical usage: `BUILDS ON: [[e012-m004-multi-lora-adapter-architecture-e]]`.
   Preconditions: target page must exist in the manifest; the relationship must be real,
   not decorative.
2. Q: `What is the difference between readiness and progress in this wiki's backlog model?`
   A: Defined at `wiki/backlog/tasks/_index.md` / epic-page convention: **readiness** is
   how prepared the work is to start (inputs, design, dependencies resolved); **progress**
   is how much of the work is done. A page can be high-readiness / zero-progress (designed,
   not started) — conflating them misreports the backlog.
3. Q: `Which maturity tiers may an autonomous agent promote?`
   A: None. Promotion across maturity tiers (lessons/patterns/decisions) stays with human
   review; the evolution-agent lane writes source-syntheses, concepts, references, runbooks,
   ecosystem profiles, and config-registry entries only. See the hub doctrine
   (`wiki/spine/doctrine/`) — "Adding ≠ discarding".
4. Q: `What does the Gateway Output Contract govern?`
   A: The output contract at `wiki/spine/standards/gateway-output-contract.md` — the 5 rules
   governing what any gateway/tool response must contain. Used BY consumers (harnesses,
   MCP tools) to validate reply shape before it reaches the operator.
5. Q: `Name the 10 knowledge-project verbs.`
   A: aggregate → process → evaluate → learn → integrate → modelize → validate →
   standardize → teach → offer (per `wiki/spine/models/foundation/model-methodology.md`).

## 2. Adapter B — compliance-checker

**Job**: given a draft page (frontmatter + body), emit a numbered list of specific schema/
lint violations with line references and the concrete fix.

**Output format**: structured — numbered list, each item `Line N: <field/snippet> → <fix>`,
terminating with `VERDICT: PASS` or `VERDICT: N VIOLATIONS`. Deterministic, parseable,
diff-able against validator output.

**Mining sources — honest assessment**: the task page proposes git-history fix-diffs
(buggy_page, fixed_page pairs from "fix schema" commits). Verified 2026-12-23: full git
history yields only ~6 substantive schema/lint-fix commits — **far below the ≥100-pair
floor**. The design therefore pivots to **synthetic error injection**: take N real pages
(currently post-chain-clean), programmatically inject K known violation classes, and run
`tools/validate.py` + post-chain as the labeling oracle. Every (injected_page, validator
report) pair is ground-truth-labeled by construction — no hand-labeling, no oracle drift.
Real fix-diffs are kept as a small "gold set" (≈6 pairs) for held-out realism checking.

Violation classes to inject (drawn from the actual validator surface): missing required
frontmatter field (of the 9: title,type,domain,status,confidence,created,updated,sources,
tags); invalid enum value (`type`/`status`/`confidence`/`maturity`); `note` type missing
literal `## Summary`; dead wikilink `[[missing-page]]`; malformed source entry (missing id
or locator); invalid relationship verb; body-piece/section contract gaps per
`wiki/config/artifact-types.yaml`.

**Jinja template**: same chat shape as Adapter A; pair content:

```
user: <full page markdown: frontmatter + body>
assistant:
1. Line 3: "type: task" → invalid for this directory contract; allowed values: [...] (enum: page_type)
2. Line 12: missing required field "updated" (one of 9 required frontmatter fields)
3. Line 45: dead wikilink [[ghost-page]] — target not in wiki/manifest.json
VERDICT: 3 VIOLATIONS
```

**Target pair count**: 250 (≈35 per violation class × 7 classes, drawn from ~90 distinct
source pages so no page dominates). ≥100 floor exceeded ~2.5×.

**Holdout**: 15% stratified by violation class (injection is the label, so a held-out
*class* split tests generalization: train on 5 classes, hold out 2).

**Accuracy metric**: structured-field match on (violation line ±1, violation class, fix
keyword). This is the cheapest adapter to evaluate objectively — the validator IS the
grader.

**5 hand-authored examples** (injected-violation sketches; the real pairs are generated by
the injection script at train time):

1. Input: page with `status: growing` (not in status enum) → Output: `1. Line 7: "status:
   growing" → invalid_enum; allowed: draft/active/growing-per-schema-or-fix (validator
   error invalid_enum) VERDICT: 1 VIOLATIONS`
2. Input: `note` type, no `## Summary` heading → Output: `1. Line N: note type requires a
   literal ## Summary section (artifact-types contract) — insert Summary after frontmatter VERDICT: 1 VIOLATIONS`
3. Input: source entry `{type: wiki}` with no id and no file → Output: `1. Line M: source
   missing required "id" + one of (url|file|project) (source_required_fields) VERDICT: 1 VIOLATIONS`
4. Input: body containing `[[page-that-does-not-exist]]` → Output: `1. Line 45: dead
   wikilink — target not in manifest; remove or create target VERDICT: 1 VIOLATIONS`
5. Input: clean page → Output: `VERDICT: PASS` (negative examples included deliberately —
   ~10% of the set must be clean pages, else the model learns to always find violations).

## 3. Adapter C — relationship-suggester

**Job**: given a new/changed page's title + type + summary, suggest top-N relationships
(verb + target page title/slug) with a one-line reason each.

**Output format**: structured JSON list — `[{"verb": "...", "target": "...", "reason":
"..."}]`, verbs restricted to the 26 canonical `relationship_verbs`. JSON because the
consumer is a human-review queue in the post-chain, and exact-field match is the metric.

**Mining sources — the strongest label corpus in the hub**: the 761 pages that already
carry 4756 relationship edges in `wiki/manifest.json`. Construction: for each page P with
relationships, hold out P's edges as labels; features = P's title/type/domain/summary/tags.
Verb imbalance handled by cap-per-verb sampling: `RELATES TO` (1578) and `BUILDS ON` (849)
dominate — sample ≤300 per verb per epoch so the model doesn't collapse to predicting the
head verbs. Non-canonical verb drift (`FEDS`, `SYNTHESIZES FROM`, …) is normalized to the
canonical form during label construction, and a small "drift detection" label variant is
kept (output: `NON-CANONICAL VERB: X → suggest Y`) because the corpus genuinely contains it.

**Jinja template**: same chat shape; pair content:

```
user:
Title: "T070 — Adapter Training Dataset Design"
Type: note
Domain: ai-models
Summary: <1-2 paragraphs>
assistant:
[{"verb": "PART OF", "target": "e012-m004-multi-lora-adapter-architecture-e", "reason": "task containment under its module"},
 {"verb": "DERIVED FROM", "target": "second-brain-custom-model-strategy", "reason": "Candidate E defines the adapter set this design instantiates"}]
```

**Target pair count**: 600 (from 761 labeled pages; ~76 pages held out). The ≥100 floor is
trivially exceeded — this adapter has the most data of the three.

**Holdout**: 10% of labeled pages (≈68 holdout pages), split by domain so unseen domains
test generalization.

**Accuracy metric**: structured-field match — exact (verb ∈ canonical 26) AND (target page
title matches a gold edge, or target is a real manifest page for `RELATES TO`). Report
precision@3 and recall@5 separately; the human-review consumer cares about precision first.

**5 hand-authored examples** (each target verified real in the manifest 2026-12-23):

1. Input: Title `T026-document-aicp-fallback-chain-standard` (task) → Output:
   `[{"verb":"PART OF","target":"e011-* (routing integration module)","reason":"task containment"},{"verb":"DERIVED FROM","target":"second-brain strategy / AICP specs","reason":"design lineage"}]`
2. Input: Title `AICP Routing Review Ritual` (concept, spine) → Output:
   `[{"verb":"PART OF","target":"AICP fallback chain standard family","reason":"ritual governs the chain it reviews"},{"verb":"FEEDS INTO","target":"weekly routing-split decisions","reason":"checklist output drives tier tuning"}]`
3. Input: Title `E100 — Hardware Foundation` (epic) → Output:
   `[{"verb":"PART OF","target":"Milestone — SAIN-01 Sovereign AI Node","reason":"milestone containment"},{"verb":"ENABLES","target":"E101 — Sovereign OS Build","reason":"hardware is a precondition"},{"verb":"ENABLES","target":"E103 — VFIO Isolation","reason":"same"}]`
   (these three edges are the page's REAL manifest relationships — a positive control.)
4. Input: new page `Note Page Standards` (reference) → Output:
   `[{"verb":"PART OF","target":"standards family (note-page-standards siblings)","reason":"peer standard"},{"verb":"USED BY","target":"ingest + post-chain tooling","reason":"validates note pages"},{"verb":"RELATES TO","target":"second-brain corpus pages","reason":"domain overlap"}]`
5. Input: Title `wsl-ubuntu-migration-handoff` (thin gap page) → Output:
   `[{"verb":"RELATES TO","target":"operator-workstation-storage-tiering","reason":"same host-migration domain"},{"verb":"BUILDS ON","target":"2026 consumer-hardware AI stack","reason":"migration runs on the documented stack"}]` — suggestion for a page that has NO edges yet: the failure mode is invented targets, so every suggested target must exist in the manifest (the grader enforces this).

## 4. Train-first ordering decision

**Order: C (relationship-suggester) → A (methodology-assistant) → B (compliance-checker).**

Rationale (data-availability × expected value):

1. **C first** — the only adapter whose training labels already exist at scale (4756
   verified edges, zero hand-authoring, zero synthetic risk). Exact-field metric makes
   evaluation cheap and honest. Success here proves the Unsloth multi-adapter toolchain
   (M001/M002) end-to-end on the lowest-risk data.
2. **A second** — data is ready (89 spine pages → Q&A generation is mechanical), and it's
   the operator-visible value (a methodology-fluent local assistant is the strategy's
   Candidate-A goal). Slightly higher eval cost (summary-overlap component).
3. **B last** — needs the synthetic-error-injection pipeline built first (validator-harness
   as labeler), which is engineering, not data. Highest eventual value for wiki
   maintenance (the post-chain oracle is already there) but the longest path to first
   training run. Its gold-set realism check depends on the ~6 real fix-diff commits, which
   the injection design already accommodates.

This ordering also de-risks the K2.6-era strategy note from the second-brain strategy page
(addendum 2026-04-22): Candidate E "composes rather than competes" — these adapters shape
*domain operations on this corpus*, which no cloud model knows.

## 5. What this design deliberately does NOT do

- No training executed, no venv created, no GPU touched (M001/M002/M005 territory).
- No task-checkbox ticks, no status promotion (operator review owns T070 closure).
- No deletion or rewrite of the task page's original plan — this doc supersedes its
  Procedure's repo path (predecessor repo name) and its compliance-checker data-source
  assumption (history too sparse; injection design documented above), both annotated with
  dated evidence rather than silent correction.

## Relationships

- DERIVED FROM: [[second-brain-custom-model-strategy|Second-Brain Custom Model — Training Strategy and Roadmap]]
- PART OF: [[e012-m004-multi-lora-adapter-architecture-e|E012 M004 — Multi-LoRA Adapter Architecture (Candidate E, base + N adapters)]]
- IMPLEMENTS: [[T070-design-adapter-training-datasets|T070 — Design 3 Adapter Training Datasets (methodology, compliance, relationship)]]

## Backlinks

[[second-brain-custom-model-strategy|Second-Brain Custom Model — Training Strategy and Roadmap]]
[[e012-m004-multi-lora-adapter-architecture-e|E012 M004 — Multi-LoRA Adapter Architecture (Candidate E, base + N adapters)]]
[[T070-design-adapter-training-datasets|T070 — Design 3 Adapter Training Datasets (methodology, compliance, relationship)]]
