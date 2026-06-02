---
template_version: 1.0.0
required: false
depends_on: ["03-architecture", "04-data-model", "05-api-contract"]
ai_native_fields: 4
estimated_minutes: 30
---

# 符号之眼 · Semiotic Eye — 评估与质量保障

> **Example**: This is a filled example for the [semiotic eye](../../../semiotic eye/) project.

## 1. 测试金字塔

```mermaid
graph TD
    subgraph "E2E 测试 (10%)"
        E2E[手动 E2E: 上传图片 → 分析 → 导出]
    end
    subgraph "集成测试 (30%)"
        INT[导入验证 / 理论注册验证 / API 调用验证]
    end
    subgraph "单元测试 (60% 目标)"
        UT[parser.extract_json / theory_builder.validate / 各理论 parse_response]
    end
```

### 各层指标

| 层级 | 占比目标 | 覆盖率目标 | 执行时间 | 失败容忍度 |
|------|----------|------------|----------|------------|
| 单元测试 | 60% | > 80% (parser, theory_builder, theories 的 parse_response) | < 5s | 0 (阻断) |
| 集成测试 | 30% | 导入验证 + 注册表验证 | < 10s | 0 (阻断) |
| E2E 测试 | 10% | 手动测试核心流程 | 按需 | 按功能判断 |

## 2. 测试框架选型

| 层级 | 框架 | 版本 | 用途 | 配置文件 |
|------|------|------|------|----------|
| 单元测试 | pytest | latest | parser / theory_builder / 各理论 parse_response 单元测试 | pyproject.toml |
| 集成测试 | Bash + Python one-liner | N/A | 导入验证、理论注册验证 | — |
| E2E 测试 | 手动 | N/A | 浏览器手动测试完整流程 | — |
| API 测试 | 手动 (curl / Python) | N/A | 验证 DashScope API 连通性 | — |
| 性能测试 | 手动计时 | N/A | 端到端分析时间测量 | — |

### 测试命名约定

- **单元测试**: `test_{module}.py` 对应每个 src 模块
- **集成测试**: `python -c "from src.theories import get_all_theories; assert len(get_all_theories()) >= 8"`
- **E2E 测试**: 手动操作清单
- **测试文件位置**: `tests/` (待创建)

## 3. 基准数据集

| 数据集 | 规模 | 评价指标 | 目标值 | 更新频率 |
|--------|------|----------|--------|----------|
| 动漫截图集 | 5 张 (不同风格: 赛博朋克/校园/奇幻/日常/机甲) | JSON 解析成功率 | 100% | 按需 |
| 广告海报集 | 3 张 (品牌/公益/电商) | 字段完整性 (signs 数组非空) | > 90% | 按需 |
| 摄影作品集 | 3 张 (人像/风景/街拍) | 分析相关性 (人工评审) | > 80% | 按需 |
| 边缘案例 | 3 张 (低分辨率/极简构图/抽象艺术) | 不崩溃 (至少返回 _error) | 100% | 按需 |

### 数据集构建标准

- **数据来源**: 公开网络图片 + 用户自有图片
- **标注流程**: 人工评审分析结果的相关性和准确性
- **标注质量**: 单评审人
- **数据分布**: 覆盖 4 种场景预设 (动漫/摄影/广告/电影)

## 4. 质量门禁

| 门禁名称 | 条件 | 负责人 | 阻断级别 | 自动/手动 | 例外审批 |
|----------|------|--------|----------|-----------|----------|
| 语法检查 | `ast.parse()` 通过 | Developer | BLOCKER | 自动 | 无 |
| 导入验证 | 所有模块可成功导入，8 个内置理论均已注册 | Developer | BLOCKER | 自动 | 无 |
| JSON 解析正确性 | extract_json() 对标准格式输入均正确解析 | Developer | BLOCKER | 手动 (pytest) | 无 |
| 理论校验 | validate_theory_json() 正确拒绝无效 JSON 和通过有效 JSON | Developer | CRITICAL | 手动 (pytest) | 可延期 |
| 端到端可用性 | 上传图片 → 分析 → 卡片渲染 → 导出完整链路可用 | Developer | CRITICAL | 手动 | 可延期 |

### 阻断级别定义

| 级别 | 含义 | 效果 |
|------|------|------|
| BLOCKER | 阻断 | 禁止提交，必须修复 |
| CRITICAL | 严重 | 发布前必须修复，可申请例外 |
| WARNING | 警告 | 允许发布，需创建跟进任务 |
| INFO | 信息 | 通知级别，不阻断 |

## 5. CI/CD 流水线

### 流水线阶段

```mermaid
graph LR
    A[代码提交] --> B[语法检查]
    B --> C[导入验证]
    C --> D[单元测试]
    D --> E[手动 E2E 测试]
    E --> F[发布 / 部署]
```

### 阶段详情

| 阶段 | 触发条件 | 操作 | 工具 | 超时 | 失败策略 |
|------|----------|------|------|------|----------|
| 代码提交 | Git commit | — | git | — | — |
| 语法检查 | 每次提交 | `ast.parse()` | Python ast | 5s | 阻断提交 |
| 导入验证 | 语法通过后 | `from src.theories import get_all_theories` | Python import | 5s | 阻断提交 |
| 单元测试 | 导入通过后 | `pytest tests/` | pytest | 30s | 阻断提交 |
| 手动 E2E 测试 | 功能开发完成后 | 启动应用，手动测试 | Streamlit | 按需 | 发现问题 → 创建 bug 任务 |
| 发布 / 部署 | 全部通过 | `streamlit run app.py` | Streamlit | — | — |

### 环境配置

| 环境 | 用途 | 部署方式 | 审批流程 | 数据策略 |
|------|------|----------|----------|----------|
| Development | 本地开发 | `streamlit run app.py` | 无 | 使用本地 data/ + .env |
| Staging | N/A (无 staging) | — | — | — |
| Production | N/A (桌面工具，不部署) | — | — | — |

## 6. 性能测试

### 6.1 负载测试

| 场景 | 并发用户 | 持续时间 | 目标响应时间 | 目标吞吐量 |
|------|----------|----------|--------------|------------|
| 单次分析 (8 理论) | 1 | 1 次 | < 90s | 1 次 / 90s |
| 追问对话 | 1 | 1 轮 | < 8s | — |
| 导出报告 | 1 | 1 次 | < 1s | — |

### 6.2 压力测试

| 指标 | 目标值 | 当前值 | 测试工具 |
|------|--------|--------|----------|
| 最大并发连接数 | N/A (单用户桌面工具) | — | — |
| 峰值 TPS | N/A | — | — |
| 故障恢复时间 | 刷新页面即可 (Streamlit 自动恢复) | < 3s | — |
| 内存上限 | < 500MB (单个 Streamlit 进程) | — | Task Manager |

### 6.3 耐久测试

| 配置项 | 值 |
|--------|-----|
| 持续时间 | N/A (不适用耐久测试) |
| 负载模式 | N/A |
| 监控指标 | N/A |
| 通过标准 | N/A |

## 7. 代码质量

| 工具 | 用途 | 配置 | 阻断阈值 |
|------|------|------|----------|
| `ast.parse()` 语法检查 | 代码语法正确性 | — | 语法错误阻断 |
| 手动 code review | 代码风格和模式一致性 | CLAUDE.md 约定 | 按情况 |
| 导入验证 | 模块间依赖正确性 | — | 导入失败阻断 |
| `.gitignore` + `.env` 检查 | 敏感信息防护 | `.gitignore` 含 `.env` 和 `.venv/` | Key 泄露阻断 |

<!-- AI-NATIVE:START -->
## 8. AI Agent 评估

### 8.1 Agent 性能指标

| Agent | 任务完成率 | 工具准确率 | 响应延迟 (P95) | 幻觉率 | 上下文利用率 |
|-------|------------|------------|---------------|--------|--------------|
| cavecrew-investigator | > 90% | > 90% (搜索准确) | < 30s | < 10% (无关结果) | 高 (返回压缩格式) |
| cavecrew-builder | > 85% | > 85% (编辑精确) | < 120s | < 15% (错误修改) | 中 (1-2 文件范围) |
| cavecrew-reviewer | > 80% | > 90% (问题识别) | < 60s | < 20% (误报) | 中 (diff 范围) |
| Qwen-VL (分析引擎) | > 90% (JSON 解析成功) | N/A | < 10s | < 20% (分析不准) | N/A (单次调用) |

### 8.2 RAG 评估

| 指标 | 目标值 | 测量方法 | 测量频率 |
|------|--------|----------|----------|
| 检索精度 (Precision) | N/A (不使用 RAG) | N/A | N/A |
| 检索召回 (Recall) | N/A (不使用 RAG) | N/A | N/A |
| 答案忠实度 (Faithfulness) | N/A (不使用 RAG) | N/A | N/A |
| 答案相关性 (Relevance) | N/A (不使用 RAG) | N/A | N/A |
| 端到端延迟 | N/A (不使用 RAG) | N/A | N/A |

### 8.3 Prompt 评估

| 评估维度 | 方法 | 频率 | 负责人 |
|----------|------|------|--------|
| Prompt 有效性 | 观察 LLM 返回结果是否符合期望的 JSON schema，字段是否完整 | 每次修改 prompt 后 | Developer |
| 输出格式一致性 | 统计 extract_json() 的各级容错命中率 | 每 50 次分析 | Developer |
| 安全对齐 | 检查是否存在泄露用户隐私、生成不当内容的风险 | 功能发布时 | Developer |

### 8.4 Agent 评估流水线

```mermaid
graph LR
    A[代码变更] --> B[语法检查 + 导入验证]
    B --> C[cavecrew-reviewer 自动审查]
    C --> D{通过?}
    D -->|是| E[合并到主分支]
    D -->|否| F[反馈给开发者修复]
    F --> A
```
<!-- AI-NATIVE:END -->
