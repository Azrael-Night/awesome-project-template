---
template_version: 1.0.0
required: false
depends_on: ["03-architecture", "04-data-model", "05-api-contract"]
ai_native_fields: 4
estimated_minutes: 30
---

# {{ PROJECT_NAME }} — 评估与质量保障

> **填写指南**: 定义测试策略、质量门禁、CI/CD 流水线和 AI 评估指标。

## 1. 测试金字塔

```mermaid
graph TD
    subgraph "{{ E2E_LAYER }} ({{ E2E_PCT }})"
        E2E[End-to-End Tests]
    end
    subgraph "{{ INTEGRATION_LAYER }} ({{ INTEGRATION_PCT }})"
        INT[Integration Tests]
    end
    subgraph "{{ UNIT_LAYER }} ({{ UNIT_PCT }})"
        UT[Unit Tests]
    end
```

### 各层指标

| 层级 | 占比目标 | 覆盖率目标 | 执行时间 | 失败容忍度 |
|------|----------|------------|----------|------------|
| 单元测试 | {{ UNIT_PCT }} | {{ UNIT_COVERAGE }} | {{ UNIT_DURATION }} | {{ UNIT_FAIL_TOLERANCE }} |
| 集成测试 | {{ INTEGRATION_PCT }} | {{ INTEGRATION_COVERAGE }} | {{ INTEGRATION_DURATION }} | {{ INTEGRATION_FAIL_TOLERANCE }} |
| E2E 测试 | {{ E2E_PCT }} | {{ E2E_COVERAGE }} | {{ E2E_DURATION }} | {{ E2E_FAIL_TOLERANCE }} |

## 2. 测试框架选型

| 层级 | 框架 | 版本 | 用途 | 配置文件 |
|------|------|------|------|----------|
| 单元测试 | {{ UNIT_FRAMEWORK }} | {{ UNIT_FRAMEWORK_VER }} | {{ UNIT_FRAMEWORK_PURPOSE }} | {{ UNIT_CONFIG }} |
| 集成测试 | {{ INTEGRATION_FRAMEWORK }} | {{ INTEGRATION_FRAMEWORK_VER }} | {{ INTEGRATION_FRAMEWORK_PURPOSE }} | {{ INTEGRATION_CONFIG }} |
| E2E 测试 | {{ E2E_FRAMEWORK }} | {{ E2E_FRAMEWORK_VER }} | {{ E2E_FRAMEWORK_PURPOSE }} | {{ E2E_CONFIG }} |
| API 测试 | {{ API_FRAMEWORK }} | {{ API_FRAMEWORK_VER }} | {{ API_FRAMEWORK_PURPOSE }} | {{ API_CONFIG }} |
| 性能测试 | {{ PERF_FRAMEWORK }} | {{ PERF_FRAMEWORK_VER }} | {{ PERF_FRAMEWORK_PURPOSE }} | {{ PERF_CONFIG }} |

### 测试命名约定

- **单元测试**: `{{ UNIT_TEST_NAMING }}`
- **集成测试**: `{{ INTEGRATION_TEST_NAMING }}`
- **E2E 测试**: `{{ E2E_TEST_NAMING }}`
- **测试文件位置**: `{{ TEST_FILE_LOCATION }}`

## 3. 基准数据集

| 数据集 | 规模 | 评价指标 | 目标值 | 更新频率 |
|--------|------|----------|--------|----------|
| {{ BENCH_1_NAME }} | {{ BENCH_1_SIZE }} | {{ BENCH_1_METRIC }} | {{ BENCH_1_TARGET }} | {{ BENCH_1_REFRESH }} |
| {{ BENCH_2_NAME }} | {{ BENCH_2_SIZE }} | {{ BENCH_2_METRIC }} | {{ BENCH_2_TARGET }} | {{ BENCH_2_REFRESH }} |
| {{ BENCH_3_NAME }} | {{ BENCH_3_SIZE }} | {{ BENCH_3_METRIC }} | {{ BENCH_3_TARGET }} | {{ BENCH_3_REFRESH }} |
| {{ BENCH_4_NAME }} | {{ BENCH_4_SIZE }} | {{ BENCH_4_METRIC }} | {{ BENCH_4_TARGET }} | {{ BENCH_4_REFRESH }} |

### 数据集构建标准

- **数据来源**: {{ BENCH_DATA_SOURCE }}
- **标注流程**: {{ BENCH_LABELING_PROCESS }}
- **标注质量**: {{ BENCH_LABEL_QUALITY }}
- **数据分布**: {{ BENCH_DISTRIBUTION }}

## 4. 质量门禁

| 门禁名称 | 条件 | 负责人 | 阻断级别 | 自动/手动 | 例外审批 |
|----------|------|--------|----------|-----------|----------|
| {{ GATE_1_NAME }} | {{ GATE_1_CONDITION }} | {{ GATE_1_OWNER }} | {{ GATE_1_LEVEL }} | {{ GATE_1_AUTO }} | {{ GATE_1_EXCEPTION }} |
| {{ GATE_2_NAME }} | {{ GATE_2_CONDITION }} | {{ GATE_2_OWNER }} | {{ GATE_2_LEVEL }} | {{ GATE_2_AUTO }} | {{ GATE_2_EXCEPTION }} |
| {{ GATE_3_NAME }} | {{ GATE_3_CONDITION }} | {{ GATE_3_OWNER }} | {{ GATE_3_LEVEL }} | {{ GATE_3_AUTO }} | {{ GATE_3_EXCEPTION }} |
| {{ GATE_4_NAME }} | {{ GATE_4_CONDITION }} | {{ GATE_4_OWNER }} | {{ GATE_4_LEVEL }} | {{ GATE_4_AUTO }} | {{ GATE_4_EXCEPTION }} |
| {{ GATE_5_NAME }} | {{ GATE_5_CONDITION }} | {{ GATE_5_OWNER }} | {{ GATE_5_LEVEL }} | {{ GATE_5_AUTO }} | {{ GATE_5_EXCEPTION }} |

### 阻断级别定义

| 级别 | 含义 | 效果 |
|------|------|------|
| BLOCKER | 阻断 | 禁止合并，必须修复 |
| CRITICAL | 严重 | 禁止合并，可申请例外 |
| WARNING | 警告 | 允许合并，需创建跟进任务 |
| INFO | 信息 | 通知级别，不阻断 |

## 5. CI/CD 流水线

### 流水线阶段

```mermaid
graph LR
    A[{{ CI_STAGE_1 }}] --> B[{{ CI_STAGE_2 }}]
    B --> C[{{ CI_STAGE_3 }}]
    C --> D[{{ CI_STAGE_4 }}]
    D --> E[{{ CI_STAGE_5 }}]
    E --> F[{{ CI_STAGE_6 }}]
```

### 阶段详情

| 阶段 | 触发条件 | 操作 | 工具 | 超时 | 失败策略 |
|------|----------|------|------|------|----------|
| {{ CI_STAGE_1 }} | {{ CI_TRIGGER_1 }} | {{ CI_ACTION_1 }} | {{ CI_TOOL_1 }} | {{ CI_TIMEOUT_1 }} | {{ CI_FAIL_1 }} |
| {{ CI_STAGE_2 }} | {{ CI_TRIGGER_2 }} | {{ CI_ACTION_2 }} | {{ CI_TOOL_2 }} | {{ CI_TIMEOUT_2 }} | {{ CI_FAIL_2 }} |
| {{ CI_STAGE_3 }} | {{ CI_TRIGGER_3 }} | {{ CI_ACTION_3 }} | {{ CI_TOOL_3 }} | {{ CI_TIMEOUT_3 }} | {{ CI_FAIL_3 }} |
| {{ CI_STAGE_4 }} | {{ CI_TRIGGER_4 }} | {{ CI_ACTION_4 }} | {{ CI_TOOL_4 }} | {{ CI_TIMEOUT_4 }} | {{ CI_FAIL_4 }} |
| {{ CI_STAGE_5 }} | {{ CI_TRIGGER_5 }} | {{ CI_ACTION_5 }} | {{ CI_TOOL_5 }} | {{ CI_TIMEOUT_5 }} | {{ CI_FAIL_5 }} |
| {{ CI_STAGE_6 }} | {{ CI_TRIGGER_6 }} | {{ CI_ACTION_6 }} | {{ CI_TOOL_6 }} | {{ CI_TIMEOUT_6 }} | {{ CI_FAIL_6 }} |

### 环境配置

| 环境 | 用途 | 部署方式 | 审批流程 | 数据策略 |
|------|------|----------|----------|----------|
| Development | {{ DEV_ENV_PURPOSE }} | {{ DEV_DEPLOY }} | {{ DEV_APPROVAL }} | {{ DEV_DATA }} |
| Staging | {{ STAGING_ENV_PURPOSE }} | {{ STAGING_DEPLOY }} | {{ STAGING_APPROVAL }} | {{ STAGING_DATA }} |
| Production | {{ PROD_ENV_PURPOSE }} | {{ PROD_DEPLOY }} | {{ PROD_APPROVAL }} | {{ PROD_DATA }} |

## 6. 性能测试

### 6.1 负载测试

| 场景 | 并发用户 | 持续时间 | 目标响应时间 | 目标吞吐量 |
|------|----------|----------|--------------|------------|
| {{ LOAD_SCENARIO_1 }} | {{ LOAD_USERS_1 }} | {{ LOAD_DURATION_1 }} | {{ LOAD_RT_1 }} | {{ LOAD_TPS_1 }} |
| {{ LOAD_SCENARIO_2 }} | {{ LOAD_USERS_2 }} | {{ LOAD_DURATION_2 }} | {{ LOAD_RT_2 }} | {{ LOAD_TPS_2 }} |
| {{ LOAD_SCENARIO_3 }} | {{ LOAD_USERS_3 }} | {{ LOAD_DURATION_3 }} | {{ LOAD_RT_3 }} | {{ LOAD_TPS_3 }} |

### 6.2 压力测试

| 指标 | 目标值 | 当前值 | 测试工具 |
|------|--------|--------|----------|
| 最大并发连接数 | {{ STRESS_MAX_CONN }} | — | {{ STRESS_TOOL }} |
| 峰值 TPS | {{ STRESS_PEAK_TPS }} | — | {{ STRESS_TOOL }} |
| 故障恢复时间 | {{ STRESS_RECOVERY }} | — | {{ STRESS_TOOL }} |
| 内存上限 | {{ STRESS_MEMORY }} | — | {{ STRESS_TOOL }} |

### 6.3 耐久测试

| 配置项 | 值 |
|--------|-----|
| 持续时间 | {{ ENDURANCE_DURATION }} |
| 负载模式 | {{ ENDURANCE_PATTERN }} |
| 监控指标 | {{ ENDURANCE_METRICS }} |
| 通过标准 | {{ ENDURANCE_CRITERIA }} |

## 7. 代码质量

| 工具 | 用途 | 配置 | 阻断阈值 |
|------|------|------|----------|
| {{ LINT_TOOL }} | 代码风格 | {{ LINT_CONFIG }} | {{ LINT_THRESHOLD }} |
| {{ STATIC_ANALYSIS }} | 静态分析 | {{ STATIC_CONFIG }} | {{ STATIC_THRESHOLD }} |
| {{ COMPLEXITY_TOOL }} | 复杂度 | {{ COMPLEXITY_CONFIG }} | {{ COMPLEXITY_THRESHOLD }} |
| {{ SECURITY_SCAN }} | 安全扫描 | {{ SECURITY_CONFIG }} | {{ SECURITY_THRESHOLD }} |

<!-- AI-NATIVE:START -->
## 8. AI Agent 评估

### 8.1 Agent 性能指标

| Agent | 任务完成率 | 工具准确率 | 响应延迟 (P95) | 幻觉率 | 上下文利用率 |
|-------|------------|------------|---------------|--------|--------------|
| {{ AGENT_EVAL_1_NAME }} | {{ AGENT_EVAL_1_COMPLETION }} | {{ AGENT_EVAL_1_TOOL_ACC }} | {{ AGENT_EVAL_1_LATENCY }} | {{ AGENT_EVAL_1_HALLUC }} | {{ AGENT_EVAL_1_CONTEXT }} |
| {{ AGENT_EVAL_2_NAME }} | {{ AGENT_EVAL_2_COMPLETION }} | {{ AGENT_EVAL_2_TOOL_ACC }} | {{ AGENT_EVAL_2_LATENCY }} | {{ AGENT_EVAL_2_HALLUC }} | {{ AGENT_EVAL_2_CONTEXT }} |
| {{ AGENT_EVAL_3_NAME }} | {{ AGENT_EVAL_3_COMPLETION }} | {{ AGENT_EVAL_3_TOOL_ACC }} | {{ AGENT_EVAL_3_LATENCY }} | {{ AGENT_EVAL_3_HALLUC }} | {{ AGENT_EVAL_3_CONTEXT }} |
| {{ AGENT_EVAL_4_NAME }} | {{ AGENT_EVAL_4_COMPLETION }} | {{ AGENT_EVAL_4_TOOL_ACC }} | {{ AGENT_EVAL_4_LATENCY }} | {{ AGENT_EVAL_4_HALLUC }} | {{ AGENT_EVAL_4_CONTEXT }} |

### 8.2 RAG 评估

| 指标 | 目标值 | 测量方法 | 测量频率 |
|------|--------|----------|----------|
| 检索精度 (Precision) | {{ RAG_PRECISION_TARGET }} | {{ RAG_PRECISION_METHOD }} | {{ RAG_PRECISION_FREQ }} |
| 检索召回 (Recall) | {{ RAG_RECALL_TARGET }} | {{ RAG_RECALL_METHOD }} | {{ RAG_RECALL_FREQ }} |
| 答案忠实度 (Faithfulness) | {{ RAG_FAITHFUL_TARGET }} | {{ RAG_FAITHFUL_METHOD }} | {{ RAG_FAITHFUL_FREQ }} |
| 答案相关性 (Relevance) | {{ RAG_RELEVANCE_TARGET }} | {{ RAG_RELEVANCE_METHOD }} | {{ RAG_RELEVANCE_FREQ }} |
| 端到端延迟 | {{ RAG_LATENCY_TARGET }} | {{ RAG_LATENCY_METHOD }} | {{ RAG_LATENCY_FREQ }} |

### 8.3 Prompt 评估

| 评估维度 | 方法 | 频率 | 负责人 |
|----------|------|------|--------|
| Prompt 有效性 | {{ PROMPT_EVAL_METHOD_1 }} | {{ PROMPT_EVAL_FREQ_1 }} | {{ PROMPT_EVAL_OWNER_1 }} |
| 输出格式一致性 | {{ PROMPT_EVAL_METHOD_2 }} | {{ PROMPT_EVAL_FREQ_2 }} | {{ PROMPT_EVAL_OWNER_2 }} |
| 安全对齐 | {{ PROMPT_EVAL_METHOD_3 }} | {{ PROMPT_EVAL_FREQ_3 }} | {{ PROMPT_EVAL_OWNER_3 }} |

### 8.4 Agent 评估流水线

```mermaid
graph LR
    A[{{ EVAL_TRIGGER }}] --> B[{{ EVAL_STAGE_1 }}]
    B --> C[{{ EVAL_STAGE_2 }}]
    C --> D[{{ EVAL_STAGE_3 }}]
    D --> E{通过?}
    E -->|是| F[{{ EVAL_PASS_ACTION }}]
    E -->|否| G[{{ EVAL_FAIL_ACTION }}]
```
<!-- AI-NATIVE:END -->
