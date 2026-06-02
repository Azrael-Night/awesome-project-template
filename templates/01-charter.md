---
template_version: 1.0.0
required: true
depends_on: []
ai_native_fields: 5
estimated_minutes: 15
---

# {{ PROJECT_NAME }} — Project Charter

> **填写指南**: 替换所有 `{{ ... }}` 占位符。方括号 `[...]` 表示选项，删除不需要的项。本模板约需 15 分钟填写。

## 1. 项目标识

| 属性 | 值 |
|------|-----|
| **项目名称** | {{ PROJECT_NAME }} |
| **代号** | {{ CODENAME }} |
| **版本** | {{ VERSION }} |
| **创建日期** | {{ CREATED_AT }} |
| **最后更新** | {{ UPDATED_AT }} |
| **作者/团队** | {{ AUTHOR }} |
| **仓库 URL** | {{ REPO_URL }} |

## 2. 项目愿景

> 一句话描述项目的核心价值。

{{ VISION }}

## 3. 目标 (SMART)

- [ ] **Goal 1**: {{ GOAL_1 }} — 衡量标准: {{ GOAL_1_METRIC }}
- [ ] **Goal 2**: {{ GOAL_2 }} — 衡量标准: {{ GOAL_2_METRIC }}
- [ ] **Goal 3**: {{ GOAL_3 }} — 衡量标准: {{ GOAL_3_METRIC }}

## 4. 非目标 (明确不做的)

- {{ NON_GOAL_1 }}
- {{ NON_GOAL_2 }}
- {{ NON_GOAL_3 }}

## 5. 干系人

| 角色 | 姓名/ID | 责任 | 联系 |
|------|---------|------|------|
| Product Owner | {{ PO_NAME }} | {{ PO_RESPONSIBILITY }} | {{ PO_CONTACT }} |
| Tech Lead | {{ TL_NAME }} | {{ TL_RESPONSIBILITY }} | {{ TL_CONTACT }} |
| Developer | {{ DEV_NAME }} | {{ DEV_RESPONSIBILITY }} | {{ DEV_CONTACT }} |

## 6. 成功指标

| 指标 | 目标值 | 测量方法 | 测量频率 |
|------|--------|----------|----------|
| {{ METRIC_1_NAME }} | {{ METRIC_1_TARGET }} | {{ METRIC_1_METHOD }} | {{ METRIC_1_FREQ }} |
| {{ METRIC_2_NAME }} | {{ METRIC_2_TARGET }} | {{ METRIC_2_METHOD }} | {{ METRIC_2_FREQ }} |

## 7. 技术栈偏好

| 层级 | 首选 | 备选 | 理由 |
|------|------|------|------|
| 语言 | {{ LANG }} | {{ LANG_ALT }} | {{ LANG_REASON }} |
| 框架 | {{ FRAMEWORK }} | {{ FRAMEWORK_ALT }} | {{ FRAMEWORK_REASON }} |
| 数据库 | {{ DB }} | {{ DB_ALT }} | {{ DB_REASON }} |
| 部署 | {{ DEPLOY }} | {{ DEPLOY_ALT }} | {{ DEPLOY_REASON }} |

## 8. 约束与假设

**约束**:
- {{ CONSTRAINT_1 }}
- {{ CONSTRAINT_2 }}

**假设**:
- {{ ASSUMPTION_1 }}
- {{ ASSUMPTION_2 }}

<!-- AI-NATIVE:START -->
## 9. AI 开发环境

| 配置项 | 路径/值 |
|--------|---------|
| CLAUDE.md | {{ CLAUDE_MD_PATH }} |
| .mcp.json | {{ MCP_JSON_PATH }} |
| Skills 目录 | {{ SKILLS_DIR }} |
| 主要 MCP Server | {{ MCP_SERVERS }} |
| Agent 类型 | {{ AGENT_TYPES }} |
| 代码索引工具 | {{ CODE_INDEX_TOOL }} |
<!-- AI-NATIVE:END -->
