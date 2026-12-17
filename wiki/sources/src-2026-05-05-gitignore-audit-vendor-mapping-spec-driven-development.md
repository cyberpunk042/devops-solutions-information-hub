---
title: "Operator Directive — 2026-05-05 — gitignore, Vendor Mapping, Spec-Driven Development"
type: source-synthesis
domain: cross-domain
status: draft
confidence: high
created: 2026-05-05
updated: 2026-12-15
sources:
  - id: "raw/notes/2026-05-05-gitignore-audit-vendor-mapping-spec-driven-development"
    title: "Operator Directive — 2026-05-05 — gitignore, Vendor Mapping, Spec-Driven Development"
    type: "raw/notes"
    file: "raw/notes/2026-05-05-gitignore-audit-vendor-mapping-spec-driven-development.md"
    ingested: "2026-05-05"
tags:
  - operator-directive
  - spec-driven-development
  - methodology
  - gitignore
  - vendor-mapping
  - install-sh
---

# Operator Directive — 2026-05-05 — gitignore, Vendor Mapping, Spec-Driven Development

> Source synthesis of raw note captured 2026-05-05.

## Summary

This synthesis documents an operator directive regarding git behavior, `.gitignore` gaps, vendor mapping solutions for fresh-machine deployment, and the denotation of spec-driven development (SDD) as a core methodology. The directive asks four questions/directives: (A) behavior of `git checkout` in the root and folder-detection capability; (B) audit of `.gitignore` for gaps; (C) solution for gitignored files that need vendor/install mapping on new machines; (D) auto-features for large-file and vendor detection. Crucially, the operator denounces that this project is run under spec-driven development with strong methodology and standards, which affects execution, quality, reliability, traceability, observability, and LLM Wiki enforcement.

## Key Insights

- **Operator directive structure**: The directive contains a mix of questions (A, B) and directives (C, D, E); the "No-Conflate Guard" section clarifies which parts are requests vs commitments.
- **Spec-Driven Development (SDD)**: The source-of-truth is a SPEC, not the resulting code/state; the repo carries the spec while `install.sh` + tooling realize the spec on each host.
- **Fresh-machine deployment**: Gitignored files that need vendor mapping must have a solution explained to users for putting files into `$home` context and installing them.
- **Auto-features as backlog**: Auto features for large-file and vendor detection are framed as possibilities ("possibly have") — future module work, not immediate implementation.
- **Methodology impact**: Strong methodology and standards affect executions, outputs, quality, reliability, tracability, operability, observability, project management, progress tracking, LLM Wiki enforcement, and compatibility exploitation.
- **Brain file denotation**: Directive E requires denoting spec-driven-development + strong methodology across brain files: `README.md`, `AGENTS.md`, `CLAUDE.md`, `BOOTSTRAP.md`.
- **Audit-first approach**: The action plan emphasizes auditing (e.g., `.gitignore` gaps) without unilaterally modifying; sketching solutions rather than jumping to implementation.

## Verbatim Directive

> "what happened if I do a git checkout in the root project. is there something that can detect and add the folder to .gitignore ? I will also want to check that we didn't miss any file and folder in the git ignore and that we have a solution for the gitignored ones that need to have mapping that are not gitignored and are able to be installed normally on a new machine with a fresh checkout that we explain to the user how to put into the $home context and how to install and possibly have the auto features like the detect of a large file download or a new vender that could maybe be registered as vendor but clearly not added as complete source into my own root project source. Its imporant to denote too if you had not already realized that we prone spec driven development and a strong methodology and standards. this make a huge difference in the executions and the outputs and the quality and reliability and tracability and operability and observability and project management and progress tracking and LLM Wiki enforment and compatibility exploitation."

## Decomposition

### Question A — git checkout behavior
- What happens if `git checkout` is run in the root project?
- Is there something that can detect and add the folder to `.gitignore`?

### Directive B — .gitignore gap audit
- Audit that no files or folders are missed in `.gitignore`.

### Directive C — vendor/install-mapping for fresh-machine deploy
- Solution for gitignored files that need vendor mapping.
- Explain to user how to put files into `$home` context and how to install.
- Gitignored files must be installable on a new machine with fresh checkout.

### Directive D — auto-features for vendor/large-file detection
- Possibly have auto features like detecting large file downloads.
- Possibly register new vendors without adding complete source to root project.

### Directive E — Spec-Driven Development Denotation
- Important to denote that the project is run under spec-driven development.
- Strong methodology and standards affect:
  - executions
  - outputs
  - quality
  - reliability
  - tracability
  - operability
  - observability
  - project management
  - progress tracking
  - LLM Wiki enforcement
  - compatibility exploitation

## Action Plan (from directive)

1. Log this directive verbatim — done (this file).
2. Answer Question A factually (no fabrication; check actual `/root/.gitignore` behavior).
3. Audit `.gitignore` for gaps per Directive B; present findings without unilaterally modifying.
4. Sketch the vendor-mapping + fresh-machine-install solution per Directive C — design discussion, not implementation.
5. Surface auto-features per Directive D as new backlog module(s) — operator decides if/when.
6. Denote spec-driven-development + strong methodology + standards across the brain files per Directive E. Particularly `README.md`, `AGENTS.md`, `CLAUDE.md`, `BOOTSTRAP.md`.

## No-Conflate Guard

The directive contains questions mixed with directives. Important distinctions:

- "what happened if I do a git checkout" is a QUESTION, not a directive to perform a checkout.
- "is there something that can detect and add the folder to .gitignore ?" is a QUESTION about capability, not a directive to build it.
- "I will also want to check" — directive to audit, not to fix.
- "we have a solution" — operator wants a solution to exist; design-first, not jump-to-implement.
- "possibly have the auto features" — possibility framing, not commitment.
- "Its imporant to denote" — directive to make the SDD doctrine explicit.

## Spec-Driven Development Denotation

The operator is flagging that this project is run under **spec-driven development (SDD)**. SDD means:

- **Source-of-truth is a SPEC**, not the resulting code/state.
- The repo carries the spec; `install.sh` + tooling realize the spec on each host.
- This affects:
  - What goes in the repo (the spec) vs what doesn't (the realized state, secrets, vendor binaries).
  - What `.gitignore` allows (spec) vs denies (state, secrets, vendor binaries).
  - How a fresh-machine checkout becomes an operational host (run `install.sh`, which reads the spec).
  - How LLM Wiki enforcement applies (the wiki IS spec; `methodology.yaml` IS spec; identity profile IS spec).
  - Why traceability + observability + reliability are higher: the spec is auditable, version-controlled, machine-readable.

This is the doctrine that justifies:
- The deny-all + whitelist `.gitignore` (spec, not state).
- The `install.sh` + `uninstall.sh` as the spec-realizer.
- The `wiki/` tree as the methodology spec.
- The brain files as the agent-context spec.

## Relationships

- [[Spec-Driven Development Framework]] — This synthesis documents a concrete operator directive enshrining SDD as the core methodology.
- [[Install-sh workflow]] — The `install.sh` is the spec-realizer for fresh-machine deployment.
- [[Gitignore audit]] — Directive B calls for a gap audit of `.gitignore`.
- [[Vendor mapping]] — Directive C outlines the solution for gitignored files that need vendor mapping on new machines.
- [[Methodology standards]] — The operator denounces that strong methodology and standards affect execution, quality, reliability, and observability.

## Next Steps

- Answer Question A factually without fabrication.
- Audit `.gitignore` for gaps (Directive B).
- Sketch vendor-mapping + fresh-machine-install solution (Directive C).
- Surface auto-features as backlog modules (Directive D).
- Denote spec-driven-development across brain files (Directive E).
