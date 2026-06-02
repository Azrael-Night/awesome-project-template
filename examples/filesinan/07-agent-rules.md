---
template_version: 1.0.0
required: false
depends_on: ["03-architecture", "06-ai-spec"]
ai_native_fields: 6
estimated_minutes: 30
---

> **Example**: This is a filled example for the [FileSiNan / AgentTaskHub](../../../FileSiNan/) project.

# FileSiNan / AgentTaskHub -- Agent Rules & Tool Definitions

## 1. Agent Role Definitions

| Attribute | file | shell | browser | app | thinker | webhook |
|------|--------|--------|--------|--------|--------|--------|
| **Icon** | 📁 | 💻 | 🌐 | 🖥️ | 🧠 | 🔗 |
| **Responsibility** | File & directory operations: search, read, write, move, copy, delete, metadata, listing | System commands & scripts: cmd, powershell, python -c, exe launch | Web page interaction: navigate, screenshot, click, fill form, extract text | Desktop app operation: launch, window list, switch, send keys | Pure reasoning: summarize, analyze, judge, text processing (no tools) | HTTP callout: webhook POST to wechat, dingtalk, or generic URL |
| **Tool Set** | search_files, read_file, write_file, move_file, copy_file, delete_file, get_file_info, list_directory | run_command, run_python, get_process_info | navigate, screenshot, extract_text, extract_links, click_element, fill_form | launch_app, get_window_list, send_keys, close_window | None (pure LLM) | send_webhook, wechat_work_notify, dingtalk_notify |
| **Model** | DeepSeek-V4 (Standard) | DeepSeek-V4 (Standard) | DeepSeek-V4 (Standard) | DeepSeek-V4 (Standard) | DeepSeek-V4-Pro | No LLM (direct HTTP) |
| **Max Concurrency** | 3 | 2 | 1 | 1 | 1 | Unlimited |
| **Timeout** | 120s (step) / 90s (tool) | 120s (step) / 90s (tool) | 120s (step) / 90s (tool) | 120s (step) / 90s (tool) | 120s (step) | 30s (HTTP timeout) |

### file Agent Detail

- **System Prompt Summary**: "You are a file management expert responsible for local filesystem operations. Confirm paths before each operation. Provide explicit completion confirmation after operations."
- **Input Schema**: `{action: string, params: {path/dir/source/dest/pattern/content/...}}`
- **Output Schema**: `{status: "ok"|"fail", summary: string, data: any, artifacts: [{type: "file", path: string, size_bytes: int}]}`
- **Context Window Requirement**: 32,000 tokens (standard)
- **Sub-Agents Callable**: None (file-only)
- **Forbidden Operations**: Delete without confirm, any operation on C:/Windows/, C:/Program Files/, files > 500MB write

### shell Agent Detail

- **System Prompt Summary**: "You are a system command expert. Execute commands safely. Always verify the command before execution. Never execute destructive commands without explicit user approval."
- **Input Schema**: `{action: string, params: {command: string, workdir?: string, timeout?: int}}`
- **Output Schema**: `{status: "ok"|"fail", summary: string, data: {stdout: string, stderr: string, exit_code: int}, artifacts: []}`
- **Context Window Requirement**: 32,000 tokens (standard)
- **Sub-Agents Callable**: None (shell-only)
- **Forbidden Operations**: rm -rf, del /f /s, format, diskpart, dd if=, chmod 777, icacls grant F, writing to /dev/

### browser Agent Detail

- **System Prompt Summary**: "You are a web interaction expert. Navigate pages, extract information, take screenshots, and fill forms. Never record password inputs. Never access localhost management ports."
- **Input Schema**: `{action: string, params: {url: string, selector?: string, fields?: object, ...}}`
- **Output Schema**: `{status: "ok"|"fail", summary: string, data: {text/links/screenshot_path}, artifacts: [{type: "screenshot", path: string}]}`
- **Context Window Requirement**: 32,000 tokens (standard)
- **Sub-Agents Callable**: None (browser-only)
- **Forbidden Operations**: file:// protocol, localhost/127.0.0.1 high ports, password field recording

### app Agent Detail

- **System Prompt Summary**: "You are a desktop app operation expert. Launch applications, manage windows, and send shortcuts. Never operate Task Manager or Registry Editor."
- **Input Schema**: `{action: string, params: {name/path: string, args?: [string], keys?: string, title_contains?: string}}`
- **Output Schema**: `{status: "ok"|"fail", summary: string, data: {window_list?: [{title, class_name}], ...}, artifacts: []}`
- **Context Window Requirement**: 32,000 tokens (standard)
- **Sub-Agents Callable**: None (app-only)
- **Forbidden Operations**: Ctrl+Alt+Del, Win+R, Win+X; launching regedit, taskmgr, mmc

### thinker Agent Detail

- **System Prompt Summary**: "You are a pure reasoning agent. Analyze, summarize, judge, and process text. You have no tools -- think carefully and output structured analysis."
- **Input Schema**: `{action: string, params: {question/context/text: string}}`
- **Output Schema**: `{status: "ok"|"fail", summary: string, data: {analysis: string, conclusion: string}, artifacts: []}`
- **Context Window Requirement**: 32,000 tokens (standard; effectively larger due to no tool schema overhead)
- **Sub-Agents Callable**: None (thinker-only)
- **Forbidden Operations**: Any system operation (no tools available)

### webhook Agent Detail

- **System Prompt Summary**: N/A -- No LLM, direct HTTP callout
- **Input Schema**: `{action: string, params: {url: string, data: object, method: string}}`
- **Output Schema**: `{status: "ok"|"fail", summary: string, data: {http_status: int, response_body: string}}`
- **Context Window Requirement**: 0 (no LLM)
- **Sub-Agents Callable**: None
- **Forbidden Operations**: POST to internal network IPs (192.168.x.x, 10.x.x.x, 172.16-31.x.x)

## 2. Tool Definitions

### Tool 1: search_files

| Attribute | Value |
|------|-----|
| **Description** | Search files and directories with glob/wildcard/substring matching, time range, and size filtering |
| **Security Level** | LOW |
| **Timeout** | 60s |
| **Retry** | 1 retry on timeout |

**Parameters**:

| Parameter | Type | Required | Description | Example |
|------|------|------|------|------|
| directory | string | Yes | Search root directory path | "C:/Users/10254/Downloads" |
| pattern | string | No | Name pattern (glob or substring) | "*.pdf" |
| recursive | boolean | No | Recursive into subdirectories | true |
| days_old | integer | No | Only files from last N days | 3 |
| min_size_mb | number | No | Minimum file size filter | 0.1 |

**Returns**: `{status: "ok"|"fail", files: [{name, path, size_bytes, size_display, modified, type}], found: int, scanned: int, elapsed_sec: float}`

### Tool 2: read_file

| Attribute | Value |
|------|-----|
| **Description** | Read file contents with UTF-8 encoding |
| **Security Level** | LOW |
| **Timeout** | 30s |
| **Retry** | 1 retry |

**Parameters**:

| Parameter | Type | Required | Description | Example |
|------|------|------|------|------|
| path | string | Yes | File path to read | "C:/Users/10254/Documents/notes.txt" |
| max_lines | integer | No | Maximum lines to return | 500 |

**Returns**: `{status: "ok"|"fail", content: string, lines: int, file_size_display: string}`

### Tool 3: write_file

| Attribute | Value |
|------|-----|
| **Description** | Write content to a file, creating or overwriting |
| **Security Level** | MEDIUM (path whitelist check) |
| **Timeout** | 30s |
| **Retry** | 1 retry |

**Parameters**:

| Parameter | Type | Required | Description | Example |
|------|------|------|------|------|
| path | string | Yes | Target file path | "C:/Users/10254/Documents/output.md" |
| content | string | Yes | Content to write | "# Report\n..." |

**Returns**: `{status: "ok"|"fail", path: string, size_display: string, bytes_written: int}`

### Tool 4: run_command

| Attribute | Value |
|------|-----|
| **Description** | Execute a system command via PowerShell. All commands pass through CommandGuard injection detection. |
| **Security Level** | HIGH (always checked by CommandGuard) |
| **Timeout** | 60s |
| **Retry** | 0 (dangerous to auto-retry) |

**Parameters**:

| Parameter | Type | Required | Description | Example |
|------|------|------|------|------|
| command | string | Yes | Command to execute | "python compress.py --input file.pdf" |
| workdir | string | No | Working directory | "C:/Users/10254/scripts" |
| timeout | integer | No | Command timeout seconds | 30 |

**Returns**: `{status: "ok"|"fail", stdout: string, stderr: string, exit_code: int}`

### Tool 5: navigate

| Attribute | Value |
|------|-----|
| **Description** | Navigate browser to URL and return page content |
| **Security Level** | MEDIUM (URL validation: no file://, localhost check) |
| **Timeout** | 30s |
| **Retry** | 1 retry on timeout |

**Parameters**:

| Parameter | Type | Required | Description | Example |
|------|------|------|------|------|
| url | string | Yes | URL to navigate to | "https://example.com" |

**Returns**: `{status: "ok"|"fail", title: string, text_content: string, links: [{text, href}]}`

### Tool 6: launch_app

| Attribute | Value |
|------|-----|
| **Description** | Launch a Windows desktop application by name or .exe path |
| **Security Level** | MEDIUM (regedit/taskmgr/mmc blocked) |
| **Timeout** | 15s |
| **Retry** | 1 retry |

**Parameters**:

| Parameter | Type | Required | Description | Example |
|------|------|------|------|------|
| name | string | Yes | App name or .exe path | "notepad.exe" or "C:/Program Files/App/app.exe" |
| args | [string] | No | Command line arguments | ["file.txt"] |

**Returns**: `{status: "ok"|"fail", pid: int, window_title: string}`

### Tool 7: send_webhook

| Attribute | Value |
|------|-----|
| **Description** | Send generic HTTP POST webhook |
| **Security Level** | MEDIUM (no internal IP POST) |
| **Timeout** | 15s |
| **Retry** | 1 retry |

**Parameters**:

| Parameter | Type | Required | Description | Example |
|------|------|------|------|------|
| url | string | Yes | Webhook URL | "https://hooks.example.com/webhook" |
| data | object | No | JSON payload | {"text": "Task completed"} |
| method | string | No | HTTP method | "POST" |

**Returns**: `{status: "ok"|"fail", http_status: int, response_body: string}`

### Tool 8: delete_file

| Attribute | Value |
|------|-----|
| **Description** | Delete a file or directory. HIGH risk -- requires user confirmation unless path is in Recycle Bin. |
| **Security Level** | HIGH (CRITICAL for system paths) |
| **Timeout** | 30s |
| **Retry** | 0 (dangerous to retry) |

**Parameters**:

| Parameter | Type | Required | Description | Example |
|------|------|------|------|------|
| path | string | Yes | Path to delete | "C:/Users/10254/Downloads/temp.txt" |
| force | boolean | No | Skip confirmation (only for Recycle Bin paths) | false |

**Returns**: `{status: "ok"|"fail", path: string, summary: string}`

## 3. Standard Operating Procedure (SOP)

### 3.1 SOP-001: Natural Language Task to Completed Plan

**Trigger**: User inputs a task via CLI (`hub "task description"`) or Web UI.

**Flow**:

1. **Parse & Preprocess**: Inject system context (username, disk structure, common paths, current time) into user input
   - Responsible Agent: Planner
   - Expected Output: Augmented prompt ready for LLM
   - Verification: Contains user input + system context fields

2. **Generate Plan JSON**: Send to DeepSeek-V4-Pro with strict JSON Schema directive
   - Responsible Agent: Planner -> LLM
   - Expected Output: Valid JSON Plan with goal + steps array
   - Verification: JSON Schema validation (valid JSON, no cycles, valid agent types, valid param refs)

3. **Display Plan for Review**: Render Plan in Rich (CLI) or React (Web); highlight HIGH/CRITICAL risk steps in red
   - Responsible Agent: CLI renderer / Web UI
   - Expected Output: Formatted plan output with per-step risk badges
   - Verification: User visually confirms all steps are correct

4. **Execute Round by Round**: Executor scans dependency graph each round, runs all READY steps concurrently
   - Responsible Agent: Executor -> AgentRunner -> Verifier
   - Expected Output: Each step transitions through READY -> RUNNING -> VERIFYING -> DONE
   - Verification: Every step passes Verifier (L1 structural + L2 artifact + optional L3 semantic)

5. **Aggregate & Report**: Collect all step results, generate final summary, emit plan.done event
   - Responsible Agent: Executor -> EventBus
   - Expected Output: plan.done event with final snapshot, elapsed_ms, step summaries
   - Verification: All steps status is DONE or SKIPPED; artifacts are accessible

**Exception Handling**: On step failure, follow the step's `on_error` strategy (abort/skip/retry/replan/ask). On plan timeout, mark as ABORTED. On crash, resume from last completed step on next startup.

### 3.2 SOP-002: Crash Recovery & Plan Resume

**Trigger**: Hub process restart detects `plans` with `status=running` in SQLite.

**Flow**:

1. **Detect Stale Plans**: Query `SELECT * FROM plans WHERE status='running'` on startup
   - Responsible Agent: Database.initialize() -> Orchestrator
   - Expected Output: List of running plans with last_heartbeat
   - Verification: Check heartbeat is older than 30s (confirm crash, not still running)

2. **Identify Resume Point**: Load Plan JSON + all steps; find last DONE/FAILED/SKIPPED step
   - Responsible Agent: Executor._resume()
   - Expected Output: Next PENDING/READY step ID to resume from
   - Verification: All steps up to resume point have terminal status

3. **Prompt User**: Show interrupted plan details; ask to resume or discard
   - Responsible Agent: CLI / Web UI
   - Expected Output: User decision (Y/n/discard)
   - Verification: User pressed Y to confirm resume

4. **Resume Execution**: Re-initialize EventBus, broadcast plan.resumed, Executor continues from breakpoint
   - Responsible Agent: Executor (resume mode)
   - Expected Output: Continued Round scheduling from breakpoint
   - Verification: Duplicate execution protection (check step status before running)

**Exception Handling**: If plan interrupted > 24h, auto-mark ABORTED. If SQLite is corrupt, restore from backup.

### 3.3 SOP-003: High-Risk Step Execution with Confirmation

**Trigger**: Executor encounters a step annotated with `risk_level: HIGH` or `CRITICAL`.

**Flow**:

1. **Risk Classification**: Classify step risk via CommandGuard before execution
   - Responsible Agent: CommandGuard.validate() before AgentRunner.run()
   - Expected Output: RiskLevel enum (LOW/MEDIUM/HIGH/CRITICAL) with reason
   - Verification: Risk classification matches the operation type matrix (section 6.4 in design doc)

2. **CRITICAL Check**: If CRITICAL, auto-deny with audit log; emit step.failed with security rejection reason
   - Responsible Agent: CommandGuard -> Executor -> EventBus
   - Expected Output: Step marked FAILED with reason "Security: CRITICAL operation auto-denied"
   - Verification: Audit log entry created; user notified via EventBus

3. **HIGH Confirmation Prompt**: If HIGH, emit step.blocked event; CLI/Web shows confirmation dialog with 30s timeout
   - Responsible Agent: Executor -> EventBus -> CLI/Web UI
   - Expected Output: Confirmation dialog displayed; user has 30s to respond
   - Verification: Timer active; timeout auto-rejects

4. **User Decision**: User confirms (step runs) or denies (step marked BLOCKED -> skipped)
   - Responsible Agent: UI -> Executor
   - Expected Output: Step proceeds or is skipped; audit log records user_action
   - Verification: Confirm/deny recorded in audit_log.user_action

**Exception Handling**: 30s timeout = auto-deny. User can configure `confirm_timeout` in config.yaml.

## 4. Escalation Path

```mermaid
graph TD
    A[AgentRunner L1 - Auto Execution] -->|FAILED + on_error=ask| B[Verifier L2 - Blocked/Suspicious]
    B -->|Needs human judgment| C[User L3 - Manual Decision]
    C -->|User confirms| D[Continue execution]
    C -->|User denies/skips| E[Step marked SKIPPED]
    C -->|User replans| F[Local replanning triggered]
```

### Escalation Rules

| Tier | Role | Decision Authority | Response SLA | Max Risk Handled |
|------|------|----------|----------|---------------------|
| L1 | AgentRunner + Executor | Auto-execute LOW/MEDIUM risk steps; auto-retry on transient errors | < 120s per step | MEDIUM |
| L2 | Verifier | Flag SUSPICIOUS results; trigger BLOCKED for user input required | < 15s (semantic verify timeout) | HIGH |
| L3 | User (Human) | Final decision on HIGH/CRITICAL operations, ambiguous verification, replan triggers | User-paced (30s confirmation timeout) | CRITICAL |

### Escalation Condition Checklist

| Condition ID | Condition Description | Escalate To | Example Scenario |
|---------|----------|------------|----------|
| ESC-001 | Step failed with on_error=ask | User L3 | "文件已存在，是否覆盖?" (File exists, overwrite?) |
| ESC-002 | Semantic verification returned SUSPICIOUS | User L3 | Agent claims "所有PDF已移动" but file count mismatch |
| ESC-003 | HIGH risk operation detected | User L3 | Delete 50 files from Documents |
| ESC-004 | CRITICAL operation detected | Auto-BLOCK (no escalation, direct deny) | Attempted rm -rf on C:/ |

## 5. Permission Matrix

| Agent | Read Code/FS | Write Files | Execute Commands | Network Calls | Call Sub-Agents | Delete Resources | Modify Config |
|-------|----------|----------|----------|----------|-------------|----------|----------|
| file | Yes (whitelist paths only) | Yes (whitelist paths only) | No | No | No | With Confirm | No |
| shell | Yes (workdir only) | Yes (workdir only) | Yes (CommandGuard filtered) | No | No | With Confirm | No |
| browser | Read (web only) | No | No | Yes (HTTP/HTTPS, no file://, no localhost) | No | No | No |
| app | Read (window list) | No | No | No | No | No | No |
| thinker | No (text input only) | No | No | No | No | No | No |
| webhook | No | No | No | Yes (HTTP POST to approved URLs) | No | No | No |

### Permission Boundary Notes

| Permission | Description | Granting Principle |
|------|------|----------|
| Read Code/FS | Read filesystem within allowed_paths | Default yes for file/shell agents; whitelist-bounded |
| Write Files | Create or modify files within allowed_paths | Path whitelist check on every write; max 500MB |
| Execute Commands | Run shell commands or python scripts | CommandGuard pattern check on every command; signed executables only |
| Network Calls | Make HTTP/HTTPS requests | Browser/webhook agents only; no internal IP; no file:// protocol |
| Call Sub-Agents | Delegate to another Agent type | Current version: no cross-agent calls (each step uses one agent) |
| Delete Resources | Remove files or directories | Requires user confirmation (HIGH risk); CRITICAL paths auto-denied |
| Modify Config | Change system or AgentTaskHub configuration | No Agent can modify config; user-only via config.yaml |

<!-- AI-NATIVE:START -->
## 6. AI-Native Extensions

### 6.1 Skill Registration Format

```yaml
skills:
  - name: "multi-agent-workflow"
    version: "1.0.0"
    description: "Auto-orchestrate complex tasks by decomposing, dispatching parallel sub-agents, and integrating results"
    triggers:
      - "parallel agents"
      - "multi-module work"
      - "tasks with 'and'"
    agent_binding: "orchestrator"
    tools_required:
      - "get_registry"
      - "TOOL_SCHEMAS"
    permissions:
      - "read_code"
      - "write_file"
    input_schema:
      type: object
      properties:
        task_description:
          type: string
          description: "Description of the complex multi-agent task to orchestrate"
        modules:
          type: array
          items:
            type: string
          description: "List of modules/files to be modified"
      required:
        - "task_description"

  - name: "systematic-debugging"
    version: "1.0.0"
    description: "Systematic debugging process: reproduce, isolate, hypothesize, fix, verify"
    triggers:
      - "bug"
      - "test failure"
      - "unexpected behavior"
    agent_binding: "thinker"
    tools_required:
      - "search_files"
      - "read_file"
    permissions:
      - "read_code"
    input_schema:
      type: object
      properties:
        bug_description:
          type: string
          description: "Description of the bug or unexpected behavior"
        error_log:
          type: string
          description: "Relevant error logs or stack traces"
      required:
        - "bug_description"

  - name: "brainstorming"
    version: "1.0.0"
    description: "Explore user intent, requirements and design before implementation"
    triggers:
      - "creative work"
      - "creating features"
      - "building components"
      - "adding functionality"
    agent_binding: "thinker"
    tools_required:
      - "search_files"
      - "read_file"
    permissions:
      - "read_code"
    input_schema:
      type: object
      properties:
        feature_idea:
          type: string
          description: "The feature or component idea to brainstorm"
        constraints:
          type: array
          items:
            type: string
          description: "Design constraints to consider"
      required:
        - "feature_idea"
```

### 6.2 Agent Handoff Protocol

```json
{
  "handoff_protocol": "EventBus event emission + dependency injection",
  "message_format": {
    "handoff_id": "UUID v4",
    "from_agent": "file-agent",
    "to_agent": "shell-agent",
    "task": {
      "type": "compress_pdf",
      "payload": {"files": ["C:/Users/10254/Downloads/doc1.pdf", "..."]},
      "priority": "normal"
    },
    "context": {
      "session_id": "plan_abc123",
      "history_summary": "Step 'classify' completed: 3 large PDFs need compression",
      "artifacts": [{"id": "art_001", "type": "file", "path": "C:/Users/10254/Downloads/doc1.pdf"}]
    },
    "expectations": {
      "deadline": "120s step timeout",
      "output_format": "{status: ok|fail, summary: str, artifacts: [{type: file, path: compressed.pdf}]}",
      "callback_agent": "executor (via EventBus step.completed)"
    }
  }
}
```

### 6.3 Multi-Agent Collaboration Topology

```mermaid
graph TD
    O[Orchestrator / Hub Core] -->|generate plan| P[Planner thinkAgent]
    O -->|round dispatch step 1| A1[file Agent]
    O -->|round dispatch step 2| A2[shell Agent]
    O -->|round dispatch step 3| A3[browser Agent]
    O -->|verify result| V[Verifier]
    A1 -->|depends_on output| A2
    A2 -->|depends_on output| A3
    A1 -->|step.completed event| O
    A2 -->|step.completed event| O
    A3 -->|step.completed event| O
    V -->|verify verdict| O
    O -->|all events + snapshot| EB[EventBus]
    EB -->|in-process subscription| CLI[CLI Rich Renderer]
    EB -->|WebSocket push| Web[Web UI React Dashboard]
```
<!-- AI-NATIVE:END -->
