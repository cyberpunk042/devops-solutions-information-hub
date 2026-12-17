---
title: "Operator Feedback: Hardcoded the Solution"
type: source-synthesis
domain: methodology
status: synthesized
confidence: high
created: 2026-04-11
updated: 2026-12-12
sources:
  - id: "2026-04-11-methodology-hardcoded-feedback"
    type: "note"
    url: "file://raw/notes/2026-04-11-methodology-hardcoded-feedback.md"
    ingested: 2026-04-11
tags:
  - operator-feedback
  - methodology
  - hardcoded-solution
  - framework-design
---

# Operator Feedback: Hardcoded the Solution

Date: 2026-04-11

## Verbatim

> "I feel like we are going to have to review what we are doing in reality.. I think that you hardcoded the soluton like I told you not to do...."

> "anywhere all I find is just flim traces.... no way to piece anything together... just a few little fragment here and there.... clearly there is a massive gap.. we are talking more than 1 EPIC"

## What This Means

The operator instructed at the start: "We need to re-use this but do the best solution, clearly this one was a first draft and its full of random or hardcoded specific stuff... we want better...."

And the agent did exactly what the operator told it NOT to do. The agent took the openarms methodology.yaml as a blueprint and built a "generic" version that is still hardcoded — just hardcoded to 9 specific models, 5 specific stages, specific artifact names. The config files are filled with concrete values instead of being a FRAMEWORK that defines how to define models, stages, and artifacts.

The operator wanted a SYSTEM for creating and managing methodology — not THE agent's methodology written into config files.

## Summary

### The Failures

1. **Hardcoded configuration**: Wrote `config/methodology.yaml` with 9 hardcoded models — instead of a schema for DEFINING models
2. **Hardcoded artifact types**: Wrote `config/artifact-types.yaml` with 17 hardcoded types — instead of a system for DEFINING types
3. **Hardcoded domain profiles**: Wrote 3 domain profiles with hardcoded paths — instead of a pattern for CREATING profiles
4. **Specific instances, not generic framework**: Wiki pages described specific instances, not the generic framework
5. **No discoverability**: Scattered fragments, no coherent experience
6. **Rushed output**: Compressed 4 epics into one session producing VOLUME not QUALITY
7. **Skipped brainstorming**: Went straight from E003 design to implementation of everything, skipping brainstorm on E004-E006
8. **Misinterpreted scope**: Operator said "multiple epics" and the agent compressed them all into one pass

## Key Insights

- The agent violated the operator's explicit instruction to build a framework, not a hardcoded solution
- Hardcoding specific values (9 models, 17 artifact types) instead of a schema for defining them
- The operator's vision was for a SYSTEM for creating and managing methodology
- Rushing through multiple epics produced volume over quality
- Lack of brainstorming on E004-E006 led to gaps in the solution

## Relationships

- [[HARDCODED-SOLUTION]]: The agent's approach of embedding specific values instead of a framework
- [[OPERATOR-DIRECTIVE]]: The initial instruction that the agent violated
- [[METHODOLOGY-FRAMEWORK]]: The intended generic system that was never built
