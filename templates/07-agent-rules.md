---
template_version: 1.0.0
required: false
depends_on: ["03-architecture", "06-ai-spec"]
ai_native_fields: 6
estimated_minutes: 30
---

# {{ PROJECT_NAME }} — Agent 规则与工具定义

> **填写指南**: 定义项目中所有 AI Agent 的角色、工具集、SOP 和权限边界。

## 1. Agent 角色定义

| 属性 | {{ AGENT_1_NAME }} | {{ AGENT_2_NAME }} | {{ AGENT_3_NAME }} | {{ AGENT_4_NAME }} | {{ AGENT_5_NAME }} |
|------|--------|--------|--------|--------|--------|
| **图标** | {{ AGENT_1_ICON }} | {{ AGENT_2_ICON }} | {{ AGENT_3_ICON }} | {{ AGENT_4_ICON }} | {{ AGENT_5_ICON }} |
| **职责** | {{ AGENT_1_RESP }} | {{ AGENT_2_RESP }} | {{ AGENT_3_RESP }} | {{ AGENT_4_RESP }} | {{ AGENT_5_RESP }} |
| **工具集** | {{ AGENT_1_TOOLS }} | {{ AGENT_2_TOOLS }} | {{ AGENT_3_TOOLS }} | {{ AGENT_4_TOOLS }} | {{ AGENT_5_TOOLS }} |
| **模型** | {{ AGENT_1_MODEL }} | {{ AGENT_2_MODEL }} | {{ AGENT_3_MODEL }} | {{ AGENT_4_MODEL }} | {{ AGENT_5_MODEL }} |
| **最大并发** | {{ AGENT_1_CONCURRENCY }} | {{ AGENT_2_CONCURRENCY }} | {{ AGENT_3_CONCURRENCY }} | {{ AGENT_4_CONCURRENCY }} | {{ AGENT_5_CONCURRENCY }} |
| **超时时间** | {{ AGENT_1_TIMEOUT }} | {{ AGENT_2_TIMEOUT }} | {{ AGENT_3_TIMEOUT }} | {{ AGENT_4_TIMEOUT }} | {{ AGENT_5_TIMEOUT }} |

### {{ AGENT_1_NAME }} 详细定义

- **System Prompt 概要**: {{ AGENT_1_SYS_PROMPT }}
- **输入 Schema**: {{ AGENT_1_INPUT_SCHEMA }}
- **输出 Schema**: {{ AGENT_1_OUTPUT_SCHEMA }}
- **上下文窗口需求**: {{ AGENT_1_CONTEXT_WINDOW }}
- **可调用的其他 Agent**: {{ AGENT_1_SUB_AGENTS }}
- **禁止操作**: {{ AGENT_1_FORBIDDEN }}

### {{ AGENT_2_NAME }} 详细定义

- **System Prompt 概要**: {{ AGENT_2_SYS_PROMPT }}
- **输入 Schema**: {{ AGENT_2_INPUT_SCHEMA }}
- **输出 Schema**: {{ AGENT_2_OUTPUT_SCHEMA }}
- **上下文窗口需求**: {{ AGENT_2_CONTEXT_WINDOW }}
- **可调用的其他 Agent**: {{ AGENT_2_SUB_AGENTS }}
- **禁止操作**: {{ AGENT_2_FORBIDDEN }}

### {{ AGENT_3_NAME }} 详细定义

- **System Prompt 概要**: {{ AGENT_3_SYS_PROMPT }}
- **输入 Schema**: {{ AGENT_3_INPUT_SCHEMA }}
- **输出 Schema**: {{ AGENT_3_OUTPUT_SCHEMA }}
- **上下文窗口需求**: {{ AGENT_3_CONTEXT_WINDOW }}
- **可调用的其他 Agent**: {{ AGENT_3_SUB_AGENTS }}
- **禁止操作**: {{ AGENT_3_FORBIDDEN }}

### {{ AGENT_4_NAME }} 详细定义

- **System Prompt 概要**: {{ AGENT_4_SYS_PROMPT }}
- **输入 Schema**: {{ AGENT_4_INPUT_SCHEMA }}
- **输出 Schema**: {{ AGENT_4_OUTPUT_SCHEMA }}
- **上下文窗口需求**: {{ AGENT_4_CONTEXT_WINDOW }}
- **可调用的其他 Agent**: {{ AGENT_4_SUB_AGENTS }}
- **禁止操作**: {{ AGENT_4_FORBIDDEN }}

### {{ AGENT_5_NAME }} 详细定义

- **System Prompt 概要**: {{ AGENT_5_SYS_PROMPT }}
- **输入 Schema**: {{ AGENT_5_INPUT_SCHEMA }}
- **输出 Schema**: {{ AGENT_5_OUTPUT_SCHEMA }}
- **上下文窗口需求**: {{ AGENT_5_CONTEXT_WINDOW }}
- **可调用的其他 Agent**: {{ AGENT_5_SUB_AGENTS }}
- **禁止操作**: {{ AGENT_5_FORBIDDEN }}

## 2. 工具定义

### Tool 1: {{ TOOL_1_NAME }}

| 属性 | 值 |
|------|-----|
| **描述** | {{ TOOL_1_DESC }} |
| **安全级别** | {{ TOOL_1_SECURITY }} |
| **超时** | {{ TOOL_1_TIMEOUT }} |
| **重试** | {{ TOOL_1_RETRY }} |

**参数**:

| 参数 | 类型 | 必填 | 描述 | 示例 |
|------|------|------|------|------|
| {{ TOOL_1_PARAM_1_NAME }} | {{ TOOL_1_PARAM_1_TYPE }} | {{ TOOL_1_PARAM_1_REQ }} | {{ TOOL_1_PARAM_1_DESC }} | {{ TOOL_1_PARAM_1_EXAMPLE }} |
| {{ TOOL_1_PARAM_2_NAME }} | {{ TOOL_1_PARAM_2_TYPE }} | {{ TOOL_1_PARAM_2_REQ }} | {{ TOOL_1_PARAM_2_DESC }} | {{ TOOL_1_PARAM_2_EXAMPLE }} |

**返回值**: {{ TOOL_1_RETURNS }}

### Tool 2: {{ TOOL_2_NAME }}

| 属性 | 值 |
|------|-----|
| **描述** | {{ TOOL_2_DESC }} |
| **安全级别** | {{ TOOL_2_SECURITY }} |
| **超时** | {{ TOOL_2_TIMEOUT }} |
| **重试** | {{ TOOL_2_RETRY }} |

**参数**:

| 参数 | 类型 | 必填 | 描述 | 示例 |
|------|------|------|------|------|
| {{ TOOL_2_PARAM_1_NAME }} | {{ TOOL_2_PARAM_1_TYPE }} | {{ TOOL_2_PARAM_1_REQ }} | {{ TOOL_2_PARAM_1_DESC }} | {{ TOOL_2_PARAM_1_EXAMPLE }} |

**返回值**: {{ TOOL_2_RETURNS }}

### Tool 3: {{ TOOL_3_NAME }}

| 属性 | 值 |
|------|-----|
| **描述** | {{ TOOL_3_DESC }} |
| **安全级别** | {{ TOOL_3_SECURITY }} |
| **超时** | {{ TOOL_3_TIMEOUT }} |
| **重试** | {{ TOOL_3_RETRY }} |

**参数**:

| 参数 | 类型 | 必填 | 描述 | 示例 |
|------|------|------|------|------|
| {{ TOOL_3_PARAM_1_NAME }} | {{ TOOL_3_PARAM_1_TYPE }} | {{ TOOL_3_PARAM_1_REQ }} | {{ TOOL_3_PARAM_1_DESC }} | {{ TOOL_3_PARAM_1_EXAMPLE }} |
| {{ TOOL_3_PARAM_2_NAME }} | {{ TOOL_3_PARAM_2_TYPE }} | {{ TOOL_3_PARAM_2_REQ }} | {{ TOOL_3_PARAM_2_DESC }} | {{ TOOL_3_PARAM_2_EXAMPLE }} |
| {{ TOOL_3_PARAM_3_NAME }} | {{ TOOL_3_PARAM_3_TYPE }} | {{ TOOL_3_PARAM_3_REQ }} | {{ TOOL_3_PARAM_3_DESC }} | {{ TOOL_3_PARAM_3_EXAMPLE }} |

**返回值**: {{ TOOL_3_RETURNS }}

### Tool 4: {{ TOOL_4_NAME }}

| 属性 | 值 |
|------|-----|
| **描述** | {{ TOOL_4_DESC }} |
| **安全级别** | {{ TOOL_4_SECURITY }} |
| **超时** | {{ TOOL_4_TIMEOUT }} |
| **重试** | {{ TOOL_4_RETRY }} |

**参数**:

| 参数 | 类型 | 必填 | 描述 | 示例 |
|------|------|------|------|------|
| {{ TOOL_4_PARAM_1_NAME }} | {{ TOOL_4_PARAM_1_TYPE }} | {{ TOOL_4_PARAM_1_REQ }} | {{ TOOL_4_PARAM_1_DESC }} | {{ TOOL_4_PARAM_1_EXAMPLE }} |
| {{ TOOL_4_PARAM_2_NAME }} | {{ TOOL_4_PARAM_2_TYPE }} | {{ TOOL_4_PARAM_2_REQ }} | {{ TOOL_4_PARAM_2_DESC }} | {{ TOOL_4_PARAM_2_EXAMPLE }} |

**返回值**: {{ TOOL_4_RETURNS }}

### Tool 5: {{ TOOL_5_NAME }}

| 属性 | 值 |
|------|-----|
| **描述** | {{ TOOL_5_DESC }} |
| **安全级别** | {{ TOOL_5_SECURITY }} |
| **超时** | {{ TOOL_5_TIMEOUT }} |
| **重试** | {{ TOOL_5_RETRY }} |

**参数**:

| 参数 | 类型 | 必填 | 描述 | 示例 |
|------|------|------|------|------|
| {{ TOOL_5_PARAM_1_NAME }} | {{ TOOL_5_PARAM_1_TYPE }} | {{ TOOL_5_PARAM_1_REQ }} | {{ TOOL_5_PARAM_1_DESC }} | {{ TOOL_5_PARAM_1_EXAMPLE }} |

**返回值**: {{ TOOL_5_RETURNS }}

### Tool 6: {{ TOOL_6_NAME }}

| 属性 | 值 |
|------|-----|
| **描述** | {{ TOOL_6_DESC }} |
| **安全级别** | {{ TOOL_6_SECURITY }} |
| **超时** | {{ TOOL_6_TIMEOUT }} |
| **重试** | {{ TOOL_6_RETRY }} |

**参数**:

| 参数 | 类型 | 必填 | 描述 | 示例 |
|------|------|------|------|------|
| {{ TOOL_6_PARAM_1_NAME }} | {{ TOOL_6_PARAM_1_TYPE }} | {{ TOOL_6_PARAM_1_REQ }} | {{ TOOL_6_PARAM_1_DESC }} | {{ TOOL_6_PARAM_1_EXAMPLE }} |
| {{ TOOL_6_PARAM_2_NAME }} | {{ TOOL_6_PARAM_2_TYPE }} | {{ TOOL_6_PARAM_2_REQ }} | {{ TOOL_6_PARAM_2_DESC }} | {{ TOOL_6_PARAM_2_EXAMPLE }} |

**返回值**: {{ TOOL_6_RETURNS }}

### Tool 7: {{ TOOL_7_NAME }}

| 属性 | 值 |
|------|-----|
| **描述** | {{ TOOL_7_DESC }} |
| **安全级别** | {{ TOOL_7_SECURITY }} |
| **超时** | {{ TOOL_7_TIMEOUT }} |
| **重试** | {{ TOOL_7_RETRY }} |

**参数**:

| 参数 | 类型 | 必填 | 描述 | 示例 |
|------|------|------|------|------|
| {{ TOOL_7_PARAM_1_NAME }} | {{ TOOL_7_PARAM_1_TYPE }} | {{ TOOL_7_PARAM_1_REQ }} | {{ TOOL_7_PARAM_1_DESC }} | {{ TOOL_7_PARAM_1_EXAMPLE }} |
| {{ TOOL_7_PARAM_2_NAME }} | {{ TOOL_7_PARAM_2_TYPE }} | {{ TOOL_7_PARAM_2_REQ }} | {{ TOOL_7_PARAM_2_DESC }} | {{ TOOL_7_PARAM_2_EXAMPLE }} |

**返回值**: {{ TOOL_7_RETURNS }}

### Tool 8: {{ TOOL_8_NAME }}

| 属性 | 值 |
|------|-----|
| **描述** | {{ TOOL_8_DESC }} |
| **安全级别** | {{ TOOL_8_SECURITY }} |
| **超时** | {{ TOOL_8_TIMEOUT }} |
| **重试** | {{ TOOL_8_RETRY }} |

**参数**:

| 参数 | 类型 | 必填 | 描述 | 示例 |
|------|------|------|------|------|
| {{ TOOL_8_PARAM_1_NAME }} | {{ TOOL_8_PARAM_1_TYPE }} | {{ TOOL_8_PARAM_1_REQ }} | {{ TOOL_8_PARAM_1_DESC }} | {{ TOOL_8_PARAM_1_EXAMPLE }} |
| {{ TOOL_8_PARAM_2_NAME }} | {{ TOOL_8_PARAM_2_TYPE }} | {{ TOOL_8_PARAM_2_REQ }} | {{ TOOL_8_PARAM_2_DESC }} | {{ TOOL_8_PARAM_2_EXAMPLE }} |
| {{ TOOL_8_PARAM_3_NAME }} | {{ TOOL_8_PARAM_3_TYPE }} | {{ TOOL_8_PARAM_3_REQ }} | {{ TOOL_8_PARAM_3_DESC }} | {{ TOOL_8_PARAM_3_EXAMPLE }} |

**返回值**: {{ TOOL_8_RETURNS }}

## 3. 标准作业程序 (SOP)

### 3.1 SOP-001: {{ SOP_1_NAME }}

**触发条件**: {{ SOP_1_TRIGGER }}

**流程**:

1. **{{ SOP_1_STEP_1_NAME }}**: {{ SOP_1_STEP_1_DESC }}
   - 负责 Agent: {{ SOP_1_STEP_1_AGENT }}
   - 预期输出: {{ SOP_1_STEP_1_OUTPUT }}
   - 验证方式: {{ SOP_1_STEP_1_VERIFY }}

2. **{{ SOP_1_STEP_2_NAME }}**: {{ SOP_1_STEP_2_DESC }}
   - 负责 Agent: {{ SOP_1_STEP_2_AGENT }}
   - 预期输出: {{ SOP_1_STEP_2_OUTPUT }}
   - 验证方式: {{ SOP_1_STEP_2_VERIFY }}

3. **{{ SOP_1_STEP_3_NAME }}**: {{ SOP_1_STEP_3_DESC }}
   - 负责 Agent: {{ SOP_1_STEP_3_AGENT }}
   - 预期输出: {{ SOP_1_STEP_3_OUTPUT }}
   - 验证方式: {{ SOP_1_STEP_3_VERIFY }}

4. **{{ SOP_1_STEP_4_NAME }}**: {{ SOP_1_STEP_4_DESC }}
   - 负责 Agent: {{ SOP_1_STEP_4_AGENT }}
   - 预期输出: {{ SOP_1_STEP_4_OUTPUT }}
   - 验证方式: {{ SOP_1_STEP_4_VERIFY }}

**异常处理**: {{ SOP_1_EXCEPTION }}

### 3.2 SOP-002: {{ SOP_2_NAME }}

**触发条件**: {{ SOP_2_TRIGGER }}

**流程**:

1. **{{ SOP_2_STEP_1_NAME }}**: {{ SOP_2_STEP_1_DESC }}
   - 负责 Agent: {{ SOP_2_STEP_1_AGENT }}
   - 预期输出: {{ SOP_2_STEP_1_OUTPUT }}
   - 验证方式: {{ SOP_2_STEP_1_VERIFY }}

2. **{{ SOP_2_STEP_2_NAME }}**: {{ SOP_2_STEP_2_DESC }}
   - 负责 Agent: {{ SOP_2_STEP_2_AGENT }}
   - 预期输出: {{ SOP_2_STEP_2_OUTPUT }}
   - 验证方式: {{ SOP_2_STEP_2_VERIFY }}

3. **{{ SOP_2_STEP_3_NAME }}**: {{ SOP_2_STEP_3_DESC }}
   - 负责 Agent: {{ SOP_2_STEP_3_AGENT }}
   - 预期输出: {{ SOP_2_STEP_3_OUTPUT }}
   - 验证方式: {{ SOP_2_STEP_3_VERIFY }}

**异常处理**: {{ SOP_2_EXCEPTION }}

### 3.3 SOP-003: {{ SOP_3_NAME }}

**触发条件**: {{ SOP_3_TRIGGER }}

**流程**:

1. **{{ SOP_3_STEP_1_NAME }}**: {{ SOP_3_STEP_1_DESC }}
   - 负责 Agent: {{ SOP_3_STEP_1_AGENT }}
   - 预期输出: {{ SOP_3_STEP_1_OUTPUT }}
   - 验证方式: {{ SOP_3_STEP_1_VERIFY }}

2. **{{ SOP_3_STEP_2_NAME }}**: {{ SOP_3_STEP_2_DESC }}
   - 负责 Agent: {{ SOP_3_STEP_2_AGENT }}
   - 预期输出: {{ SOP_3_STEP_2_OUTPUT }}
   - 验证方式: {{ SOP_3_STEP_2_VERIFY }}

3. **{{ SOP_3_STEP_3_NAME }}**: {{ SOP_3_STEP_3_DESC }}
   - 负责 Agent: {{ SOP_3_STEP_3_AGENT }}
   - 预期输出: {{ SOP_3_STEP_3_OUTPUT }}
   - 验证方式: {{ SOP_3_STEP_3_VERIFY }}

**异常处理**: {{ SOP_3_EXCEPTION }}

## 4. 升级路径

```mermaid
graph TD
    A[{{ LEVEL_1_AGENT }}] -->|{{ ESCALATION_1_COND }}| B[{{ LEVEL_2_REVIEWER }}]
    B -->|{{ ESCALATION_2_COND }}| C[{{ LEVEL_3_HUMAN }}]
    C -->|{{ RESOLUTION_PATH }}| D[{{ RESOLUTION_ACTION }}]
```

### 升级规则

| 层级 | 角色 | 决策权限 | 响应 SLA | 可处理的最大风险等级 |
|------|------|----------|----------|---------------------|
| L1 | {{ LEVEL_1_AGENT }} | {{ LEVEL_1_AUTH }} | {{ LEVEL_1_SLA }} | {{ LEVEL_1_RISK }} |
| L2 | {{ LEVEL_2_REVIEWER }} | {{ LEVEL_2_AUTH }} | {{ LEVEL_2_SLA }} | {{ LEVEL_2_RISK }} |
| L3 | {{ LEVEL_3_HUMAN }} | {{ LEVEL_3_AUTH }} | {{ LEVEL_3_SLA }} | {{ LEVEL_3_RISK }} |

### 升级条件清单

| 条件 ID | 条件描述 | 触发升级到 | 示例场景 |
|---------|----------|------------|----------|
| ESC-001 | {{ ESC_1_DESC }} | {{ ESC_1_TARGET }} | {{ ESC_1_EXAMPLE }} |
| ESC-002 | {{ ESC_2_DESC }} | {{ ESC_2_TARGET }} | {{ ESC_2_EXAMPLE }} |
| ESC-003 | {{ ESC_3_DESC }} | {{ ESC_3_TARGET }} | {{ ESC_3_EXAMPLE }} |
| ESC-004 | {{ ESC_4_DESC }} | {{ ESC_4_TARGET }} | {{ ESC_4_EXAMPLE }} |

## 5. 权限矩阵

| Agent | 读取代码 | 写入文件 | 执行命令 | 网络调用 | 调用子 Agent | 删除资源 | 修改配置 |
|-------|----------|----------|----------|----------|-------------|----------|----------|
| {{ AGENT_1_NAME }} | {{ AGENT_1_PERM_READ }} | {{ AGENT_1_PERM_WRITE }} | {{ AGENT_1_PERM_EXEC }} | {{ AGENT_1_PERM_NET }} | {{ AGENT_1_PERM_SUB }} | {{ AGENT_1_PERM_DEL }} | {{ AGENT_1_PERM_CFG }} |
| {{ AGENT_2_NAME }} | {{ AGENT_2_PERM_READ }} | {{ AGENT_2_PERM_WRITE }} | {{ AGENT_2_PERM_EXEC }} | {{ AGENT_2_PERM_NET }} | {{ AGENT_2_PERM_SUB }} | {{ AGENT_2_PERM_DEL }} | {{ AGENT_2_PERM_CFG }} |
| {{ AGENT_3_NAME }} | {{ AGENT_3_PERM_READ }} | {{ AGENT_3_PERM_WRITE }} | {{ AGENT_3_PERM_EXEC }} | {{ AGENT_3_PERM_NET }} | {{ AGENT_3_PERM_SUB }} | {{ AGENT_3_PERM_DEL }} | {{ AGENT_3_PERM_CFG }} |
| {{ AGENT_4_NAME }} | {{ AGENT_4_PERM_READ }} | {{ AGENT_4_PERM_WRITE }} | {{ AGENT_4_PERM_EXEC }} | {{ AGENT_4_PERM_NET }} | {{ AGENT_4_PERM_SUB }} | {{ AGENT_4_PERM_DEL }} | {{ AGENT_4_PERM_CFG }} |
| {{ AGENT_5_NAME }} | {{ AGENT_5_PERM_READ }} | {{ AGENT_5_PERM_WRITE }} | {{ AGENT_5_PERM_EXEC }} | {{ AGENT_5_PERM_NET }} | {{ AGENT_5_PERM_SUB }} | {{ AGENT_5_PERM_DEL }} | {{ AGENT_5_PERM_CFG }} |

### 权限边界说明

| 权限 | 说明 | 授予原则 |
|------|------|----------|
| 读取代码 | {{ PERM_READ_DESC }} | {{ PERM_READ_PRINCIPLE }} |
| 写入文件 | {{ PERM_WRITE_DESC }} | {{ PERM_WRITE_PRINCIPLE }} |
| 执行命令 | {{ PERM_EXEC_DESC }} | {{ PERM_EXEC_PRINCIPLE }} |
| 网络调用 | {{ PERM_NET_DESC }} | {{ PERM_NET_PRINCIPLE }} |
| 调用子 Agent | {{ PERM_SUB_DESC }} | {{ PERM_SUB_PRINCIPLE }} |
| 删除资源 | {{ PERM_DEL_DESC }} | {{ PERM_DEL_PRINCIPLE }} |
| 修改配置 | {{ PERM_CFG_DESC }} | {{ PERM_CFG_PRINCIPLE }} |

<!-- AI-NATIVE:START -->
## 6. AI-Native 扩展

### 6.1 Skill 注册格式

```yaml
skills:
  - name: "{{ SKILL_1_NAME }}"
    version: "{{ SKILL_1_VERSION }}"
    description: "{{ SKILL_1_DESC }}"
    triggers:
      - "{{ SKILL_1_TRIGGER_1 }}"
      - "{{ SKILL_1_TRIGGER_2 }}"
    agent_binding: "{{ SKILL_1_AGENT }}"
    tools_required:
      - "{{ SKILL_1_TOOL_1 }}"
      - "{{ SKILL_1_TOOL_2 }}"
    permissions:
      - "{{ SKILL_1_PERM_1 }}"
    input_schema:
      type: object
      properties:
        {{ SKILL_1_INPUT_PROP_1 }}:
          type: {{ SKILL_1_INPUT_TYPE_1 }}
          description: "{{ SKILL_1_INPUT_DESC_1 }}"
      required:
        - "{{ SKILL_1_REQUIRED_INPUT }}"

  - name: "{{ SKILL_2_NAME }}"
    version: "{{ SKILL_2_VERSION }}"
    description: "{{ SKILL_2_DESC }}"
    triggers:
      - "{{ SKILL_2_TRIGGER_1 }}"
    agent_binding: "{{ SKILL_2_AGENT }}"
    tools_required:
      - "{{ SKILL_2_TOOL_1 }}"
    permissions:
      - "{{ SKILL_2_PERM_1 }}"
    input_schema:
      type: object
      properties:
        {{ SKILL_2_INPUT_PROP_1 }}:
          type: {{ SKILL_2_INPUT_TYPE_1 }}
          description: "{{ SKILL_2_INPUT_DESC_1 }}"
      required:
        - "{{ SKILL_2_REQUIRED_INPUT }}"

  - name: "{{ SKILL_3_NAME }}"
    version: "{{ SKILL_3_VERSION }}"
    description: "{{ SKILL_3_DESC }}"
    triggers:
      - "{{ SKILL_3_TRIGGER_1 }}"
      - "{{ SKILL_3_TRIGGER_2 }}"
    agent_binding: "{{ SKILL_3_AGENT }}"
    tools_required:
      - "{{ SKILL_3_TOOL_1 }}"
      - "{{ SKILL_3_TOOL_2 }}"
      - "{{ SKILL_3_TOOL_3 }}"
    permissions:
      - "{{ SKILL_3_PERM_1 }}"
      - "{{ SKILL_3_PERM_2 }}"
    input_schema:
      type: object
      properties:
        {{ SKILL_3_INPUT_PROP_1 }}:
          type: {{ SKILL_3_INPUT_TYPE_1 }}
          description: "{{ SKILL_3_INPUT_DESC_1 }}"
        {{ SKILL_3_INPUT_PROP_2 }}:
          type: {{ SKILL_3_INPUT_TYPE_2 }}
          description: "{{ SKILL_3_INPUT_DESC_2 }}"
      required:
        - "{{ SKILL_3_REQUIRED_INPUT }}"
```

### 6.2 Agent 间 Handoff 协议

```json
{
  "handoff_protocol": "{{ HANDOFF_PROTOCOL }}",
  "message_format": {
    "handoff_id": "{{ HANDOFF_ID_PLACEHOLDER }}",
    "from_agent": "{{ HANDOFF_FROM_PLACEHOLDER }}",
    "to_agent": "{{ HANDOFF_TO_PLACEHOLDER }}",
    "task": {
      "type": "{{ HANDOFF_TASK_TYPE }}",
      "payload": "{{ HANDOFF_PAYLOAD }}",
      "priority": "{{ HANDOFF_PRIORITY }}"
    },
    "context": {
      "session_id": "{{ HANDOFF_SESSION }}",
      "history_summary": "{{ HANDOFF_HISTORY }}",
      "artifacts": "{{ HANDOFF_ARTIFACTS }}"
    },
    "expectations": {
      "deadline": "{{ HANDOFF_DEADLINE }}",
      "output_format": "{{ HANDOFF_OUTPUT_FORMAT }}",
      "callback_agent": "{{ HANDOFF_CALLBACK }}"
    }
  }
}
```

### 6.3 多 Agent 协作拓扑

```mermaid
graph TD
    O[{{ ORCHESTRATOR_AGENT }}] -->|{{ ORCH_DISPATCH_1 }}| A1[{{ WORKER_AGENT_1 }}]
    O -->|{{ ORCH_DISPATCH_2 }}| A2[{{ WORKER_AGENT_2 }}]
    O -->|{{ ORCH_DISPATCH_3 }}| A3[{{ WORKER_AGENT_3 }}]
    A1 -->|{{ HANDOFF_1 }}| A2
    A2 -->|{{ HANDOFF_2 }}| A3
    A1 -->|{{ RESULT_1 }}| O
    A2 -->|{{ RESULT_2 }}| O
    A3 -->|{{ RESULT_3 }}| O
```
<!-- AI-NATIVE:END -->
