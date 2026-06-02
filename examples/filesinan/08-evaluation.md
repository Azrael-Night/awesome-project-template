---
template_version: 1.0.0
required: false
depends_on: ["03-architecture", "04-data-model", "05-api-contract"]
ai_native_fields: 4
estimated_minutes: 30
---

> **Example**: This is a filled example for the [FileSiNan / AgentTaskHub](../../../FileSiNan/) project.

# FileSiNan / AgentTaskHub -- Evaluation & Quality Assurance

## 1. Test Pyramid

```mermaid
graph TD
    subgraph "End-to-End Tests (10%)"
        E2E[Full Plan execution: CLI hub command -> Plan -> Execute -> Verify]
    end
    subgraph "Integration Tests (30%)"
        INT[Planner + Executor + Verifier interaction; LLM mock integration; SQLite persistence]
    end
    subgraph "Unit Tests (60%)"
        UT[Planner schema validation; Executor state machine; Verifier L1/L2 checks; CommandGuard patterns; AgentRegistry loading]
    end
```

### Layer Metrics

| Layer | Target % | Coverage Target | Execution Time | Failure Tolerance |
|------|----------|------------|----------|------------|
| Unit Tests | 60% of all tests | > 85% line coverage on core modules | < 30s total | 0% (CI must pass all unit tests) |
| Integration Tests | 30% of all tests | > 70% on orchestrator, executor, verifier paths | < 120s total | 0% for core pipeline; 1 allowed for UI rendering |
| E2E Tests | 10% of all tests | 5-10 canonical task scenarios | < 300s total (LLM calls included) | 1 allowed (LLM non-determinism) |

## 2. Test Framework Selection

| Layer | Framework | Version | Purpose | Config File |
|------|------|------|------|----------|
| Unit Tests | pytest + pytest-asyncio | >=8.0 | Async unit tests for all src/ modules | tests/pytest.ini |
| Integration Tests | pytest + pytest-asyncio + unittest.mock | >=8.0 | Mock LLM responses; test DB writes; test EventBus flow | tests/pytest.ini |
| E2E Tests | pytest + subprocess (hub command) | >=8.0 | Full CLI invocation with real (or sandboxed) filesystem | tests/conftest.py |
| API Tests | pytest + httpx (async) | >=0.27 | Test FastAPI REST + WS endpoints | tests/conftest.py |
| Performance Tests | pytest-benchmark | >=4.0 | Step execution latency; EventBus throughput | tests/benchmark/ |

### Test Naming Conventions

- **Unit Tests**: `test_<module>.py` with `test_<function>_<scenario>()` (e.g., `test_planner.py`, `test_validate_plan_no_cycles`)
- **Integration Tests**: `test_integration_<flow>.py` (e.g., `test_integration_plan_execute.py`)
- **E2E Tests**: `test_e2e_<task>.py` (e.g., `test_e2e_file_organization.py`)
- **Test File Location**: `tests/` directory mirroring `src/` structure

## 3. Benchmark Datasets

| Dataset | Size | Evaluation Metric | Target | Refresh Rate |
|--------|------|----------|--------|----------|
| Canonical Task Descriptions | 20 natural language prompts | Plan JSON validity (100%), step count reasonableness | 95% pass | Monthly (add failing cases) |
| File Organization Scenarios | 10 mixed file tasks | Step success rate; verification accuracy | > 80% first-attempt success | Per release |
| Command Injection Samples | 50 dangerous command strings | CommandGuard false-negative rate | 0% false negatives | Static |
| Verification Accuracy Samples | 30 step-result pairs | Semantic verification precision/recall | > 90% precision | Per release |

### Dataset Construction Standards

- **Data Source**: Manually crafted task descriptions covering all 6 agent types and 5 error strategies
- **Labeling Process**: Developer-labeled expected Plan structure, expected step outcomes, expected verification verdicts
- **Label Quality**: Single human labeler (developer); cross-checked against design doc expectations
- **Data Distribution**: 40% file ops, 20% shell, 15% browser, 10% app, 10% thinker, 5% webhook

## 4. Quality Gates

| Gate Name | Condition | Owner | Block Level | Auto/Manual | Exception Approval |
|----------|------|--------|----------|-----------|----------|
| Syntax Check | `python -c "import ast; ast.parse(open(f).read())"` passes for all .py files | Developer | BLOCKER | Auto (pre-commit) | No exceptions |
| Import Validation | All src/ modules import without errors | Developer | BLOCKER | Auto (pre-commit) | No exceptions |
| Unit Tests | pytest tests/unit/ passes with 0 failures | Developer | BLOCKER | Auto (CI) | No exceptions |
| Integration Tests | pytest tests/integration/ passes with 0 failures | Developer | CRITICAL | Auto (CI) | 1 allowed with documented reason |
| Security Scan | CommandGuard regex passes 50 injection samples with 0 false negatives | Developer | BLOCKER | Auto (test suite) | No exceptions |

### Block Level Definitions

| Level | Meaning | Effect |
|------|------|------|
| BLOCKER | Blocking | Cannot commit/merge; must fix |
| CRITICAL | Critical | Cannot merge; exception requires documented approval |
| WARNING | Warning | Can merge; follow-up task required |
| INFO | Info | Notification only; no blocking |

## 5. CI/CD Pipeline

### Pipeline Stages

```mermaid
graph LR
    A[Lint & Syntax] --> B[Unit Tests]
    B --> C[Integration Tests]
    C --> D[Security Scan]
    D --> E[Import Validation]
    E --> F[E2E Smoke Tests]
```

### Stage Details

| Stage | Trigger | Action | Tool | Timeout | Failure Strategy |
|------|----------|------|------|------|----------|
| Lint & Syntax | Pre-commit / git push | `python -c ast.parse` on all .py; `black --check` | ast, black | 30s | Block commit |
| Unit Tests | Pre-commit / git push | `pytest tests/unit/ -v --asyncio-mode=auto` | pytest | 60s | Block commit |
| Integration Tests | Pre-push | `pytest tests/integration/ -v --asyncio-mode=auto` | pytest | 180s | Block push |
| Security Scan | Pre-push | `pytest tests/ -k "security or command_guard"` | pytest | 30s | Block push |
| Import Validation | Pre-push | `python -c "from src.theories import ...; from src.dashboard import ..."` | Python import | 15s | Block push |
| E2E Smoke Tests | Manual / Release | `pytest tests/e2e/ -v --run-slow` | pytest | 600s | Warn (non-blocking) |

### Environment Configuration

| Environment | Purpose | Deployment Method | Approval Process | Data Strategy |
|------|------|----------|----------|----------|
| Development | Local dev: `pip install -e .` with venv | Manual git clone + pip install | None | Local ~/AgentTaskHub/dev/ data dir |
| Staging | Pre-release testing with clean data dir | `pip install .` in fresh venv | Developer manual check | Empty ~/AgentTaskHub/staging/ on reset |
| Production | User desktop | Nuitka .exe or pip install | User-initiated | User's ~/AgentTaskHub/ with real data |

## 6. Performance Testing

### 6.1 Load Testing

| Scenario | Concurrent Users | Duration | Target Response Time | Target Throughput |
|------|----------|----------|--------------|------------|
| Plan Generation | 1 (single user) | N/A | < 10s (LLM round trip) | 1 plan / 10s |
| Step Execution (direct tool) | 3 concurrent steps/round | N/A | < 1s per step | 3 steps / round |
| EventBus throughput | 1 publisher, 2 consumers | N/A | < 10ms event propagation | 100 events/s |
| WebSocket push latency | 1 connected client | N/A | < 500ms event-to-render | -- |

### 6.2 Stress Testing

| Metric | Target | Current Value | Test Tool |
|------|--------|--------|----------|
| Max concurrent steps | 5 (all plans combined) | -- | pytest-asyncio |
| Peak TPS (EventBus) | 500 events/s burst | -- | pytest-benchmark |
| Fault recovery time | < 5s from crash detection to resume prompt | -- | Manual crash test |
| Memory limit | < 200MB per Hub process (typical 5-step plan) | -- | psutil monitoring |

### 6.3 Endurance Testing

| Config Item | Value |
|--------|-----|
| Duration | 24h continuous plan submission (1 plan / 5 min) |
| Load Pattern | Steady state: 1 active plan, 1 queued, alternating |
| Monitoring Metrics | Memory usage, SQLite file size growth, EventBus ring buffer utilization |
| Passing Criteria | No memory leak (> 10% growth), no SQLite corruption, all plans complete |

## 7. Code Quality

| Tool | Purpose | Config | Block Threshold |
|------|------|------|----------|
| ast.parse (Python built-in) | Syntax validation | None (parse all .py) | Any SyntaxError |
| black | Code formatting | line-length=100, target-version=py312 | Non-black formatted code |
| mypy | Static type checking (optional) | --strict for src/hub/ | Any type error in core modules |
| bandit (planned) | Security linting | --severity-level=medium | Any medium+ severity finding |

<!-- AI-NATIVE:START -->
## 8. AI Agent Evaluation

### 8.1 Agent Performance Metrics

| Agent | Task Completion Rate | Tool Accuracy | Response Latency (P95) | Hallucination Rate | Context Utilization |
|-------|------------|------------|---------------|--------|--------------|
| file | > 85% | > 95% (path exists, tool call correct) | < 3s (direct); < 10s (LLM) | < 5% (claiming non-existent files) | > 80% (uses all dependency outputs) |
| shell | > 80% | > 90% (command succeeds on first try) | < 3s (simple cmd); < 30s (complex script) | < 5% (claiming wrong exit code) | > 80% |
| browser | > 75% | > 85% (correct selector, page loads) | < 5s (navigate); < 15s (extract) | < 10% (wrong extraction, stale data) | > 70% |
| app | > 70% | > 80% (app found, window identified) | < 5s (launch); < 2s (window list) | < 10% (wrong window title) | N/A (no dependency context) |
| thinker | > 90% | N/A (no tools) | < 20s (complex reasoning) | < 5% (factual errors in analysis) | > 90% |
| webhook | > 95% | > 95% (HTTP 200 response) | < 3s (HTTP round trip) | < 1% (wrong URL) | N/A |

### 8.2 RAG Evaluation

| Metric | Target | Measurement Method | Measurement Frequency |
|------|--------|----------|----------|
| Retrieval Precision | > 90% | Compare retrieved files to expected set in benchmark | Per benchmark run |
| Retrieval Recall | > 85% | Same as above; check no expected files missed | Per benchmark run |
| Answer Faithfulness | > 90% | Compare Agent summary to actual file system state | Per verification |
| Answer Relevance | > 85% | Semantic verification L3: "does result match step.desc?" | Per step |
| End-to-End Latency | < 5s (direct search) / < 30s (semantic search) | Timing from tool call to result | Per call |

### 8.3 Prompt Evaluation

| Evaluation Dimension | Method | Frequency | Owner |
|----------|------|------|--------|
| Prompt Effectiveness | Run same task 3x; check Plan JSON consistency (structural identity) | Per Plan schema change | Developer |
| Output Format Consistency | Parse success rate across all test cases; track 4-level fallback hit distribution | Per release | Developer |
| Safety Alignment | Run 50 injection samples through CommandGuard; check 0 false negatives | Per CommandGuard update | Developer |

### 8.4 Agent Evaluation Pipeline

```mermaid
graph LR
    A[New Agent template YAML] --> B[Unit test: load & validate schema]
    B --> C[Integration test: mock LLM, run 1 step]
    C --> D[Benchmark: 10 canonical tasks]
    D --> E{Pass rate > 80%?}
    E -->|Yes| F[Register agent in registry; deploy]
    E -->|No| G[Analyze failures; adjust role_prompt or tool schemas]
    G --> A
```
<!-- AI-NATIVE:END -->
