---
template_version: 1.0.0
required: true
depends_on: ["01-charter", "02-prd"]
ai_native_fields: 4
estimated_minutes: 30
---

# {{ PROJECT_NAME }} — System Architecture

> **填写指南**: 使用 C4 模型描述架构。用 Mermaid 语法绘制图表。

## 1. C4 Level 1: 系统上下文图

```mermaid
C4Context
    title System Context Diagram for {{ PROJECT_NAME }}
    Person(user, "{{ USER_ROLE }}", "{{ USER_DESC }}")
    System(project, "{{ PROJECT_NAME }}", "{{ SYSTEM_DESC }}")
    System_Ext(ext1, "{{ EXT_SYSTEM_1 }}", "{{ EXT_SYSTEM_1_DESC }}")
    Rel(user, project, "{{ USER_INTERACTION }}")
    Rel(project, ext1, "{{ SYSTEM_INTEGRATION }}")
```

## 2. C4 Level 2: 容器图

```mermaid
C4Container
    title Container Diagram for {{ PROJECT_NAME }}
    Person(user, "{{ USER_ROLE }}", "{{ USER_DESC }}")
    Container(web, "{{ WEB_APP }}", "{{ WEB_TECH }}", "{{ WEB_DESC }}")
    Container(api, "{{ API_SERVER }}", "{{ API_TECH }}", "{{ API_DESC }}")
    ContainerDb(db, "{{ DATABASE }}", "{{ DB_TECH }}", "{{ DB_DESC }}")
    Rel(user, web, "Uses", "{{ PROTOCOL }}")
    Rel(web, api, "API calls", "{{ API_PROTOCOL }}")
    Rel(api, db, "Read/Write", "{{ DB_PROTOCOL }}")
```

## 3. 模块分解

| 模块 | 职责 | 技术 | 接口 | 依赖 |
|------|------|------|------|------|
| {{ MOD1_NAME }} | {{ MOD1_RESP }} | {{ MOD1_TECH }} | {{ MOD1_IFACE }} | {{ MOD1_DEPS }} |
| {{ MOD2_NAME }} | {{ MOD2_RESP }} | {{ MOD2_TECH }} | {{ MOD2_IFACE }} | {{ MOD2_DEPS }} |
| {{ MOD3_NAME }} | {{ MOD3_RESP }} | {{ MOD3_TECH }} | {{ MOD3_IFACE }} | {{ MOD3_DEPS }} |
| {{ MOD4_NAME }} | {{ MOD4_RESP }} | {{ MOD4_TECH }} | {{ MOD4_IFACE }} | {{ MOD4_DEPS }} |

## 4. 技术栈详情

| 层级 | 选型 | 版本 | 用途 | 选型理由 |
|------|------|------|------|----------|
| {{ LAYER_1 }} | {{ TECH_1 }} | {{ VER_1 }} | {{ USE_1 }} | {{ WHY_1 }} |
| {{ LAYER_2 }} | {{ TECH_2 }} | {{ VER_2 }} | {{ USE_2 }} | {{ WHY_2 }} |
| {{ LAYER_3 }} | {{ TECH_3 }} | {{ VER_3 }} | {{ USE_3 }} | {{ WHY_3 }} |
| {{ LAYER_4 }} | {{ TECH_4 }} | {{ VER_4 }} | {{ USE_4 }} | {{ WHY_4 }} |

## 5. 部署拓扑

```mermaid
graph TD
    subgraph "{{ ENV_NAME }}"
        A[{{ COMPONENT_1 }}]
        B[{{ COMPONENT_2 }}]
        C[{{ COMPONENT_3 }}]
    end
    A --> B
    B --> C
```

## 6. 横切关注点

| 关注点 | 方案 | 工具/库 |
|--------|------|---------|
| 日志 | {{ LOG_SOLUTION }} | {{ LOG_TOOL }} |
| 监控 | {{ MONITOR_SOLUTION }} | {{ MONITOR_TOOL }} |
| 配置管理 | {{ CONFIG_SOLUTION }} | {{ CONFIG_TOOL }} |
| 错误处理 | {{ ERROR_SOLUTION }} | {{ ERROR_TOOL }} |
| 认证授权 | {{ AUTH_SOLUTION }} | {{ AUTH_TOOL }} |

## 7. 关键设计决策 (ADR)

### ADR-001: {{ ADR1_TITLE }}
- **状态**: {{ ADR1_STATUS }}
- **背景**: {{ ADR1_CONTEXT }}
- **决策**: {{ ADR1_DECISION }}
- **后果**: {{ ADR1_CONSEQUENCES }}

<!-- AI-NATIVE:START -->
## 8. AI Agent 架构

### Agent Pool

| Agent | 角色 | 工具集 | 模型 | 约束 |
|-------|------|--------|------|------|
| {{ AGENT1_NAME }} | {{ AGENT1_ROLE }} | {{ AGENT1_TOOLS }} | {{ AGENT1_MODEL }} | {{ AGENT1_CONSTRAINTS }} |
| {{ AGENT2_NAME }} | {{ AGENT2_ROLE }} | {{ AGENT2_TOOLS }} | {{ AGENT2_MODEL }} | {{ AGENT2_CONSTRAINTS }} |

### MCP Server 拓扑

```mermaid
graph LR
    CC[Claude Code] --> MCP1[{{ MCP_SERVER_1 }}]
    CC --> MCP2[{{ MCP_SERVER_2 }}]
    MCP1 --> EXT1[{{ EXT_RESOURCE_1 }}]
    MCP2 --> EXT2[{{ EXT_RESOURCE_2 }}]
```

### Skill 依赖图

```
arch-wizard (最高优先)
    └── 生成架构文档
brainstorming
    └── 创意工作前
multi-agent-workflow / orchestrate
    └── 复杂任务协作
```
<!-- AI-NATIVE:END -->
