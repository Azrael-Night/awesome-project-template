---
name: arch-wizard
description: HIGHEST PRIORITY. Initialize new projects with complete architecture documentation. Auto-triggers on "new project", "init project", "create project", "初始化项目", "创建项目", "/arch-wizard". Generates 10-module architecture docs via interactive wizard covering charter, PRD, architecture, data model, API contract, AI spec, agent rules, evaluation, security, and implementation plan.
---

# Arch Wizard — Project Architecture Scaffold Generator

## Priority

**HIGHEST.** This skill fires BEFORE brainstorming for any new project. A project without architecture documentation must not proceed to implementation.

## Trigger Conditions

- User says: "new project", "init", "初始化", "创建项目", "/arch-wizard", "start project"
- Current directory is empty or only has README/CLAUDE.md/.git
- User describes a project they want to build from scratch
- User asks "how should I structure my project?"

## Workflow

```
Trigger detected
    │
    ▼
Step 1: Assess current state
    ├─ Is this a new project? (empty dir / user says "new")
    ├─ Existing project? Ask to confirm: "This looks like an existing project. Generate architecture docs anyway?"
    └─ Proceed on confirmation.
    │
    ▼
Step 2: Collect project metadata
    ├─ Project name, codename, version
    ├─ Vision (one sentence)
    ├─ Tech preferences (language, framework, database, deployment)
    └─ Mode: AI-native (auto-detect .mcp.json/CLAUDE.md) or Standard
    │
    ▼
Step 3: Template selection
    ├─ Default: all 10 templates
    ├─ Required: 01-charter, 02-prd, 03-architecture, 09-security, 10-implementation
    └─ Optional: user can skip non-required templates
    │
    ▼
Step 4: Generate documents
    ├─ Copy templates from awesome-project-template/templates/
    ├─ Fill all {{ PLACEHOLDER }} with collected metadata
    ├─ AI-native mode: enable AI-NATIVE blocks, auto-fill from .mcp.json and CLAUDE.md
    └─ Standard mode: strip AI-NATIVE blocks
    │
    ▼
Step 5: Output to docs/architecture/
    ├── 01-charter.md
    ├── 02-prd.md
    ├── ...
    └── 10-implementation-plan.md
    │
    ▼
Step 6: Verify & Report
    ├─ Run validate.py on output directory
    ├─ List remaining unfilled placeholders (user needs to fill manually)
    ├─ Print next steps: review, fill gaps, git init
    └─ Optionally update CLAUDE.md with arch-wizard reference
```

## Template Reference

| # | Template | Required | Key Contents |
|---|----------|----------|-------------|
| 1 | charter | YES | Vision, SMART goals, stakeholders, success metrics, tech preferences, constraints |
| 2 | prd | YES | User personas, user stories, features, acceptance criteria, NFRs, dependencies |
| 3 | architecture | YES | C4 diagrams (context + container), module breakdown, tech stack, deployment topology, ADRs |
| 4 | data-model | Conditional | ER diagrams, entity definitions, indexes, migration strategy, data flow, volume estimates |
| 5 | api-contract | NO | API style, endpoints, auth, rate limiting, versioning, pagination |
| 6 | ai-spec | NO | LLM selection matrix, prompt strategy, context management, caching, cost budget |
| 7 | agent-rules | NO | Agent roles, tool definitions, SOPs, escalation path, permissions matrix |
| 8 | evaluation | NO | Test pyramid, benchmarks, quality gates, CI/CD pipeline, performance testing |
| 9 | security-privacy | YES | STRIDE threat model, data classification, compliance, secret management, incident response |
| 10 | implementation-plan | YES | Milestones, task breakdown, risk register, dependency graph, resource plan |

## AI-Native Auto-Detection

When in AI-native mode, automatically read and fill:

| Source File | Extracted Fields |
|-------------|-----------------|
| `.mcp.json` | `MCP_SERVERS` (server names), `MCP_JSON_PATH` |
| `CLAUDE.md` | `CLAUDE_MD_PATH`, project conventions, tech stack hints |
| `.claude/settings.json` | Skill list, permissions, model configuration |
| `.codegraph/` | `CODE_INDEX_TOOL = "codegraph"` |
| `.env` | Check for API keys (report presence/absence, NEVER reveal values) |

## Post-Generation Actions

1. Announce: "Architecture documentation generated at docs/architecture/"
2. Run validation: `python scripts/validate.py --path docs/architecture/`
3. List any unfilled `{{ PLACEHOLDER }}` — these need manual attention
4. Suggest: "Review each file starting with 01-charter.md. Fill remaining placeholders, then start implementation."
5. Offer: "Would you like me to update CLAUDE.md to reference these architecture docs?"

## Key Principles

- **Fill what you can, mark what you can't** — AI fills from context automatically, leaves unknowns as `{{ PLACEHOLDER }}` for the user
- **Never block on missing info** — generate with placeholders, user fills later
- **Templates are living docs** — update as the project evolves
- **AI-native is additive** — standard templates work standalone; AI-native blocks add agent-specific depth
- **Highest priority skill** — architecture before implementation, always

## Edge Cases

- **Existing docs/architecture/**: Ask before overwriting. Offer to merge or skip.
- **No .mcp.json**: Standard mode by default. User can still choose AI-native and fill MCP fields manually.
- **Empty project**: Detect from git status / directory listing. Suggest `git init` after generation.
- **Partial generation**: If user skips required templates, warn but don't block.
