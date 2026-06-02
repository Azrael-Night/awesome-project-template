---
template_version: 1.0.0
required: true
depends_on: []
ai_native_fields: 5
estimated_minutes: 15
---

> **Example**: This is a filled example for the [FileSiNan / AgentTaskHub](../../../FileSiNan/) project.

# FileSiNan / AgentTaskHub — Project Charter

## 1. Project Identity

| Attribute | Value |
|------|-----|
| **Project Name** | FileSiNan / AgentTaskHub |
| **Code Name** | FileSiNan |
| **Version** | 1.0.0 |
| **Created** | 2025-06-01 |
| **Last Updated** | 2026-06-01 |
| **Author / Team** | Personal (Desktop) |
| **Repo URL** | file:///C:/Users/10254/Desktop/Azraels%20working/FileSiNan |

## 2. Vision

> A personal Windows desktop multi-agent task orchestration platform. Users describe tasks in natural language; the system automatically plans, schedules, verifies, and coordinates multiple specialized agents to complete tasks collaboratively.

## 3. Goals (SMART)

- [ ] **Goal 1**: Natural language to executable Plan -- Metric: End-to-end success rate > 85% for file/shell/browser tasks
- [ ] **Goal 2**: Per-step instant verification with crash recovery -- Metric: < 5% false-positive plan completions; zero data loss on crash
- [ ] **Goal 3**: CLI-first UX with real-time Web dashboard -- Metric: Sub-500ms event-to-UI latency via WebSocket; Rich-powered CLI progress bars

## 4. Non-Goals (Explicitly Excluded)

- Multi-user / team collaboration (single-user personal desktop)
- Remote agent clusters or distributed execution nodes
- Cloud-hosted SaaS or subscription billing
- Real-time human-in-the-loop approval for every step (only for HIGH/CRITICAL risk)

## 5. Stakeholders

| Role | Name/ID | Responsibility | Contact |
|------|---------|------|------|
| Product Owner | Self | Define scope, test, accept | localhost |
| Tech Lead | Self | Architecture, code review, security | localhost |
| Developer | Self (Claude Code assisted) | Implementation, testing, docs | localhost |

## 6. Success Metrics

| Metric | Target | Measurement Method | Frequency |
|------|--------|----------|----------|
| Plan generation accuracy | > 90% valid JSON DAG on first attempt | Schema validation pass rate | Per Plan |
| Step execution success rate | > 80% first-attempt success | Step status ratio (DONE / total) | Per Plan |
| Crash recovery reliability | 100% data integrity after crash | SQLite integrity check + plan resume test | Weekly |
| UI latency (event to render) | < 500ms | WebSocket event timestamp delta | Per session |
| Token cost per plan | < $0.05 USD for typical 5-step plan | Token counter from LLM API | Per Plan |

## 7. Tech Stack Preferences

| Tier | Preferred | Alternative | Rationale |
|------|------|------|------|
| Language | Python 3.12+ | -- | Rich async ecosystem, rapid agent tool implementation |
| Framework | FastAPI + WebSocket | -- | Lightweight, native async WS, suitable for single-machine |
| Database | SQLite (aiosqlite) | -- | Zero configuration, sufficient for single-user |
| Deployment | Nuitka packaged .exe | pip install | Convenient Windows usage |
| Frontend | React + TanStack Query + Tailwind | -- | Kanban-style pages, lightweight |
| CLI | Rich (Python) | -- | Progress bars, tables, colored rendering |
| Process Mgmt | asyncio + TaskGroup | -- | Python 3.12 native, no Celery/Redis overhead |
| LLM API | DeepSeek-V4 / Tencent Hunyuan Hy3 | Qwen-VL | Low cost, good Chinese, JSON Schema support |

## 8. Constraints & Assumptions

**Constraints**:
- Runs on personal Windows 11 Home desktop only
- No external Redis/Celery/message queue dependencies (all asyncio-based)
- `~/.agenttaskhub/config.yaml` for user overrides; `.env` for API keys
- Single Plan must complete within 600s (configurable `plan_timeout`)

**Assumptions**:
- User has basic terminal literacy (can run `hub` command)
- LLM API key (DeepSeek) is available and network-connected
- Desktop has Python 3.12+ installed
- Single-user; no authentication system needed in V1

<!-- AI-NATIVE:START -->
## 9. AI Development Environment

| Config Item | Path / Value |
|--------|---------|
| CLAUDE.md | `C:\Users\10254\Desktop\Azraels working\CLAUDE.md` |
| .mcp.json | `C:\Users\10254\Desktop\Azraels working\.mcp.json` |
| Skills Directory | `C:\Users\10254\Desktop\Azraels working\.claude\skills` |
| Primary MCP Servers | playwright, filesystem, context7, codegraph |
| Agent Types | file, shell, browser, app, thinker, webhook |
| Code Index Tool | codegraph (SQLite knowledge graph of every symbol/edge/file) |
<!-- AI-NATIVE:END -->
