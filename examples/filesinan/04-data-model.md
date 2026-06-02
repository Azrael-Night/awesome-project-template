---
template_version: 1.0.0
required: false
depends_on: ["03-architecture"]
ai_native_fields: 3
estimated_minutes: 25
---

> **Example**: This is a filled example for the [FileSiNan / AgentTaskHub](../../../FileSiNan/) project.

# FileSiNan / AgentTaskHub — Data Model

## 1. Entity Relationship Diagram (ER)

```mermaid
erDiagram
    plans ||--o{ steps : "has"
    plans ||--o{ events : "produces"
    steps ||--o{ artifacts : "generates"
    steps ||--o{ audit_log : "triggers"

    plans {
        TEXT id PK "UUID plan identifier"
        TEXT goal "User's overall goal in one sentence"
        TEXT plan_json "Full Plan JSON DAG"
        TEXT status "planning | running | done | aborted"
        INTEGER created_at "Unix timestamp"
        INTEGER finished_at "Unix timestamp (nullable)"
        INTEGER last_heartbeat "Last executor heartbeat timestamp"
        TEXT resumed_from "Recovery snapshot JSON (nullable)"
    }

    steps {
        TEXT id PK "UUID step identifier"
        TEXT plan_id FK "FK -> plans.id"
        INTEGER round "Round number in scheduling"
        TEXT agent_type "Agent type: file|shell|browser|app|thinker|webhook"
        TEXT desc "Human-readable step description"
        TEXT params_json "Step parameters JSON"
        TEXT status "pending|ready|running|verifying|done|failed|skipped|blocked"
        TEXT result_json "Execution result JSON (nullable)"
        TEXT error "Error message (nullable)"
        TEXT on_error "Error strategy: abort|skip|retry|replan|ask"
        INTEGER started_at "Unix timestamp (nullable)"
        INTEGER ended_at "Unix timestamp (nullable)"
    }

    events {
        TEXT id PK "UUID event identifier"
        TEXT plan_id FK "FK -> plans.id"
        TEXT type "Event type: plan.created|step.started|step.completed|..."
        TEXT payload_json "Full event payload JSON including snapshot"
        INTEGER timestamp "Unix timestamp"
    }

    artifacts {
        TEXT id PK "UUID artifact identifier"
        TEXT step_id FK "FK -> steps.id"
        TEXT type "file|data|screenshot"
        TEXT path "Filesystem path (nullable)"
        INTEGER size_bytes "File size in bytes (nullable)"
        TEXT checksum "SHA-256 checksum (nullable)"
    }
```

## 2. Entity Definitions

### plans

| Field | Type | Constraint | Default | Description |
|------|------|------|--------|------|
| id | TEXT | PK, NOT NULL | -- | UUID v4 plan identifier |
| goal | TEXT | NOT NULL | -- | User's overall goal in one sentence |
| plan_json | TEXT | NOT NULL | -- | Complete Plan JSON including all steps |
| status | TEXT | NOT NULL | -- | planning | running | done | aborted |
| created_at | INTEGER | NOT NULL | NOW() | Unix timestamp |
| finished_at | INTEGER | NULLABLE | NULL | Unix timestamp; set when status reaches done/aborted |
| last_heartbeat | INTEGER | NULLABLE | NULL | Updated every 10s by Executor during execution |
| resumed_from | TEXT | NULLABLE | NULL | JSON snapshot of state at recovery time |

### steps

| Field | Type | Constraint | Default | Description |
|------|------|------|--------|------|
| id | TEXT | PK, NOT NULL | -- | UUID v4 step identifier |
| plan_id | TEXT | FK -> plans(id), NOT NULL | -- | Parent plan |
| round | INTEGER | NOT NULL | -- | Round number from Executor scheduling |
| agent_type | TEXT | NOT NULL | -- | Agent type: file | shell | browser | app | thinker | webhook |
| desc | TEXT | NOT NULL | -- | Human-readable step description |
| params_json | TEXT | NOT NULL | -- | JSON blob with action + params |
| status | TEXT | NOT NULL | pending | pending | ready | running | verifying | done | failed | skipped | blocked |
| result_json | TEXT | NULLABLE | NULL | Structured result: {status, summary, data, artifacts} |
| error | TEXT | NULLABLE | NULL | Error message when status=failed |
| on_error | TEXT | NOT NULL | abort | abort | skip | retry | replan | ask |
| started_at | INTEGER | NULLABLE | NULL | Unix timestamp of execution start |
| ended_at | INTEGER | NULLABLE | NULL | Unix timestamp of execution end |

### events

| Field | Type | Constraint | Default | Description |
|------|------|------|--------|------|
| id | TEXT | PK, NOT NULL | -- | UUID v4 event identifier |
| plan_id | TEXT | FK -> plans(id), NOT NULL | -- | Parent plan |
| type | TEXT | NOT NULL | -- | Event type (10 types: plan.created, plan.confirmed, plan.replan, plan.done, plan.aborted, step.started, step.progress, step.completed, step.failed, step.blocked) |
| payload_json | TEXT | NOT NULL | -- | Full event payload including global snapshot |
| timestamp | INTEGER | NOT NULL | NOW() | Unix timestamp |

### artifacts

| Field | Type | Constraint | Default | Description |
|------|------|------|--------|------|
| id | TEXT | PK, NOT NULL | -- | UUID v4 artifact identifier |
| step_id | TEXT | FK -> steps(id), NOT NULL | -- | Parent step |
| type | TEXT | NOT NULL | -- | file | data | screenshot |
| path | TEXT | NULLABLE | NULL | Filesystem path for file artifacts |
| size_bytes | INTEGER | NULLABLE | NULL | File size in bytes |
| checksum | TEXT | NULLABLE | NULL | SHA-256 checksum for deduplication |

## 3. Index Strategy

| Index Name | Table | Fields | Type | Reason |
|--------|----|------|------|------|
| idx_plans_status | plans | status, created_at | B-tree | Fast lookup of running plans for crash recovery |
| idx_steps_plan | steps | plan_id, round | B-tree | Fetch all steps for a plan ordered by round |
| idx_steps_status | steps | plan_id, status | B-tree | Find next ready/pending steps |
| idx_events_plan | events | plan_id, timestamp | B-tree | Replay events for a plan in order |
| idx_events_type | events | type, timestamp | B-tree | Query events by type over time range |
| idx_artifacts_step | artifacts | step_id | B-tree | Lookup artifacts generated by a step |
| idx_plans_heartbeat | plans | last_heartbeat | B-tree | Detect stale/crashed plans (heartbeat > 30s old) |

## 4. Migration Strategy

- **Tool**: Manual SQL via `Database.initialize()` with `CREATE TABLE IF NOT EXISTS`
- **Strategy**: Forward-only; no rollback; new columns added with `ALTER TABLE ADD COLUMN` at startup
- **Version Management**: `PRAGMA user_version` stored in SQLite; check on init
- **Rollback Plan**: No auto-rollback. Schema is append-only (additive). Backup database file before version bump.
- **Seed Data**: YAML Agent templates loaded at startup (not from DB). User custom agents loaded from `~/.agenttaskhub/agents/*.yaml`.

## 5. Data Flow

```mermaid
sequenceDiagram
    participant User as User (CLI / Web)
    participant Hub as Hub Core
    participant LLM as DeepSeek-V4 API
    participant DB as SQLite (aiosqlite)
    participant FS as Windows Filesystem
    participant EB as EventBus

    User->>Hub: Natural language task
    Hub->>LLM: Generate Plan (goal -> JSON DAG)
    LLM-->>Hub: Plan JSON
    Hub->>DB: INSERT INTO plans (status=planning)
    Hub->>EB: plan.created (with snapshot)
    EB-->>User: Display Plan for review
    User->>Hub: Confirm Plan
    Hub->>DB: UPDATE plans SET status=running
    Hub->>EB: plan.confirmed
    loop Round Scheduling
        Hub->>DB: SELECT steps WHERE status=ready
        Hub->>FS: Execute tools (read/write/move)
        Hub->>LLM: Semantic verification (optional)
        Hub->>DB: UPDATE steps SET status, result_json
        Hub->>EB: step.completed / step.failed
        EB-->>User: Real-time progress update
    end
    Hub->>DB: UPDATE plans SET status=done
    Hub->>EB: plan.done (with final snapshot)
```

## 6. Data Volume Estimates

| Entity | Initial Volume | Annual Growth Rate | 3-Year Estimate |
|------|--------|----------|---------|
| plans | ~30/month | 20% | ~1,440 plans (3 years at ~40/month) |
| steps | ~150/month | 20% | ~7,200 steps (avg 5 steps/plan) |
| events | ~600/month | 20% | ~28,800 events (avg 4 events/step) |
| artifacts | ~60/month | 20% | ~2,880 artifact records |

<!-- AI-NATIVE:START -->
## 7. AI Data Layer

### Vector Database

| Config Item | Value |
|--------|-----|
| Vector Database | None (V1); semantic search uses embeddings via DeepSeek API directly |
| Embedding Model | DeepSeek-V4 embedding endpoint (or Tencent Hunyuan) |
| Vector Dimension | 1024 (DeepSeek default) |
| Index Type | In-memory cosine similarity (SQLite stores embedding JSON for cache) |
| Similarity Metric | Cosine similarity |

### Agent Memory Model

```json
{
  "memory_type": "stateless (V1) -- each step is a fresh LLM call with injected context",
  "retention": "per-plan. Completed plan JSON archived to ~/AgentTaskHub/archive/ after 7 days",
  "max_tokens": 32000,
  "summarization": "When context exceeds 8000 chars, compress dependency outputs into structured summaries before injecting into next step"
}
```

### AI Data Governance

| Rule | Description | Implementation |
|------|------|------|
| Token budget enforcement | Total plan tokens must not exceed max_plan_tokens (150000) | PlanTracker class checks cumulative token usage before each step |
| Context window cap | Single LLM call context must not exceed max_context_tokens (32000) | Inject summarized outputs when dependency data exceeds threshold |
| Audit trace | All security-relevant LLM decisions logged | audit_log table with 365-day retention; archived to ~/AgentTaskHub/audit/ |
<!-- AI-NATIVE:END -->
