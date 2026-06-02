---
template_version: 1.0.0
required: false
depends_on: ["03-architecture"]
ai_native_fields: 8
estimated_minutes: 30
---

# 符号之眼 · Semiotic Eye — AI 模型与策略规范

> **Example**: This is a filled example for the [semiotic eye](../../../semiotic eye/) project.

## 1. LLM 选型矩阵

| 模型 | 用途 | Temperature | Max Tokens | 每 1K Token 成本 | 提供方 | 延迟目标 |
|------|------|-------------|------------|-------------------|--------|----------|
| qwen-vl-plus | 图像符号学分析 (8 种理论) | 0.3 | 4096 | ~$0.002 (DashScope 定价) | 阿里云 DashScope | < 10s / 调用 |
| qwen-vl-plus | 综合分析摘要 (run_synthesis) | 0.4 | 512 | ~$0.002 | 阿里云 DashScope | < 5s / 调用 |
| qwen-vl-plus | 追问对话 (ChatSession) | 0.5 | 4096 | ~$0.002 | 阿里云 DashScope | < 8s / 轮 |

### 选型理由

| 模型 | 选型依据 |
|------|----------|
| qwen-vl-plus | 1) 原生支持中文 + 图像多模态输入；2) 对符号学/文化分析领域的中文术语理解准确；3) OpenAI 兼容 API 降低接入成本；4) 性价比高，适合个人/学术场景；5) 无需 GPU 自建推理服务 |

## 2. Prompt 工程策略

### 2.1 System Prompt 设计原则

- **角色设定**: 每个理论指定"你是一位 [领域] 专家"，如"符号学家"、"格式塔心理学家"、"色彩理论研究者"
- **任务边界**: 明确分析范围 (该特定理论的关注点)，不与其他理论交叉
- **输出格式约束**: 所有理论统一要求返回纯 JSON (不带 markdown fence)，结构由各理论的 output_schema 定义
- **安全护栏**: 不分析人物敏感信息，仅分析视觉符号和构图元素

### 2.2 System Prompt 模板

```
你是一位{领域}专家，擅长{具体能力}。

请仔细观察上传的图像，从{理论视角}的角度进行分析。

{具体分析要求：列出需要提取的维度、格式要求等}

返回纯 JSON（不要 ```json 代码块，不要任何解释文字）：

{
  "key_1": "...",
  "key_2": "...",
  ...
}

只返回 JSON，不要任何其他文字。
```

### 2.3 Few-Shot 策略

| 场景 | 示例数量 | 示例来源 | 更新频率 |
|------|----------|----------|----------|
| 索绪尔能指提取 | 0 (zero-shot) | N/A | N/A |
| 皮尔士符号类型分类 | 0 (zero-shot) | N/A | N/A |
| 色彩符号学 | 0 (zero-shot) | N/A | N/A |

注: 当前版本所有理论均使用 zero-shot prompt，依赖 Qwen-VL 的通用理解能力，未使用 few-shot 示例。

### 2.4 Chain-of-Thought 使用策略

- **适用场景**: 不显式使用 CoT。代替方案：在 prompt 中通过分步骤的指令引导模型按顺序思考 (e.g. "先列出所有视觉元素 → 再分析每个元素的符号意义 → 最后总结")
- **触发条件**: N/A (内置在 prompt 结构中)
- **CoT 格式**: N/A
- **验证机制**: parse_response() 校验输出结构的完整性和字段的类型正确性

### 2.5 结构化输出策略

- **JSON Schema 校验**: 各理论的 `parse_response()` 方法内置字段级校验，使用 `.setdefault()` 补全缺失字段
- **Pydantic 模型映射**: 不使用 Pydantic，使用 Python dataclass (`CardData`, `Finding`)
- **解析容错**: 4 级容错提取器 (`parser.extract_json()`)：直接解析 → ```json fence → ``` generic fence → 花括号对

## 3. Context Window 管理

### 3.1 上下文预算分配

| 组件 | Token 预算 | 占比 |
|------|------------|------|
| System Prompt | ~800 tokens | 40% |
| 历史消息 | 0 tokens (串行理论间通过 context dict 传递，不含完整历史) | 0% |
| 工具定义 | 0 tokens (不使用 function calling) | 0% |
| 输入数据 | ~400 tokens (图片 base64 + user 指令) | 20% |
| 输出预留 | ~800 tokens (max_tokens=4096，大部分请求实际输出 < 1000) | 40% |

### 3.2 压缩策略

- **方法**: 不使用压缩。单个理论分析独立调用 API，每次调用上下文干净
- **触发阈值**: N/A
- **保留规则**: N/A

### 3.3 截断策略

- **优先级顺序**: N/A (不使用对话截断)
- **最小保留消息数**: ChatSession 保留最近 6 条消息 (3 轮对话)
- **截断标记插入**: N/A

### 3.4 摘要策略

- **摘要触发**: 所有理论分析完成后自动触发 `run_synthesis()`
- **摘要格式**: 200 字以内中文段落文字 (非 JSON)
- **摘要存储**: 不持久化存储，仅在 session state 中保留供当前页面使用

## 4. Prompt 缓存策略

| 缓存部分 | 类型 | TTL | 最大版本数 | 失效条件 |
|----------|------|-----|------------|----------|
| System Prompt | 无缓存 (每次独立构建) | N/A | N/A | N/A |
| 工具定义 | N/A (不使用 function calling) | N/A | N/A | N/A |
| Few-Shot 示例 | N/A (不使用 few-shot) | N/A | N/A | N/A |
| 对话前缀 | ChatSession 保留最近 6 条消息 | 会话级 | 1 个会话 | 清除上下文按钮或页面刷新 |

### 缓存命中率监控

| 指标 | 目标值 | 当前值 | 告警阈值 |
|------|--------|--------|----------|
| System Prompt 命中率 | N/A (不使用缓存) | — | — |
| 工具定义命中率 | N/A (不使用 function calling) | — | — |
| 整体命中率 | N/A | — | — |

## 5. 模型回退层级

```mermaid
graph TD
    A[qwen-vl-plus] -->|超时/连接错误| B[自动重试 1 次]
    B -->|再次失败| C[返回 RuntimeError + 分类中文提示]
```

### 回退规则

| 层级 | 模型 | 触发条件 | 降级行为 |
|------|------|----------|----------|
| Primary | qwen-vl-plus | — | — |
| Fallback 1 | qwen-vl-plus (重试) | 超时、连接错误 | 自动重试 1 次 |
| Emergency | 无 | 重试仍失败 | 返回 RuntimeError，UI 显示中文错误提示 (配额/认证/超时分别提示) |

## 6. 成本预算

| 场景 | 调用模型 | 预估 Token/次 | 日均调用量 | 月 Token 量 | 月预算 (USD) |
|------|----------|---------------|------------|-------------|-------------|
| 单理论分析 | qwen-vl-plus | ~2,000 (in+out) | 40 | 2,400,000 | ~$4.80 |
| 综合摘要 | qwen-vl-plus | ~1,000 | 5 | 150,000 | ~$0.30 |
| 追问对话 | qwen-vl-plus | ~3,000 (多轮) | 10 | 900,000 | ~$1.80 |
| **合计** | — | — | — | **3,450,000** | **~$6.90** |

## 7. Token 用量追踪与告警

### 7.1 追踪维度

| 维度 | 粒度 | 存储 | 保留期 |
|------|------|------|--------|
| 按模型 | N/A (未实现自动追踪) | — | — |
| 按 Agent | N/A | — | — |
| 按场景 | 可通过 data/*.json 分析结果数量反推 | 文件系统 | 永久 (手动清理) |
| 按用户 | N/A (单用户工具) | — | — |

### 7.2 告警规则

| 告警名 | 条件 | 级别 | 通知方式 | 接收人 |
|--------|------|------|----------|--------|
| 配额不足 | API 返回 "quota" / "insufficient" / "balance" 错误 | 严重 | UI 红色错误提示 | 用户 |
| API Key 无效 | API 返回 "auth" / "unauthorized" / "invalid" 错误 | 严重 | UI 红色错误提示 | 用户 |
| 请求超时 | API 超时 2 次后仍失败 | 警告 | UI 黄色警告提示 | 用户 |

## 8. 模型评估与选型流程

- **评估周期**: 每次 DashScope 发布新模型版本时评估
- **基准测试集**: 项目内部使用一组测试图片 (动漫、广告、摄影各 3 张) 进行手动评估
- **评估指标**: JSON 解析成功率、字段完整性、分析质量 (人工评审)
- **A/B 测试流程**: 通过修改 `.env` 中 `VISION_MODEL` 变量切换模型
- **选型决策流程**: 测试新模型 → 对比分析质量 → 决定是否更新默认 VISION_MODEL

<!-- AI-NATIVE:START -->
## 9. AI-Native 扩展

### 9.1 动态 Prompt 组装

```json
{
  "prompt_builder": "BaseTheory.build_prompt(context)",
  "components": [
    {
      "id": "role_assignment",
      "source": "theory 内部硬编码的角色设定",
      "condition": "always",
      "priority": 1
    },
    {
      "id": "analysis_instructions",
      "source": "theory 内部硬编码的分析指令",
      "condition": "always",
      "priority": 2
    },
    {
      "id": "context_injection",
      "source": "前置理论的分析结果 (context dict)",
      "condition": "context is not None and len(context) > 0",
      "priority": 3
    },
    {
      "id": "output_format",
      "source": "固定 JSON 格式要求 + output_schema",
      "condition": "always",
      "priority": 4
    }
  ]
}
```

### 9.2 自动 Prompt 优化

| 优化器 | 方法 | 频率 | 验证方式 |
|--------|------|------|----------|
| 手动优化 | 观察解析失败案例 → 调整 prompt → 重新测试 | 按需 (发现解析失败时) | 重新运行分析，检查 JSON 解析成功率 |
| 理论注册表维护 | 审查新理论的 prompt 是否符合 base 规范 | 每次添加新理论时 | `validate_theory_json()` 校验 + 手动分析测试 |

### 9.3 模型路由策略

```json
{
  "router": "环境变量 VISION_MODEL (默认 qwen-vl-plus)",
  "routing_rules": [
    {
      "condition": "VISION_MODEL 环境变量已设置",
      "model": "os.getenv('VISION_MODEL')",
      "priority": 1
    },
    {
      "condition": "VISION_MODEL 未设置",
      "model": "qwen-vl-plus (默认值)",
      "priority": 2
    }
  ]
}
```
<!-- AI-NATIVE:END -->
