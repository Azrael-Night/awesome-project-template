---
template_version: 1.0.0
required: false
depends_on: ["03-architecture", "06-ai-spec"]
ai_native_fields: 6
estimated_minutes: 30
---

# 符号之眼 · Semiotic Eye — Agent 规则与工具定义

> **Example**: This is a filled example for the [semiotic eye](../../../semiotic eye/) project.

## 1. Agent 角色定义

| 属性 | cavecrew-investigator | cavecrew-builder | cavecrew-reviewer | Claude Code (主 Orchestrator) | Qwen-VL (分析引擎) |
|------|--------|--------|--------|--------|--------|
| **图标** | 🔍 | 🔨 | 👀 | 🧠 | 👁️ |
| **职责** | 定位代码、搜索符号、跟踪调用链 | 小范围代码编辑 (1-2 文件) | Diff review，输出审查意见 | 协调子 Agent，制定计划，集成结果，验证完成 | 视觉图像分析 + 结构化 JSON 生成 |
| **工具集** | codegraph_search, codegraph_context, codegraph_trace, Grep, Glob | Read, Write, Edit, Bash | Read, Bash (git diff) | 全部工具 + Task (子 Agent 调度) | 仅 API (无工具调用，纯文本/图像推理) |
| **模型** | Claude 4 | Claude 4 | Claude 4 | Claude 4 | qwen-vl-plus |
| **最大并发** | 1 | 1 | 1 | 无限 (串行调度) | 1 (每次 1 个理论，串行) |
| **超时时间** | 120s | 300s | 120s | 600s | 10s / 调用 |

### cavecrew-investigator 详细定义

- **System Prompt 概要**: "你是一个代码搜索专家，负责快速定位和分析代码中的符号、文件和调用关系。只读不写。"
- **输入 Schema**: `{ "task": "描述搜索目标", "file_filter": "可选的文件范围" }`
- **输出 Schema**: `{ "found_at": ["file:line"], "summary": "分析摘要" }`
- **上下文窗口需求**: 中等 (~8K tokens)
- **可调用的其他 Agent**: 无 (叶子节点)
- **禁止操作**: 写入文件、执行 Bash 命令、修改任何文件

### cavecrew-builder 详细定义

- **System Prompt 概要**: "你是一个代码实现专家，负责在 1-2 个文件内进行精确的代码编辑。编辑前确认理解现有代码，编辑后验证语法。"
- **输入 Schema**: `{ "task": "实现描述", "files_to_edit": ["path1", "path2"], "plan": "编辑计划" }`
- **输出 Schema**: `{ "files_changed": ["path1", "path2"], "diff_summary": "变更摘要" }`
- **上下文窗口需求**: 中等 (~8K tokens)
- **可调用的其他 Agent**: cavecrew-investigator (需搜索依赖时)
- **禁止操作**: 修改 2 个以上的文件，执行 `git push` 或 `git commit`

### cavecrew-reviewer 详细定义

- **System Prompt 概要**: "你是一个代码审查专家，负责审查 diff 中的正确性、可维护性和安全性问题。只输出审查意见，不修改代码。"
- **输入 Schema**: `{ "files_to_review": ["path1"], "focus_areas": ["correctness", "security"] }`
- **输出 Schema**: `{ "findings": [{ "file": "path", "line": N, "severity": "high/medium/low", "issue": "...", "suggestion": "..." }] }`
- **上下文窗口需求**: 中等 (~8K tokens)
- **可调用的其他 Agent**: 无 (叶子节点)
- **禁止操作**: 写入文件、修改代码、提交

### Claude Code (主 Orchestrator) 详细定义

- **System Prompt 概要**: "你是主协调者，负责理解用户意图、分解复杂任务、分派子 Agent、集成结果并验证完成。遵循 CLAUDE.md 中的项目约定。"
- **输入 Schema**: 用户的自然语言任务描述
- **输出 Schema**: 完成的任务 + 变更摘要
- **上下文窗口需求**: 大 (~200K tokens)
- **可调用的其他 Agent**: cavecrew-investigator, cavecrew-builder, cavecrew-reviewer (通过 Task tool)
- **禁止操作**: 不得跳过 CLAUDE.md 约定的 skill 调用顺序 (brainstorming → writing-plans → exec)

### Qwen-VL (分析引擎) 详细定义

- **System Prompt 概要**: "你是一位符号学专家，擅长 [具体理论领域]。观察上传的图像并返回结构化 JSON。"
- **输入 Schema**: `{ "image": "base64 data URI", "system_prompt": "理论特定的分析指令" }`
- **输出 Schema**: `{ "signs": [...], "analysis": {...} }` (依理论而异)
- **上下文窗口需求**: 小 (图片 + prompt ≈ 2K tokens)
- **可调用的其他 Agent**: 无 (纯推理，无工具)
- **禁止操作**: 无 (纯文本输出，无工具访问)

## 2. 工具定义

### Tool 1: run_pipeline_iter

| 属性 | 值 |
|------|-----|
| **描述** | 顺序执行已启用理论的分析管线，每个理论完成后 yield (name, result)。UI 用此实现流式进度。 |
| **安全级别** | 内部 (仅 app.py 调用) |
| **超时** | 90s (8 理论) |
| **重试** | 单个理论超时后自动重试 1 次，失败不阻塞后续理论 |

**参数**:

| 参数 | 类型 | 必填 | 描述 | 示例 |
|------|------|------|------|------|
| image_bytes | bytes | 是 | 图片原始字节 | `open("test.png","rb").read()` |
| mime_type | str | 是 | MIME 类型 | `"image/png"` |
| api_key | str | 是 | DashScope API Key | `"sk-..."` |
| enabled_ids | set[str] \| None | 否 | 启用的理论名称集合 | `{"索绪尔 · 能指提取", "格式塔 · 视觉原则"}` |

**返回值**: Generator[(str, dict)] - 每个 item 为 (理论名称, 分析结果 dict)

### Tool 2: extract_json

| 属性 | 值 |
|------|-----|
| **描述** | 从 LLM 原始文本中提取 JSON dict，4 级容错。 |
| **安全级别** | 内部 |
| **超时** | < 1ms |
| **重试** | 无 (如果 4 级全失败则抛出 ValueError) |

**参数**:

| 参数 | 类型 | 必填 | 描述 | 示例 |
|------|------|------|------|------|
| text | str | 是 | LLM 原始返回文本 | `"```json\n{...}\n```"` |

**返回值**: dict - 解析后的 JSON 字典，或抛出 ValueError

### Tool 3: render_card_grid

| 属性 | 值 |
|------|-----|
| **描述** | 在 Streamlit UI 中渲染卡片网格，应用 Ink-Scholar 主题 (Noto Serif SC 字体)。 |
| **安全级别** | 内部 |
| **超时** | < 1s |
| **重试** | 无 |

**参数**:

| 参数 | 类型 | 必填 | 描述 | 示例 |
|------|------|------|------|------|
| cards | list[CardData] | 是 | 卡片数据列表 | `[CardData(title="...", findings=[...])]` |
| cols | int | 否 | 每行列数 | `3` |

**返回值**: None (Streamlit 直接渲染到页面)

## 3. 标准作业程序 (SOP)

### 3.1 SOP-001: 添加新内置理论

**触发条件**: 需要增加新的符号学/视觉分析理论维度

**流程**:

1. **创建理论文件**: 在 `src/theories/` 下创建 `new_theory.py`，继承 `BaseTheory`
   - 负责 Agent: cavecrew-builder
   - 预期输出: 实现了 `build_prompt()`, `parse_response()`, `render_card()` 的类
   - 验证方式: `python -c "from src.theories.new_theory import NewTheory; t = NewTheory(); print(t.name)"`

2. **注册理论**: 在 `src/theories/__init__.py` 中 import 并添加到 `_theories` 列表
   - 负责 Agent: cavecrew-builder
   - 预期输出: 新理论出现在 `get_all_theories()` 返回值中
   - 验证方式: `python -c "from src.theories import get_all_theories; print([t.name for t in get_all_theories()])"`

3. **集成验证**: 运行完整导入验证
   - 负责 Agent: Claude Code (主 Orchestrator)
   - 预期输出: 所有导入成功，无 ImportError
   - 验证方式: 运行语法检查和导入验证命令

4. **手动测试**: 启动应用，上传测试图片，勾选新理论，验证分析结果
   - 负责 Agent: 人工
   - 预期输出: 正确渲染卡片，JSON 解析成功
   - 验证方式: 检查卡片内容和导出报告

**异常处理**: 如果新理论导致导入失败，检查类名和文件路径是否匹配，base 类方法是否完整实现。

### 3.2 SOP-002: Debug 分析管线失败

**触发条件**: 某个理论的分析返回 `_error` 或 JSON 解析失败

**流程**:

1. **定位错误**: 检查 st.session_state 中的 `_last_results`，找到 `_error` 字段
   - 负责 Agent: cavecrew-investigator
   - 预期输出: 定位失败的理论名称和错误信息
   - 验证方式: 确认错误类型 (API 错误 / 解析错误 / 渲染错误)

2. **API 层排查**: 如果错误来自 API (配额/认证/超时)，检查 `.env` 配置和 DashScope 控制台
   - 负责 Agent: 人工
   - 预期输出: 确认 API Key 有效且有配额
   - 验证方式: 手动 curl 测试 API

3. **解析层排查**: 如果 `_call_vision` 成功返回但 `extract_json` 失败，检查 LLM 原始输出
   - 负责 Agent: Claude Code (主 Orchestrator)
   - 预期输出: 理解 LLM 输出格式变异，调整 prompt 或 parser
   - 验证方式: 重新运行分析，确认解析成功率提升

**异常处理**: 如果所有 8 个理论均失败，可能是 API Key 配置问题，检查 `.env` 文件。

### 3.3 SOP-003: 创建用户自定义理论

**触发条件**: 用户在 UI 中通过 JSON 编辑器创建了新理论

**流程**:

1. **JSON 校验**: `validate_theory_json()` 检查必填字段和类型
   - 负责 Agent: Streamlit App (用户触发)
   - 预期输出: 通过校验或返回具体错误信息
   - 验证方式: UI 展示校验结果

2. **持久化保存**: `save_theory()` 写入 `user_theories/{name}.json`
   - 负责 Agent: Streamlit App
   - 预期输出: 文件成功写入
   - 验证方式: 检查 `user_theories/` 目录

3. **动态注册**: `register_user_theory()` 将 UserTheory 实例加入 `_theories` 列表
   - 负责 Agent: Streamlit App
   - 预期输出: 新理论在下次理论列表刷新时出现
   - 验证方式: `get_all_theories()` 返回值中包含新理论

**异常处理**: 如果保存失败 (权限/磁盘空间)，UI 显示 `st.error` 并保留 JSON 编辑器内容。

## 4. 升级路径

```mermaid
graph TD
    A[Qwen-VL API 调用失败] -->|自动重试 1 次仍失败| B[RuntimeError 分类提示]
    B -->|配额不足| C[用户检查 DashScope 账户]
    C -->|充值后| D[重新运行分析]
    B -->|连接超时| E[用户检查网络]
    E -->|恢复后| D
```

### 升级规则

| 层级 | 角色 | 决策权限 | 响应 SLA | 可处理的最大风险等级 |
|------|------|----------|----------|---------------------|
| L1 | Qwen-VL (自动重试) | 自动重试超时/连接错误 1 次 | < 20s | 临时网络波动 |
| L2 | Streamlit UI (错误展示) | 分类显示错误，引导用户操作 | 即时 | API 配额/认证问题 |
| L3 | 用户 | 手动检查配置、网络、额度 | 按需 | 所有需要人工介入的问题 |

### 升级条件清单

| 条件 ID | 条件描述 | 触发升级到 | 示例场景 |
|---------|----------|------------|----------|
| ESC-001 | API 返回 quota/insufficient/balance 错误 | L2: UI 错误提示 | 月度配额用尽 |
| ESC-002 | API 返回 auth/unauthorized/invalid 错误 | L2: UI 错误提示 | API Key 过期或被撤销 |
| ESC-003 | API 超时 2 次后仍失败 | L2: UI 错误提示 | 网络不稳定或 DashScope 服务异常 |
| ESC-004 | 解析失败 (4 级容错全部失败) | L2: UI 显示 warning | LLM 返回了完全非 JSON 的格式 |

## 5. 权限矩阵

| Agent | 读取代码 | 写入文件 | 执行命令 | 网络调用 | 调用子 Agent | 删除资源 | 修改配置 |
|-------|----------|----------|----------|----------|-------------|----------|----------|
| cavecrew-investigator | ✅ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ |
| cavecrew-builder | ✅ | ✅ | ✅ (验证命令) | ❌ | ✅ (investigator) | ❌ | ❌ |
| cavecrew-reviewer | ✅ | ❌ | ✅ (git diff) | ❌ | ❌ | ❌ | ❌ |
| Claude Code (Orchestrator) | ✅ | ✅ | ✅ | ✅ (API calls) | ✅ (全部子 Agent) | ✅ | ✅ |
| Qwen-VL (分析引擎) | N/A | N/A | N/A | N/A (被动调用) | N/A | N/A | N/A |

### 权限边界说明

| 权限 | 说明 | 授予原则 |
|------|------|----------|
| 读取代码 | 使用 Read/Glob/Grep/codegraph 工具读取 | 所有 Agent 可读 |
| 写入文件 | 使用 Write/Edit 修改源代码 | 仅 Builder 和 Orchestrator |
| 执行命令 | Bash 执行 Python 验证命令 | 仅 Builder (验证) 和 Orchestrator (运行) |
| 网络调用 | API 外部调用 | 仅 Orchestrator (DashScope API) |
| 调用子 Agent | Task tool 调度子 Agent | 仅 Orchestrator 可调度，Builder 可回调 investigator |
| 删除资源 | 使用 Delete/rm 删除文件 | 仅 Orchestrator |
| 修改配置 | 编辑 settings.json / .env / CLAUDE.md | 仅 Orchestrator |

<!-- AI-NATIVE:START -->
## 6. AI-Native 扩展

### 6.1 Skill 注册格式

```yaml
skills:
  - name: "superpowers:brainstorming"
    version: "1.0"
    description: "任何创造性/架构性工作前先头脑风暴，明确需求和设计"
    triggers:
      - "创建功能"
      - "实现新特性"
      - "修改行为"
    agent_binding: "Claude Code Orchestrator"
    tools_required:
      - "Skill"
      - "Read"
    permissions:
      - "读取代码"
    input_schema:
      type: object
      properties:
        task:
          type: string
          description: "需要头脑风暴的任务描述"
      required:
        - "task"

  - name: "multi-agent-workflow"
    version: "1.0"
    description: "日常 2-4 模块并行任务分解和调度"
    triggers:
      - "3+ 文件修改"
      - "涉及多个模块"
      - "and 任务"
    agent_binding: "Claude Code Orchestrator"
    tools_required:
      - "Task"
      - "TaskCreate"
    permissions:
      - "调度子 Agent"
    input_schema:
      type: object
      properties:
        modules:
          type: array
          description: "涉及的模块名称列表"
      required:
        - "modules"

  - name: "orchestrate"
    version: "1.0"
    description: "中大型任务编排：Research Swarm、Epic Parallel Build、Wave Dispatch"
    triggers:
      - "swarm"
      - "fan-out"
      - "5+ 模块"
      - "大规模调研"
    agent_binding: "Claude Code Orchestrator"
    tools_required:
      - "Task"
      - "TaskCreate"
      - "Bash"
    permissions:
      - "调度子 Agent"
      - "执行命令"
    input_schema:
      type: object
      properties:
        strategy:
          type: string
          description: "编排策略: Research Swarm / Epic Parallel Build / Sequential Pipeline / Parallel Sweep / Multi-Dimensional Audit / Full Lifecycle"
        modules:
          type: array
          description: "涉及的模块或子系统"
      required:
        - "strategy"
```

### 6.2 Agent 间 Handoff 协议

```json
{
  "handoff_protocol": "Task tool (JSON)",
  "message_format": {
    "handoff_id": "uuid-xxxx",
    "from_agent": "Claude Code Orchestrator",
    "to_agent": "cavecrew-builder",
    "task": {
      "type": "code_edit",
      "payload": "{ \"files\": [\"src/theories/new_theory.py\"], \"action\": \"实现 BaseTheory 子类\" }",
      "priority": "high"
    },
    "context": {
      "session_id": "session_abc",
      "history_summary": "需要添加一个新的符号学理论模块，继承 BaseTheory",
      "artifacts": "[base.py 的代码片段, __init__.py 的注册模式]"
    },
    "expectations": {
      "deadline": "immediate",
      "output_format": "修改后的文件 + diff 摘要",
      "callback_agent": "Claude Code Orchestrator"
    }
  }
}
```

### 6.3 多 Agent 协作拓扑

```mermaid
graph TD
    O[Claude Code Orchestrator] -->|分析代码结构| A1[cavecrew-investigator]
    O -->|实现新理论| A2[cavecrew-builder]
    O -->|审查变更| A3[cavecrew-reviewer]
    A2 -->|需要搜索依赖| A1
    A2 -->|返回变更| O
    A3 -->|返回审查意见| O
    O -->|人类确认| H[用户]
```
<!-- AI-NATIVE:END -->
