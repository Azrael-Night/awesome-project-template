---
template_version: 1.0.0
required: false
depends_on: ["03-architecture"]
ai_native_fields: 3
estimated_minutes: 25
---

# 符号之眼 · Semiotic Eye — Data Model

> **Example**: This is a filled example for the [semiotic eye](../../../semiotic eye/) project.

## 1. 实体关系图 (ER)

```mermaid
erDiagram
    Analysis ||--o{ TheoryResult : "包含"
    TheoryResult ||--o| CardData : "渲染为"

    Analysis {
        string filename PK "YYYYMMDD_HHMMSS_图片名.json"
        string image_name "原始图片文件名"
        string image_mime "image/png | image/jpeg | image/webp"
        datetime timestamp "分析时间戳"
        list enabled_theories "启用的理论名称列表"
    }

    TheoryResult {
        string theory_name PK "理论名称 (e.g. 索绪尔 · 能指提取)"
        json raw_data "LLM 原始返回的 JSON 数据"
        boolean has_error "是否分析失败"
        string error_message "错误信息 (如有)"
    }

    CardData {
        string title "卡片标题"
        list findings "Finding 对象列表"
        list keywords "关键词列表"
        string detail_md "详细分析 (Markdown)"
    }
```

## 2. 实体定义

### Analysis (JSON 文件)

| 字段 | 类型 | 约束 | 默认值 | 描述 |
|------|------|------|--------|------|
| filename | string | PK, NOT NULL | — | 文件名格式: YYYYMMDD_HHMMSS_图片名.json |
| image_name | string | NOT NULL | — | 用户上传的原始图片文件名 |
| image_mime | string | NOT NULL | — | 图片 MIME 类型 |
| timestamp | datetime | NOT NULL | — | 分析执行时间，从文件名前 15 位解析 |
| enabled_theories | list[string] | NOT NULL | — | 本次分析启用的理论名称列表 |
| results | dict[string, dict] | NOT NULL | — | 每个理论的分析结果 (key=理论名, value=LLM 返回 JSON) |

### TheoryResult (results 中的每个值)

| 字段 | 类型 | 约束 | 默认值 | 描述 |
|------|------|------|--------|------|
| theory_name | string | — | — | 对应于 results dict 的 key |
| raw_data | dict | — | — | 理论 build_prompt → Qwen-VL → extract_json → parse_response 后的数据 |
| _error | string | optional | — | 存在此字段表示分析失败，值为错误描述 |

### CardData (运行时对象，不持久化)

| 字段 | 类型 | 约束 | 默认值 | 描述 |
|------|------|------|--------|------|
| title | string | NOT NULL | "" | 卡片标题，通常为理论名称 |
| findings | list[Finding] | NOT NULL | [] | 核心发现列表 |
| keywords | list[string] | NOT NULL | [] | 关键词/标签列表 |
| detail_md | string | NOT NULL | "" | Markdown 格式的详细分析内容 |
| created_at | — | — | — | 运行时对象，无持久化时间戳 |
| updated_at | — | — | — | 运行时对象，无持久化时间戳 |

### Finding (CardData 子对象)

| 字段 | 类型 | 约束 | 默认值 | 描述 |
|------|------|------|--------|------|
| label | string | NOT NULL | — | 发现标签 (e.g. "角色服饰") |
| value | string | NOT NULL | — | 发现内容 (e.g. "和服→传统/身份认同") |

### User Theory (user_theories/*.json)

| 字段 | 类型 | 约束 | 默认值 | 描述 |
|------|------|------|--------|------|
| name | string | PK, NOT NULL, minLength 1 | — | 理论名称 |
| icon | string | optional, maxLength 4 | "🔧" | 图标 (emoji) |
| category | string | optional | "视觉分析" | 分类: 符号学 / 视觉分析 / 传播学 |
| description | string | optional | "" | 一句话描述 |
| system_prompt | string | NOT NULL, minLength 10 | — | LLM system prompt |
| output_schema | dict | NOT NULL, non-empty | — | 期望的 JSON 输出结构 (key: default_value) |
| _filename | string | optional (运行时注入) | — | 从文件名解析的理论标识 |

## 3. 索引策略

| 索引名 | 表 | 字段 | 类型 | 原因 |
|--------|----|------|------|------|
| data_timestamp_sort | data/*.json | filename (前 15 位) | 文件名前缀排序 | 按时间排序历史记录列表 |
| theory_name_lookup | results dict | key (理论名称) | dict key access | O(1) 按理论名查找结果 |
| user_theory_name_lookup | user_theories/*.json | name 字段 | JSON key | 去重和快速查找自定义理论 |

## 4. 迁移策略

- **工具**: 无 (纯文件存储，无 schema 迁移需求)
- **策略**: 无 schema 版本管理，JSON 文件结构由各理论的 parse_response() 自行控制。若新增理论字段，旧分析结果自动兼容（render_card 使用 `.get()` 默认值）
- **版本管理**: 文件名时间戳自然实现版本演进的追溯
- **回滚方案**: JSON 文件可直接编辑或删除，回滚无风险
- **种子数据**: 无

## 5. 数据流

```mermaid
sequenceDiagram
    participant User as 用户
    participant UI as Streamlit App
    participant Orchestrator as run_pipeline_iter()
    participant Theory as BaseTheory
    participant API as Qwen-VL API
    participant Parser as extract_json()
    participant Store as data/*.json

    User->>UI: 上传图片 + 勾选理论 → 点击「开始分析」
    UI->>Orchestrator: run_pipeline_iter(image, enabled_ids)
    loop 每个已启用理论
        Orchestrator->>Theory: build_prompt(context)
        Theory-->>Orchestrator: system prompt string
        Orchestrator->>API: 图片 (base64) + prompt (temperature=0.3)
        API-->>Orchestrator: raw text response
        Orchestrator->>Parser: extract_json(raw_text)
        Parser-->>Orchestrator: parsed dict (4 级容错)
        Orchestrator->>Theory: parse_response(parsed)
        Theory-->>Orchestrator: validated result dict
        Orchestrator-->>UI: yield (theory_name, result)
        UI-->>User: 实时进度更新 + 卡片预览
    end
    Orchestrator->>Store: 写入 JSON (YYYYMMDD_HHMMSS_图片名.json)
    UI-->>User: 完整卡片网格 + 综合摘要
```

## 6. 数据量估算

| 实体 | 初始量 | 年增长率 | 3年预估 |
|------|--------|----------|---------|
| Analysis | 50 条 | 200 条/年 | 650 条 |
| TheoryResult | 400 (50*8) | 1,600/年 | 5,200 |
| Custom Theory | 5 条 | 10 条/年 | 35 条 |

<!-- AI-NATIVE:START -->
## 7. AI 数据层

### Vector Database

| 配置项 | 值 |
|--------|-----|
| 向量数据库 | N/A (当前版本不使用 RAG) |
| Embedding 模型 | N/A |
| 向量维度 | N/A |
| 索引类型 | N/A |
| 相似度度量 | N/A |

### Agent 记忆模型

```json
{
  "memory_type": "session-only (上下文通过 orchestration context dict 传递)",
  "retention": "单次分析内有效，理论间通过 context dict 传递 signs 等公共字段",
  "max_tokens": 6144,
  "summarization": "run_synthesis() 生成 200 字综合分析摘要"
}
```

### AI 数据治理

| 规则 | 描述 | 实施方式 |
|------|------|----------|
| API Key 隔离 | 不持久化 API Key，不包含在分析结果 JSON 中 | `.env` + `.gitignore`，数据文件仅存分析结果 |
| 图片隐私 | 上传图片仅以 base64 传递给 API，不持久化到磁盘 | 图片仅在内存中处理，base64 不写入数据文件 |
| 数据最小化 | 分析结果仅存储 LLM 返回的符号学数据，不存储原始图片 | data/*.json 文件仅包含 results dict |
<!-- AI-NATIVE:END -->
