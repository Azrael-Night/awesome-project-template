---
template_version: 1.0.0
required: false
depends_on: ["03-architecture"]
ai_native_fields: 8
estimated_minutes: 30
---

> **Example**: This is a filled example for the [FileSiNan / AgentTaskHub](../../../FileSiNan/) project.

# FileSiNan / AgentTaskHub -- AI Model & Strategy Specification

## 1. LLM Selection Matrix

| Model | Purpose | Temperature | Max Tokens | Cost per 1K Tokens | Provider | Latency Target |
|------|------|-------------|------------|-------------------|--------|----------|
| DeepSeek-V4-Pro | Complex reasoning: Plan generation, semantic verification, thinker agent | 0.1 | 8192 | ~$0.0028 input / ~$0.0112 output | DeepSeek (api.deepseek.com/v1) | < 5s |
| DeepSeek-V4 (Standard) | General agent execution: file, shell, browser, app operations | 0.1 | 8192 | ~$0.0014 input / ~$0.0056 output | DeepSeek (api.deepseek.com/v1) | < 3s |
| DeepSeek-V4-Lite | Simple I/O verification, low-complexity step execution | 0.1 | 4096 | ~$0.0003 input / ~$0.0012 output | DeepSeek (api.deepseek.com/v1) | < 1s |
| Tencent Hunyuan Hy3 | Fallback for Plan generation when DeepSeek unavailable | 0.1 | 8192 | ~$0.002 input / ~$0.008 output | Tencent Cloud (hunyuan.tencentcloudapi.com) | < 8s |
| No LLM (Direct Tool) | Deterministic operations: search_files, list_directory, read_file, move, copy | 0 | 0 | $0.00 | Local (Python function) | < 500ms |

### Selection Rationale

| Model | Rationale |
|------|----------|
| DeepSeek-V4-Pro | Best price/performance for complex multi-step reasoning; JSON Schema output is reliable; Chinese language support for Chinese UI |
| DeepSeek-V4 (Standard) | Cost-effective for typical agent tool-loop operations; 128K context window sufficient for dependency injection |
| DeepSeek-V4-Lite | 1/5 cost of standard model; suitable for semantic verification (simple yes/no/completion check) with batch processing |
| Tencent Hunyuan Hy3 | Fallback provider with similar API contract; prevents single-vendor lock-in |
| No LLM (Direct Tool) | Zero cost, sub-second latency; covers ~40% of step types (file search, list, read, get_info, simple move/copy) |

## 2. Prompt Engineering Strategy

### 2.1 System Prompt Design Principles

- **Role Setting**: Each Agent has a dedicated `role_prompt` in its YAML template (e.g., "You are a file management expert, responsible for local filesystem operations")
- **Task Boundaries**: Agent tools are explicitly enumerated; Planner validates agent capabilities before assigning tasks
- **Output Format Constraints**: All Agent responses must be valid JSON: `{"status":"ok"|"fail","summary":"...","data":{},"artifacts":[]}`. Strict JSON Schema validation via parser.py 4-level fallback.
- **Safety Guardrails**: Injected into every shell/browser/file agent prompt: forbidden operations list, path whitelist reminder, required confirmation for dangerous operations

### 2.2 System Prompt Template

```
You are {agent.role_prompt}

## Available Tools
{tools_schema_json}

## Task
{task_description}

## Parameters
```json
{params_json}
```

## Context from Previous Steps
```json
{context_summarized_json}
```

## Output Format
After completing the task, respond with a JSON object:
{"status": "ok" or "fail", "summary": "brief description of what was done", "data": {...}, "artifacts": [{"type": "file|data|screenshot", "path": "...", "size_bytes": 123}]}

## Safety
- Allowed paths: {constraints.allowed_paths}
- Forbidden paths: {constraints.forbidden_paths}
- Dangerous operations (delete, move outside allowed paths, unsigned .exe) require explicit confirmation
- CRITICAL operations (rm -rf, format, diskpart, C:\Windows\ delete) are auto-denied
```

### 2.3 Few-Shot Strategy

| Scenario | Example Count | Example Source | Refresh Rate |
|------|----------|----------|----------|
| Plan Generation (file organization) | 3 examples | AgentTaskHub-重新设计.md section 3.1 (PDF organization plan) | Static; update on failure analysis |
| Plan Generation (web search) | 2 examples | Cached successful plans with goal-similarity match | Per successful plan |
| Semantic Verification (completion check) | 1 example (the yes/partial/no template) | Hard-coded in verifier.py prompt | Static |

### 2.4 Chain-of-Thought Usage Strategy

- **Applicable Scenarios**: Plan generation only (Planner), semantic verification (Verifier), thinker agent analysis tasks
- **Trigger Condition**: `complexity >= "complex"` in step annotation; Planner always uses CoT
- **CoT Format**: "First, analyze the user's goal and break it into subtasks. Then, for each subtask, identify the appropriate agent type and tool. Finally, construct the JSON DAG with dependency ordering."
- **Validation Mechanism**: Output is validated against JSON Schema; structural errors trigger re-generation with error feedback injected into prompt

### 2.5 Structured Output Strategy

- **JSON Schema Validation**: All LLM outputs parsed via `parser.py` 4-level fallback: direct `json.loads` -> ```json fence extraction -> ``` generic fence extraction -> brace-pair extraction
- **Pydantic Model Mapping**: Not used (V1); plain Python dicts with manual key checking
- **Parse Tolerance**: If JSON parse fails entirely but status can be inferred, default to `{"status": "ok", "summary": raw_content[:500], "data": {"raw_output": raw_content[:2000]}}`

## 3. Context Window Management

### 3.1 Context Budget Allocation

| Component | Token Budget | Percentage |
|------|------------|------|
| System Prompt | ~500 tokens | 1.6% of 32K window |
| History Messages | 0 (stateless per step; only dependency outputs injected) | 0% |
| Tool Definitions | ~800 tokens | 2.5% |
| Input Data (dependency outputs) | Variable, up to 24,000 tokens | 75% |
| Output Reserved | 8,192 tokens (max_tokens_per_step) | 25% |

### 3.2 Compression Strategy

- **Method**: When context exceeds 8KB, compress dependency outputs into structured summaries: "Step 'scan' produced 500 files. First 20: [...]. Statistics: 120 PDFs, 200 images, 180 docs."
- **Trigger Threshold**: 8KB of raw dependency output data
- **Retention Rules**: Always keep: step desc, action, error messages. Summarize: file lists > 20 items, raw text > 4000 chars.

### 3.3 Truncation Strategy

- **Priority Order**: 1. Keep step desc + action + params. 2. Keep first 20 items of dependency outputs. 3. Truncate tail with "... (500 items total, showing first 20)".
- **Minimum Messages Retained**: 1 (the system prompt + current task)
- **Truncation Marker**: `\n... (truncated, N items omitted)` injected at cut point

### 3.4 Summarization Strategy

- **Summarization Trigger**: After each step completes (always summarize before passing to next step)
- **Summary Format**: `{step_id}: {"status": "ok", "summary": "Found 12 PDFs in ~/Downloads", "artifact_count": 12}`
- **Summary Storage**: In-memory within Executor's context dict; persisted to steps.result_json in SQLite after commit

## 4. Prompt Caching Strategy

| Cache Portion | Type | TTL | Max Versions | Invalidation Condition |
|----------|------|-----|------------|----------|
| System Prompt | Anthropic-style cache_control (if using Anthropic API) / manual prefix reuse for OpenAI | Session lifetime | 1 | Agent YAML template changes |
| Tool Definitions | Per-agent static schema | Session lifetime | 1 per agent type | Tool addition/removal |
| Few-Shot Examples | Manual prefix; placed at beginning of user messages | Infinite (hardcoded) | Static | Version bump on template update |
| Conversation Prefix | Not applicable (stateless per-step execution) | N/A | N/A | N/A |

### Cache Hit Rate Monitoring

| Metric | Target | Current Value | Alert Threshold |
|------|--------|--------|----------|
| System Prompt Reuse Rate | > 90% (same agent type across steps) | -- | < 70% |
| Tool Definition Reuse Rate | > 90% | -- | < 70% |
| Overall Cache Efficiency | > 60% token savings from reuse vs full context | -- | < 40% |

*(Note: DeepSeek API does not support Anthropic-style prompt caching -- cache strategy is primarily about minimizing redundant prompt components in each API call.)*

## 5. Model Fallback Hierarchy

```mermaid
graph TD
    A[DeepSeek-V4-Pro<br/>Plan generation, complex reasoning] -->|API timeout or rate limit| B[Tencent Hunyuan Hy3<br/>Fallback Plan generation]
    A -->|Lightweight task| C[DeepSeek-V4-Lite<br/>Simple I/O, semantic verify]
    B -->|Hunyuan also unavailable| D[DeepSeek-V4 Standard<br/>Degraded Plan quality]
    C -->|Requires more reasoning| E[DeepSeek-V4 Standard<br/>Upgraded execution]
    D -->|All LLMs down| F[User notification<br/>Manual execution mode]
```

### Fallback Rules

| Tier | Model | Trigger Condition | Degradation Behavior |
|------|------|----------|----------|
| Primary | DeepSeek-V4-Pro | -- | -- |
| Fallback 1 | Tencent Hunyuan Hy3 | DeepSeek API key invalid, rate limit (429), connection timeout > 10s | Plan quality may vary; Chinese prompt style differs |
| Fallback 2 | DeepSeek-V4 (Standard) | Hunyuan unavailable; or task complexity downgraded to "simple" | Slightly lower reasoning quality; same JSON Schema output |
| Emergency | User notification + manual mode | All LLM endpoints unreachable | Pause execution; offer manual step-by-step mode via CLI |

## 6. Cost Budget

| Scenario | Model Used | Estimated Tokens/Call | Daily Calls | Monthly Token Volume | Monthly Budget (USD) |
|------|----------|---------------|------------|-------------|-------------|
| Plan Generation | DeepSeek-V4-Pro | ~2,000 input + ~1,000 output | 10 | ~30,000 input + ~15,000 output | ~$0.25 |
| Standard Agent Execution | DeepSeek-V4 (Standard) | ~3,000 input + ~500 output | 30 | ~90,000 input + ~15,000 output | ~$0.21 |
| Lite Verification | DeepSeek-V4-Lite | ~500 input + ~100 output | 25 | ~12,500 input + ~2,500 output | ~$0.007 |
| Complex Reasoning (thinker) | DeepSeek-V4-Pro | ~4,000 input + ~2,000 output | 5 | ~20,000 input + ~10,000 output | ~$0.17 |
| Direct Tool (no LLM) | None (Python function) | 0 | 40 | 0 | $0.00 |
| **Total** | -- | -- | -- | ~185,000 total tokens | **~$0.64** |

*(Costs are estimates based on personal desktop usage ~10 plans/day, avg 5 steps/plan. DeepSeek pricing as of 2025.)*

## 7. Token Usage Tracking & Alerts

### 7.1 Tracking Dimensions

| Dimension | Granularity | Storage | Retention |
|------|------|------|--------|
| By Model | Per API call | SQLite token_usage table (aggregated from LLM response.usage) | Plan lifetime (deleted with plan archive) |
| By Agent | Per step execution | steps table: token_in, token_out fields | Same as step retention |
| By Scenario | Per plan | plans table: total_tokens_used field | Plan lifetime |
| By User | N/A (single user) | N/A | N/A |

### 7.2 Alert Rules

| Alert Name | Condition | Level | Notification Method | Recipient |
|--------|------|------|----------|--------|
| Plan Token Budget Warning | plan_tokens_used > max_plan_tokens * 0.8 (120,000 tokens) | WARNING | CLI yellow warning; Web UI toast | User |
| Plan Token Budget Exceeded | plan_tokens_used >= max_plan_tokens (150,000 tokens) | CRITICAL | Pause execution; prompt user to continue or abort | User |
| Monthly Budget Warning | monthly_token_cost > $1.00 | WARNING | CLI notification on startup | User |
| Step Retry Cost Spike | retry_tokens > original_step_tokens * 3 | WARNING | Reject retry; mark step as FAILED with cost-overrun reason | Executor |

## 8. Model Evaluation & Selection Process

- **Evaluation Cycle**: Per major version release; continuous monitoring of step success rates
- **Benchmark Test Set**: 20 canonical task descriptions (file ops, web search, shell commands, mixed) with expected plan structures
- **Evaluation Metrics**: Plan JSON validity (100% required), step success rate (>80%), verification accuracy (false positive rate <5%)
- **A/B Test Process**: Not applicable (single-user, manual developer testing)
- **Selection Decision Process**: Evaluate new model versions quarterly; switch if cost/quality ratio improves >20%

<!-- AI-NATIVE:START -->
## 9. AI-Native Extensions

### 9.1 Dynamic Prompt Assembly

```json
{
  "prompt_builder": "AgentRunner._build_prompt()",
  "components": [
    {
      "id": "role_prompt",
      "source": "agent_def.get('role_prompt', '') from YAML template",
      "condition": "always included",
      "priority": 1
    },
    {
      "id": "task_description",
      "source": "step.desc + step.params from Plan JSON",
      "condition": "always included",
      "priority": 2
    },
    {
      "id": "dependency_context",
      "source": "Summarized outputs of depends_on steps from Executor context dict",
      "condition": "only if step has depends_on with non-empty results",
      "priority": 3
    },
    {
      "id": "output_format",
      "source": "Hardcoded JSON template: {status, summary, data, artifacts}",
      "condition": "always appended at end",
      "priority": 4
    }
  ]
}
```

### 9.2 Auto Prompt Optimization

| Optimizer | Method | Frequency | Validation Method |
|--------|------|------|----------|
| Plan Schema Validator | Feed parse errors back to Planner as correction hints in retry prompt | Per Plan generation failure | Re-validate against JSON Schema |
| Verification Accuracy | Track SUSPICIOUS verdicts that user manually overrides; adjust semantic verification threshold | Monthly review | Compare verdict vs. user action |

### 9.3 Model Routing Strategy

```json
{
  "router": "AgentRunner.run() -- smart routing at step execution time",
  "routing_rules": [
    {
      "condition": "action in DIRECT_OPS mapping (search_files, list_directory, read_file, get_file_info, etc.) AND tool function available",
      "model": "None (direct tool call, zero LLM cost)",
      "priority": 1
    },
    {
      "condition": "step.complexity == 'simple' AND agent_type != 'thinker'",
      "model": "DeepSeek-V4-Lite",
      "priority": 2
    },
    {
      "condition": "step.complexity == 'standard' OR agent_type in ['file', 'shell', 'browser', 'app']",
      "model": "DeepSeek-V4 (Standard)",
      "priority": 3
    },
    {
      "condition": "step.complexity == 'complex' OR agent_type == 'thinker' OR action == 'semantic_verify'",
      "model": "DeepSeek-V4-Pro",
      "priority": 4
    }
  ]
}
```
<!-- AI-NATIVE:END -->
