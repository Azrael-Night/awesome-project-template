---
template_version: 1.0.0
required: true
depends_on: ["02-prd", "03-architecture", "04-data-model"]
ai_native_fields: 4
estimated_minutes: 35
---

# {{ PROJECT_NAME }} — Implementation Plan

> **填写指南**: 定义里程碑、任务分解、风险登记和资源计划。本模板约需 35 分钟填写。

## 1. 里程碑

| 里程碑 | 日期 | 交付物 | 状态 | 验收人 |
|--------|------|--------|------|--------|
| {{ MILESTONE_1_NAME }} | {{ MILESTONE_1_DATE }} | {{ MILESTONE_1_DELIVERABLES }} | {{ MILESTONE_1_STATUS }} | {{ MILESTONE_1_ACCEPTOR }} |
| {{ MILESTONE_2_NAME }} | {{ MILESTONE_2_DATE }} | {{ MILESTONE_2_DELIVERABLES }} | {{ MILESTONE_2_STATUS }} | {{ MILESTONE_2_ACCEPTOR }} |
| {{ MILESTONE_3_NAME }} | {{ MILESTONE_3_DATE }} | {{ MILESTONE_3_DELIVERABLES }} | {{ MILESTONE_3_STATUS }} | {{ MILESTONE_3_ACCEPTOR }} |
| {{ MILESTONE_4_NAME }} | {{ MILESTONE_4_DATE }} | {{ MILESTONE_4_DELIVERABLES }} | {{ MILESTONE_4_STATUS }} | {{ MILESTONE_4_ACCEPTOR }} |
| {{ MILESTONE_5_NAME }} | {{ MILESTONE_5_DATE }} | {{ MILESTONE_5_DELIVERABLES }} | {{ MILESTONE_5_STATUS }} | {{ MILESTONE_5_ACCEPTOR }} |
| {{ MILESTONE_6_NAME }} | {{ MILESTONE_6_DATE }} | {{ MILESTONE_6_DELIVERABLES }} | {{ MILESTONE_6_STATUS }} | {{ MILESTONE_6_ACCEPTOR }} |

### 里程碑状态定义

| 状态 | 含义 |
|------|------|
| 🟢 On Track | 按计划进行，无明显风险 |
| 🟡 At Risk | 存在风险但可控，需关注 |
| 🔴 Blocked | 被外部依赖或未预见问题阻塞 |
| ✅ Completed | 已完成并验收通过 |
| ⬜ Not Started | 尚未开始 |

## 2. 任务分解

| Task ID | 任务名称 | 依赖 | 预估工时 (h) | 负责人 | 状态 | 备注 |
|---------|----------|------|-------------|--------|------|------|
| T-001 | {{ TASK_1_NAME }} | — | {{ TASK_1_HOURS }} | {{ TASK_1_OWNER }} | {{ TASK_1_STATUS }} | {{ TASK_1_NOTES }} |
| T-002 | {{ TASK_2_NAME }} | T-001 | {{ TASK_2_HOURS }} | {{ TASK_2_OWNER }} | {{ TASK_2_STATUS }} | {{ TASK_2_NOTES }} |
| T-003 | {{ TASK_3_NAME }} | T-001 | {{ TASK_3_HOURS }} | {{ TASK_3_OWNER }} | {{ TASK_3_STATUS }} | {{ TASK_3_NOTES }} |
| T-004 | {{ TASK_4_NAME }} | T-002, T-003 | {{ TASK_4_HOURS }} | {{ TASK_4_OWNER }} | {{ TASK_4_STATUS }} | {{ TASK_4_NOTES }} |
| T-005 | {{ TASK_5_NAME }} | T-002 | {{ TASK_5_HOURS }} | {{ TASK_5_OWNER }} | {{ TASK_5_STATUS }} | {{ TASK_5_NOTES }} |
| T-006 | {{ TASK_6_NAME }} | T-004 | {{ TASK_6_HOURS }} | {{ TASK_6_OWNER }} | {{ TASK_6_STATUS }} | {{ TASK_6_NOTES }} |
| T-007 | {{ TASK_7_NAME }} | T-004, T-005 | {{ TASK_7_HOURS }} | {{ TASK_7_OWNER }} | {{ TASK_7_STATUS }} | {{ TASK_7_NOTES }} |
| T-008 | {{ TASK_8_NAME }} | T-006 | {{ TASK_8_HOURS }} | {{ TASK_8_OWNER }} | {{ TASK_8_STATUS }} | {{ TASK_8_NOTES }} |
| T-009 | {{ TASK_9_NAME }} | T-007 | {{ TASK_9_HOURS }} | {{ TASK_9_OWNER }} | {{ TASK_9_STATUS }} | {{ TASK_9_NOTES }} |
| T-010 | {{ TASK_10_NAME }} | T-008, T-009 | {{ TASK_10_HOURS }} | {{ TASK_10_OWNER }} | {{ TASK_10_STATUS }} | {{ TASK_10_NOTES }} |
| T-011 | {{ TASK_11_NAME }} | T-003 | {{ TASK_11_HOURS }} | {{ TASK_11_OWNER }} | {{ TASK_11_STATUS }} | {{ TASK_11_NOTES }} |
| T-012 | {{ TASK_12_NAME }} | T-010, T-011 | {{ TASK_12_HOURS }} | {{ TASK_12_OWNER }} | {{ TASK_12_STATUS }} | {{ TASK_12_NOTES }} |

### 工时汇总

| 类型 | 总工时 |
|------|--------|
| 计划总工时 | {{ TOTAL_PLANNED_HOURS }} |
| 已消耗工时 | {{ TOTAL_SPENT_HOURS }} |
| 剩余工时 | {{ TOTAL_REMAINING_HOURS }} |
| 缓冲 ({{ BUFFER_PCT }}) | {{ TOTAL_BUFFER_HOURS }} |

## 3. 风险登记册

| 风险 ID | 描述 | 概率 | 影响 | 等级 | 缓解措施 | 责任人 | 状态 |
|---------|------|------|------|------|----------|--------|------|
| R-001 | {{ RISK_1_DESC }} | {{ RISK_1_PROB }} | {{ RISK_1_IMPACT }} | {{ RISK_1_LEVEL }} | {{ RISK_1_MITIGATION }} | {{ RISK_1_OWNER }} | {{ RISK_1_STATUS }} |
| R-002 | {{ RISK_2_DESC }} | {{ RISK_2_PROB }} | {{ RISK_2_IMPACT }} | {{ RISK_2_LEVEL }} | {{ RISK_2_MITIGATION }} | {{ RISK_2_OWNER }} | {{ RISK_2_STATUS }} |
| R-003 | {{ RISK_3_DESC }} | {{ RISK_3_PROB }} | {{ RISK_3_IMPACT }} | {{ RISK_3_LEVEL }} | {{ RISK_3_MITIGATION }} | {{ RISK_3_OWNER }} | {{ RISK_3_STATUS }} |
| R-004 | {{ RISK_4_DESC }} | {{ RISK_4_PROB }} | {{ RISK_4_IMPACT }} | {{ RISK_4_LEVEL }} | {{ RISK_4_MITIGATION }} | {{ RISK_4_OWNER }} | {{ RISK_4_STATUS }} |
| R-005 | {{ RISK_5_DESC }} | {{ RISK_5_PROB }} | {{ RISK_5_IMPACT }} | {{ RISK_5_LEVEL }} | {{ RISK_5_MITIGATION }} | {{ RISK_5_OWNER }} | {{ RISK_5_STATUS }} |
| R-006 | {{ RISK_6_DESC }} | {{ RISK_6_PROB }} | {{ RISK_6_IMPACT }} | {{ RISK_6_LEVEL }} | {{ RISK_6_MITIGATION }} | {{ RISK_6_OWNER }} | {{ RISK_6_STATUS }} |

### 风险等级矩阵

| 等级 | 定义 | 响应策略 |
|------|------|----------|
| 🔴 Critical | 概率高 + 影响大 | 立即制定应急计划，每日跟踪 |
| 🟠 High | 概率高 + 影响小 或 概率低 + 影响大 | 制定预案，每周跟踪 |
| 🟡 Medium | 概率中 + 影响中 | 定期监控，月度回顾 |
| 🟢 Low | 概率低 + 影响小 | 记录备查，按需跟踪 |

## 4. 依赖图

```mermaid
flowchart TD
    T001[T-001: {{ TASK_1_NAME }}]
    T002[T-002: {{ TASK_2_NAME }}]
    T003[T-003: {{ TASK_3_NAME }}]
    T004[T-004: {{ TASK_4_NAME }}]
    T005[T-005: {{ TASK_5_NAME }}]
    T006[T-006: {{ TASK_6_NAME }}]
    T007[T-007: {{ TASK_7_NAME }}]
    T008[T-008: {{ TASK_8_NAME }}]
    T009[T-009: {{ TASK_9_NAME }}]
    T010[T-010: {{ TASK_10_NAME }}]
    T011[T-011: {{ TASK_11_NAME }}]
    T012[T-012: {{ TASK_12_NAME }}]

    T001 --> T002
    T001 --> T003
    T002 --> T004
    T002 --> T005
    T003 --> T011
    T004 --> T006
    T004 --> T007
    T005 --> T007
    T006 --> T008
    T007 --> T009
    T008 --> T010
    T009 --> T010
    T010 --> T012
    T011 --> T012
```

### 关键路径

```
{{ CRITICAL_PATH }}
```

**关键路径总工时**: {{ CRITICAL_PATH_HOURS }}

## 5. 资源计划

| 角色 | 人数 | 职责 | 技能要求 |
|------|------|------|----------|
| {{ ROLE_1 }} | {{ ROLE_1_COUNT }} | {{ ROLE_1_RESP }} | {{ ROLE_1_SKILLS }} |
| {{ ROLE_2 }} | {{ ROLE_2_COUNT }} | {{ ROLE_2_RESP }} | {{ ROLE_2_SKILLS }} |
| {{ ROLE_3 }} | {{ ROLE_3_COUNT }} | {{ ROLE_3_RESP }} | {{ ROLE_3_SKILLS }} |
| {{ ROLE_4 }} | {{ ROLE_4_COUNT }} | {{ ROLE_4_RESP }} | {{ ROLE_4_SKILLS }} |
| {{ ROLE_5 }} | {{ ROLE_5_COUNT }} | {{ ROLE_5_RESP }} | {{ ROLE_5_SKILLS }} |

### 团队组成

| 团队 | 成员 | 汇报对象 | 沟通渠道 |
|------|------|----------|----------|
| {{ TEAM_1 }} | {{ TEAM_1_MEMBERS }} | {{ TEAM_1_REPORTS_TO }} | {{ TEAM_1_CHANNEL }} |
| {{ TEAM_2 }} | {{ TEAM_2_MEMBERS }} | {{ TEAM_2_REPORTS_TO }} | {{ TEAM_2_CHANNEL }} |
| {{ TEAM_3 }} | {{ TEAM_3_MEMBERS }} | {{ TEAM_3_REPORTS_TO }} | {{ TEAM_3_CHANNEL }} |

## 6. 各阶段 Definition of Done

### {{ PHASE_1_NAME }}

- [ ] {{ PHASE_1_DOD_1 }}
- [ ] {{ PHASE_1_DOD_2 }}
- [ ] {{ PHASE_1_DOD_3 }}
- [ ] {{ PHASE_1_DOD_4 }}

### {{ PHASE_2_NAME }}

- [ ] {{ PHASE_2_DOD_1 }}
- [ ] {{ PHASE_2_DOD_2 }}
- [ ] {{ PHASE_2_DOD_3 }}
- [ ] {{ PHASE_2_DOD_4 }}

### {{ PHASE_3_NAME }}

- [ ] {{ PHASE_3_DOD_1 }}
- [ ] {{ PHASE_3_DOD_2 }}
- [ ] {{ PHASE_3_DOD_3 }}
- [ ] {{ PHASE_3_DOD_4 }}

### {{ PHASE_4_NAME }}

- [ ] {{ PHASE_4_DOD_1 }}
- [ ] {{ PHASE_4_DOD_2 }}
- [ ] {{ PHASE_4_DOD_3 }}
- [ ] {{ PHASE_4_DOD_4 }}

### {{ PHASE_5_NAME }}

- [ ] {{ PHASE_5_DOD_1 }}
- [ ] {{ PHASE_5_DOD_2 }}
- [ ] {{ PHASE_5_DOD_3 }}
- [ ] {{ PHASE_5_DOD_4 }}

## 7. 沟通计划

| 会议/活动 | 频率 | 参与者 | 目的 | 时长 |
|-----------|------|--------|------|------|
| {{ MEETING_1_NAME }} | {{ MEETING_1_FREQ }} | {{ MEETING_1_ATTENDEES }} | {{ MEETING_1_PURPOSE }} | {{ MEETING_1_DURATION }} |
| {{ MEETING_2_NAME }} | {{ MEETING_2_FREQ }} | {{ MEETING_2_ATTENDEES }} | {{ MEETING_2_PURPOSE }} | {{ MEETING_2_DURATION }} |
| {{ MEETING_3_NAME }} | {{ MEETING_3_FREQ }} | {{ MEETING_3_ATTENDEES }} | {{ MEETING_3_PURPOSE }} | {{ MEETING_3_DURATION }} |
| {{ MEETING_4_NAME }} | {{ MEETING_4_FREQ }} | {{ MEETING_4_ATTENDEES }} | {{ MEETING_4_PURPOSE }} | {{ MEETING_4_DURATION }} |

## 8. 进度跟踪

### 8.1 燃尽图数据 (示例)

| 周次 | 计划剩余 | 实际剩余 | 偏差 | 备注 |
|------|----------|----------|------|------|
| W1 | {{ BURN_W1_PLAN }} | {{ BURN_W1_ACTUAL }} | {{ BURN_W1_DEV }} | {{ BURN_W1_NOTES }} |
| W2 | {{ BURN_W2_PLAN }} | {{ BURN_W2_ACTUAL }} | {{ BURN_W2_DEV }} | {{ BURN_W2_NOTES }} |
| W3 | {{ BURN_W3_PLAN }} | {{ BURN_W3_ACTUAL }} | {{ BURN_W3_DEV }} | {{ BURN_W3_NOTES }} |
| W4 | {{ BURN_W4_PLAN }} | {{ BURN_W4_ACTUAL }} | {{ BURN_W4_DEV }} | {{ BURN_W4_NOTES }} |

### 8.2 跟踪工具

- **项目管理**: {{ PM_TOOL }}
- **任务看板**: {{ BOARD_URL }}
- **时间跟踪**: {{ TIME_TRACKING }}
- **文档协作**: {{ DOC_COLLAB }}

<!-- AI-NATIVE:START -->
## 9. AI Agent 调度策略

### 9.1 任务分配矩阵

| 任务组 | 负责 Agent | 并行/串行 | 预计耗时 | 前置条件 |
|--------|------------|-----------|----------|----------|
| {{ AGENT_TASK_GROUP_1 }} | {{ AGENT_TASK_AGENT_1 }} | {{ AGENT_TASK_MODE_1 }} | {{ AGENT_TASK_DUR_1 }} | {{ AGENT_TASK_PRE_1 }} |
| {{ AGENT_TASK_GROUP_2 }} | {{ AGENT_TASK_AGENT_2 }} | {{ AGENT_TASK_MODE_2 }} | {{ AGENT_TASK_DUR_2 }} | {{ AGENT_TASK_PRE_2 }} |
| {{ AGENT_TASK_GROUP_3 }} | {{ AGENT_TASK_AGENT_3 }} | {{ AGENT_TASK_MODE_3 }} | {{ AGENT_TASK_DUR_3 }} | {{ AGENT_TASK_PRE_3 }} |
| {{ AGENT_TASK_GROUP_4 }} | {{ AGENT_TASK_AGENT_4 }} | {{ AGENT_TASK_MODE_4 }} | {{ AGENT_TASK_DUR_4 }} | {{ AGENT_TASK_PRE_4 }} |
| {{ AGENT_TASK_GROUP_5 }} | {{ AGENT_TASK_AGENT_5 }} | {{ AGENT_TASK_MODE_5 }} | {{ AGENT_TASK_DUR_5 }} | {{ AGENT_TASK_PRE_5 }} |

### 9.2 调度模式推荐

| 模块数 | 推荐模式 | 理由 |
|--------|----------|------|
| 1-3 模块 | {{ MODE_SMALL }} | {{ MODE_SMALL_RATIONALE }} |
| 4-7 模块 | {{ MODE_MEDIUM }} | {{ MODE_MEDIUM_RATIONALE }} |
| 8+ 模块 | {{ MODE_LARGE }} | {{ MODE_LARGE_RATIONALE }} |

### 9.3 并行执行时间表

```mermaid
gantt
    title Agent 并行执行计划
    dateFormat  YYYY-MM-DD
    section {{ GANTT_SECTION_1 }}
    {{ GANTT_TASK_1_1 }} :{{ GANTT_TASK_1_1_STATUS }}, {{ GANTT_TASK_1_1_ID }}, {{ GANTT_TASK_1_1_START }}, {{ GANTT_TASK_1_1_DUR }}
    {{ GANTT_TASK_1_2 }} :{{ GANTT_TASK_1_2_STATUS }}, {{ GANTT_TASK_1_2_ID }}, {{ GANTT_TASK_1_2_START }}, {{ GANTT_TASK_1_2_DUR }}
    section {{ GANTT_SECTION_2 }}
    {{ GANTT_TASK_2_1 }} :{{ GANTT_TASK_2_1_STATUS }}, {{ GANTT_TASK_2_1_ID }}, {{ GANTT_TASK_2_1_START }}, {{ GANTT_TASK_2_1_DUR }}
    {{ GANTT_TASK_2_2 }} :{{ GANTT_TASK_2_2_STATUS }}, {{ GANTT_TASK_2_2_ID }}, {{ GANTT_TASK_2_2_START }}, {{ GANTT_TASK_2_2_DUR }}
    section {{ GANTT_SECTION_3 }}
    {{ GANTT_TASK_3_1 }} :{{ GANTT_TASK_3_1_STATUS }}, {{ GANTT_TASK_3_1_ID }}, {{ GANTT_TASK_3_1_START }}, {{ GANTT_TASK_3_1_DUR }}
    {{ GANTT_TASK_3_2 }} :{{ GANTT_TASK_3_2_STATUS }}, {{ GANTT_TASK_3_2_ID }}, {{ GANTT_TASK_3_2_START }}, {{ GANTT_TASK_3_2_DUR }}
```

### 9.4 Agent 执行规则

- **重试策略**: {{ AGENT_RETRY_STRATEGY }}
- **超时处理**: {{ AGENT_TIMEOUT_HANDLING }}
- **结果合并**: {{ AGENT_RESULT_MERGE }}
- **冲突解决**: {{ AGENT_CONFLICT_RESOLUTION }}
- **人工介入触发**: {{ AGENT_HUMAN_INTERVENTION }}

### 9.5 Agent 工作流定义

```yaml
workflow:
  name: "{{ WORKFLOW_NAME }}"
  version: "{{ WORKFLOW_VERSION }}"
  stages:
    - stage: "{{ WORKFLOW_STAGE_1 }}"
      agent: "{{ WORKFLOW_STAGE_1_AGENT }}"
      parallel: {{ WORKFLOW_STAGE_1_PARALLEL }}
      tasks:
        - "{{ WORKFLOW_STAGE_1_TASK_1 }}"
        - "{{ WORKFLOW_STAGE_1_TASK_2 }}"
      review_gate: "{{ WORKFLOW_STAGE_1_GATE }}"

    - stage: "{{ WORKFLOW_STAGE_2 }}"
      agent: "{{ WORKFLOW_STAGE_2_AGENT }}"
      depends_on: ["{{ WORKFLOW_STAGE_1 }}"]
      parallel: {{ WORKFLOW_STAGE_2_PARALLEL }}
      tasks:
        - "{{ WORKFLOW_STAGE_2_TASK_1 }}"
        - "{{ WORKFLOW_STAGE_2_TASK_2 }}"
        - "{{ WORKFLOW_STAGE_2_TASK_3 }}"
      review_gate: "{{ WORKFLOW_STAGE_2_GATE }}"

    - stage: "{{ WORKFLOW_STAGE_3 }}"
      agent: "{{ WORKFLOW_STAGE_3_AGENT }}"
      depends_on: ["{{ WORKFLOW_STAGE_2 }}"]
      parallel: {{ WORKFLOW_STAGE_3_PARALLEL }}
      tasks:
        - "{{ WORKFLOW_STAGE_3_TASK_1 }}"
      review_gate: "{{ WORKFLOW_STAGE_3_GATE }}"
```
<!-- AI-NATIVE:END -->
