---
template_version: 1.0.0
required: false
depends_on: ["03-architecture"]
ai_native_fields: 3
estimated_minutes: 25
---

# {{ PROJECT_NAME }} — Data Model

> **填写指南**: 如果项目有数据持久化需求则必填。用 Mermaid ER 图描述实体关系。

## 1. 实体关系图 (ER)

```mermaid
erDiagram
    {{ ENTITY_1 }} ||--o{ {{ ENTITY_2 }} : "{{ RELATIONSHIP_1_2 }}"
    {{ ENTITY_2 }} }o--|| {{ ENTITY_3 }} : "{{ RELATIONSHIP_2_3 }}"

    {{ ENTITY_1 }} {
        {{ ENTITY_1_TYPE }} {{ ENTITY_1_PK }} PK "{{ ENTITY_1_PK_DESC }}"
        {{ ENTITY_1_TYPE }} {{ ENTITY_1_FIELD_1 }} "{{ ENTITY_1_FIELD_1_DESC }}"
        {{ ENTITY_1_TYPE }} {{ ENTITY_1_FIELD_2 }} "{{ ENTITY_1_FIELD_2_DESC }}"
    }

    {{ ENTITY_2 }} {
        {{ ENTITY_2_TYPE }} {{ ENTITY_2_PK }} PK "{{ ENTITY_2_PK_DESC }}"
        {{ ENTITY_2_TYPE }} {{ ENTITY_2_FK }} FK "{{ ENTITY_2_FK_DESC }}"
        {{ ENTITY_2_TYPE }} {{ ENTITY_2_FIELD_1 }} "{{ ENTITY_2_FIELD_1_DESC }}"
    }

    {{ ENTITY_3 }} {
        {{ ENTITY_3_TYPE }} {{ ENTITY_3_PK }} PK "{{ ENTITY_3_PK_DESC }}"
        {{ ENTITY_3_TYPE }} {{ ENTITY_3_FIELD_1 }} "{{ ENTITY_3_FIELD_1_DESC }}"
        {{ ENTITY_3_TYPE }} {{ ENTITY_3_FIELD_2 }} "{{ ENTITY_3_FIELD_2_DESC }}"
    }
```

## 2. 实体定义

### {{ ENTITY_1 }}

| 字段 | 类型 | 约束 | 默认值 | 描述 |
|------|------|------|--------|------|
| {{ ENTITY_1_PK }} | {{ ENTITY_1_PK_TYPE }} | PK, NOT NULL | — | {{ ENTITY_1_PK_DESC }} |
| {{ ENTITY_1_FIELD_1 }} | {{ ENTITY_1_FIELD_1_TYPE }} | {{ ENTITY_1_FIELD_1_CONSTRAINT }} | {{ ENTITY_1_FIELD_1_DEFAULT }} | {{ ENTITY_1_FIELD_1_DESC }} |
| {{ ENTITY_1_FIELD_2 }} | {{ ENTITY_1_FIELD_2_TYPE }} | {{ ENTITY_1_FIELD_2_CONSTRAINT }} | {{ ENTITY_1_FIELD_2_DEFAULT }} | {{ ENTITY_1_FIELD_2_DESC }} |
| created_at | TIMESTAMP | NOT NULL | NOW() | 创建时间 |
| updated_at | TIMESTAMP | NOT NULL | NOW() | 最后更新时间 |

### {{ ENTITY_2 }}

| 字段 | 类型 | 约束 | 默认值 | 描述 |
|------|------|------|--------|------|
| {{ ENTITY_2_PK }} | {{ ENTITY_2_PK_TYPE }} | PK, NOT NULL | — | {{ ENTITY_2_PK_DESC }} |
| {{ ENTITY_2_FK }} | {{ ENTITY_2_FK_TYPE }} | FK → {{ ENTITY_1 }} | — | {{ ENTITY_2_FK_DESC }} |
| {{ ENTITY_2_FIELD_1 }} | {{ ENTITY_2_FIELD_1_TYPE }} | {{ ENTITY_2_FIELD_1_CONSTRAINT }} | {{ ENTITY_2_FIELD_1_DEFAULT }} | {{ ENTITY_2_FIELD_1_DESC }} |
| created_at | TIMESTAMP | NOT NULL | NOW() | 创建时间 |
| updated_at | TIMESTAMP | NOT NULL | NOW() | 最后更新时间 |

### {{ ENTITY_3 }}

| 字段 | 类型 | 约束 | 默认值 | 描述 |
|------|------|------|--------|------|
| {{ ENTITY_3_PK }} | {{ ENTITY_3_PK_TYPE }} | PK, NOT NULL | — | {{ ENTITY_3_PK_DESC }} |
| {{ ENTITY_3_FIELD_1 }} | {{ ENTITY_3_FIELD_1_TYPE }} | {{ ENTITY_3_FIELD_1_CONSTRAINT }} | {{ ENTITY_3_FIELD_1_DEFAULT }} | {{ ENTITY_3_FIELD_1_DESC }} |
| {{ ENTITY_3_FIELD_2 }} | {{ ENTITY_3_FIELD_2_TYPE }} | {{ ENTITY_3_FIELD_2_CONSTRAINT }} | {{ ENTITY_3_FIELD_2_DEFAULT }} | {{ ENTITY_3_FIELD_2_DESC }} |
| created_at | TIMESTAMP | NOT NULL | NOW() | 创建时间 |
| updated_at | TIMESTAMP | NOT NULL | NOW() | 最后更新时间 |

## 3. 索引策略

| 索引名 | 表 | 字段 | 类型 | 原因 |
|--------|----|------|------|------|
| {{ IDX_1_NAME }} | {{ IDX_1_TABLE }} | {{ IDX_1_FIELDS }} | {{ IDX_1_TYPE }} | {{ IDX_1_REASON }} |
| {{ IDX_2_NAME }} | {{ IDX_2_TABLE }} | {{ IDX_2_FIELDS }} | {{ IDX_2_TYPE }} | {{ IDX_2_REASON }} |
| {{ IDX_3_NAME }} | {{ IDX_3_TABLE }} | {{ IDX_3_FIELDS }} | {{ IDX_3_TYPE }} | {{ IDX_3_REASON }} |

## 4. 迁移策略

- **工具**: {{ MIGRATION_TOOL }}
- **策略**: {{ MIGRATION_STRATEGY }}
- **版本管理**: {{ MIGRATION_VERSIONING }}
- **回滚方案**: {{ MIGRATION_ROLLBACK }}
- **种子数据**: {{ SEED_DATA }}

## 5. 数据流

```mermaid
sequenceDiagram
    participant Client as {{ CLIENT_NAME }}
    participant API as {{ API_NAME }}
    participant DB as {{ DB_NAME }}
    participant Cache as {{ CACHE_NAME }}

    Client->>API: {{ FLOW_1_REQUEST }}
    API->>Cache: {{ FLOW_1_CACHE_CHECK }}
    alt Cache Miss
        API->>DB: {{ FLOW_1_DB_QUERY }}
        DB-->>API: {{ FLOW_1_DB_RESPONSE }}
        API->>Cache: {{ FLOW_1_CACHE_SET }}
    end
    API-->>Client: {{ FLOW_1_RESPONSE }}
```

## 6. 数据量估算

| 实体 | 初始量 | 年增长率 | 3年预估 |
|------|--------|----------|---------|
| {{ ENTITY_1 }} | {{ ENTITY_1_INITIAL }} | {{ ENTITY_1_GROWTH }} | {{ ENTITY_1_3YR }} |
| {{ ENTITY_2 }} | {{ ENTITY_2_INITIAL }} | {{ ENTITY_2_GROWTH }} | {{ ENTITY_2_3YR }} |
| {{ ENTITY_3 }} | {{ ENTITY_3_INITIAL }} | {{ ENTITY_3_GROWTH }} | {{ ENTITY_3_3YR }} |

<!-- AI-NATIVE:START -->
## 7. AI 数据层

### Vector Database

| 配置项 | 值 |
|--------|-----|
| 向量数据库 | {{ VECTOR_DB }} |
| Embedding 模型 | {{ EMBEDDING_MODEL }} |
| 向量维度 | {{ VECTOR_DIM }} |
| 索引类型 | {{ VECTOR_INDEX_TYPE }} |
| 相似度度量 | {{ SIMILARITY_METRIC }} |

### Agent 记忆模型

```json
{
  "memory_type": "{{ MEMORY_TYPE }}",
  "retention": "{{ MEMORY_RETENTION }}",
  "max_tokens": {{ MEMORY_MAX_TOKENS }},
  "summarization": "{{ MEMORY_SUMMARIZATION }}"
}
```

### AI 数据治理

| 规则 | 描述 | 实施方式 |
|------|------|----------|
| {{ AI_DATA_RULE_1_NAME }} | {{ AI_DATA_RULE_1_DESC }} | {{ AI_DATA_RULE_1_IMPL }} |
| {{ AI_DATA_RULE_2_NAME }} | {{ AI_DATA_RULE_2_DESC }} | {{ AI_DATA_RULE_2_IMPL }} |
| {{ AI_DATA_RULE_3_NAME }} | {{ AI_DATA_RULE_3_DESC }} | {{ AI_DATA_RULE_3_IMPL }} |
<!-- AI-NATIVE:END -->
