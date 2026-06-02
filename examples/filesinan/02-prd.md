---
template_version: 1.0.0
required: true
depends_on: ["01-charter"]
ai_native_fields: 3
estimated_minutes: 25
---

> **Example**: This is a filled example for the [FileSiNan / AgentTaskHub](../../../FileSiNan/) project.

# FileSiNan / AgentTaskHub — Product Requirements Document

## 1. Product Overview

**One-liner**: A personal Windows desktop multi-agent task orchestration platform -- describe tasks in natural language, and the system plans, schedules, verifies, and executes them via 6 specialized AI agents.

**Target Users**: Individual Windows desktop users -- developers, power users, researchers handling repetitive file/shell/browser tasks.

**Core Problem**: Manually coordinating complex multi-step desktop operations (file organization, PDF compression, web data extraction, document indexing) is tedious, error-prone, and unrecoverable on failure.

**Solution**: Plan-driven multi-agent pipeline: Planner generates a JSON DAG from natural language, Executor applies Round scheduling with per-step verification, and the Verifier catches errors immediately with 3-layer checking (structural, artifact, semantic).

## 2. Personas

### Persona 1: Developer / Power User
- **Background**: Works on Windows desktop, handles large volumes of files, documents, screenshots, downloads
- **Goal**: Automate repetitive file management and data extraction tasks with minimal supervision
- **Pain**: Manual `Ctrl+C/V` for organizing downloads; writing throwaway scripts for one-off tasks; losing work on unexpected crashes
- **Scenario**: "Organize all PDFs in Downloads from the last 3 days into Documents/PDF, compress large ones, and generate an index" -- executed in 5 automated steps

### Persona 2: Researcher / Student
- **Background**: Collects papers, screenshots, web articles; needs document ingestion and search
- **Goal**: Automatically archive, OCR, index, and search documents across local storage
- **Pain**: Manually renaming files, running OCR, maintaining indexes; cannot find documents by semantic meaning
- **Scenario**: "OCR all screenshots on Desktop, extract text, and make them searchable by keyword"

## 3. User Stories

| ID | As a... | I want to... | So that... | Priority | MVP |
|----|---------|-----------|---------|--------|-----|
| US-01 | Desktop user | Describe a file organization task in natural language | The system plans and executes it automatically | P0 | [x] |
| US-02 | Desktop user | See the execution plan before it runs | I can review, edit, or cancel dangerous steps | P0 | [x] |
| US-03 | Desktop user | Have each step verified immediately after execution | Failures are caught early, not after everything runs | P0 | [x] |
| US-04 | Desktop user | Resume a task after a crash | I don't lose progress if my machine restarts | P1 | [x] |
| US-05 | Desktop user | Monitor task progress via a web dashboard | I can track long-running tasks from a browser tab | P1 | [x] |

## 4. Functional Requirements

| ID | Feature | Description | Related Story | Priority |
|----|------|------|----------|--------|
| F-01 | Planner -- Natural Language to DAG | Convert user input to structured JSON Plan with steps, agents, params, dependencies | US-01 | P0 |
| F-02 | Plan Review UI | Display generated Plan with step details, risk highlights; allow edit/confirm/cancel | US-02 | P0 |
| F-03 | Executor -- Round Scheduling | Execute Plan DAG via round-based scanning; concurrency up to 3 steps/round | US-01 | P0 |
| F-04 | Verifier -- 3-Layer Instant Check | Structural (schema), artifact (file exists), semantic (LLM-match to goal) per step | US-03 | P0 |
| F-05 | Crash Recovery -- Resume from SQLite | On restart, detect running plans, resume from last completed step with heartbeat check | US-04 | P1 |

## 5. Non-Functional Requirements

| ID | Category | Requirement | Metric |
|----|------|------|------|
| NFR-01 | Performance | Single step timeout < 120s; plan timeout < 600s | step_timeout=120s, plan_timeout=600s |
| NFR-02 | Security | 3-layer defense: constraints + plan marking + execution interception; command injection guard | CRITICAL operations auto-denied; HIGH require user confirmation |
| NFR-03 | Reliability | Crash recovery restores plan state with zero data loss; heartbeat every 10s | SQLite WAL mode; atomic step status transactions |
| NFR-04 | Cost | Token budget management per plan; model tier degradation for simple ops | max_plan_tokens=150000; lite model for list/read operations |

## 6. Acceptance Criteria (Example)

### US-01: Describe a file organization task in natural language
- [ ] User types `hub "organize PDFs from Downloads"` and receives a valid JSON Plan within 30s
- [ ] Plan contains at least 1 step with valid agent type, action, params, and dependency graph
- [ ] Plan passes JSON Schema validation (no cycles, valid agent types, valid param references)

## 7. Out of Scope

- Multi-user authentication and role-based access control (personal desktop only)
- Remote agent execution on other machines
- Cloud storage integration (Google Drive, OneDrive, etc.) in V1
- Mobile app or tablet UI

## 8. External Dependencies

| Dependency | Provider | Impact | Risk Mitigation |
|------|--------|------|----------|
| DeepSeek-V4 LLM API | DeepSeek / Tencent Hunyuan | Core: Plan generation, Agent execution, Semantic verification | Model fallback chain; token budget guard; retry with exponential backoff |
| Windows OS APIs | Microsoft | File ops, shell execution, app launch, window management | Graceful degradation with clear error messages; cross-platform abstraction layer |

<!-- AI-NATIVE:START -->
## 9. AI Agent Actionable Requirements

The following requirements are structured in an Agent-parseable format:

```json
{
  "requirements": [
    {
      "id": "F-01",
      "agent": "thinker",
      "action": "generate_plan",
      "inputs": {"user_input": "string", "system_context": {"username": "string", "disk_structure": "object", "current_time": "string"}},
      "outputs": {"plan_json": {"goal": "string", "steps": [{"id": "string", "agent": "enum[file,shell,browser,app,thinker]", "action": "string", "params": "object", "produces": ["string"], "depends_on": ["string"], "on_error": "enum[abort,skip,retry,replan,ask]"}]}},
      "verification": "JSON Schema validation (no cycles, valid agents, valid param refs)"
    },
    {
      "id": "F-03",
      "agent": "orchestrator",
      "action": "execute_plan_rounds",
      "inputs": {"plan": "object", "max_parallel": 3, "step_timeout": 120, "plan_timeout": 600},
      "outputs": {"plan_status": "enum[done,aborted]", "steps": [{"id": "string", "status": "enum[pending,ready,running,verifying,done,failed,skipped]", "result": "object"}]},
      "verification": "Every step passes Verifier (L1 structural + L2 artifact + optional L3 semantic)"
    },
    {
      "id": "F-04",
      "agent": "verifier",
      "action": "three_layer_verify",
      "inputs": {"step": "object", "result": "object", "context": "object"},
      "outputs": {"status": "enum[ok,suspicious,blocked,failed]", "reason": "string"},
      "verification": "L1: schema check; L2: os.path.exists for claimed artifacts; L3: LLM semantic match"
    }
  ]
}
```
<!-- AI-NATIVE:END -->
