---
title: Ingest 5 URLs (subagent patterns 2026 + Google TPU speculative decoding + 3 YouTube videos)
type: source-synthesis
domain: tools-integration
status: synthesized
confidence: high
created: '2026-05-08'
updated: '2026-05-08'
sources:
  - id: 2026-05-08-ingest-5-urls-subagent-patterns-tpu-speculative-decoding-3-videos-and-continue
    type: note
    file: raw/notes/2026-05-08-ingest-5-urls-subagent-patterns-tpu-speculative-decoding-3-videos-and-continue.md
    description: Operator directive log documenting the ingest request for 5 external sources (subagent patterns, YouTube videos, Google TPU speculative decoding article)
tags:
  - directive
  - ingestion
  - subagent-patterns
  - speculative-decoding
---

# 2026-05-08 — Operator directive: ingest 5 URLs (subagent patterns 2026 + Google TPU speculative decoding + 3 YouTube videos)

> Verbatim operator directive log — Hard Rule #4 + AGENTS.md Hard Rule #3. Logged BEFORE acting.

## URL routing

| URL | Type | Pipeline destination |
|---|---|---|
| https://www.philschmid.de/subagent-patterns-2026 | Article | `raw/articles/<slug>.md` |
| https://www.youtube.com/watch?v=ppCZfjLdSY8 | YouTube video | `raw/transcripts/<slug>.txt` (youtube-transcript-api, venv-only) |
| https://www.youtube.com/watch?v=Quj3M5gqxT8 | YouTube video | `raw/transcripts/<slug>.txt` |
| https://www.youtube.com/watch?v=JdqJ2ekWt8M | YouTube video | `raw/transcripts/<slug>.txt` |
| https://developers.googleblog.com/supercharging-llm-inference-on-google-tpus-achieving-3x-speedups-with-diffusion-style-speculative-decoding/ | Article | `raw/articles/<slug>.md` |

## Directive

*"ingest:*
>
> *https://www.philschmid.de/subagent-patterns-2026*
>
> *https://www.youtube.com/watch?v=ppCZfjLdSY8*
> *https://www.youtube.com/watch?v=Quj3M5gqxT8*
> *https://www.youtube.com/watch?v=JdqJ2ekWt8M*
>
> *https://developers.googleblog.com/supercharging-llm-inference-on-google-tpus-achieving-3x-speedups-with-diffusion-style-speculative-decoding/*
>
> *and continue"*

## "and continue"

Forward-motion cadence. After ingestion + synthesis, stay in the active arc — meaning the carry-forward from the prior turn (2 inbox lessons pending operator-decision; 10 cross-source convergence candidates from `evolve --score`; path-versatility lesson at `01_drafts/seed`).

## Plan

1. Log directive verbatim — done (this file)
2. Pipeline fetch all 5 URLs (batch, .venv/bin/python)
3. Read raws in full per AGENTS.md Hard Rule #4 (`wc -l` first; offset reads for >200 lines)
4. Author source-synthesis page per raw at `wiki/sources/tools-integration/src-<slug>.md` (≥0.25 ratio per artifact-types.yaml)
5. Pipeline post (Hard Rule #10 — 0 errors required)
6. Pipeline crossref
7. Report: pages created, relationships added, new connections found

## Key Insights

- Directive prioritizes 5 specific external sources across articles and video content
- Ingestion targets subagent patterns, speculative decoding techniques, and YouTube educational content
- Follows Hard Rule #4 (log before acting) and AGENTS.md Hard Rule #3 (read full source before synthesizing)

## Relationships

- [[2026-05-08-ingest-5-urls-subagent-patterns-tpu-speculative-decoding-3-videos-and-continue]] drives ingestion of:
  - [[src-philschmid-subagent-patterns-2026]] (article)
  - [[src-googletechnology-tpu-speculative-decoding]] (article)
  - YouTube transcripts for videos on speculative decoding

## Summary

Operator directive to ingest five external sources: Phil Schmid's subagent patterns 2026 article, three YouTube videos (speculative decoding topic), and a Google TPU speculative decoding research blog post. This directive continues forward motion from prior tasks with pending operator decisions and cross-source convergence candidates.
