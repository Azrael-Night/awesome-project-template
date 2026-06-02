---
template_version: 1.0.0
required: false
depends_on: ["03-architecture"]
ai_native_fields: 8
estimated_minutes: 30
---

# {{ PROJECT_NAME }} — AI 模型与策略规范

> **填写指南**: 定义项目中所有 LLM 调用场景的模型选择、Prompt 策略、缓存方案和成本控制。

## 1. LLM 选型矩阵

| 模型 | 用途 | Temperature | Max Tokens | 每 1K Token 成本 | 提供方 | 延迟目标 |
|------|------|-------------|------------|-------------------|--------|----------|
| {{ MODEL_1_NAME }} | {{ MODEL_1_PURPOSE }} | {{ MODEL_1_TEMP }} | {{ MODEL_1_MAX_TOK }} | {{ MODEL_1_COST }} | {{ MODEL_1_PROVIDER }} | {{ MODEL_1_LATENCY }} |
| {{ MODEL_2_NAME }} | {{ MODEL_2_PURPOSE }} | {{ MODEL_2_TEMP }} | {{ MODEL_2_MAX_TOK }} | {{ MODEL_2_COST }} | {{ MODEL_2_PROVIDER }} | {{ MODEL_2_LATENCY }} |
| {{ MODEL_3_NAME }} | {{ MODEL_3_PURPOSE }} | {{ MODEL_3_TEMP }} | {{ MODEL_3_MAX_TOK }} | {{ MODEL_3_COST }} | {{ MODEL_3_PROVIDER }} | {{ MODEL_3_LATENCY }} |
| {{ MODEL_4_NAME }} | {{ MODEL_4_PURPOSE }} | {{ MODEL_4_TEMP }} | {{ MODEL_4_MAX_TOK }} | {{ MODEL_4_COST }} | {{ MODEL_4_PROVIDER }} | {{ MODEL_4_LATENCY }} |
| {{ MODEL_5_NAME }} | {{ MODEL_5_PURPOSE }} | {{ MODEL_5_TEMP }} | {{ MODEL_5_MAX_TOK }} | {{ MODEL_5_COST }} | {{ MODEL_5_PROVIDER }} | {{ MODEL_5_LATENCY }} |

### 选型理由

| 模型 | 选型依据 |
|------|----------|
| {{ MODEL_1_NAME }} | {{ MODEL_1_RATIONALE }} |
| {{ MODEL_2_NAME }} | {{ MODEL_2_RATIONALE }} |
| {{ MODEL_3_NAME }} | {{ MODEL_3_RATIONALE }} |
| {{ MODEL_4_NAME }} | {{ MODEL_4_RATIONALE }} |
| {{ MODEL_5_NAME }} | {{ MODEL_5_RATIONALE }} |

## 2. Prompt 工程策略

### 2.1 System Prompt 设计原则

- **角色设定**: {{ SYSTEM_PROMPT_ROLE }}
- **任务边界**: {{ SYSTEM_PROMPT_BOUNDARIES }}
- **输出格式约束**: {{ SYSTEM_PROMPT_OUTPUT_FORMAT }}
- **安全护栏**: {{ SYSTEM_PROMPT_GUARDRAILS }}

### 2.2 System Prompt 模板

```
{{ SYSTEM_PROMPT_TEMPLATE }}
```

### 2.3 Few-Shot 策略

| 场景 | 示例数量 | 示例来源 | 更新频率 |
|------|----------|----------|----------|
| {{ FEWSHOT_SCENARIO_1 }} | {{ FEWSHOT_COUNT_1 }} | {{ FEWSHOT_SOURCE_1 }} | {{ FEWSHOT_REFRESH_1 }} |
| {{ FEWSHOT_SCENARIO_2 }} | {{ FEWSHOT_COUNT_2 }} | {{ FEWSHOT_SOURCE_2 }} | {{ FEWSHOT_REFRESH_2 }} |
| {{ FEWSHOT_SCENARIO_3 }} | {{ FEWSHOT_COUNT_3 }} | {{ FEWSHOT_SOURCE_3 }} | {{ FEWSHOT_REFRESH_3 }} |

### 2.4 Chain-of-Thought 使用策略

- **适用场景**: {{ COT_SCENARIOS }}
- **触发条件**: {{ COT_TRIGGER }}
- **CoT 格式**: {{ COT_FORMAT }}
- **验证机制**: {{ COT_VALIDATION }}

### 2.5 结构化输出策略

- **JSON Schema 校验**: {{ JSON_SCHEMA_VALIDATION }}
- **Pydantic 模型映射**: {{ PYDANTIC_MAPPING }}
- **解析容错**: {{ PARSE_TOLERANCE }}

## 3. Context Window 管理

### 3.1 上下文预算分配

| 组件 | Token 预算 | 占比 |
|------|------------|------|
| System Prompt | {{ CONTEXT_BUDGET_SYSTEM }} | {{ CONTEXT_BUDGET_SYSTEM_PCT }} |
| 历史消息 | {{ CONTEXT_BUDGET_HISTORY }} | {{ CONTEXT_BUDGET_HISTORY_PCT }} |
| 工具定义 | {{ CONTEXT_BUDGET_TOOLS }} | {{ CONTEXT_BUDGET_TOOLS_PCT }} |
| 输入数据 | {{ CONTEXT_BUDGET_INPUT }} | {{ CONTEXT_BUDGET_INPUT_PCT }} |
| 输出预留 | {{ CONTEXT_BUDGET_OUTPUT }} | {{ CONTEXT_BUDGET_OUTPUT_PCT }} |

### 3.2 压缩策略

- **方法**: {{ COMPACTION_METHOD }}
- **触发阈值**: {{ COMPACTION_THRESHOLD }}
- **保留规则**: {{ COMPACTION_RETENTION }}

### 3.3 截断策略

- **优先级顺序**: {{ TRUNCATION_PRIORITY }}
- **最小保留消息数**: {{ TRUNCATION_MIN_MESSAGES }}
- **截断标记插入**: {{ TRUNCATION_MARKER }}

### 3.4 摘要策略

- **摘要触发**: {{ SUMMARIZATION_TRIGGER }}
- **摘要格式**: {{ SUMMARIZATION_FORMAT }}
- **摘要存储**: {{ SUMMARIZATION_STORAGE }}

## 4. Prompt 缓存策略

| 缓存部分 | 类型 | TTL | 最大版本数 | 失效条件 |
|----------|------|-----|------------|----------|
| System Prompt | {{ CACHE_SYSTEM_TYPE }} | {{ CACHE_SYSTEM_TTL }} | {{ CACHE_SYSTEM_VERSIONS }} | {{ CACHE_SYSTEM_INVALIDATION }} |
| 工具定义 | {{ CACHE_TOOLS_TYPE }} | {{ CACHE_TOOLS_TTL }} | {{ CACHE_TOOLS_VERSIONS }} | {{ CACHE_TOOLS_INVALIDATION }} |
| Few-Shot 示例 | {{ CACHE_FEWSHOT_TYPE }} | {{ CACHE_FEWSHOT_TTL }} | {{ CACHE_FEWSHOT_VERSIONS }} | {{ CACHE_FEWSHOT_INVALIDATION }} |
| 对话前缀 | {{ CACHE_PREFIX_TYPE }} | {{ CACHE_PREFIX_TTL }} | {{ CACHE_PREFIX_VERSIONS }} | {{ CACHE_PREFIX_INVALIDATION }} |

### 缓存命中率监控

| 指标 | 目标值 | 当前值 | 告警阈值 |
|------|--------|--------|----------|
| System Prompt 命中率 | {{ CACHE_HIT_SYS_TARGET }} | — | {{ CACHE_HIT_SYS_ALERT }} |
| 工具定义命中率 | {{ CACHE_HIT_TOOL_TARGET }} | — | {{ CACHE_HIT_TOOL_ALERT }} |
| 整体命中率 | {{ CACHE_HIT_OVERALL_TARGET }} | — | {{ CACHE_HIT_OVERALL_ALERT }} |

## 5. 模型回退层级

```mermaid
graph TD
    A[{{ PRIMARY_MODEL }}] -->|{{ FAILOVER_1_CONDITION }}| B[{{ FALLBACK_1_MODEL }}]
    B -->|{{ FAILOVER_2_CONDITION }}| C[{{ FALLBACK_2_MODEL }}]
    C -->|{{ FAILOVER_3_CONDITION }}| D[{{ EMERGENCY_MODEL }}]
```

### 回退规则

| 层级 | 模型 | 触发条件 | 降级行为 |
|------|------|----------|----------|
| Primary | {{ PRIMARY_MODEL }} | — | — |
| Fallback 1 | {{ FALLBACK_1_MODEL }} | {{ FALLBACK_1_TRIGGER }} | {{ FALLBACK_1_DEGRADATION }} |
| Fallback 2 | {{ FALLBACK_2_MODEL }} | {{ FALLBACK_2_TRIGGER }} | {{ FALLBACK_2_DEGRADATION }} |
| Emergency | {{ EMERGENCY_MODEL }} | {{ EMERGENCY_TRIGGER }} | {{ EMERGENCY_DEGRADATION }} |

## 6. 成本预算

| 场景 | 调用模型 | 预估 Token/次 | 日均调用量 | 月 Token 量 | 月预算 (USD) |
|------|----------|---------------|------------|-------------|-------------|
| {{ COST_SCENARIO_1 }} | {{ COST_MODEL_1 }} | {{ COST_TOKENS_1 }} | {{ COST_DAILY_1 }} | {{ COST_MONTHLY_TOK_1 }} | {{ COST_BUDGET_1 }} |
| {{ COST_SCENARIO_2 }} | {{ COST_MODEL_2 }} | {{ COST_TOKENS_2 }} | {{ COST_DAILY_2 }} | {{ COST_MONTHLY_TOK_2 }} | {{ COST_BUDGET_2 }} |
| {{ COST_SCENARIO_3 }} | {{ COST_MODEL_3 }} | {{ COST_TOKENS_3 }} | {{ COST_DAILY_3 }} | {{ COST_MONTHLY_TOK_3 }} | {{ COST_BUDGET_3 }} |
| {{ COST_SCENARIO_4 }} | {{ COST_MODEL_4 }} | {{ COST_TOKENS_4 }} | {{ COST_DAILY_4 }} | {{ COST_MONTHLY_TOK_4 }} | {{ COST_BUDGET_4 }} |
| {{ COST_SCENARIO_5 }} | {{ COST_MODEL_5 }} | {{ COST_TOKENS_5 }} | {{ COST_DAILY_5 }} | {{ COST_MONTHLY_TOK_5 }} | {{ COST_BUDGET_5 }} |
| **合计** | — | — | — | {{ COST_TOTAL_TOKENS }} | **{{ COST_TOTAL_BUDGET }}** |

## 7. Token 用量追踪与告警

### 7.1 追踪维度

| 维度 | 粒度 | 存储 | 保留期 |
|------|------|------|--------|
| 按模型 | {{ TRACK_GRANULARITY_MODEL }} | {{ TRACK_STORE_MODEL }} | {{ TRACK_RETENTION_MODEL }} |
| 按 Agent | {{ TRACK_GRANULARITY_AGENT }} | {{ TRACK_STORE_AGENT }} | {{ TRACK_RETENTION_AGENT }} |
| 按场景 | {{ TRACK_GRANULARITY_SCENE }} | {{ TRACK_STORE_SCENE }} | {{ TRACK_RETENTION_SCENE }} |
| 按用户 | {{ TRACK_GRANULARITY_USER }} | {{ TRACK_STORE_USER }} | {{ TRACK_RETENTION_USER }} |

### 7.2 告警规则

| 告警名 | 条件 | 级别 | 通知方式 | 接收人 |
|--------|------|------|----------|--------|
| {{ ALERT_1_NAME }} | {{ ALERT_1_CONDITION }} | {{ ALERT_1_LEVEL }} | {{ ALERT_1_CHANNEL }} | {{ ALERT_1_RECIPIENT }} |
| {{ ALERT_2_NAME }} | {{ ALERT_2_CONDITION }} | {{ ALERT_2_LEVEL }} | {{ ALERT_2_CHANNEL }} | {{ ALERT_2_RECIPIENT }} |
| {{ ALERT_3_NAME }} | {{ ALERT_3_CONDITION }} | {{ ALERT_3_LEVEL }} | {{ ALERT_3_CHANNEL }} | {{ ALERT_3_RECIPIENT }} |
| {{ ALERT_4_NAME }} | {{ ALERT_4_CONDITION }} | {{ ALERT_4_LEVEL }} | {{ ALERT_4_CHANNEL }} | {{ ALERT_4_RECIPIENT }} |

## 8. 模型评估与选型流程

- **评估周期**: {{ EVAL_CYCLE }}
- **基准测试集**: {{ EVAL_BENCHMARK }}
- **评估指标**: {{ EVAL_METRICS }}
- **A/B 测试流程**: {{ EVAL_AB_TEST_PROCESS }}
- **选型决策流程**: {{ EVAL_DECISION_PROCESS }}

<!-- AI-NATIVE:START -->
## 9. AI-Native 扩展

### 9.1 动态 Prompt 组装

```json
{
  "prompt_builder": "{{ PROMPT_BUILDER }}",
  "components": [
    {
      "id": "{{ PROMPT_COMP_1_ID }}",
      "source": "{{ PROMPT_COMP_1_SOURCE }}",
      "condition": "{{ PROMPT_COMP_1_CONDITION }}",
      "priority": {{ PROMPT_COMP_1_PRIORITY }}
    },
    {
      "id": "{{ PROMPT_COMP_2_ID }}",
      "source": "{{ PROMPT_COMP_2_SOURCE }}",
      "condition": "{{ PROMPT_COMP_2_CONDITION }}",
      "priority": {{ PROMPT_COMP_2_PRIORITY }}
    }
  ]
}
```

### 9.2 自动 Prompt 优化

| 优化器 | 方法 | 频率 | 验证方式 |
|--------|------|------|----------|
| {{ PROMPT_OPT_1_NAME }} | {{ PROMPT_OPT_1_METHOD }} | {{ PROMPT_OPT_1_FREQ }} | {{ PROMPT_OPT_1_VALIDATION }} |
| {{ PROMPT_OPT_2_NAME }} | {{ PROMPT_OPT_2_METHOD }} | {{ PROMPT_OPT_2_FREQ }} | {{ PROMPT_OPT_2_VALIDATION }} |

### 9.3 模型路由策略

```json
{
  "router": "{{ MODEL_ROUTER }}",
  "routing_rules": [
    {
      "condition": "{{ ROUTE_RULE_1_COND }}",
      "model": "{{ ROUTE_RULE_1_MODEL }}",
      "priority": {{ ROUTE_RULE_1_PRIORITY }}
    },
    {
      "condition": "{{ ROUTE_RULE_2_COND }}",
      "model": "{{ ROUTE_RULE_2_MODEL }}",
      "priority": {{ ROUTE_RULE_2_PRIORITY }}
    }
  ]
}
```
<!-- AI-NATIVE:END -->
