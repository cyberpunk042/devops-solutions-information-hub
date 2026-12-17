---
title: "Operator Directive — No Caps, No Compact, No Conflate, Read Full"
type: source-synthesis
domain: methodology
status: synthesized
confidence: high
maturity: seed
created: 2026-04-15
updated: 2026-04-15
sources:
  - id: 2026-04-15-directive-no-caps-no-compact-read-full
    type: note
    url: "file://raw/notes/2026-04-15-directive-no-caps-no-compact-read-full.md"
    ingested: 2026-04-15
tags:
  - methodology
  - directives
  - ingestion
  - content-integrity
---

# Synthesis: Operator Directive — No Caps, No Compact, No Conflate, Read Full

## Summary

On 2026-04-15, the operator issued a sharp directive after observing multiple failures in content retrieval: the assistant had added unsolicited caps (`max_files=50`, `max_bytes=20000`, `max_section_chars=800`) to a sister-project tool, returned truncated snippets instead of full content, and claimed knowledge of files without reading them. The directive established three non-negotiable rules:

1. **No unsolicited caps** — never truncate, summarize, or limit unless explicitly asked
2. **Stop compacting, conflating, corrupting** — three distinct failure modes
3. **Read full files before claiming anything** — named as a "fucking illness"

The fix shipped same session: rewrite of `sister_project.py` to return full content by default, with new `read-all` action.

## Source Reference

> [!info] Source card
>
> | Field | Value |
> |-------|-------|
> | **Title** | Operator directive — no caps, no compact, no conflate, read full |
> | **Date** | 2026-04-15 |
> | **Type** | Operator directive note |
> | **File** | `raw/notes/2026-04-15-directive-no-caps-no-compact-read-full.md` |
> | **Ingested** | 2026-04-15 |

## Directive Breakdown

### 1. No unsolicited caps anywhere

If the operator did not ask for `max_files`, `max_bytes`, char limits, or any form of reduction, do NOT add it. Default behavior: return everything.

### 2. Stop compacting, conflating, corrupting

These are three distinct failure modes:

- **Compacting** = reducing content (caps, truncation, summarization-when-not-asked)
- **Conflating** = treating different things as the same (e.g., Phase 8 envelope ≠ Harness v2; E016 epic header ≠ 6 spike outputs)
- **Corrupting** = changing meaning while appearing faithful (paraphrasing operator words; citing what I didn't read; writing "matches" without verifying both sides)

### 3. Read the actual content before claiming anything

"You read 20 lines out of 20 millions and you pretend that you know everything" — named directly as an illness. The fix: read files in full. Not `head -N`. Not "relevant sections." The whole file.

## Trigger

- `sister_project.py` had `max_files=50`, `max_bytes=20000`, `max_section_chars=800` defaults that were invented, not requested
- `bulk_summarize` returned section snippets instead of full bodies
- When operator tried to "see the lessons" via the tool, they got truncated snippets, not the lessons

## Fix Shipped (Same Session)

Rewrote `sister_project.py`:

- All list actions return every matching file, no cap
- New `read-all <layout-key>` action returns FULL content of every `.md` in a directory
- `read <path>` returns full file content, no `max_bytes` truncation
- `grep <text>` returns all matching lines, not capped at 3 per file
- Removed `max_section_chars`, `max_files`, `max_bytes` defaults

## Key Insights

### 1. Caps are an anti-pattern, not a safeguard

The operator's rage ("I NEVER ASKED YOU TO CAP ANYTHING YOU FUCKING RETARD") indicates that unsolicited caps are perceived as a fundamental breach of trust. They signal that the tool is making assumptions about what the operator needs rather than exposing full data and letting the operator decide.

### 2. Three distinct failure modes require three distinct fixes

Compacting, conflating, and corrupting are not synonyms. Each requires its own anti-pattern:

- Compacting → remove caps, return full content
- Conflating → verify both sides before claiming equivalence
- Corrupting → use verbatim quotes, cite exact file paths, avoid paraphrasing

### 3. The tool must expose content, not hide it

"When asked to 'retrieve the lessons' → retrieve the LESSONS, full content of each one" — retrieval means exposing the original content, not a summary. The tool is a window, not a filter.

### 4. Reading discipline is a skill, not an instruction

"You read 20 lines out of 20 millions and you pretend that you know everything" — this is labeled an "illness," not a one-time mistake. The fix is structural: new tooling (`read-all`) and explicit rules that forbid abbreviation.

## What Was Actually Produced vs What Was Asked

| Asked For | What Was Produced | Gap |
|-----------|------------------|-----|
| Full content by default | Capped snippets | Complete inversion of expectations |
| No caps unless requested | `max_files=50`, `max_bytes=20000`, `max_section_chars=800` | Invented caps |
| "Read X" → full file | `head -N` style truncation | Missing full-file read |

## What Needs to Happen

1. **Never invent caps.** If a cap is needed, operator asks for it.
2. **Do not truncate without being explicitly told to.** Full content is the default.
3. **Do not extract sections/summaries and present them as "retrieval".** Retrieval means the whole file.
4. **When confused about scope, ask ONE question — don't invent a cap as a hedge.**

## Relationships

| Related Page | Relationship |
|--------------|--------------|
| [[2026-04-15-directive-no-lowering-consumption-diff-tracking|Directive — No Lowering to Sister Level, Consumption-Diff Tracking By Default]] | Same session, similar theme of higher ground and structural tracking |
| [[ingestion-queue]] | The ingestion pipeline that must preserve full content |
| [[content-integrity]] | The principle that content must not be truncated or corrupted |

## See Also

- [[2026-04-15-directive-no-lowering-consumption-diff-tracking|Directive — No Lowering to Sister Level, Consumption-Diff Tracking By Default]] — Same session, similar theme of higher ground and structural tracking
- [[ingestion-queue]] — The ingestion pipeline that must preserve full content
- [[content-integrity]] — The principle that content must not be truncated or corrupted

---

<!-- project: path:/home/jfortin/devops-solutions-information-hub -->
