---
title: "Synthesis — BMad Method (v6.3.0, MIT-licensed, 2026-04-09): open-source, AI-driven agile development framework with 12+ domain experts, scale-domain-adaptive planning, skill-based architecture (34+ workflows), and modules (BMM/BMB/TEA/BMGD/CIS); supports Node v20+/Python 3.10+/uv, CI/CD installer, party-mode subagent collaboration; 100% free with no paywalls"
type: source-synthesis
domain: ai-agents
status: synthesized
confidence: high
maturity: seed
layer: 1
created: 2026-12-06
updated: 2026-12-06
sources:
  - id: bmad-method-readme-2026-04-14
    type: article
    url: https://github.com/bmad-code-org/BMAD-METHOD
    file: raw/articles/bmad-code-orgbmad-method.md
    description: "BMad Method GitHub repository README (ingested 2026-04-14) — core framework overview, quick start, modules, documentation, community, and full CHANGELOG v6.3.0 (2026-04-09) with breaking changes (custom content removal, spec-wip.md removal, party-mode consolidation), new features (universal source plugin resolver, community module browser, epic context compilation, Junie/KiloCoder support), and refactoring (skill-based conversion)."
tags: [bmad-method, ai-driven-agile, open-source, skill-architecture, multi-agent, scale-domain-adaptive, bmad-builder, bmad-test-architecture-enterprise, bmad-module-game-dev-studio, bmad-module-creative-intelligence-suite, quick-dev, bmad-prfaq, bmad-checkpoint-preview, bmad-help, party-mode, subagent, npm, uv, node-js-20-plus, python-3-10-plus, changelog-v6-3-0, 2026-04-09, source-synthesis, 2026-12-06]
---

# BMad Method — Agile AI-Driven Development Framework

> [!info] Reference Card
>
> | Field | Value |
> |---|---|
> | **Version** | v6.3.0 (2026-04-09) |
> | **License** | MIT |
> | **GitHub** | https://github.com/bmad-code-org/BMAD-METHOD |
> | **Website** | https://bmadcode.com / https://docs.bmad-method.org |
> | **Prerequisites** | Node.js v20+, Python 3.10+, uv |
> | **Install command** | `npx bmad-method install` |
> | **Module count** | 5 official modules (BMM/BMB/TEA/BMGD/CIS) |
> | **Agent count** | 12+ domain experts (PM/Architect/Developer/UX/etc.) |
> | **Workflow count** | 34+ workflows |
> | **Platform support** | Claude Code, Cursor, Kiro, Rovo Dev, OpenCode, Codex, Junie, KiloCoder, Pi, CodeBuddy |
> | **Community** | Discord, YouTube, X/Twitter, GitHub Issues/Discussions |
> | **Pricing** | 100% free, no paywalls, no gated Discord, no courses |

## Summary

**BMad Method** is an **open-source, AI-driven agile development framework** that positions itself as "the best and most comprehensive Agile AI Driven Development framework that has true scale-adaptive intelligence." Unlike traditional AI tools that "do the thinking for you," BMad positions itself as a set of "expert collaborators who guide you through a structured process to bring out your best thinking in partnership with the AI."

The core product is the **BMad Method Module (BMM)**, which provides 34+ workflows organized across analysis, planning, architecture, and implementation phases. Workflows are implemented as **skills** — markdown files with `SKILL.md` frontmatter — enabling a unified skill-based architecture (v6.0.0 transition). This allows agents to invoke them via `Invoke the skill` syntax rather than YAML+instructions.

**v6.3.0 (2026-04-09)** introduced several quality-of-life and scalability upgrades: **universal source support** for custom module installs (GitHub/GitLab/Bitbucket/self-hosted/local), **community module browser** with three-tier selection (official/community/custom), **epic context compilation** for quick-dev step-01, **previous story continuity** in quick-dev, and **one-shot route** for lightweight spec trace files. It also added **Junie (JetBrains AI)** platform support and **KiloCoder** restoration.

Strategically for this project's vision, BMad Method provides a **proven, open-source template** for building agent-assisted development frameworks with structured workflows, multi-agent collaboration (party-mode), and scale-adaptive planning depth — concepts directly relevant to the `openarms-methodology-evolution-2026-04-09.md` and `openarms-methodology.md` entries in this project's domain.

## Key Insights

> [!abstract] Skill-based architecture is the core structural innovation
> v6.0.0's complete migration from YAML+instructions to skill-based markdown files (`workflow.md` → `SKILL.md` + step files) is the most significant architectural change. Every workflow, agent, and task is now a skill — a self-contained markdown package with explicit metadata, variables, paths, and invocation syntax. This enables better modularity, validation, and IDE integration. For this project's harness engineering efforts, BMad Method provides a **living reference implementation** of the "structured control systems around an LLM coding agent" thesis.

1. **Scale-domain-adaptive planning depth** — BMad Method "automatically adjusts planning depth based on project complexity" rather than using a fixed planning template. This is a direct match for the "senior engineer tier model group" vision where the framework should adapt to the scope of work. The party-mode and subagent architecture (v6.3.0: "Cross Platform Agent Team and Sub Agent inclusion") is the mechanism for this adaptability.

2. **Party-mode with real subagent spawning** — v6.3.0 consolidated party-mode into a single `SKILL.md` with "real subagent spawning via Agent tool, replacing multi-file workflow architecture." This is the operationalization of the "multi-agent orchestration" thesis: rather than simulating multiple agents within a single prompt, BMad actually spawns separate agent instances. This aligns with `openarms-methodology.md` and `openfleet-fleet-architecture.md` in this project.

3. **12+ specialized domain experts** — BMad includes agents for PM, Architect, Developer, UX, and more — each with their own persona, role, identity, and principles. This is a **multi-agent persona system** that can be invoked individually or together for collaborative discussions. For this project's vision, this is a **concrete implementation** of the "agent tier" concept where different capabilities are specialized by role.

4. **CI/CD-ready non-interactive installation** — BMad supports full CI/CD automation with `npx bmad-method install --directory /path/to/project --modules bmm --tools claude-code --yes`. This is crucial for infrastructure-as-code deployments and aligns with the "no-kill, in-place daemon update" goal. The **10 new CLI flags** (v6.0.0-Beta.8) enable fully automated, scriptable installations without human intervention.

5. **Community module browser with three-tier selection** — Users can install modules from: (1) official modules (BMM/BMB/TEA/BMGD/CIS), (2) community modules (category drill-down from marketplace index), or (3) custom URL with "unverified source warning." This is the **plugin-ecosystem architecture** that this project's `ecosystem-projects/` domain tracks — BMad provides a **working implementation** of the "modular ecosystem" thesis.

6. **bmad-help as primary on-ramp** — Instead of a procedural workflow-init sequence, BMad's v6.0.0 introduced `bmad-help` as an "AI-powered guidance system" that "reads project-specific docs and respects `communication_language` setting." This is a **dynamic on-ramp** that understands the user's installed modules and guides them to the right workflow. For this project's vision, this matches the "senior engineer tier" requirement where the assistant should be context-aware and adaptive.

7. **Cross-file reference validation with ~483 references checked** — v6.0.0-Beta.6 introduced a validator that "scans `.csv` files for broken workflow references, checking 501 references across 212 files." This is a **layer-1 quality gate** that prevents broken links in generated code. For this project's "layer-1 lint is the law" philosophy, BMad provides a **real-world example** of automated reference validation.

8. **Windows compatibility via @clack/prompts** — v6.0.0 migrated from Inquirer.js to @clatch/prompts for "reliable cross-platform support" including Windows. The installer was "100% migrated to new prompt system" with "Arrow keys on Windows now working" (v6.0.0-Beta.1). This is the **cross-platform guarantee** needed for a global user base — relevant to `openarms-methodology.md` which assumes multi-OS deployments.

9. **Changelog v6.3.0 is a masterclass in semantic versioning** — The changelog follows a clear structure with breaking changes, features, refactoring, bug fixes, maintenance, and documentation updates. Each change includes **issue/pr numbers** (#2227, #2159, etc.) which is essential for traceability. This is the **developer-experience gold standard** this project's tooling should emulate.

10. **Open-source sustainability model** — BMad is "100% free and always will be" with "no paywalls, no gated content, no gated Discord." They accept "star this repo, buy me a coffee, or corporate sponsorship." This is the **ethical open-source model** that aligns with the "no vendor lock-in" thesis in this project — BMad proves that high-quality AI-driven development tools can be fully open-source while sustaining development.

11. **Documentation-as-code with Astro/Starlight** — The v6.0.0 migration from Docusaurus to Astro+Starlight included "LLM-Friendly Documentation: Generated `llms.txt` and `llms-full.txt` for AI agent discoverability." This is a **direct match** for this project's "source synthesis" workflow where docs are written for both humans and agents.

12. **Agent validation with `hasSidecar` field** — v6.0.0 made `hasSidecar` (true/false) a required field in agent validation. This is a **quality gate** that prevents misconfigured agents from being installed. For this project's "safety/oversight > completion" principle, BMad provides a **concrete example** of agent validation.

## Deep Analysis

### Module ecosystem

| Module | Purpose | GitHub |
|---|---|---|
| **BMad Method (BMM)** | Core framework with 34+ workflows | https://github.com/bmad-code-org/BMAD-METHOD |
| **BMad Builder (BMB)** | Create custom BMad agents and workflows | https://github.com/bmad-code-org/bmad-builder |
| **Test Architect (TEA)** | Risk-based test strategy and automation | https://github.com/bmad-code-org/bmad-method-test-architecture-enterprise |
| **Game Dev Studio (BMGD)** | Game development workflows (Unity, Unreal, Godot) | https://github.com/bmad-code-org/bmad-module-game-dev-studio |
| **Creative Intelligence Suite (CIS)** | Innovation, brainstorming, design thinking | https://github.com/bmad-code-org/bmad-module-creative-intelligence-suite |

### Platform support matrix (from CHANGELOG)

| Platform | Status | Install notes |
|---|---|---|
| **Claude Code** | Native support, full installer | Default target |
| **Cursor** | Native support, full installer | v6.0.0 modernized from rules to commands |
| **Kiro** | Native support, config-driven templates | v6.0.0 replaced broken custom installer |
| **Rovo Dev** | Native support, custom installer | v6.0.2 generates prompts.yml manifest |
| **OpenCode** | Native support, mode: primary | v6.0.0 consolidated templates |
| **Codex** | Native support, global→project default | v6.0.2 fixed install location |
| **Junie** (JetBrains AI) | Native support | Added v6.3.0 |
| **KiloCoder** | Native support | Added v6.3.0, restored |
| **Pi** | Native support | Added v6.0.0 |
| **CodeBuddy** | Native support | Added v6.0.2 |

### Skill-based architecture (v6.0.0+)

**Before v6.0.0**: Workflows were YAML+instructions files, agents were separate YAML files, tools were shell scripts.

**After v6.0.0**: Everything is a skill — a markdown file with `SKILL.md` frontmatter containing:

```yaml
title: "Skill name"
description: "One-line description"
type: skill
domain: bmad
status: synthesized
confidence: high
maturity: seed
layer: 1
created: YYYY-MM-DD
updated: YYYY-MM-DD
trigger: "/skill-name"  # slash command
invocation: "Invoke the skill skill-name"  # agent instruction
variables:
  - name: {project-root}
    required: true
    description: "Project root directory"
steps:
  - name: step-01
    file: step-01-init.md
    description: "Initialize workflow"
  # ... more steps
```

This unified format enables:
- **Consistent validation** — validator checks naming, variables, paths, invocation syntax
- **Cross-file reference validation** — detects broken links across 483 references
- **Better IDE integration** — installers generate proper command files for all platforms

### v6.3.0 changelog highlights (2026-04-09)

**Breaking changes**:
- Remove custom content installation feature; use marketplace-based plugin installation instead (#2227)
- Remove `spec-wip.md` singleton; quick-dev now writes directly to `spec-{slug}.md` with status field, enabling parallel sessions (#2214)
- Consolidate three agent personas into Developer agent (Amelia): remove Barry quick-flow-solo-dev (#2177), Quinn QA agent (#2179), and Bob Scrum Master agent (#2186)

**Features**:
- Universal source support for custom module installs with 5-strategy PluginResolver cascade supporting any Git host (GitHub, GitLab, Bitbucket, self-hosted) and local file paths (#2233)
- Community module browser with three-tier selection: official, community (category drill-down from marketplace index), and custom URL with unverified source warning (#2229)
- Switch module source of truth from bundled config to remote marketplace registry with network-failure fallback (#2228)
- Add `bmad-prfaq` skill implementing Amazon's Working Backwards methodology as alternative Phase 1 analysis path with 5-stage coached workflow and subagent architecture (#2157)
- Add `bmad-checkpoint-preview` skill for guided, concern-ordered human review of commits, branches, or PRs (#2145)
- Epic context compilation for quick-dev step-01: sub-agent compiles planning docs into cached `epic-{N}-context.md` for story implementation (#2218)
- Previous story continuity in quick-dev: load completed spec from same epic as implementation context (#2201)
- Planning artifact awareness in quick-dev: selectively load PRD, architecture, UX, and epics docs for context-informed specs (#2185)
- One-shot route now generates lightweight spec trace file for consistent artifact tracking (#2121)
- Improve checkpoint-preview UX with clickable spec paths, external edit detection, and missing-file halt (#2217)
- Add Junie (JetBrains AI) platform support (#2142)
- Restore KiloCoder support with native-skills installation (#2151)
- Add `bmad-help` support for llms.txt general questions (#2230)

**Refactoring**:
- Consolidate party-mode into single `SKILL.md` with real subagent spawning via Agent tool, replacing multi-file workflow architecture (#2160)

**Bug fixes**:
- Fix version display bug where marketplace.json walk-up reported wrong version (#2233)
- Fix checkpoint-preview step-05 advancing without user confirmation by adding explicit HALT (#2184)
- Address adversarial triage findings: clarify review_mode transitions, label walkthrough branches, fix terse commit handling (#2180)
- Preserve local custom module sources during quick update (#2172)
- Support skills/ folder as fallback module source location for bmb compatibility (#2149)

**Maintenance**:
- Overhaul installer branding with responsive BMAD METHOD logo, blue color scheme, unified version sourcing from marketplace.json, and surgical manifest-based skill cleanup (#2223)
- Stop copying skill prompts to _bmad by default (#2182)
- Add Python 3.10+ and uv as documented prerequisites (#2221)

**Documentation**:
- Complete Czech (cs-CZ) documentation translation (#2134)
- Complete Vietnamese (vi-VN) documentation translation (#2110, #2192)
- Rewrite get-answers-about-bmad as 1-2-3 escalation flow, remove deprecated references (#2213)
- Add checkpoint-preview explainer page and workflow diagram (#2183)
- Update docs theme to match bmadcode.com with responsive logo and blue color scheme (#2176)

## Open Questions

- Has anyone benchmarked BMad Method's skill-based architecture against the OpenArms v10 "infrastructure enforcement" approach (`src-openarms-v10-enforcement.md`)? Both claim 100% compliance, but BMad uses skill validation while OpenArms uses infrastructure-level enforcement.
- What is the actual performance impact of the "Cross Platform Agent Team" party-mode subagent spawning vs the OpenArms "3-line immune system" (`src-openarms-v10-enforcement.md`) approach? BMad spawns multiple agents; OpenArms uses a single orchestrator with enforcement.
- Does BMad's "bmad-checkpoint-preview" skill (v6.3.0) provide the same "guided, concern-ordered human review" that this project's harness needs for `operator directive` verification?

## Relationships

- **SISTER FRAMEWORK**: OpenArms — see `src-openarms-readme.md` and `src-openarms-v10-enforcement.md` — both provide agent-assisted development frameworks, but OpenArms emphasizes "infrastructure enforcement" while BMad emphasizes "skill-based validation."
- **FLEET ARCHITECTURE**: OpenFleet — see `src-openfleet-fleet-architecture.md` — BMad's party-mode with subagent spawning is a simpler version of the multi-agent orchestration that OpenFleet implements with its immune system, dispatch, and tiers.
- **SKILL ARCHITECTURE REFERENCE**: Claude Code Hooks — see `src-claude-code-hooks-reference.md` — BMad's skill-based architecture mirrors Claude Code's 26 lifecycle events, suggesting this is a converging pattern for agent-assisted development.
- **COMMUNITY MODULE ECOSYSTEM**: The `bmad-builder` module (`bmad-code-org/bmad-builder`) provides the template for building custom modules — this is the **plugin-ecosystem pattern** this project tracks in `ecosystem-projects/`.
