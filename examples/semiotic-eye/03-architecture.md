---
template_version: 1.0.0
required: true
depends_on: ["01-charter", "02-prd"]
ai_native_fields: 4
estimated_minutes: 30
---

# 符号之眼 · Semiotic Eye — System Architecture

> **Example**: This is a filled example for the [semiotic eye](../../../semiotic eye/) project.

## 1. C4 Level 1: 系统上下文图

```mermaid
C4Context
    title System Context Diagram for Semiotic Eye
    Person(user, "符号学研究者 / 学生", "上传图片，选择理论维度，查看分析报告")
    System(project, "Semiotic Eye", "Python/Streamlit 多模态符号学分析工作台")
    System_Ext(dashscope, "DashScope Qwen-VL", "阿里云多模态大模型 API，提供视觉理解和文本生成能力")
    System_Ext(gfonts, "Google Fonts", "提供 Noto Serif SC 字体资源")
    Rel(user, project, "上传图片、勾选理论、查看卡片、导出报告、追问对话")
    Rel(project, dashscope, "发送 base64 图片 + system prompt，接收 JSON 分析结果", "HTTPS (OpenAI-compatible API)")
    Rel(project, gfonts, "加载 Noto Serif SC 字体", "HTTPS")
```

## 2. C4 Level 2: 容器图

```mermaid
C4Container
    title Container Diagram for Semiotic Eye
    Person(user, "符号学研究者", "通过浏览器访问 Web UI")
    Container(web, "Streamlit Web App", "Python / Streamlit", "提供文件上传、理论选择、卡片渲染、报告导出的单页应用")
    ContainerDb(data, "JSON 文件存储", "File System (data/)", "存储历史分析结果为 JSON 文件，按时间戳命名")
    System_Ext(api, "DashScope API", "OpenAI-compatible HTTP API", "Qwen-VL 视觉理解模型服务")
    Rel(user, web, "访问 :8501", "HTTPS (本地回环)")
    Rel(web, api, "调用视觉分析", "HTTPS + Bearer Token")
    Rel(web, data, "读写历史记录", "文件系统 I/O")
```

## 3. 模块分解

| 模块 | 职责 | 技术 | 接口 | 依赖 |
|------|------|------|------|------|
| app.py | Streamlit Web UI 入口：侧边栏控件、主区域渲染、session state 管理 | Streamlit | `st.set_page_config()` + 组件 API | orchestrator, theories, dashboard, renderer, magazine, chat, theory_builder |
| src/orchestrator.py | 分析管线：顺序遍历已启用理论 → 调用 Qwen-VL → 容错解析 → yield 流式结果 | OpenAI Python SDK | `run_pipeline()`, `run_pipeline_iter()`, `run_synthesis()` | theories, parser, client |
| src/theories/ | 插件式理论注册表 + 8 种内置理论 + 用户自定义理论加载器 | ABC / dataclasses | `get_all_theories()`, `get_enabled_theories()`, `register_user_theory()` | base (CardData, Finding, BaseTheory) |
| src/parser.py | 4 级 JSON 容错提取：直接解析 → ```json fence → ``` generic fence → 花括号对 | stdlib json + re | `extract_json(text: str) -> dict` | — |
| src/dashboard.py | Ink-Scholar 主题 CSS 注入 + 卡片网格渲染 | Streamlit HTML/CSS | `inject_theme()`, `render_card_grid(cards, cols)` | base (CardData) |
| src/renderer.py | Markdown 完整报告生成 | Python string ops | `render_full_report(results, all_theories, image_name) -> str` | base (CardData via render_card) |
| src/chat.py | 分析结果追问对话：ChatSession 管理多轮对话上下文 | OpenAI Python SDK | `ChatSession.send(user_msg) -> str` | client (build_client) |
| src/magazine.py | 杂志风格全屏报告：封面 + 理论段落 + 综合关键词 | HTML / CSS via Python | `MagazineRenderer.render_cover/section/synthesis/footer()` | — |
| src/theory_builder.py | 自定义理论 JSON 模板、校验、存取/删除 | stdlib json + pathlib | `validate_theory_json()`, `save_theory()`, `delete_theory()`, `list_user_theories()` | — |
| src/client.py | DashScope API 客户端封装：build + encode | OpenAI SDK + base64 | `build_client(api_key) -> OpenAI`, `encode_image(bytes, mime) -> str` | — |

## 4. 技术栈详情

| 层级 | 选型 | 版本 | 用途 | 选型理由 |
|------|------|------|------|----------|
| UI 框架 | Streamlit | latest (≥1.28) | Web UI 渲染、文件上传、卡片布局 | Python 原生、零前端成本、声明式组件、内置 state 管理 |
| LLM SDK | openai (Python) | latest | 调用 DashScope Qwen-VL (OpenAI-compatible) | DashScope 提供 OpenAI 兼容接口，无需专用 SDK |
| 视觉模型 | qwen-vl-plus | — | 图像理解和结构化 JSON 生成 | 中文理解能力强，支持图像 + 文本多模态输入 |
| 存储 | JSON 文件 (data/) | — | 历史分析结果持久化 | 单用户桌面工具，无需数据库服务器 |
| 配置 | python-dotenv | latest | `.env` 文件加载 API Key 和模型配置 | 标准 12-factor app 实践 |
| 字体 | Noto Serif SC | — | Ink-Scholar 主题视觉风格 | Google Fonts CDN，开源，中英文混排美观 |
| 包管理 | pyproject.toml + pip | — | 依赖声明和安装 | Python 标准打包方式 |

## 5. 部署拓扑

```mermaid
graph TD
    subgraph "Localhost (单用户桌面)"
        A[Streamlit Server :8501]
        B[JSON 文件 data/*.json]
        C[.env 配置文件]
    end
    A --> B
    A --> D[DashScope API]
    A --> E[Google Fonts CDN]
    C -.->|加载环境变量| A
```

## 6. 横切关注点

| 关注点 | 方案 | 工具/库 |
|--------|------|---------|
| 日志 | Streamlit 内置 status/progress 组件 + Python stderr | streamlit.status, st.warning/error, sys.stderr |
| 监控 | 无独立监控（桌面工具） | 手动检查 data/ 目录下的 JSON 文件 |
| 配置管理 | `.env` 文件 + `os.getenv()` + `python-dotenv` | python-dotenv |
| 错误处理 | 分层错误处理：API 层重试 + 分类提示；解析层 4 级容错；UI 层 st.error/warning | 内置 `try/except` + `RuntimeError` 分类 |
| 认证授权 | API Key via `.env` (DASHSCOPE_API_KEY) | Bearer Token 通过 OpenAI SDK 传递 |

## 7. 关键设计决策 (ADR)

### ADR-001: 选择 Streamlit 而非 Gradio / Next.js
- **状态**: Accepted
- **背景**: 需要快速构建交互式数据分析 Web UI，目标用户非技术背景，开发者熟悉 Python
- **决策**: 使用 Streamlit，利用其内置的 file_uploader、columns、chat_input 等组件，避免任何前端框架
- **后果**: 正面 — 开发速度快，代码量少；负面 — 无法做复杂的客户端交互，Streamlit 每次交互会重新运行整个脚本

### ADR-002: 插件式理论注册表而非硬编码
- **状态**: Accepted
- **背景**: 8 种符号学理论各有不同的 prompt 和解析逻辑，未来需要支持用户自定义理论
- **决策**: 使用抽象基类 BaseTheory（含 build_prompt / parse_response / render_card 三个方法），通过注册表模式管理所有理论实例。用户自定义理论通过 JSON 配置 + UserTheory 适配器实现
- **后果**: 新增理论只需继承 BaseTheory 并在 __init__.py 中注册，不修改管线代码。用户自定义理论可运行时动态注册

### ADR-003: 4 级 JSON 容错解析而非强制 structured output
- **状态**: Accepted
- **背景**: Qwen-VL 有时会在 JSON 外包裹 markdown fence 或说明文字
- **决策**: 实现 4 级回退解析器：直接 json.loads → 提取 ```json fence → 提取 ``` generic fence → 正则匹配首尾花括号对
- **后果**: 大幅提升解析成功率（理论上覆盖 99% 的 LLM 输出变体），代价是可能漏掉极端的非 JSON 输出

<!-- AI-NATIVE:START -->
## 8. AI Agent 架构

### Agent Pool

| Agent | 角色 | 工具集 | 模型 | 约束 |
|-------|------|--------|------|------|
| cavecrew-investigator | 定位代码、搜索符号、跟踪调用链 | codegraph_search, codegraph_context, codegraph_trace, Grep, Glob | Claude 4 | 只读，不修改代码 |
| cavecrew-builder | 小范围代码编辑（1-2 文件） | Read, Write, Edit, Bash | Claude 4 | 单次只编辑 1-2 个文件，完成后返回 diff |
| cavecrew-reviewer | 代码审查（diff review） | Read, Bash (git diff) | Claude 4 | 只输出审查意见，不直接修改 |

### MCP Server 拓扑

```mermaid
graph LR
    CC[Claude Code] --> MCP1[playwright]
    CC --> MCP2[filesystem]
    CC --> MCP3[context7]
    MCP1 --> EXT1[Browser Automation]
    MCP2 --> EXT2[Local Filesystem Access]
    MCP3 --> EXT3[Library Documentation]
```

### Skill 依赖图

```
superpowers:brainstorming (最高优先)
    └── 任何创造性/架构性工作前
multi-agent-workflow (2-4 模块)
    └── 日常并行任务
orchestrate (5+ 模块)
    └── 中大型协作、Research Swarm、Epic Build
superpowers:writing-plans
    └── 多步骤任务前
superpowers:systematic-debugging
    └── 遇到 bug 时
superpowers:verification-before-completion
    └── 声称完成前
```
<!-- AI-NATIVE:END -->
