---
title: "Synthesis — Operator Directive (2026-04-15): Computed Timeline as a Gateway Command — On-Demand Cross-Project Event Views, Position-Aware Scope, and the Computed-Not-Stored Standing Rule (shipped as tools/timeline.py)"
aliases:
  - "Synthesis — Computed Timeline Gateway Directive"
  - "Operator Directive — Computed Timeline as a Gateway Command"
type: source-synthesis
domain: cross-domain
status: synthesized
confidence: high
maturity: seed
layer: 1
created: 2026-12-19
updated: 2026-12-19
sources:
  - id: directive-2026-04-15-timeline-computed-gateway
    type: directive
    file: raw/notes/2026-04-15-directive-timeline-computed-gateway.md
    title: "Operator directive — computed timeline as a gateway command (2026-04-15)"
    description: "Verbatim operator directive + confirmed design: a gateway command that COMPUTES a chronological cross-project timeline on demand (commits, lessons/patterns/decisions/syntheses/concepts, epics/tasks, directives, sessions/handoffs) with position-aware set-valued scope (self / brain / all / explicit names, comma-composed), default 7-day window, delta events for progress fields, and the standing rule that timelines are computed, never stored."
    ingested: 2026-04-15
tags:
  - operator-directive
  - gateway
  - timeline
  - computed-view
  - cross-project
  - scope
  - sister-projects
  - second-brain
  - source-synthesis
relationships:
  - verb: RELATES TO
    targets:
      - "[[src-2026-04-15-directive-project-based-source-mechanism-with-git-fallback|Synthesis — Operator Directive (2026-04-15): Project-Based Source Mechanism with Git-Remote Fallback]]"
      - "[[gateway-output-contract|Gateway Output Contract — What Good Tool Output Looks Like]]"
      - "[[gateway-tools-reference|Gateway Tools Reference — Complete Command Documentation]]"
      - "[[observe-fix-verify-loop|Pattern — Observe-Fix-Verify Loop]]"
  - verb: FEEDS INTO
    targets:
      - "[[src-openarms-first-consumer-integration-feedback-2026-04-16|Synthesis — OpenArms First Consumer Integration Feedback — Three OFV Rounds]]"
---

# Synthesis — Operator Directive (2026-04-15): Computed Timeline as a Gateway Command

## Summary

This raw note captures a verbatim operator directive from 2026-04-15, confirmed with the operator ("Yesh but just to confirm… I confirm. You can get started"), directing the construction of a **computed timeline** — a gateway command that dynamically generates a chronological view of project activity across one or more projects, with **no stored artifact and no manual digest**. The operator's opening ask was deliberately open-ended ("this was just a simple example I want something much more advanced and yet smart and simple"), then sharpened verbatim: *"not a manual timeline silly... a computed one, one demand, with the given arguments, like the rest via the gateway... you can check only your project or you can check all sister projects. do not minimize or corrupt what I said."*

The confirmed design has five pillars:

1. **Computed, not stored.** Every invocation re-reads the source of truth (git logs, wiki frontmatter, backlog, raw notes, session logs). No `wiki/timeline/` artifacts are ever written.
2. **Position-aware, set-valued scope.** `self` = the invoking project (resolved via `--wiki-root`; depends on WHERE the command runs); `brain` = the declared second-brain (from a sister that is `research-wiki`; from the wiki itself `self == brain`); `all` = every project in the brain's registry; explicit names (`openarms`, `openfleet`, `aicp`) compose freely via comma (`--scope self,brain,openarms`, duplicates collapse). Default scope differs by caller: `self` from the brain, `self,brain` from a sister.
3. **Uniform event sources per project**, reusing existing readers: commits (`git log`), lesson/pattern/decision/synthesis/concept pages (`wiki/**/*.md` frontmatter created/updated), epics/tasks (`wiki/backlog/**` frontmatter + stage transitions), directives (`raw/notes/YYYY-MM-DD-*.md`), sessions/handoffs (`docs/SESSION-*.md` or `log/YYYY-MM-DD-*.md`).
4. **Registry stays at the brain.** The brain's `sister-projects.yaml` is the single source of truth for "what projects exist"; sisters consume it via MCP callback or source_resolver fetch and never duplicate it locally.
5. **Token-bounding defaults.** Default window is 7 days ("what happened this week" is the operator's most common question); default output is title+subject+signal preview, with `--full-content` as the explicit no-caps opt-in; `--group-by date|project|type` (default date) and `--format markdown|json`.

Phase 1 adds a **delta-event enhancement**: for fields that show progress (epic `readiness: 45 → 70`, task `stages_completed` growth, page `maturity: seed → growing`), the timeline emits delta events in addition to plain snapshot events.

## Verbatim Operator Words (Sacrosanct)

> "we should be able to see a timeline. can we compute such a thing ? I would like to see the evolutions of each repo / projects and see them in time and be able to look at the lessons for example and aggregate them all in a timeline and such. […] I would also be able to see the sessions and the logs and the handoffs and such. Specs creations, plan, Epic progress, task deliveries. etc...."

> "not a manual timeline silly... a computed one, one demand, with the given armuments, like the rest via the gateway... you can check only your project or you can check all sister projects. do not minimize or corrupt what I said. But yeah you have pieces of it, just focus and remember what I said."

> "Yesh but just to confirm, self when inside another project is the self no the second-brain, the second-brain then become the backup source of config and for general cases […] for the timeline it counds as a sistem project, although we might also offer them to look at only themselves plus the second-brain […] we might want to look only at ourself, the second-brain and only one sistem project, e.g. openarms."

The third quote is the subtlety of the whole design: the operator pre-confirmed the position-aware semantics before work started — `self` from inside a sister means the *sister*, with the brain as backup config source; the timeline itself "counts as a sistem project" scope-wise; and partial scopes (self + brain + one named sister) are first-class.

## Key Insights

> [!tip] "Computed, not stored" is the load-bearing rule
> The directive explicitly rejects the digest pattern the wiki already uses for daily rollups. A stored timeline is a cache that goes stale and must be reconciled; a computed timeline is always truthful because it re-reads source of truth each call. The standing rule: **no `wiki/timeline/` artifacts, ever.** The trade-off accepted is recomputation cost per invocation, bounded by the default 7-day window.

> [!warning] Scope semantics are position-aware — the trap this directive pre-empts
> The naive implementation resolves `self` to the wiki. The operator's confirmation quote locks the correct semantics: `self` = the *invoking* project, resolved via `--wiki-root`, and `brain` = the declared second-brain. Getting this wrong would silently collapse the sister's view into the wiki's — exactly the "minimize or corrupt what I said" failure the operator called out.

> [!info] One CLI, one MCP tool, two consumers
> The design specifies both surfaces: `python3 -m tools.gateway timeline [--scope] [--since] [--until] [--type] [--group-by] [--format] [--full-content] [--wiki-root] [--brain]` and the MCP exposure `wiki_gateway_timeline(scope, since, until, types, group_by, format, full_content)`. Humans and agents consume the same computed view — consistent with the gateway-as-unified-knowledge-interface direction.

> [!tip] Delta events turn the timeline from a log into a progress instrument
> Snapshot events (`updated`) answer "what changed"; delta events (`readiness 45 → 70`) answer "how fast is it moving." Restricting deltas to progress-bearing fields keeps the event stream small while giving retros and the OFV loop something quantitative to read.

### Where the directive landed (implementation state)

The directive was implemented as **`tools/timeline.py`** — its module docstring mirrors the confirmed design line-for-line (scope model, default-by-caller, event-source table, "No stored artifact; no manual digest") and cites this raw note by path. The command is wired into the gateway CLI (`tools/gateway.py` registers a `timeline` subcommand: "Computed cross-project temporal view (commits, lessons, sessions, directives, epics, tasks)"). Downstream pages already consume it: the [[gateway-output-contract|Gateway Output Contract]] documents `gateway timeline --scope all` without a ceiling as an explicit **ANTI-PATTERN** (context flooding without operator opt-in) and maps "aggregation sweep" and "cross-ecosystem retro" workflows to `timeline`; the [[observe-fix-verify-loop|OFV pattern]] names `sister-projects.yaml + gateway contribute + gateway timeline` as the infrastructure for cross-project Verify.

## Deep Analysis

### The three standing rules beyond the command itself

The note closes with rules that outlive the feature:

1. **Timeline is computed, not stored** — architectural precedent for any future "view" the gateway grows: compute-on-demand beats stored artifacts for truthfulness.
2. **Scope semantics are position-aware** — `self`/`brain` are roles, not projects; the same string resolves differently by invocation site.
3. **Registry stays at the brain** — sisters consume `sister-projects.yaml` via MCP/source_resolver; no local duplication. This is the same single-source-of-truth principle the [[src-2026-04-15-directive-project-based-source-mechanism-with-git-fallback|project-based-source-mechanism directive]] forged the same week.

### Relationship to the same-day source-mechanism directive

Both 2026-04-15 directives attack the same weakness — the wiki's cross-project reads were ad hoc. The source-mechanism directive fixed *where* sources resolve (registry + resolver + git fallback); the timeline directive fixed *what* can be asked across projects (a unified temporal query). Together they form the read-side infrastructure of the second-brain integration chain: locate any sister's data, then aggregate it along time.

### CLI shape as specified

```
python3 -m tools.gateway timeline
    [--scope LIST]                 # default: self (from brain) or self,brain (from sister)
    [--since DATE|DURATION]        # default: 7d
    [--until DATE|DURATION]
    [--type LIST]                  # lesson,pattern,decision,synthesis,epic,task,session,directive,commit
    [--group-by date|project|type] # default: date
    [--format markdown|json]
    [--full-content]               # no-caps: include full event body
    [--wiki-root PATH] [--brain PATH]
```

## Open Questions

> [!question] Does the 7-day default + `--scope all` combination need a hard event ceiling in the tool itself?
> The Gateway Output Contract names unbounded `timeline --scope all` as an anti-pattern, but the contract is documentation, not enforcement. A `--max-events` cap with a truncation receipt would make the anti-pattern structurally impossible rather than merely discouraged. (Requires: reading tools/timeline.py's output path for any existing ceiling.)

## Relationships

- RELATES TO: [[src-2026-04-15-directive-project-based-source-mechanism-with-git-fallback|Synthesis — Project-Based Source Mechanism Directive]] — same-day read-side companion directive
- RELATES TO: [[gateway-output-contract|Gateway Output Contract]] — consumes timeline; names unbounded scope as anti-pattern
- RELATES TO: [[gateway-tools-reference|Gateway Tools Reference]] — gateway command surface documentation
- RELATES TO: [[observe-fix-verify-loop|Pattern — Observe-Fix-Verify Loop]] — timeline is cross-project Verify infrastructure
- FEEDS INTO: [[src-openarms-first-consumer-integration-feedback-2026-04-16|Synthesis — OpenArms First Consumer Integration Feedback]] — OFV rounds exercised the gateway read tools

## Backlinks

[[src-2026-04-15-directive-project-based-source-mechanism-with-git-fallback|Synthesis — Project-Based Source Mechanism Directive]]
[[gateway-output-contract|Gateway Output Contract]]
[[Gateway Tools Reference]]
[[Pattern — Observe-Fix-Verify Loop]]
[[src-openarms-first-consumer-integration-feedback-2026-04-16|Synthesis — OpenArms First Consumer Integration Feedback]]
