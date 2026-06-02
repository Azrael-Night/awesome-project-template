# ARCH -- Project Architecture Template System

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Validate Templates](https://github.com/azrael/awesome-project-template/actions/workflows/validate.yml/badge.svg)](https://github.com/azrael/awesome-project-template/actions/workflows/validate.yml)
[![Templates](https://img.shields.io/badge/templates-10-blue.svg)](templates/)
[![Python](https://img.shields.io/badge/python-3.10%2B-3776AB.svg)](https://www.python.org/)

**Stop starting from scratch. Generate a complete architecture documentation suite in 15 minutes.**

ARCH is a battle-tested, 10-module project architecture template system that covers everything from vision and requirements through system design, data modeling, API contracts, AI/LLM specifications, agent orchestration rules, evaluation frameworks, security & privacy, and a detailed implementation plan.

ARCH is **dual-mode**: choose **Standard** mode for traditional software projects, or **AI-native** mode for projects built with Claude Code, MCP servers, and AI agents.

---

## Quick Start

### Option 1: Claude Code Skill (Recommended)

If you have Claude Code installed, just run:

```
/arch-wizard
```

The skill auto-detects your project structure (language, framework, existing config files), reads `CLAUDE.md` and `.mcp.json` if present, and guides you through an interactive fill-in session. When it finishes, your `docs/architecture/` directory is ready.

### Option 2: CLI Wizard

```bash
# Clone the repo
git clone https://github.com/azrael/awesome-project-template.git
cd awesome-project-template

# Interactive mode (standard)
python scripts/init.py

# AI-native mode (enables AI-specific template sections)
python scripts/init.py --ai-native

# Non-interactive from JSON config
python scripts/init.py --config project.json

# Custom output directory
python scripts/init.py --output my-project/docs/architecture/

# AI-native + custom output
python scripts/init.py --ai-native --output my-project/docs/architecture/
```

The wizard walks you through ~400 placeholders across all 10 modules. Fields marked "required" cannot be skipped. Most have sensible defaults you can accept by pressing Enter.

### Option 3: Manual Copy & Fill

```bash
cp -r templates/ my-project/docs/architecture/
# Edit each .md file, replacing every {{ PLACEHOLDER }}
python scripts/validate.py --path my-project/docs/architecture/
```

Re-run `validate.py` after editing to confirm nothing was missed.

---

## The 10 Modules

| # | Module | Required | Est. Time | What It Covers |
|---|--------|:--------:|:---------:|----------------|
| 1 | **Project Charter** | Yes | 5 min | Vision statement, SMART goals, stakeholders & RACI matrix, success metrics (OKRs), non-goals, tech preferences & constraints |
| 2 | **Product Requirements Document** | Yes | 20 min | Problem statement, user personas (3-5), user stories (as-a / I-want / so-that), feature prioritization (MoSCoW), acceptance criteria, non-functional requirements (performance, availability, scalability) |
| 3 | **System Architecture** | Yes | 30 min | C4 model diagrams (Context, Container, Component, Code), module breakdown & responsibilities, technology stack with versions & rationale, deployment topology, architecture decision records (ADR template with status, context, decision, consequences) |
| 4 | **Data Model** | Conditional | 25 min | Entity-Relationship diagrams (Mermaid), entity definitions (fields, types, constraints), index strategy, migration & seeding plan, data flow diagrams, storage sizing estimates, backup & retention policy |
| 5 | **API Contract** | No | 25 min | API style choice (REST / GraphQL / gRPC / WebSocket) with rationale, endpoint catalogue (method, path, request/response schemas), authentication & authorization scheme, rate limiting & throttling, versioning strategy, pagination convention, error response format |
| 6 | **AI Specification** | No | 30 min | LLM selection matrix (model, provider, strengths, cost/token, fallback), prompt strategy (system prompt architecture, few-shot examples, chain-of-thought patterns), context window budget & caching plan, RAG pipeline design (if applicable), cost estimation & monitoring, model evaluation criteria |
| 7 | **Agent Rules** | No | 35 min | Agent role definitions (purpose, capabilities, constraints), tool definitions (name, description, parameters, MCP server binding), standard operating procedures (SOPs) per agent, permissions matrix (read/write/execute per resource), inter-agent communication protocol, escalation & handoff rules, safety guardrails |
| 8 | **Evaluation** | No | 25 min | Test pyramid (unit / integration / e2e / manual), benchmark suites & baselines, quality gates per environment, CI/CD pipeline stages, code coverage targets, performance & load testing plan, acceptance test criteria, regression test strategy |
| 9 | **Security & Privacy** | Yes | 30 min | Threat model (STRIDE / attack trees), data classification (public / internal / confidential / restricted), authentication & authorization design, encryption at rest & in transit, secrets management, compliance requirements (GDPR, SOC2, HIPAA, ISO 27001), incident response plan, vulnerability disclosure process, dependency audit cadence |
| 10 | **Implementation Plan** | Yes | 35 min | Milestones with dates & deliverables, task breakdown (epic -> story -> task), effort estimates & capacity planning, risk register (probability, impact, mitigation, owner), dependency graph, resource requirements (people, infra, budget), release checklist, rollback plan |

**Total estimated time for required modules only (1, 2, 3, 9, 10): ~2 hours.**
**Full suite (all 10): ~4-5 hours.** But the templates do 80% of the structuring for you -- most of that time is thinking and decision-making, not writing boilerplate.

---

## AI-Native Mode

Enable `--ai-native` in the CLI wizard (or answer "yes" when prompted) to unlock AI-specific sections in every module. This adds:

### What Changes

| Module | What AI-Native Adds |
|--------|---------------------|
| **Charter** | AI-first vision; LLM cost as a top-level constraint; "AI readiness" as a success metric |
| **PRD** | AI interaction personas (power user, casual prompter, etc.); prompt-driven features; model-behavioral acceptance criteria |
| **Architecture** | MCP server topology auto-detected from `.mcp.json`; Agent Pool sizing; vector DB integration; LLM gateway / load-balancing layer |
| **Data Model** | Vector embeddings schema; prompt/response logging tables; token usage audit trail; RAG chunk storage |
| **API Contract** | Streaming endpoints (SSE / WebSocket); model inference API; tool-use callback endpoints |
| **AI Spec** | Full LLM selection matrix; prompt architecture with caching; context budget calculator; RAG design; cost dashboard |
| **Agent Rules** | Agent role definitions; MCP tool bindings; SOP documents; inter-agent messaging contract; safety guardrails |
| **Evaluation** | LLM-as-judge evaluation; prompt regression tests; toxicity & bias benchmarks; hallucination detection pipeline |
| **Security** | Prompt injection threat model; agent permission tiers; data exfiltration prevention; model output sanitization |
| **Implementation** | Agent rollout phases; MCP server deployment; vector DB provisioning; LLM API key rotation schedule |

### Auto-Discovery

The wizard reads these files if they exist in your project root and pre-fills relevant fields:

- **`.mcp.json`** -- Extracts MCP server names, commands, environment variables, and tool counts. Populates the agent tools matrix and MCP topology section.
- **`CLAUDE.md`** -- Extracts project description, tech stack mentions, conventions, and gotchas. Pre-fills the Charter, Architecture tech stack, and Agent Rules with your actual project context.
- **`pyproject.toml` / `package.json` / `go.mod` / `Cargo.toml`** -- Detects project language, dependencies, and build system. Pre-fills the technology stack in the Architecture module.

### Conditional Template Blocks

Templates use HTML-comment markers to include or exclude AI-native content:

```markdown
<!-- AI-NATIVE:START -->
## Agent Pool Topology
| Agent | Role | MCP Servers | Max Concurrency |
|-------|------|-------------|-----------------|
| {{ AGENT_ORCHESTRATOR_ROLE }} | Orchestrator | {{ AGENT_ORCHESTRATOR_MCP_SERVERS }} | {{ AGENT_ORCHESTRATOR_CONCURRENCY }} |
<!-- AI-NATIVE:END -->
```

In standard mode, `init.py` strips these blocks. In AI-native mode, it keeps them and prompts for each `{{ PLACEHOLDER }}` inside.

---

## Features

### Template Engine

- **Zero external dependencies** -- The `init.py` wizard uses only Python 3.10+ standard library (`pathlib`, `json`, `re`, `datetime`). No `pip install` needed.
- **Jinja2-compatible `{{ PLACEHOLDER }}` syntax** -- If your team already uses Jinja2 or Ansible, the syntax is identical.
- **YAML frontmatter** -- Every template starts with metadata: title, version, dependencies (which other modules it references), estimated completion time, and required status.
- **AI-Native conditional blocks** -- `<!-- AI-NATIVE:START -->` / `<!-- AI-NATIVE:END -->` markers let one template serve both modes.
- **Smart defaults** -- ~60% of placeholders have intelligent defaults. You can accept most of them by pressing Enter.
- **Context-aware prompting** -- The wizard remembers your earlier answers. If you named your project "FilesInan" in the Charter, it auto-fills the project name in every subsequent module.

### Validator

- **Completeness check** -- `validate.py` scans every `.md` file for leftover `{{ PLACEHOLDER }}` patterns (uppercase + underscore convention).
- **Code-block aware** -- Ignores `{{ patterns }}` inside fenced code blocks (triple backtick or triple tilde), so example templates in your docs won't cause false positives.
- **GitHub CI integration** -- The included `.github/workflows/validate.yml` runs validation on every push and PR. A red badge means you forgot a placeholder.
- **Exit code semantics** -- Returns 0 if all templates are clean, 1 if placeholders remain. Perfect for CI pipelines.

### Project Structure

```
awesome-project-template/
├── templates/                          # 10 architecture templates (Markdown)
│   ├── 01-charter.md                   # Project Charter
│   ├── 02-prd.md                       # Product Requirements Document
│   ├── 03-architecture.md              # System Architecture (C4, ADRs)
│   ├── 04-data-model.md                # Data Model (ER, entities, indexes)
│   ├── 05-api-contract.md              # API Contract (endpoints, auth, versioning)
│   ├── 06-ai-spec.md                   # AI Specification (LLMs, prompts, RAG)
│   ├── 07-agent-rules.md               # Agent Rules (roles, tools, SOPs)
│   ├── 08-evaluation.md                # Evaluation (tests, benchmarks, CI/CD)
│   ├── 09-security-privacy.md          # Security & Privacy (threats, compliance)
│   └── 10-implementation-plan.md       # Implementation Plan (milestones, risks)
├── scripts/
│   ├── __init__.py                     # Package marker
│   ├── init.py                         # Interactive CLI wizard (~8,500 lines)
│   └── validate.py                     # Placeholder completeness validator
├── examples/                           # Real-world filled examples
│   ├── semiotic-eye/                   # Python/Streamlit AI analysis tool
│   └── filesinan/                      # Multi-agent orchestration platform
├── .claude/
│   └── skills/
│       └── arch-wizard/                # Claude Code skill definition
│           ├── SKILL.md                # Skill instructions
│           └── references/             # Reference docs for the skill
├── .github/
│   └── workflows/
│       └── validate.yml                # CI: auto-validate on push/PR
├── docs/                               # Project documentation (you are here)
├── README.md                           # English README
├── README_zh.md                        # Chinese README (中文文档)
└── LICENSE                             # MIT License
```

---

## Why ARCH?

Most software projects start without architecture documentation. The reasons are always the same:

- "We'll document it later." (You won't.)
- "It's obvious." (It's not, especially to new team members.)
- "We're moving too fast." (You're accumulating technical debt you'll pay for with interest.)

Two weeks in, nobody remembers why the team chose PostgreSQL over MongoDB. Three months in, onboarding a new developer takes two weeks of oral history. Six months in, you're making architectural decisions without context from earlier ones because the rationale was never written down.

**ARCH forces the architecture conversation upfront.** In a few hours of structured thinking (spread across the team, not one person), you will have written answers to:

**What and Why**
- What are we building, and why does it matter? (Charter)
- Who are we building it for, and what do they need? (PRD)

**How**
- How do the pieces fit together? (Architecture, Data Model)
- How do external systems interact with it? (API Contract)

**AI-Specific (if applicable)**
- Which LLMs, and why those? (AI Spec)
- Which agents do what, and how do they coordinate? (Agent Rules)
- Where are the security boundaries? (Agent Rules: permission tiers)

**Confidence**
- How do we know it works? (Evaluation)
- How do we keep it safe? (Security & Privacy)

**Execution**
- How do we get from here to done? (Implementation Plan)
- What could go wrong, and what's our plan? (Risk Register)

### What ARCH Is Not

- **Not a project management tool** -- ARCH outputs Markdown files, not Gantt charts. Integrate with Linear, Jira, or Notion separately.
- **Not a replacement for thinking** -- Templates prompt the right questions, but you still need to answer them honestly. Filling placeholders with "TBD" defeats the purpose.
- **Not a one-time exercise** -- Architecture docs rot if unmaintained. ARCH templates include a `last_reviewed` frontmatter field for a reason. Schedule quarterly reviews.
- **Not a silver bullet** -- If your project is a one-week prototype that will be thrown away, you probably don't need all 10 modules. Use the Charter (module 1) and Implementation Plan (module 10). Skip the rest.

### When to Use ARCH

| Project Profile | Recommended Modules | Rationale |
|-----------------|---------------------|-----------|
| **Weekend hackathon project** | 1 (Charter), 10 (Impl Plan) | Define the goal and the rough plan. Skip the rest. |
| **Early-stage startup MVP** | 1, 2, 3, 9, 10 | Charter, PRD, high-level architecture, security basics, and a plan. Skip AI modules unless you're AI-native. |
| **Growth-stage product** | All standard modules (1-5, 8-10) | Add data model, API contract, and evaluation. |
| **AI-native product** | All 10 modules | You need the full AI Spec, Agent Rules, and AI-specific evaluation. |
| **Enterprise / compliance-heavy** | All 10 + extra compliance appendices | Every module is required. Add GDPR/SOC2/HIPAA-specific sections to module 9. |

---

## Template Format

Every template follows a consistent structure:

```markdown
---
title: "Project Charter"
module: 1
version: "1.0.0"
required: true
dependencies: []
estimated_time: "5 min"
last_reviewed: "{{ DATE }}"
---

# Project Charter: {{ PROJECT_NAME }}

## 1. Vision
{{ PROJECT_VISION }}

## 2. SMART Goals
| Goal | Specific | Measurable | Achievable | Relevant | Time-bound |
|------|----------|------------|------------|----------|------------|
| {{ GOAL_1_NAME }} | {{ GOAL_1_SPECIFIC }} | {{ GOAL_1_MEASURABLE }} | ... | ... | ... |
...
```

Key conventions:

- **`{{ PLACEHOLDER }}`** -- UPPERCASE + underscores. The wizard prompts for each one. The validator checks that none remain.
- **`<!-- AI-NATIVE:START -->` / `<!-- AI-NATIVE:END -->`** -- Conditionally included blocks. Stripped in standard mode, filled in AI-native mode.
- **YAML frontmatter** -- Machine-readable metadata. Used by the wizard to determine question ordering (respects dependencies) and estimate total completion time.
- **Mermaid diagrams** -- Architecture (C4), data model (ER), and deployment topology diagrams are written in Mermaid syntax. Render natively on GitHub, in VS Code (with extension), and in most Markdown viewers.

---

## Comparison to Alternatives

| Tool | ARCH | ADR Tools (adr-tools, log4brains) | C4 Model (Structurizr) | Notion / Confluence Templates |
|------|------|----------------------------------|------------------------|-------------------------------|
| **Scope** | Full architecture suite (10 modules) | Architecture Decision Records only | System architecture diagrams only | General-purpose |
| **AI-native support** | Built-in (agent rules, AI spec, MCP topology) | None | None | None |
| **Validation** | CLI validator + CI | Manual review | DSL compiler | Manual review |
| **Format** | Markdown (git-friendly) | Markdown | DSL (Structurizr) | Proprietary |
| **Offline** | Yes (local files) | Yes | Depends on tool | No (cloud) |
| **Cost** | Free, MIT | Free | Free (open source) / Paid (cloud) | Free / Paid |
| **Dependencies** | Python 3.10+ (stdlib only) | Shell + editor | Java / Docker | Browser |

ARCH is not "better" than these tools -- it is a different scope. ADR tools are great for decision records. Structurizr is great for C4 diagrams. Notion is great for collaborative editing. ARCH is great for bootstrapping a comprehensive architecture documentation suite from zero, in one sitting, with built-in validation.

---

## Contributing

We welcome contributions. Here is how:

### Reporting Issues

Open a GitHub issue. Include:
- What you were doing (command, mode)
- What you expected to happen
- What actually happened
- Your Python version (`python --version`) and OS

### Submitting Pull Requests

1. Fork the repository.
2. Create a feature branch (`git checkout -b feat/my-feature`).
3. Make your changes.
4. Add or update tests if applicable.
5. Run the validator on the templates to confirm nothing is broken:
   ```bash
   python scripts/validate.py --path templates/
   ```
6. Submit a PR with a clear description of what changed and why.

### Quality Bar for PRs

- Template changes: include a filled example in `examples/` showing real-world usage.
- Script changes: maintain zero-dependency purity (stdlib only).
- New modules: follow the existing template format (YAML frontmatter, `{{ PLACEHOLDER }}` convention, AI-NATIVE blocks where relevant).

### Adding Examples

Real-world examples live in `examples/` and demonstrate what a fully filled ARCH suite looks like. To contribute an example:

1. Create a directory: `examples/your-project-name/`
2. Copy all 10 templates from `templates/` into it.
3. Fill them out with real (or realistic) data.
4. Run `python scripts/validate.py --path examples/your-project-name/` to confirm zero remaining placeholders.
5. Submit a PR.

Current examples:
- **semiotic-eye** -- A Python/Streamlit multimodal semiotics analysis tool using DashScope Qwen-VL. Demonstrates a solo-developer AI-native project with a plugin architecture.
- **filesinan** -- A multi-agent orchestration platform for parallel file processing. Demonstrates a team-built AI-native project with complex agent topology and MCP server integration.

---

## Frequently Asked Questions

### Do I have to fill all 10 modules?

No. Four modules are required (1, 2, 3, 9, 10). The rest are conditional or optional. The wizard will ask you which modules you want to enable. You can also delete any generated `.md` file you do not need -- the validator only checks files that exist.

### Can I skip modules and add them later?

Yes. Run `python scripts/init.py` again with the same `--output` directory. It will detect existing files and only prompt for missing ones. Use `--ai-native` consistently across runs.

### What if my project does not use AI?

Use standard mode (no `--ai-native` flag). The AI-NATIVE blocks are stripped from the output, and you will not be prompted for AI-specific fields. Module 6 (AI Spec) and Module 7 (Agent Rules) are skipped entirely.

### Does ARCH work with non-Python projects?

Yes. ARCH outputs Markdown files. The templates are language-agnostic. The wizard (`init.py`) requires Python 3.10+, but the generated output is just `.md` files that any project can use.

### Can I customize the templates?

Yes. Edit the files in `templates/` directly. The wizard reads them at runtime, so any changes (added sections, removed placeholders, new AI-NATIVE blocks) are picked up automatically. If you maintain a fork, update `templates/` to match your team's conventions.

### How do I integrate ARCH into my existing project?

```bash
# From your project root
git clone https://github.com/azrael/awesome-project-template.git /tmp/arch-templates
python /tmp/arch-templates/scripts/init.py --output ./docs/architecture/
# Answer the prompts
rm -rf /tmp/arch-templates
```

Or use the Claude Code skill (`/arch-wizard`) which handles everything in-place.

### What is the difference between ARCH and a `.github/CONTRIBUTING.md` or `docs/CONTRIBUTING.md`?

CONTRIBUTING.md tells people how to contribute code. ARCH tells people what the code is, why it exists, how it is structured, and how it is built. They are complementary. A healthy project has both.

### Is ARCH only for new projects?

No. ARCH works well for existing projects that never had architecture documentation. The process of filling the templates forces you to articulate decisions that were made implicitly. This is painful but valuable -- it surfaces inconsistencies and undocumented assumptions.

---

## Roadmap

Planned improvements (no timeline, community-driven):

- **`arch-diff` tool** -- Compare two versions of a filled ARCH suite and produce a changelog of architectural decisions.
- **Template variants** -- Mobile app variant, game development variant, data pipeline variant (specialized templates beyond the general-purpose set).
- **`arch-update` tool** -- Interactive tool to update a single module without re-running the full wizard. Respects existing answers as defaults.
- **Multi-language wizard** -- CLI wizard available in Chinese, Japanese, and Spanish (currently English only).
- **Git hooks integration** -- Pre-commit hook that runs `validate.py` and blocks commits with unfilled placeholders.
- **Export formats** -- Render ARCH suite to PDF (via Pandoc) or HTML (static site).

---

## License

MIT -- see [LICENSE](LICENSE) for full text.

---

## Acknowledgments

ARCH was inspired by:

- The **C4 model** (Simon Brown) -- For the idea that architecture documentation should be hierarchical and accessible.
- **Architecture Decision Records** (Michael Nygard, ThoughtWorks) -- For the idea that architectural decisions should be captured as structured, immutable records.
- **The Twelve-Factor App** -- For the idea that a well-architected application follows a set of explicit principles.
- **Claude Code** and the **MCP protocol** (Anthropic) -- For creating a platform where AI agents need their own architecture documentation.
- Every developer who joined a project and asked, "Where are the docs?" only to hear, "We don't have any."
