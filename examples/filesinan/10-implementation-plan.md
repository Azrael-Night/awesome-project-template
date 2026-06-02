---
template_version: 1.0.0
required: true
depends_on: ["02-prd", "03-architecture", "04-data-model"]
ai_native_fields: 4
estimated_minutes: 35
---

> **Example**: This is a filled example for the [FileSiNan / AgentTaskHub](../../../FileSiNan/) project.

# FileSiNan / AgentTaskHub -- Implementation Plan

## 1. Milestones

| Milestone | Date | Deliverables | Status | Acceptor |
|--------|------|--------|------|--------|
| M1: Core Pipeline (Planner + Executor) | 2025-06-15 | Planner generates valid JSON DAG; Executor round-schedules steps; result output to stdout | [x] Completed | Developer (Self) |
| M2: Verification + Error Handling | 2025-07-01 | Verifier 3-layer check; 5 error strategies (abort/skip/retry/replan/ask); local replanning | [x] Completed | Developer (Self) |
| M3: Persistence + Crash Recovery | 2025-07-15 | SQLite schema + CRUD; plan resume from crash; heartbeat; audit logging | [x] Completed | Developer (Self) |
| M4: Agent Pool (6 agents) | 2025-08-01 | file, shell, browser, app, thinker, webhook agents with YAML templates; smart routing; tool implementations | [x] Completed | Developer (Self) |
| M5: CLI + Web UI | 2025-08-15 | Rich CLI with progress bars; React dashboard with WebSocket real-time updates; plan review/edit UI | ⬜ In Progress | Developer (Self) |
| M6: Security Hardening + Polish | 2025-09-01 | CommandGuard full coverage; security audit log; config.yaml user customization; Nuitka packaging; documentation | ⬜ Not Started | Developer (Self) |

### Milestone Status Definitions

| Status | Meaning |
|------|------|
| [x] Completed | Accepted and signed off |
| ⬜ In Progress | Under active development |
| ⬜ Not Started | Planned but not yet begun |

## 2. Task Breakdown

| Task ID | Task Name | Dependencies | Est. Hours | Owner | Status | Notes |
|---------|----------|------|-------------|--------|------|------|
| T-001 | Project scaffolding + config module | -- | 8 | Developer | [x] Completed | config.py with dataclass hierarchy; .env loading; config.yaml hot-reload |
| T-002 | Planner: NL -> JSON DAG generation | T-001 | 16 | Developer | [x] Completed | LLM prompt design; JSON Schema validation; cycle detection; param ref validation |
| T-003 | Agent Registry + YAML templates | T-001 | 12 | Developer | [x] Completed | Built-in 5 agent YAML templates; register_tool decorator; TOOL_REGISTRY dict |
| T-004 | Executor: Round scheduling + state machine | T-002 | 20 | Developer | [x] Completed | READY -> RUNNING -> VERIFYING -> DONE/Failed; max_parallel=3; timeout management |
| T-005 | AgentRunner: Smart routing (direct + LLM) | T-003 | 20 | Developer | [x] Completed | DIRECT_OPS mapping; fuzzy action matching; _direct_run + _llm_run paths; MAX_TOOL_ROUNDS=6 |
| T-006 | Verifier: 3-layer verification | T-004 | 12 | Developer | [x] Completed | Structural (schema), Artifact (os.path.exists), Semantic (LLM check); timeout degradation |
| T-007 | EventBus + shared event consumption | T-004, T-005 | 10 | Developer | [x] Completed | Async generator; snapshot pattern; 10 event types; CLI/Web shared consumer |
| T-008 | Persistence: SQLite + models | T-006 | 12 | Developer | [x] Completed | aiosqlite; plans/steps/events/artifacts tables; WAL mode; atomic transactions |
| T-009 | Crash recovery: resume + heartbeat | T-007 | 10 | Developer | [x] Completed | Detect running plans on startup; last_heartbeat check; resume from last DONE step |
| T-010 | Security: CommandGuard + 3-layer defense | T-008, T-009 | 16 | Developer | [x] Completed | 10+ regex patterns; path whitelist; risk level classification; audit_log schema |
| T-011 | Tool implementations (file, shell, browser, app, webhook, system, document, OCR, search, etc.) | T-003 | 40 | Developer | ⬜ In Progress | ~40 tool functions across 14 tool modules; each with typed params and error handling |
| T-012 | CLI (Rich) + Web UI (React + FastAPI + WS) | T-010, T-011 | 40 | Developer | ⬜ In Progress | CLI: plan review, progress bars, `hub status/cancel/resume`; Web: dashboard, chat, WS event stream |
| T-013 | Integration testing + bug fixes | T-012 | 20 | Developer | ⬜ Not Started | Test all canonical scenarios; fix edge cases; performance profiling |
| T-014 | Packaging (Nuitka .exe) + docs | T-012 | 12 | Developer | ⬜ Not Started | Nuitka build; README; user guide; config.yaml template |

### Effort Summary

| Type | Total Hours |
|------|--------|
| Planned Total | 248 hours |
| Spent So Far | ~180 hours (T-001 through T-011 partial) |
| Remaining | ~68 hours |
| Buffer (20%) | ~50 hours |

## 3. Risk Register

| Risk ID | Description | Probability | Impact | Level | Mitigation | Owner | Status |
|---------|------|------|------|------|----------|--------|------|
| R-001 | DeepSeek API rate limit or outage blocks all agent execution | Medium | High | High | Fallback to Tencent Hunyuan Hy3; model degradation chain; graceful error messages | Developer | Active |
| R-002 | LLM output JSON parse failures cause Plan generation to fail frequently | Medium | Medium | Medium | 4-level JSON fallback parser; retry with error feedback; user manual plan edit as last resort | Developer | Active |
| R-003 | Command injection bypass due to regex gaps | Low | Critical | High | Comprehensive regex suite (10+ patterns); audit log for all shell commands; user review for HIGH risk steps | Developer | Active |
| R-004 | SQLite corruption or locking issues under concurrent access | Low | Medium | Low | WAL mode; atomic step status transactions; integrity check on startup; single Hub process lock | Developer | Active |
| R-005 | React frontend complexity exceeds single-developer capacity | Medium | Medium | Medium | Start with CLI-first (Rich is simpler); React dashboard as progressive enhancement; use TanStack Query for state management simplicity | Developer | Active |
| R-006 | Windows-specific API calls break on different Windows versions | Low | Medium | Low | Graceful fallback with clear error messages; test on Windows 10 and 11 | Developer | Active |

### Risk Level Matrix

| Level | Definition | Response Strategy |
|------|------|----------|
| Critical | High probability + High impact | Immediate mitigation plan; daily tracking |
| High | High prob + Low impact OR Low prob + High impact | Prepare contingency; weekly review |
| Medium | Medium prob + Medium impact | Regular monitoring; monthly review |
| Low | Low prob + Low impact | Log for reference; track as needed |

## 4. Dependency Graph

```mermaid
flowchart TD
    T001[T-001: Project scaffold + config]
    T002[T-002: Planner NL->DAG]
    T003[T-003: Agent Registry + YAML]
    T004[T-004: Executor Round scheduling]
    T005[T-005: AgentRunner Smart routing]
    T006[T-006: Verifier 3-layer]
    T007[T-007: EventBus + shared consumer]
    T008[T-008: Persistence SQLite]
    T009[T-009: Crash recovery]
    T010[T-010: Security CommandGuard]
    T011[T-011: Tool implementations]
    T012[T-012: CLI + Web UI]
    T013[T-013: Integration testing]
    T014[T-014: Packaging + docs]

    T001 --> T002
    T001 --> T003
    T002 --> T004
    T003 --> T005
    T004 --> T006
    T004 --> T007
    T005 --> T007
    T006 --> T008
    T007 --> T009
    T008 --> T010
    T009 --> T010
    T003 --> T011
    T010 --> T012
    T011 --> T012
    T012 --> T013
    T012 --> T014
```

### Critical Path

```
T-001 → T-002 → T-004 → T-006 → T-008 → T-010 → T-012 → T-013
```

**Critical Path Total Hours**: 8 + 16 + 20 + 12 + 12 + 16 + 40 + 20 = 144 hours

## 5. Resource Plan

| Role | Headcount | Responsibilities | Skills Required |
|------|------|------|----------|
| Backend Developer | 1 (Self) | Python core: Planner, Executor, Verifier, AgentRunner, EventBus, DB, CommandGuard, tool implementations | Python 3.12+, asyncio, aiosqlite, OpenAI SDK, YAML |
| Frontend Developer | 1 (Self + Claude Code) | React dashboard, FastAPI WebSocket, Rich CLI | React 18+, TanStack Query, Tailwind CSS, FastAPI, Rich |
| DevOps / QA | 1 (Self) | Testing, CI pipeline, packaging, documentation | pytest, pytest-asyncio, Nuitka, GitHub Actions |
| Security Auditor | 1 (Self) | STRIDE analysis, CommandGuard design, audit log design, threat modeling | Security fundamentals, regex, Windows security |
| Product Owner | 1 (Self) | Scope definition, user testing, acceptance | Domain knowledge (desktop automation, LLM systems) |

### Team Composition

| Team | Members | Reports To | Communication Channel |
|------|------|----------|----------|
| Core Development | Self (+ Claude Code as AI assistant) | Self | -- |
| AI-Assisted Development | Claude Code via CLAUDE.md instructions + MCP tools | Self | CLI / IDE |
| Testing & QA | Self + automated test suite | Self | pytest output |
| Documentation | Self + Claude Code | Self | Markdown files in repo |

## 6. Definition of Done per Phase

### Phase 1: Core Pipeline

- [ ] User types `hub "task description"` and receives a valid JSON Plan within 10s
- [ ] Plan passes JSON Schema validation: valid JSON, no cycles, valid agent types, valid param references
- [ ] Executor runs Plan with Round scheduling: steps progress through READY -> RUNNING -> DONE
- [ ] Step outputs are displayed to user in real time
- [ ] Any step failure triggers the configured on_error strategy

### Phase 2: Verification + Error Handling

- [ ] Every step passes through Verifier before marked DONE
- [ ] L1 (structural) and L2 (artifact) verification runs on every step (< 100ms)
- [ ] L3 (semantic) verification runs on write/delete/shell steps; skipped for simple read operations
- [ ] 5 error strategies work correctly: abort stops plan, skip continues, retry re-runs once, replan triggers LLM regeneration, ask pauses for user input
- [ ] Verification timeout (15s) degrades gracefully to OK+warning

### Phase 3: Persistence + Crash Recovery

- [ ] Plan and step state persisted to SQLite within 1 second of any status change
- [ ] On restart, running plans are detected and user is prompted to resume or discard
- [ ] Resume correctly continues from the last DONE/FAILED/SKIPPED step
- [ ] Heartbeat updates every 10s during execution; stale plans (no heartbeat for >30s) detected as crashed
- [ ] Plans interrupted >24h are auto-marked ABORTED

### Phase 4: Agent Pool (6 agents)

- [ ] All 6 agent types (file, shell, browser, app, thinker, webhook) loadable from YAML templates
- [ ] Each agent's tool set correctly mapped to implemented tool functions
- [ ] Smart routing: simple operations use direct tool calls (no LLM); complex operations use LLM loop
- [ ] Each agent's constraints enforced: path whitelist, forbidden commands, size limits
- [ ] User can add custom agents via `~/.agenttaskhub/agents/*.yaml` and custom tools via `~/.agenttaskhub/tools/*.py`

### Phase 5: CLI + Web UI

- [ ] CLI: `hub <task>` shows Plan, prompts for confirmation, displays progress bars per step
- [ ] CLI: `hub status` shows active plan states; `hub cancel <id>` cancels; `hub resume` recovers crashed plans
- [ ] Web UI: localhost:8710 serves React dashboard with chat panel + task board
- [ ] Web UI: real-time step status updates via WebSocket (< 500ms latency)
- [ ] Web UI: plan review/edit mode; risk level indicators (high=red); confirm/cancel buttons for HIGH risk operations

## 7. Communication Plan

| Meeting / Activity | Frequency | Participants | Purpose | Duration |
|-----------|------|------|------|------|
| Self Code Review | Per commit | Self | Review diff before commit; run pre-commit checks | 5-10 min |
| Weekly Progress Review | Weekly (Sunday) | Self | Review completed tasks, plan next week, update risk register | 15 min |
| Claude Code Planning Session | Per major feature | Self + Claude Code | Brainstorm approach; generate implementation plan; run codegraph analysis | 30-60 min |
| Release Checklist | Per release | Self | Run full test suite; security scan; build; documentation update | 30 min |

## 8. Progress Tracking

### 8.1 Burndown Data

| Week | Planned Remaining (h) | Actual Remaining (h) | Variance | Notes |
|------|----------|----------|------|------|
| W1 (Jun 1-7) | 240 | 240 | 0 | Project setup + config + Planner started |
| W2 (Jun 8-14) | 224 | 220 | -4 | Planner complete; Agent Registry started |
| W3 (Jun 15-21) | 200 | 195 | -5 | Executor + AgentRunner complete |
| W4 (Jun 22-28) | 168 | 165 | -3 | Verifier + EventBus operational |

### 8.2 Tracking Tools

- **Project Management**: GitHub Issues (personal board)
- **Task Board**: Local TODO list in CLAUDE.md milestones section
- **Time Tracking**: Manual WakaTime / terminal session logs
- **Document Collaboration**: Markdown files in repo; CLAUDE.md for AI context

<!-- AI-NATIVE:START -->
## 9. AI Agent Scheduling Strategy

### 9.1 Task Assignment Matrix

| Task Group | Responsible Agent | Parallel / Sequential | Est. Duration | Precondition |
|--------|------------|-----------|----------|----------|
| Project scaffold + config | Claude Code (file tools) | Sequential | 8h | CLAUDE.md loaded |
| Planner + Executor + Verifier core | Claude Code (codegen) | Sequential (dependencies) | 48h | Config module complete |
| Agent Registry + Tool implementations | Claude Code (codegen) + parallel agents | Parallel (tools are independent per module) | 52h | Registry + YAML templates ready |
| CLI + Web UI | Claude Code (codegen) | Parallel (CLI and Web are independent) | 40h | Core pipeline operational |
| Testing + Packaging | Claude Code (test runner + review) | Sequential | 32h | All features complete |

### 9.2 Recommended Scheduling Modes

| Module Count | Recommended Mode | Rationale |
|--------|----------|------|
| 1-3 modules | Direct coding (single agent) | Overhead of orchestration > benefit for small tasks |
| 4-7 modules | multi-agent-workflow / orchestrate | Fan-out independent work; merge results |
| 8+ modules | orchestrate + wave dispatch | Batch by dependency; 3 waves max; review between waves |

### 9.3 Parallel Execution Timeline

```mermaid
gantt
    title AgentTaskHub Implementation Timeline
    dateFormat  YYYY-MM-DD
    section Core
    Project scaffold + config :done, t001, 2025-06-01, 5d
    Planner NL->DAG         :done, t002, 2025-06-06, 7d
    Executor Round schedule :done, t004, 2025-06-13, 8d
    Verifier 3-layer        :done, t006, 2025-06-21, 5d
    section Agents
    Agent Registry + YAML   :done, t003, 2025-06-06, 4d
    AgentRunner Smart route :done, t005, 2025-06-10, 8d
    Tool implementations    :active, t011, 2025-06-18, 18d
    section Infrastructure
    EventBus + consumer     :done, t007, 2025-06-15, 5d
    Persistence SQLite      :done, t008, 2025-06-20, 5d
    Crash recovery          :done, t009, 2025-06-25, 4d
    Security CommandGuard   :done, t010, 2025-06-29, 7d
    section UI
    CLI + Web UI            :active, t012, 2025-07-06, 18d
    section Ship
    Integration testing     :t013, 2025-07-24, 10d
    Packaging + docs        :t014, 2025-08-03, 5d
```

### 9.4 Agent Execution Rules

- **Retry Strategy**: Max 2 retries per step; Reject retry if plan_tokens_used > 80% of max_plan_tokens; Emit `step.retry_costly` warning for first-round retries
- **Timeout Handling**: step_timeout=120s kills AgentRunner; tool_timeout=90s kills individual tool call; plan_timeout=600s stops all execution
- **Result Merging**: Step outputs injected as context into dependent steps; summarized if >8KB; dependency graph resolves merge order
- **Conflict Resolution**: No cross-step conflicts (steps operate on disjoint data per Plan DAG); SQLite WAL handles concurrent read/write
- **Human Intervention Trigger**: `on_error=ask` step; HIGH risk operation requiring confirmation; BLOCKED verification status; plan token budget exceeded

### 9.5 Agent Workflow Definition

```yaml
workflow:
  name: "FileSiNan Full Build"
  version: "1.0.0"
  stages:
    - stage: "Foundation"
      agent: "Claude Code (developer)"
      parallel: false
      tasks:
        - "T-001: Project scaffold + config module"
      review_gate: "Import validation passes; config loads from .env"

    - stage: "Core Pipeline"
      agent: "Claude Code (developer)"
      depends_on: ["Foundation"]
      parallel: true
      tasks:
        - "T-002: Planner NL->DAG generation"
        - "T-003: Agent Registry + YAML templates"
        - "T-007: EventBus + shared event consumer"
      review_gate: "Planner generates valid JSON; Agent templates load without errors; EventBus emits correctly"

    - stage: "Execution Engine"
      agent: "Claude Code (developer)"
      depends_on: ["Core Pipeline"]
      parallel: false
      tasks:
        - "T-004: Executor Round scheduling"
        - "T-005: AgentRunner Smart routing"
        - "T-006: Verifier 3-layer check"
      review_gate: "Full pipeline: Plan -> Execute -> Verify works for 1-step plan"

    - stage: "Infrastructure"
      agent: "Claude Code (developer)"
      depends_on: ["Execution Engine"]
      parallel: true
      tasks:
        - "T-008: Persistence SQLite"
        - "T-009: Crash recovery"
        - "T-010: Security CommandGuard"
      review_gate: "Plan persists to SQLite; resume works after simulated crash; CommandGuard blocks all test attacks"

    - stage: "Tools + UI"
      agent: "Claude Code (developer) + parallel agents"
      depends_on: ["Infrastructure"]
      parallel: true
      tasks:
        - "T-011: Tool implementations (14 modules)"
        - "T-012: CLI (Rich) + Web UI (React + FastAPI)"
      review_gate: "All 6 agent types execute successfully; CLI and Web UI display live plan progress"

    - stage: "Ship"
      agent: "Claude Code (developer + reviewer)"
      depends_on: ["Tools + UI"]
      parallel: false
      tasks:
        - "T-013: Integration testing + bug fixes"
        - "T-014: Packaging (Nuitka .exe) + documentation"
      review_gate: "Full test suite passes; .exe builds successfully; README complete"
```
<!-- AI-NATIVE:END -->
