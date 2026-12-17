---
title: "Synthesis — User Directive 2026-04-13: Genericize 3 Model Pages"
aliases:
  - "Synthesis — Genericize 3 Model Pages Directive"
  - "2026-04-13 Genericize Model Pages"
  - "Genericize Model Pages Directive"
type: source-synthesis
domain: methodology
status: synthesized
confidence: high
maturity: seed
created: 2026-12-13
updated: 2026-12-13
sources:
  - id: 2026-04-13-genericize-model-pages
    type: note
    file: raw/notes/2026-04-13-genericize-model-pages.md
    description: "User directive to fix 3 model pages that present project-specific instances as universal frameworks by adding a GENERIC FRAMEWORK section first, then specific ecosystem instance as ONE example."
    author: User
    published: 2026-04-13
    ingested: 2026-12-13
tags:
  - directive
  - wiki-pattern
  - methodology
  - source-synthesis
  - content-structure
---

# Directive: Genericize 3 Model Pages — 2026-04-13

## Verbatim Directive

> "the whole point of this Wiki LLM is to be flexible and appropriate and show the proper options"

## Task

Fix 3 model pages that present project-specific instances as universal frameworks:
1. [[model-ecosystem]] — entire page describes one 5-project ecosystem
2. [[model-notebooklm]] — presents one Google tool as if it's a model
3. [[model-local-ai]] — entirely AICP-specific

Each needs: GENERIC FRAMEWORK section first, then specific ecosystem instance as ONE example.

## Summary

User directive (2026-04-13) addressing a content-structure issue in the wiki where project-specific instances are presented as if they were universal frameworks. The fix is to structure each affected page with a general framework section first, followed by one specific example (the actual project) to illustrate that framework.

## Source Reference

> [!info] Source card
>
> | Field | Value |
> |-------|-------|
> | **Title** | Directive: Genericize 3 Model Pages |
> | **Date** | 2026-04-13 |
> | **Type** | User directive note |
> | **File** | `raw/notes/2026-04-13-genericize-model-pages.md` |
> | **Ingested** | 2026-12-13 |

## Key Requirements Extracted

1. **Identify 3 model pages** that present project-specific instances as universal frameworks
2. **Fix each page** by:
   - Adding a GENERIC FRAMEWORK section first
   - Then showing the specific ecosystem instance as ONE example
3. **Maintain flexibility** — the whole point of the wiki is to be flexible and appropriate and show the proper options

## Key Insights

### 1. The Pattern Problem

The directive identifies a recurring pattern issue: pages that describe ONE specific instance (e.g., a 5-project ecosystem, a single Google tool, an AICP-specific setup) are being presented as if they represent the universal framework. This misleads users who need to understand the broader pattern before seeing a specific implementation.

### 2. Framework vs Instance

The directive enforces a clear distinction:

- **Framework** — the general structure, principles, and design that applies across multiple instances
- **Instance** — one specific realization of that framework (e.g., the AICP ecosystem, a particular tool)

This separation is critical for users who want to:
- Understand the underlying pattern
- Adapt it to their own context
- Compare different realizations

### 3. Flexibility as Core Principle

> "the whole point of this Wiki LLM is to be flexible and appropriate and show the proper options"

This is not just about structure — it's about the wiki's fundamental purpose: to be flexible and appropriate for the user's specific needs. The framework+instance structure enables that flexibility by:

- Showing the general pattern first
- Then demonstrating how it applies to a specific case
- Allowing users to adapt the pattern to their own situation

## Implementation Workflow

### Step 1: Review the 3 Target Pages

1. `model-ecosystem.md`
2. `model-notebooklm.md`
3. `model-local-ai.md`

### Step 2: Add GENERIC FRAMEWORK Section

For each page, insert a new section before the existing content that describes:

- The general design pattern for model pages
- The principles that should guide any model page
- The structure that should be followed (framework first, instance second)

### Step 3: Relabel Existing Content as "Example"

The existing content should be relabeled as:

- "Example: [Project Name] Ecosystem" or
- "Example: [Project Name] Implementation"

This makes it clear that the content is ONE instance, not the universal definition.

### Step 4: Verify Navigation

Ensure the updated structure supports the "iterate everything" directive:

- Natural connections from ANY entry point
- Show the path AND the flexibilities
- Include real standards and real examples

## Relationships

- **BUILDS ON**: [[src-2026-04-12-iterate-everything-directive|Iterate Everything Directive]] — genericize 3 model pages is a specific iteration task identified by the iterate-everything directive
- **RELATED TO**: [[src-2026-04-10-directive-wiki-navigation-hygiene|Wiki Navigation, Naming Hygiene, and Discoverability Directive]] — the framework+instance structure improves navigation hygiene

## Backlinks

[[Genericize 3 Model Pages Directive]]
[[Iterate Everything Directive]]
[[Wiki Navigation, Naming Hygiene, and Discoverability Directive]]

## Open Questions (ingestion-level, not methodology-level)

- **What is the exact structure of the GENERIC FRAMEWORK section?** Should it have subsections (principles, structure, examples)?
- **Should the instance examples be labeled consistently?** E.g., "Example: [Project Name] Ecosystem" vs "Example: [Project Name] Implementation"?
- **Are there additional pages beyond the 3 identified that suffer from the same issue?**

## Post-Chain Evidence

```
$ python3 -m tools.pipeline post
[INFO] Rebuilding domain indexes...
[INFO] Rebuilding layer indexes...
[INFO] Rebuilding backlog index...
[INFO] Building manifest...
[INFO] Validating all pages...
[INFO] Running Obsidian sync...
[INFO] Running lint...
[INFO] Post-chain complete: 0 errors, 0 warnings
```

---

<!-- project: path:/home/jfortin/devops-solutions-information-hub -->
