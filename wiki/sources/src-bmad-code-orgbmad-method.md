---
title: "Synthesis — BMAD Method: AI-Driven Agile Development Framework"
aliases:
  - "Synthesis — BMAD Method"
  - "BMAD Method"
  - "BMAD-METHOD"
  - "Build More Architect Dreams"
type: source-synthesis
domain: ai-agents
status: synthesized
confidence: high
maturity: seed
created: 2026-12-06
updated: 2026-12-06
sources:
  - id: bmad-method
    type: article
    url: "https://github.com/bmad-code-org/BMAD-METHOD"
tags:
  - ai-agents
  - agile-development
  - workflow-framework
  - multi-agent
  - scale-adaptive
  - human-ai-collaboration
---

# Synthesis — BMAD Method: AI-Driven Agile Development Framework

## Summary

The BMAD (Build More Architect Dreams) Method is an open-source, AI-driven agile development framework designed to amplify human-AI collaboration through specialized agents and guided workflows. Unlike traditional AI tools that "do the thinking" for users, BMAD acts as an expert collaborator that guides users through structured, scale-adaptive processes spanning analysis, planning, architecture, and implementation. The framework supports 12+ specialized agents (PM, Architect, Developer, UX, etc.), multiple workflow types (brainstorming, PRD, architecture, code review), and a module ecosystem (BMM core, BMB builder, TEA testing, BMGD game dev, CIS creative intelligence). Version 6 (released 2026-04) introduced sharded workflow architecture, unified CLI installer, language integration, and a "party mode" for multi-agent collaboration. The project is 100% free and open source with no paywalls or gated content.

## Key Insights

1. **Human Amplification, Not Replacement Philosophy.** BMAD emphasizes "Human Amplification, Not Replacement" — bringing out the best thinking in both humans and AI through guided collaboration. Contributions must answer "Does this make humans and AI better together?" The framework provides structured workflows while expecting heavy human curation of AI outputs.

2. **Scale-Adaptive Planning Depth.** The framework automatically adjusts planning depth based on project complexity — from bug fixes to enterprise systems. Phase routing offers multiple tracks: Quick Flow (rapid development), BMad Core (full planning), and Enterprise (comprehensive planning with governance). This adaptability prevents over-engineering for small changes while ensuring thorough planning for large undertakings.

3. **Sharded Workflow Architecture.** Version 6 converted from monolithic YAML+instructions to sharded `workflow.md` files with individual step files. Each workflow has a `workflow.md` entrypoint with frontmatter, and substeps are stored as separate files (e.g., `step-01-init.md`, `step-02-research.md`). This modular approach enables better version control, easier maintenance, and independent step refinement.

4. **Unified Installer Architecture.** BMAD uses a single `npx bmad-method install` command that supports interactive and non-interactive CI/CD modes. The installer:
   - Detects existing installations and offers upgrade paths
   - Supports module selection (BMM, BMB, TEA, BMGD, CIS)
   - Generates IDE-specific command files (Claude Code, Cursor, Roo, Windsurf, etc.)
   - Creates agent definitions with sidecar memory support
   - Preserves customizations during updates

5. **Module Ecosystem for Domain Specialization.** BMAD extends through official modules:
   - **BMM (BMad Method)**: Core framework with 34+ workflows covering analysis, planning, architecture, and implementation
   - **BMB (BMad Builder)**: Create custom agents, workflows, and modules; supports agent sidecar patterns
   - **TEA (Test Architect)**: Risk-based test strategy and automation (moved to external repo in v6)
   - **BMGD (Game Dev Studio)**: Game development workflows for Unity, Unreal, Godot
   - **CIS (Creative Intelligence Suite)**: Innovation, brainstorming, design thinking workflows

6. **Agent Memory Architecture.** Agents use sidecar folders (`_bmad/_memory/`) for persistent learning and memory. The migration from `.bmad` (dot-folder) to `_bmad` (underscore-folder) ensures LLMs don't ignore BMAD content — dot folders are commonly filtered out by AI systems. Each agent can have its own sidecar with memories, memories, and context.

7. **Language Integration at Every Step.** Version 6 added comprehensive language support across all workflows. Every step includes language preference context, and AI agents respond in the configured language. Verified working with Spanish and Pirate Speak, with translations available for Chinese and Vietnamese. This enables non-English teams to use BMAD natively.

8. **Party Mode for Multi-Agent Collaboration.** "Party mode" brings multiple agent personas into one session to collaborate and discuss. The agent compilation process automatically injects party mode into all agents. This enables scenario simulation, cross-functional review, and collaborative problem solving with multiple specialized agents.

9. **Professional Documentation with Diataxis Structure.** BMAD uses Diátaxis framework for documentation with four content types: Tutorials, How-to Guides, Explanations, and References. The docs site (Astro+Starlight) supports multiple languages and includes comprehensive guides for agents, workflows, and configuration. All documentation follows strict style guidelines with markdownlint-cli2 validation.

10. **Version 6 Breaking Changes and Improvements.** v6 introduced several breaking changes:
    - All workflows converted to skills-based architecture with unified skill manifests
    - Migration from legacy YAML/XML workflow engine to markdown with SKILL.md entrypoints
    - Consolidation of three agent personas (Barry, Quinn, Bob) into Developer agent (Amelia)
    - Removal of legacy `.bmad` folder (replaced by `_bmad`)
    - Standardized command naming (`bmad-module-workflow-name.md`)

## Deep Analysis

### Development History and Evolution

**v1.0.0 (April 6, 2025)**: Initial release as a tech demo showing how different custom agile personas could build artifacts for planning and executing complex applications. Featured specialized AI agent personas (PM, Architect, Developer, etc.), template-based document generation, and hard-coded custom mode prompts.

**v2.0.0 (April 17, 2025)**: Addressed V1 shortcomings with separation of concerns — templates decoupled from agent definitions, quality checklists introduced, and web agent recognition for Gemini Gems and Custom GPTs. Added installer that copied correct files to project folders.

**v3.0.0 (May 20, 2025)**: Introduced the revolutionary orchestrator concept — an uber-agent that orchestrates all specialized agents. Added web-first approach with pre-compiled agent bundles, simplified onboarding, and scripts to compile web agents from modular components.

**v4.x Series (June-July 2025)**: Version 4 represented a complete architectural overhaul, transforming BMAD from prompts into a professional, distributable framework. Key changes:
- NPM package distribution via `npx bmad-method install`
- Multi-IDE support (Claude Code, Cursor, Roo, Windsurf, etc.)
- Schema standardization with YAML-based agent definitions
- Brownfield/greenfield project support
- Expansion pack architecture for domain specialization

**v5.0.0**: Skipped due to NPX registry issues that corrupted the version.

**v6.0.0-Beta (January 2026)**: Transition from Alpha to Beta with major feature improvements:
- `bmad-help` AI-powered guidance system replaces legacy workflow-init
- Module ecosystem expansion (BMB, CIS, Game Dev Studio moved to separate repos)
- Installer consolidation with unified architecture
- Windows compatibility (migration from Inquirer.js to @clack/prompts)
- Comprehensive documentation platform migration (Docusaurus → Astro+Starlight)

**v6.3.0 (April 9, 2026)**: Latest release with features including:
- Universal source support for custom module installs with 5-strategy PluginResolver cascade
- Community module browser with three-tier selection (official, community, custom URL)
- Epic context compilation for quick-dev step-01
- Previous story continuity in quick-dev
- Planning artifact awareness in quick-dev
- Junie (JetBrains AI) platform support

### Architecture Components

**Agent System.** BMAD uses specialized agents with distinct personas:
- **BMM Module**: PM, Analyst, Architect, Developer (Amelia), UX-Designer, Tech-Writer, Scrum-Master, QA, Quick-Flow-Solo-Dev
- **BMGD Module**: Game-Architect, Game-Designer, Game-Dev, Game-QA, Game-Scrum-Master, Game-Solo-Dev
- **CIS Module**: Innovation-Strategist, Design-Thinking-Coach, Creative-Problem-Solver, Brainstorming-Coach, Presentation-Master, Storyteller
- **BMB Module**: BMad-Builder, Agent-Builder, Module-Builder, Workflow-Builder

Each agent has:
- Metadata (id, name, title, icon, module)
- Persona (role, identity, communication_style, principles)
- Menu triggers (2-letter compound codes like `bmm-rd`, `bmm-ca`)
- Skills (workflow calls or skill invocations)

**Workflow Architecture.** Workflows follow a sharded format:
- `workflow.md`: Entrypoint with frontmatter and instructions
- `step-XX-description.md`: Individual steps stored as separate files
- `steps-c/`, `steps-e/`, `steps-v/`: Create, Edit, Validate paths for agent workflows
- `data/`: Centralized knowledge base for agent-building intel

Workflow patterns:
- **Orient-first**: Understand before investigating (quick-dev)
- **Sequential**: Step-by-step progression
- **Sharded**: Multiple step files for modularity

**Installer System.** The unified installer (`npx bmad-method install`) supports:
- Interactive mode with prompts for configuration
- Non-interactive mode with CLI flags for CI/CD
- Custom content installation from local paths
- Module selection (BMM, BMB, TEA, BMGD, CIS)
- IDE selection (Claude Code, Cursor, Roo, Windsurf, etc.)
- Language configuration
- Quick update support for existing installations

The installer uses `@clack/prompts` for cross-platform compatibility (Windows fix) and supports custom configuration via YAML files.

**Configuration Management.** BMAD uses `_bmad/` folder for configuration:
- `_bmad/bmm/config.yaml`: Core module configuration
- `_bmad/_config/`: Configuration directory
- `_bmad/_memory/`: Agent sidecar memories
- `bmad-modules.json`: Module manifest

Configuration keys include:
- `default_paths`: Planning vs Implementation artifacts
- `communication_language`: Agent response language
- `document_output_language`: Documentation language
- `sidecar_locations`: Memory and customization paths

### Community and Governance

**Contribution Process.** BMAD follows a structured contribution workflow:
1. Search existing issues before creating new ones
2. Discord confirmation for non-trivial changes (5-minute conversation recommended)
3. PR submission to `main` branch with conventional commits
4. CI/CD auto-publishes to npm under `next` tag; stable releases cut weekly to `latest`

PR guidelines:
- **Ideal size**: 200-400 lines (max 800 excluding generated files)
- **One feature/fix per PR**
- **Heavy human curation** required for AI-assisted contributions
- **Conventional commits**: `feat:`, `fix:`, `docs:`, `refactor:`, `test:`, `chore:`

**Code of Conduct and Security.** BMAD enforces strict security policies:
- Security vulnerabilities reported via GitHub Security Advisories (not public issues)
- Response timeline: 48h initial, 7d status, 30-90d resolution
- Security scope includes framework code, agent definitions, and path traversal issues
- Out of scope: user-created custom agents, third-party AI providers, physical access issues

**Trademark and Licensing.** BMad and BMAD-METHOD are trademarks of BMad Code, LLC:
- Protected under trademark law (not MIT License)
- Permitted: Using software under MIT, accurate compatibility descriptions, linking to repo
- Not permitted: Using "BMad" in product/service names without authorization, suggesting endorsement

**Contributor Recognition.** BMAD credits contributors through:
- Git history preservation
- Dynamic contributors badge on README
- GitHub contributors graph
- No minimum contribution requirements — any PR merge qualifies

## Relationships

<!-- [[wikilink]] relationships (use ALL-CAPS-verb) -->

- [[BMad Builder]] — Module for creating custom BMad agents and workflows
- [[Creative Intelligence Suite]] — Module for innovation, brainstorming, and design thinking
- [[Game Dev Studio]] — Module for game development workflows (Unity, Unreal, Godot)
- [[Test Architect]] — Module for risk-based test strategy and automation (external in v6)
- [[Agent Sidecar Pattern]] — Memory and customization architecture
- [[Sharded Workflow Architecture]] — Step-file based workflow format
- [[Human-AI Collaboration]] — Core philosophy of amplification over replacement
