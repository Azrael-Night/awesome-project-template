---
template_version: 1.0.0
required: true
depends_on: ["01-charter"]
ai_native_fields: 3
estimated_minutes: 25
---

# {{ PROJECT_NAME }} — Product Requirements Document

> **填写指南**: 本模板基于用户故事方法。MVP 列用 ⭐ 标记。

## 1. 产品概述

**一句话描述**: {{ PRODUCT_ONE_LINER }}

**目标用户**: {{ TARGET_USERS }}

**核心问题**: {{ CORE_PROBLEM }}

**解决方案**: {{ SOLUTION_SUMMARY }}

## 2. 用户画像

### Persona 1: {{ PERSONA_1_NAME }}
- **背景**: {{ PERSONA_1_BG }}
- **目标**: {{ PERSONA_1_GOAL }}
- **痛点**: {{ PERSONA_1_PAIN }}
- **使用场景**: {{ PERSONA_1_SCENARIO }}

### Persona 2: {{ PERSONA_2_NAME }}
- **背景**: {{ PERSONA_2_BG }}
- **目标**: {{ PERSONA_2_GOAL }}
- **痛点**: {{ PERSONA_2_PAIN }}
- **使用场景**: {{ PERSONA_2_SCENARIO }}

## 3. 用户故事

| ID | 作为... | 我想要... | 以便... | 优先级 | MVP |
|----|---------|-----------|---------|--------|-----|
| US-01 | {{ US1_ROLE }} | {{ US1_WANT }} | {{ US1_SO_THAT }} | P{{ US1_PRI }} | {{ US1_MVP }} |
| US-02 | {{ US2_ROLE }} | {{ US2_WANT }} | {{ US2_SO_THAT }} | P{{ US2_PRI }} | {{ US2_MVP }} |
| US-03 | {{ US3_ROLE }} | {{ US3_WANT }} | {{ US3_SO_THAT }} | P{{ US3_PRI }} | {{ US3_MVP }} |
| US-04 | {{ US4_ROLE }} | {{ US4_WANT }} | {{ US4_SO_THAT }} | P{{ US4_PRI }} | {{ US4_MVP }} |
| US-05 | {{ US5_ROLE }} | {{ US5_WANT }} | {{ US5_SO_THAT }} | P{{ US5_PRI }} | {{ US5_MVP }} |

## 4. 功能需求

| ID | 功能 | 描述 | 关联故事 | 优先级 |
|----|------|------|----------|--------|
| F-01 | {{ F1_NAME }} | {{ F1_DESC }} | US-{{ F1_US }} | P{{ F1_PRI }} |
| F-02 | {{ F2_NAME }} | {{ F2_DESC }} | US-{{ F2_US }} | P{{ F2_PRI }} |
| F-03 | {{ F3_NAME }} | {{ F3_DESC }} | US-{{ F3_US }} | P{{ F3_PRI }} |
| F-04 | {{ F4_NAME }} | {{ F4_DESC }} | US-{{ F4_US }} | P{{ F4_PRI }} |
| F-05 | {{ F5_NAME }} | {{ F5_DESC }} | US-{{ F5_US }} | P{{ F5_PRI }} |

## 5. 非功能需求

| ID | 类别 | 需求 | 指标 |
|----|------|------|------|
| NFR-01 | 性能 | {{ NFR1_DESC }} | {{ NFR1_METRIC }} |
| NFR-02 | 安全 | {{ NFR2_DESC }} | {{ NFR2_METRIC }} |
| NFR-03 | 可用性 | {{ NFR3_DESC }} | {{ NFR3_METRIC }} |
| NFR-04 | 可维护性 | {{ NFR4_DESC }} | {{ NFR4_METRIC }} |

## 6. 验收标准 (示例)

### US-01: {{ US1_WANT }}
- [ ] {{ US1_AC1 }}
- [ ] {{ US1_AC2 }}
- [ ] {{ US1_AC3 }}

## 7. 不在范围内 (Out of Scope)

- {{ OUT_OF_SCOPE_1 }}
- {{ OUT_OF_SCOPE_2 }}

## 8. 外部依赖

| 依赖 | 提供方 | 影响 | 风险缓解 |
|------|--------|------|----------|
| {{ DEP1_NAME }} | {{ DEP1_PROVIDER }} | {{ DEP1_IMPACT }} | {{ DEP1_MITIGATION }} |
| {{ DEP2_NAME }} | {{ DEP2_PROVIDER }} | {{ DEP2_IMPACT }} | {{ DEP2_MITIGATION }} |

<!-- AI-NATIVE:START -->
## 9. AI Agent 可操作需求

下列需求已结构化为 Agent 可直接解析的格式：

```json
{
  "requirements": [
    {
      "id": "F-01",
      "agent": "{{ AGENT_TYPE }}",
      "action": "{{ ACTION }}",
      "inputs": {{ INPUTS_JSON }},
      "outputs": {{ OUTPUTS_JSON }},
      "verification": "{{ VERIFICATION }}"
    }
  ]
}
```
<!-- AI-NATIVE:END -->
