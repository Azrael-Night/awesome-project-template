---
template_version: 1.0.0
required: true
depends_on: ["01-charter", "02-prd"]
ai_native_fields: 4
estimated_minutes: 30
---

> **Example**: This is a filled example for the [FileSiNan / AgentTaskHub](../../../FileSiNan/) project.

# FileSiNan / AgentTaskHub — System Architecture

## 1. C4 Level 1: System Context Diagram

```mermaid
C4Context
    title System Context Diagram for FileSiNan / AgentTaskHub
    Person(user, "Windows Desktop User", "Uses natural language to describe tasks")
    System(project, "AgentTaskHub", "Multi-agent task orchestration: Planner -> Executor -> Verifier pipeline")
    System_Ext(deepseek, "DeepSeek-V4 API", "LLM provider for Plan generation, Agent execution, and Semantic verification")
    System_Ext(sqlite, "SQLite", "Local persistence for plans, steps, events, and audit logs")
    System_Ext(filesystem, "Windows Filesystem", "Target for file operations (C:/Users/, D:/, E:/)")
    Rel(user, project, "Natural language commands via CLI (Rich) or Web UI (React)")
    Rel(project, deepseek, "REST API calls for LLM inference (Plan, Execute, Verify)")
    Rel(project, sqlite, "Read/Write plans, steps, events, artifacts, audit logs")
    Rel(project, filesystem, "Read/Write/Move/Delete files within allowed paths")
```

## 2. C4 Level 2: Container Diagram

```mermaid
C4Container
    title Container Diagram for FileSiNan / AgentTaskHub
    Person(user, "Windows Desktop User", "Issues tasks via CLI or Web browser")
    Container(cli, "CLI (Rich)", "Python Rich", "Terminal UI: plan review, progress bars, step output")
    Container(web, "Web UI", "React + TanStack Query + Tailwind", "Browser dashboard: task board, chat panel, history")
    Container(api, "FastAPI + WebSocket Server", "Python FastAPI + asyncio", "REST endpoints + WS event push; single-machine only")
    Container(hub, "Hub Core", "Python asyncio", "Planner + Executor + Verifier + EventBus orchestration")
    ContainerDb(db, "SQLite (aiosqlite)", "SQLite WAL", "Plans, steps, events, artifacts, audit logs")
    Container(llm, "LLM Client", "AsyncOpenAI client", "Connects to DeepSeek-V4 compatible API")
    Rel(user, cli, "Types commands", "stdin/stdout")
    Rel(user, web, "Opens browser", "HTTP + WS on localhost:8710")
    Rel(cli, hub, "EventBus subscription (in-process)", "Python async generator")
    Rel(web, api, "REST + WebSocket", "JSON over HTTP/WS")
    Rel(api, hub, "EventBus subscription (in-process via shared.py)", "Python async generator")
    Rel(hub, llm, "LLM API calls", "HTTPS to api.deepseek.com/v1")
    Rel(hub, db, "CRUD operations", "SQL via aiosqlite")
```

## 3. Module Decomposition

| Module | Responsibility | Technology | Interface | Dependencies |
|------|------|------|------|------|
| hub/planner | Generate structured JSON DAG Plan from natural language; Schema validation | Python, LLM (DeepSeek-V4) | `plan(input_text) -> dict` | LLM Client, config |
| hub/executor | Round-based DAG scheduling; single-step execution via AgentRunner; retry/replan logic | Python asyncio, TaskGroup | `execute(plan_json) -> async generator` | EventBus, AgentRunner, Verifier, DB |
| hub/verifier | 3-layer instant verification (structural, artifact, semantic); timeout degradation | Python, LLM (lite model), os.path | `verify(step, result, context) -> VerifyResult` | LLM Client, filesystem |
| hub/event_bus | Real-time event streaming with snapshot pattern; in-process pub/sub | Python async generator | `emit(event)`, `subscribe() -> async generator` | -- (zero deps) |
| agents/runner | Smart agent execution: direct tool call for simple ops, LLM loop for complex ops | Python, AsyncOpenAI, tool functions | `run(agent_id, task_desc, params, context) -> dict` | AgentRegistry, tool functions, LLM Client, CommandGuard |
| agents/registry | Load built-in + user YAML agent definitions; tool schema registry | Python, YAML, importlib | `get(agent_id)`, `get_tools(agent_id)`, `get_tool_schemas(agent_id)` | YAML templates, tool modules |
| persistence/db | SQLite connection management, schema migration, crash-safe writes | Python aiosqlite, WAL mode | `save_plan()`, `save_step()`, `save_event()`, `resume_running_plans()` | SQLite |
| ui/cli | Rich-powered terminal rendering: progress bars, plan display, event consumption | Python Rich, shared event consumer | `hub <task_description>` | EventBus, shared.py |
| ui/web/server | FastAPI REST + WebSocket server; serve React static build | FastAPI, WebSocket, Jinja2 | `GET /api/plans`, `WS /ws/events` | EventBus, shared.py |
| config | Dotenv + YAML config loader; dataclass hierarchy for all settings | Python dataclass, dotenv, YAML | `get_config() -> AppConfig` | .env file, config.yaml |

## 4. Tech Stack Details

| Tier | Selection | Version | Purpose | Rationale |
|------|------|------|------|----------|
| Runtime | Python | 3.12+ | Core logic, async I/O, agent tools | Native asyncio, rich stdlib, rapid prototyping |
| LLM SDK | AsyncOpenAI (openai lib) | >=1.0 | LLM calls to DeepSeek compatible API | Standard OpenAI-compatible protocol |
| Web Backend | FastAPI + WebSocket | latest | REST API + real-time event push | Lightweight, native WS support, perfect for single-machine |
| Web Frontend | React + TanStack Query + Tailwind | React 18+ | Kanban dashboard, chat panel | Component-based, lightweight for dashboard UI |
| DB | SQLite (aiosqlite) | >=0.20 | Plans, steps, events, artifacts, audit | Zero-config, single-user sufficient, WAL for concurrent reads |
| CLI | Rich | >=13 | Progress bars, tables, syntax highlighting | Best-in-class Python terminal UI library |
| Process Mgmt | asyncio.TaskGroup | 3.12 built-in | Concurrent step execution, Plan lifecycle | Native, no Redis/Celery overhead |
| Packaging | Nuitka | latest | Windows .exe distribution | Single-file deployment for end users |
| Auth | None (V1) | N/A | Single-user personal desktop | No auth needed for local-only operation |

## 5. Deployment Topology

```mermaid
graph TD
    subgraph "Windows 11 Desktop"
        A[hub.exe -- CLI entry point]
        B[Python asyncio event loop]
        C[SQLite hub.db]
        D[React SPA served by FastAPI]
        E[DeepSeek API over HTTPS]
        F[Windows Filesystem]
    end
    A --> B
    B --> C
    B --> E
    B --> F
    D --> B
```

## 6. Cross-Cutting Concerns

| Concern | Solution | Tool / Library |
|--------|------|---------|
| Logging | Standard Python logging; agent logs stored in SQLite | `logging` stdlib |
| Monitoring | EventBus snapshot pattern; CLI and Web share same event stream | `EventBus` class (async generator) |
| Configuration | `.env` for secrets + `~/.agenttaskhub/config.yaml` for overrides; hot-reload | `python-dotenv`, `PyYAML`, `AppConfig` dataclass |
| Error Handling | 5 error strategies (abort/skip/retry/replan/ask); 4-level verify results (ok/suspicious/blocked/failed) | `on_error` field in Plan step; `Verifier` class |
| Auth/Authz | None (V1 single-user); pseudo-auth via filesystem path whitelist | `constraints.allowed_paths`, `CommandGuard` |

## 7. Key Design Decisions (ADR)

### ADR-001: Plan is the First Citizen
- **Status**: Accepted
- **Background**: Early design had the system directly executing user intents without showing the plan. Risk of irreversible operations without user review.
- **Decision**: All execution starts from a structured, visible plan. Planner generates JSON DAG; user reviews and confirms before Executor runs.
- **Consequences**: Adds a user-confirmation step (~3-5s overhead) but eliminates dangerous blind execution. Enables plan editing and re-planning.

### ADR-002: Agent as Role Card + Tool Set, Not Independent Process
- **Status**: Accepted
- **Background**: Original design considered each Agent as an independent Sub-Agent process (like Celery workers). Heavy operational overhead.
- **Decision**: Each Agent is a "role card" (system prompt + tool schema + constraints). Each step execution is a single LLM call within the asyncio event loop. No subprocesses, no message queues.
- **Consequences**: Simpler architecture, easier debugging, lower resource usage. Tradeoff: no cross-machine distribution.

### ADR-003: EventBus with Snapshot Pattern
- **Status**: Accepted
- **Background**: Traditional observer pattern requires consumers to maintain their own state machine, causing inconsistency on reconnect.
- **Decision**: Every event carries a complete global snapshot. Consumers extract the latest snapshot to render -- no local state needed. Web UI reconnects by reading the latest event.
- **Consequences**: Larger event payloads (~2-5KB each) but eliminates stale state bugs.

<!-- AI-NATIVE:START -->
## 8. AI Agent Architecture

### Agent Pool

| Agent | Role | Tool Set | Model | Constraints |
|-------|------|--------|------|------|
| file | File system expert -- search, read, write, move, copy, delete, stat, list | search_files, read_file, write_file, move_file, copy_file, delete_file, get_file_info, list_directory | DeepSeek-V4 (standard) | Delete requires confirm; path whitelist (C:/Users/, D:/, E:/); max write 500MB |
| shell | System command & script expert -- cmd, powershell, python | run_command, run_python, get_process_info | DeepSeek-V4 (standard) | Forbidden: rm -rf, format, del /f /s; workdir restricted; signed .exe only |
| browser | Web page interaction -- navigate, screenshot, click, fill form, extract | navigate, screenshot, extract_text, extract_links, click_element, fill_form | DeepSeek-V4 (standard) | No password recording; no localhost admin ports; file:// protocol blocked |
| app | Desktop app operation -- launch, window list, switch, send keys | launch_app, get_window_list, send_keys, close_window | DeepSeek-V4 (standard) | No taskmgr/regedit; Ctrl+Alt+Del blocked; Win+R requires confirm |
| thinker | Pure reasoning -- summarize, analyze, judge, text processing | None (pure LLM) | DeepSeek-V4-Pro (strong) | No system operations; text-only output |
| webhook | HTTP callout -- wechat, dingtalk, generic webhook POST | send_webhook, wechat_work_notify, dingtalk_notify | No LLM (direct HTTP) | URL validation; no internal network POST |

### MCP Server Topology

```mermaid
graph LR
    CC[Claude Code IDE] --> FS[filesystem MCP]
    CC --> PW[playwright MCP]
    CC --> C7[context7 MCP]
    CC --> CG[codegraph MCP]
    FS --> Local[Local filesystem C:/Users/...]
    PW --> Browser[Headless Chromium]
    C7 --> Docs[Upstream library docs]
    CG --> Index[SQLite code index]
```

### Skill Dependency Graph

```
multi-agent-workflow / orchestrate (highest priority)
    └── Dispatch parallel sub-agents for complex tasks
brainstorming
    └── Before any creative work or feature design
writing-plans
    └── Before multi-step implementation tasks
systematic-debugging
    └── When encountering bugs or unexpected behavior
verification-before-completion
    └── Before claiming work is done
test-driven-development
    └── Before writing implementation code
dispatching-parallel-agents
    └── For 2+ independent tasks
subagent-driven-development
    └── Execute implementation plans with independent tasks
```
<!-- AI-NATIVE:END -->
