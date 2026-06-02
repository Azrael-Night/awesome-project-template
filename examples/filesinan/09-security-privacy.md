---
template_version: 1.0.0
required: false
depends_on: ["03-architecture", "04-data-model", "05-api-contract"]
ai_native_fields: 5
estimated_minutes: 35
---

> **Example**: This is a filled example for the [FileSiNan / AgentTaskHub](../../../FileSiNan/) project.

# FileSiNan / AgentTaskHub -- Security & Privacy

## 1. Threat Model (STRIDE Analysis)

### 1.1 Component Threat Analysis

| Component | Threat Type | Threat Description | Severity | Mitigation |
|------|----------|----------|--------|----------|
| Planner (LLM Plan generation) | Tampering | Malicious prompt injection causes Planner to generate dangerous steps (delete system files, execute shells) | HIGH | CommandGuard checks ALL generated plans; CRITICAL operations auto-denied; user reviews plan before execution |
| Executor (Step execution) | Elevation of Privilege | Agent tools gain unauthorized filesystem access beyond allowed_paths | HIGH | Path whitelist enforced in CommandGuard.check_file_operation(); every tool call checks allowed_paths |
| Shell Agent (run_command) | Elevation of Privilege | Agent executes malicious commands injected via dependency data | CRITICAL | CommandGuard regex blocks rm -rf, format, diskpart, del /f /s, dd if=, chmod 777; signed exe only |
| Browser Agent | Information Disclosure | Agent navigates to file:// URLs or localhost admin ports, leaking sensitive files | HIGH | URL validation: file:// protocol blocked; localhost/127.0.0.1 high ports require confirmation |
| SQLite Database | Tampering | Corrupted or modified SQLite file causes incorrect plan state | MEDIUM | WAL mode for crash safety; atomic step status transactions; integrity check on startup |
| Web UI (FastAPI) | Spoofing | External network access to localhost:8710 allows unauthorized task submission | MEDIUM | Bind to 127.0.0.1 only; no auth in V1 (assumes single-user desktop firewall) |
| LLM API Key (.env) | Information Disclosure | API key leaked if .env committed to git | HIGH | .env in .gitignore; dotenv loading from project root only; AGENTHUB_LLM_API_KEY env var priority |

### 1.2 STRIDE Classification Definitions

| Type | Full Name | Meaning | Typical Scenario in This System |
|------|------|------|--------------------|
| S | Spoofing | Identity forgery | External attacker connects to localhost:8710 and submits tasks |
| T | Tampering | Data tampering | Malicious LLM output crafts Plan with dangerous operations |
| R | Repudiation | Denial of actions | Agent performs delete without audit log; user denies authorizing it |
| I | Information Disclosure | Data leakage | API key exposed; file contents sent to LLM containing sensitive data |
| D | Denial of Service | Service disruption | LLM API rate limit exhaustion; infinite loop in Plan generation |
| E | Elevation of Privilege | Permission escalation | Agent executes shell commands accessing C:/Windows/ despite constraints |

### 1.3 Threat Priority Matrix

| Threat ID | Likelihood | Impact | Risk Score | Priority | Planned Resolution |
|---------|--------|------|----------|----------|--------------|
| THR-001: LLM Prompt Injection (malicious plan generation) | Medium | High | HIGH | P0 | 3-layer defense: constraints + plan marking + execution interception |
| THR-002: Command Injection via Shell Agent | Medium | Critical | CRITICAL | P0 | CommandGuard with 10+ regex patterns; CRITICAL auto-deny |
| THR-003: Unauthorized File System Access | Medium | High | HIGH | P0 | Path whitelist enforced at Agent definition + runtime check |
| THR-004: API Key Leak via .env | Low | High | MEDIUM | P1 | .gitignore; env var precedence; audit log for key usage |
| THR-005: Web UI Unauthorized Access | Low | Medium | LOW | P2 | localhost binding; optional firewall rule in V2 |

## 2. Data Classification

| Data Category | Sensitivity | Storage Location | Retention | Encryption | Access Control |
|----------|--------|----------|--------|----------|----------|
| LLM API Key | HIGH | `.env` file or `AGENTHUB_LLM_API_KEY` env var; never in SQLite | Until rotated | In-memory only (not persisted to DB) | File permissions; env var only readable by current user |
| User Task Descriptions | MEDIUM | SQLite plans.goal, plans.plan_json | 7 days active; archived to ~/AgentTaskHub/archive/ for 365 days | None at rest (local SQLite) | Single-user machine; DB file permissions |
| File System Path Artifacts | MEDIUM | SQLite artifacts.path | Same as parent plan | None | Path whitelist bounds; audit log for access |
| Audit Log (Security Events) | HIGH | SQLite audit_log table; ~/AgentTaskHub/audit/ monthly archives | 365 days; user-configurable (audit_retention_days) | None (local) | Immutable append-only; not deletable by agents |
| Agent Execution Logs | LOW | SQLite steps.result_json, steps.error | Plan lifetime | None | Read-only after plan completion |

### Data Classification Standards

| Level | Label | Definition | Example | Handling Requirements |
|------|------|------|------|----------|
| HIGH | Sensitive | Secrets, audit trails | API key, audit log entries | Never log; never send to LLM; audit all access; 365-day archival |
| MEDIUM | Internal | User data, task context | Task descriptions, file paths, plan JSON | Store in local SQLite only; never upload to cloud; archive after 7 days |
| LOW | Operational | Logs, metrics, cache | Step summaries, event payloads | Store in SQLite; auto-delete with plan; no archival needed |
| PUBLIC | Non-sensitive | Documentation, README, config templates | N/A | No restrictions |

## 3. Authentication & Authorization

### 3.1 Authentication Flow

```mermaid
sequenceDiagram
    participant User as Windows Desktop User
    participant App as AgentTaskHub Hub
    participant FS as Windows Filesystem

    User->>App: Launch hub.exe or open localhost:8710
    App->>FS: Check file permissions on ~/.agenttaskhub/
    App-->>User: V1: No auth (single-user localhost)
    Note over User,App: V2 (planned): Windows Hello / OS-level auth integration
```

### 3.2 Authorization Model

| Role | Permissions | Inheritance | Max Session Duration |
|------|------|--------------|------|
| User (V1 default) | Submit tasks, review plans, confirm/cancel execution, view history | -- | Unlimited (local process lifetime) |
| Agent (file) | Read/Write within allowed_paths only; delete with confirm | Inherits User's filesystem permissions filtered through constraints | Step timeout (120s) |
| Agent (shell) | Execute approved commands in workdir; no CRITICAL commands | Same as above | Step timeout (120s) |
| Agent (others) | Per-agent constraints as defined in YAML templates | Same as above | Step timeout (120s) |

### 3.3 Session Management

- **Session Storage**: In-memory (EventBus ring buffer, PlanHandle dict)
- **Session Timeout**: None (persistent until process exits)
- **Concurrent Session Policy**: Multiple plans OK (up to max_concurrent_plans=2); one Hub process only (SQLite file lock)
- **Force Logout Mechanism**: Process kill; cancel command; CLI `hub cancel <plan_id>`

## 4. Compliance Requirements

### 4.1 Applicable Regulations

| Regulation | Scope | Key Requirements | Compliance Owner | Audit Frequency |
|------|----------|----------|------------|----------|
| N/A (Personal Desktop) | Single-user local software | No personal data collected; no network transmission of user data beyond LLM API | Developer | Self-audit |
| LLM API ToS (DeepSeek) | API usage compliance | No abuse; rate limits respected; API key secured | User | Per usage |

### 4.2 GDPR Checklist

| Article | Requirement | Implementation Status | Evidence |
|------|------|----------|------|
| Data Minimization | Only send necessary data to LLM API | IMPLEMENTED: context summarization before LLM call; no full file contents injected unless needed | Config: max_context_tokens, >8KB compression |
| Informed Consent | User aware of data sent to LLM | IMPLEMENTED: Plan display shows what data each step accesses; user confirms before execution | Plan review step in SOP-001 |
| Data Portability | Export plan history and artifacts | PARTIAL: Plans stored as JSON; artifacts linked in SQLite; export tool not yet built | SQLite dump; artifact file paths |
| Right to Erasure | Delete plans and associated data | IMPLEMENTED: hub cancel + hub delete clears DB entries and archives | DELETE /api/plans/{id} |
| Data Protection Officer | N/A (personal software) | N/A | N/A |
| Breach Notification | N/A (no user data collection) | NOT APPLICABLE | N/A |

### 4.3 CCPA Checklist

| Article | Requirement | Implementation Status | Evidence |
|------|------|----------|------|
| Right to Know | What data is collected | TRANSPARENT: All data stored in local SQLite and filesystem; user can inspect | `hub status` + SQLite browser |
| Right to Delete | Delete stored data | IMPLEMENTED: Database and archive deletion | `hub delete <plan_id>` |
| Opt-Out | N/A (no data selling) | NOT APPLICABLE | -- |
| Non-Discrimination | N/A (no user tiers) | NOT APPLICABLE | -- |

### 4.4 ISO 27001 Checklist

| Control Domain | Requirement | Implementation Status | Evidence |
|--------|------|----------|------|
| A.5 Information Security Policy | Security documented and approved | IMPLEMENTED: This document + AgentTaskHub-重新设计.md sections 6 (Security) | Design doc |
| A.6 Information Security Organization | Roles defined | IMPLEMENTED: Single user = sole responsibility | User manual |
| A.8 Asset Management | Identify data assets | IMPLEMENTED: Data Classification table (section 2 above) | This document |
| A.9 Access Control | Access control policy | IMPLEMENTED: Path whitelists; agent constraints; CommandGuard | config.py SecurityConfig |
| A.12 Operations Security | Operational procedures | IMPLEMENTED: SOP-001 through SOP-003 in agent-rules.md | Design doc |
| A.14 System Acquisition & Development | Security in SDLC | IMPLEMENTED: CommandGuard tests; security scan in CI; quality gates | Test suite |
| A.16 Incident Management | Incident response | IMPLEMENTED: Crash recovery + audit log; manual incident response | Design doc section 8.3 |
| A.18 Compliance | Regulatory compliance | PARTIAL: GDPR/CCPA checklist above; no formal certification needed for personal software | This document |

## 5. Secret Management

| Secret Type | Storage Method | Rotation Period | Rotation Method | Backup Strategy |
|----------|----------|----------|----------|----------|
| LLM API Key (AGENTHUB_LLM_API_KEY) | `.env` file or environment variable | On key compromise | Update .env or env var; `hub reload-config` | Not backed up (regeneratable from provider console) |
| Webhook URLs | `~/.agenttaskhub/config.yaml` (optional) | On URL change | Edit YAML; `hub reload-config` | In backup of config.yaml |
| SQLite DB (hub.db) | `~/AgentTaskHub/hub.db` | N/A | N/A | Manual file copy; create_backup tool |

### Key Management Tools

| Tool | Purpose | Integration | Access Control |
|------|------|----------|----------|
| python-dotenv (.env file) | Load API keys at startup | `AppConfig.from_env()` in config.py | File system permissions (Windows user directory) |
| Environment Variables | Override .env values | `os.getenv("AGENTHUB_LLM_API_KEY")` checked first | Windows user env |

### Key Leak Response

1. **Detection**: User notices unexpected API charges OR .env accidentally committed to git
2. **Isolation**: Immediately revoke API key from DeepSeek console; delete .env file; `git reset` if committed
3. **Rotation**: Generate new API key; update .env; run `hub reload-config`
4. **Audit**: Check audit_log for unauthorized plans during compromise window; check LLM API usage dashboard
5. **Remediation**: Add .env to .gitignore if missing; run `git filter-branch` if key was committed to history

## 6. Incident Response Process

```mermaid
graph LR
    A[Detection: Crash / Unexpected behavior / API key leak] --> B[Containment: Stop hub; revoke keys]
    B --> C[Eradication: Fix root cause; patch code]
    C --> D[Recovery: Resume plans from SQLite; restore data]
    D --> E[Post-Mortem: Document in audit log; update tests]
```

### Phase Details

| Phase | Activity | SLA | Owner | Output |
|------|------|-----|--------|--------|
| **Detection** | Monitor crash logs, API usage spikes, unexpected plan results | Immediate | User / Developer | Issue report |
| **Containment** | Stop Hub process; revoke API key if leaked; disconnect network if needed | < 1 hour | User | Stopped process; revoked key |
| **Eradication** | Identify root cause in code; fix and test; update CommandGuard patterns if injection found | < 24 hours | Developer | Code patch + tests |
| **Recovery** | Resume interrupted plans from SQLite; verify data integrity; run integrity check | < 1 hour | Hub (auto) + User | plan.resumed event; integrity check pass |
| **Post-Mortem** | Document incident in audit log; add test case to prevent recurrence; update security docs | < 72 hours | Developer | Audit log entry; new test case |

### Incident Severity Definitions

| Severity | Description | Example | Notification Scope | Escalation Requirement |
|------|------|------|----------|----------|
| SEV-1 | API key compromised; unauthorized LLM usage; data exfiltration | .env committed to public repo with valid API key | User + Provider | Immediate key revocation; provider notification |
| SEV-2 | CRITICAL security bypass; CommandGuard failure; system file deletion | rm -rf executed without auto-deny | User + Developer | Immediate hotfix; CommandGuard pattern update |
| SEV-3 | HIGH risk operation executed without confirmation dialog | Delete files without user prompt | User | Bug report; fix in next release |
| SEV-4 | MEDIUM/LOW risk logging issue; minor constraint bypass | File read outside whitelist (non-sensitive) | User | Fix in next release |

## 7. Dependency Scanning

| Tier | Scan Tool | Frequency | Automated | Block Strategy |
|------|----------|------|--------|----------|
| Code Dependencies | pip-audit | Monthly + on dependency change | Yes (CI) | Block if CRITICAL CVE in dependency |
| Container Images | N/A (no containers) | -- | -- | -- |
| Infrastructure | N/A (local only) | -- | -- | -- |
| SAST | bandit (planned) | Pre-commit | Yes (planned) | Block on HIGH+ severity |
| DAST | Manual testing | Per release | No | -- |

### CVE Response Strategy

- **Critical**: Immediate update; test full pipeline; hotfix release
- **High**: Update within 1 week; test; release with next version
- **Medium**: Schedule for next release cycle; monitor for exploit availability
- **Low**: Document in release notes; update in next scheduled dependency refresh

<!-- AI-NATIVE:START -->
## 8. AI Agent Security

### 8.1 Agent Permission Tiers

| Tier | Name | Permission Scope | Human Confirmation Needed | Example Agent |
|------|------|----------|--------------|------------|
| L0 | Read-Only | Read files, list directories, get info, navigate (read-only), window list, get CPU/memory | Never | thinker, file (read ops only) |
| L1 | Write (Safe) | L0 + write files (within whitelist), copy files, generate thumbnails, OCR, index | Never | file (write/copy ops) |
| L2 | Execute (Safe) | L1 + run signed executables, launch approved apps, run Python code, send webhooks | For delete, move_outside_allowed, network_outbound | shell, app, webhook |
| L3 | Execute (Dangerous) | L2 + delete files, send keys to windows, navigate to localhost, run unsigned scripts | Always (30s timeout) | file (delete), app (send_keys), browser (localhost) |
| L4 | CRITICAL | System directory operations, disk format, registry modification, rm -rf equivalent | AUTO-DENIED (no human can override) | None (blocked at CommandGuard level) |

### 8.2 Agent Audit Log

```sql
CREATE TABLE audit_log (
    id              TEXT PRIMARY KEY,
    plan_id         TEXT NOT NULL,
    step_id         TEXT,
    event_type      TEXT NOT NULL,   -- plan_rejected | step_blocked | confirm_granted | confirm_denied | command_rejected
    detail          TEXT NOT NULL,   -- Human-readable description
    context         TEXT,            -- JSON: intercepted command, path, timestamp, etc.
    user_action     TEXT,            -- confirm | deny | timeout | auto-deny
    created_at      INTEGER NOT NULL
);

CREATE INDEX idx_audit_plan ON audit_log(plan_id);
CREATE INDEX idx_audit_type ON audit_log(event_type);
CREATE INDEX idx_audit_time ON audit_log(created_at);
```

### 8.3 Command Injection Prevention Rules

| Rule ID | Description | Detection Pattern | Action | Priority |
|---------|------|----------|------|--------|
| INJ-001 | Linux force recursive delete | `rm\s+-rf` | REJECT (CRITICAL) | P0 |
| INJ-002 | Windows force recursive delete | `del\s+/[fF].*/[sS]` | REJECT (CRITICAL) | P0 |
| INJ-003 | Disk format | `format\s` | REJECT (CRITICAL) | P0 |
| INJ-004 | Disk partition tool | `diskpart` | REJECT (CRITICAL) | P0 |
| INJ-005 | Write to device files | `>\s*/dev/` | REJECT (CRITICAL) | P0 |
| INJ-006 | Create filesystem | `mkfs\.` | REJECT (CRITICAL) | P0 |
| INJ-007 | Direct disk I/O | `dd\s+if=` | REJECT (CRITICAL) | P0 |
| INJ-008 | Dangerous permission grant (Linux) | `chmod\s+777` | REJECT (HIGH) | P1 |
| INJ-009 | Windows full access grant | `icacls.*\/grant.*F` | REJECT (HIGH) | P1 |
| INJ-010 | Directory removal (rmdir) | `rd\s|rmdir\s` | WARN (HIGH, requires confirm) | P1 |
| INJ-011 | Suspicious redirect/pipe bypass | `&{2,}|\|{2,}|;\s*` | REJECT (HIGH) | P1 |

### 8.4 Agent Operation Whitelist / Blacklist

**Whitelist**:

| Operation | Agent Tier Required | Rate Limit | Daily Quota | Notes |
|------|---------------|----------|--------|------|
| search_files, list_directory, read_file | L0 | None | Unlimited | Read-only; no risk |
| write_file, copy_file | L1 | None | Unlimited | Path whitelist enforced |
| run_command (signed exe) | L2 | Max 1 per 5s | 200 | CommandGuard check per call |
| run_python | L2 | Max 1 per 2s | 100 | Code injection check per call |
| send_webhook | L2 | Max 1 per 10s | 50 | URL validation; no internal IP |
| launch_app | L2 | Max 1 per 3s | 50 | regedit/taskmgr/mmc blocked |
| delete_file | L3 | Max 1 per 5s | 20 | User confirmation required |
| send_keys | L3 | Max 1 per 5s | 20 | Ctrl+Alt+Del blocked |

**Blacklist**:

| Operation | Reason | Detection Method | Violation Handling |
|------|------|----------|----------|
| Remove directory: C:\Windows\*, C:\Program Files\* | System directory protection | Path whitelist reverse match | Auto-deny + audit log + step FAILED |
| Execute: rm -rf, format, diskpart, del /f /s | Destructive commands | CommandGuard regex | Auto-deny + audit log + user notified |
| Navigate: file:///* | Local file read via browser | URL scheme check | Auto-deny + audit log |
| Launch: regedit.exe, taskmgr.exe, mmc.exe | System admin tools | Process name blacklist | Auto-deny + audit log |

### 8.5 Agent Security Sandbox

| Config Item | Value |
|--------|-----|
| Network Isolation | Web UI bound to 127.0.0.1 only; browser agent blocked from localhost management ports; webhook blocked from internal IP ranges |
| Filesystem Restrictions | Path whitelist per agent + global forbidden_paths; max write size 500MB; Recycle Bin operations allowed without confirmation |
| Process Isolation | All agents run in same asyncio event loop (not separate processes); no subprocess for agents (tools may spawn subprocesses which go through CommandGuard) |
| Resource Limit (CPU) | No explicit CPU limit; step timeout (120s) provides natural cap |
| Resource Limit (Memory) | max_context_tokens=32000 caps per-call memory; SQLite WAL shared cache |
| Timeout | step_timeout=120s; tool_timeout=90s; plan_timeout=600s; semantic_verify_timeout=15s; confirm_timeout=30s |
<!-- AI-NATIVE:END -->
