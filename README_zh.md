# ARCH —— 项目架构文档模板系统

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Validate Templates](https://github.com/azrael/awesome-project-template/actions/workflows/validate.yml/badge.svg)](https://github.com/azrael/awesome-project-template/actions/workflows/validate.yml)
[![Templates](https://img.shields.io/badge/templates-10-blue.svg)](templates/)
[![Python](https://img.shields.io/badge/python-3.10%2B-3776AB.svg)](https://www.python.org/)

**别再从零开始了。15 分钟生成一套完整的项目架构文档。**

ARCH 是一套经过实战检验的 10 模块项目架构文档模板系统，覆盖从愿景到部署计划的全流程。支持双模式：**标准模式**（传统软件项目）与 **AI 原生模式**（Claude Code + MCP + AI Agent 项目）。

---

## 快速上手

### 方式一：Claude Code Skill（推荐）

如果你已安装 Claude Code，直接运行：

```
/arch-wizard
```

Skill 会自动探测你的项目结构（语言、框架、已有配置文件），读取 `CLAUDE.md` 和 `.mcp.json`（如果存在），然后引导你以交互方式完成填写。完成后，`docs/architecture/` 目录即准备就绪。

### 方式二：CLI 向导

```bash
# 克隆仓库
git clone https://github.com/azrael/awesome-project-template.git
cd awesome-project-template

# 交互模式（标准）
python scripts/init.py

# AI 原生模式（启用 AI 专属模板内容）
python scripts/init.py --ai-native

# 从 JSON 配置文件非交互式生成
python scripts/init.py --config project.json

# 指定输出目录
python scripts/init.py --output my-project/docs/architecture/

# AI 原生 + 自定义输出路径
python scripts/init.py --ai-native --output my-project/docs/architecture/
```

向导会遍历全部 10 个模块的约 400 个占位符。标记为"必填"的字段不可跳过。大部分字段都有合理的默认值，按 Enter 即可接受。

### 方式三：手动复制并填写

```bash
cp -r templates/ my-project/docs/architecture/
# 编辑每个 .md 文件，替换所有 {{ 占位符 }}
python scripts/validate.py --path my-project/docs/architecture/
```

编辑完成后重新运行 `validate.py`，确保没有遗漏。

---

## 十大模块

| # | 模块名称 | 必填 | 预计时长 | 覆盖内容 |
|---|----------|:----:|:--------:|----------|
| 1 | **项目章程** | 是 | 5 分钟 | 愿景声明、SMART 目标、干系人与 RACI 矩阵、成功指标（OKR）、不做的事、技术偏好与约束 |
| 2 | **产品需求文档** | 是 | 20 分钟 | 问题陈述、用户画像（3-5 个）、用户故事（作为...我希望...以便...）、MoSCoW 优先级排序、验收标准、非功能性需求（性能、可用性、可扩展性） |
| 3 | **系统架构** | 是 | 30 分钟 | C4 模型图（上下文、容器、组件、代码）、模块划分与职责、技术栈（含版本与选型理由）、部署拓扑、架构决策记录（ADR，含状态/背景/决策/后果） |
| 4 | **数据模型** | 条件必填 | 25 分钟 | ER 图（Mermaid）、实体定义（字段、类型、约束）、索引策略、数据迁移与种子方案、数据流图、存储容量估算、备份与保留策略 |
| 5 | **API 契约** | 否 | 25 分钟 | API 风格（REST/GraphQL/gRPC/WebSocket）及选型理由、端点目录（方法、路径、请求/响应模式）、认证鉴权方案、限流策略、版本管理策略、分页规范、错误响应格式 |
| 6 | **AI 技术规格** | 否 | 30 分钟 | LLM 选型矩阵（模型、供应商、优势、每 token 成本、备选方案）、Prompt 策略（系统提示词架构、few-shot 示例、思维链模式）、上下文窗口预算与缓存方案、RAG 管线设计（如适用）、成本估算与监控、模型评估标准 |
| 7 | **Agent 规则** | 否 | 35 分钟 | Agent 角色定义（职责、能力边界、约束）、工具定义（名称、描述、参数、MCP 服务绑定）、标准作业程序（SOP）、权限矩阵（按资源分读/写/执行）、Agent 间通信协议、升级与交接规则、安全护栏 |
| 8 | **评估体系** | 否 | 25 分钟 | 测试金字塔（单元/集成/端到端/手工）、基准测试套件与基线、各环境质量门禁、CI/CD 流水线阶段、代码覆盖率目标、性能与压力测试方案、验收测试标准、回归测试策略 |
| 9 | **安全与隐私** | 是 | 30 分钟 | 威胁模型（STRIDE/攻击树）、数据分级（公开/内部/机密/绝密）、认证与授权设计、静态与传输加密、密钥管理、合规要求（GDPR、等保、SOC2、HIPAA、ISO 27001）、应急响应预案、漏洞披露流程、依赖审计周期 |
| 10 | **实施计划** | 是 | 35 分钟 | 里程碑（含日期与交付物）、任务分解（Epic → Story → Task）、工作量估算与产能规划、风险登记册（概率、影响、缓解措施、责任人）、依赖关系图、资源需求（人员、基础设施、预算）、发布检查清单、回滚方案 |

**仅必填模块（1、2、3、9、10）预计总耗时：约 2 小时。**
**全套 10 模块：约 4-5 小时。** 但模板为你完成了 80% 的结构化工作——大部分时间是思考和决策，不是在写样板文字。

---

## AI 原生模式

在 CLI 向导中启用 `--ai-native`（或在提示时回答"是"），即可解锁每个模块中的 AI 专属内容：

### 各模块新增内容

| 模块 | AI 原生模式增加的内容 |
|------|---------------------|
| **项目章程** | AI 优先愿景；LLM 成本作为顶层约束；"AI 就绪度"作为成功指标 |
| **产品需求文档** | AI 交互角色画像（高级用户、普通提示用户等）；Prompt 驱动功能；模型行为验收标准 |
| **系统架构** | 从 `.mcp.json` 自动探测 MCP 服务拓扑；Agent Pool 规模规划；向量数据库集成；LLM 网关/负载均衡层 |
| **数据模型** | 向量嵌入 Schema；Prompt/响应日志表；Token 用量审计追踪；RAG 文档块存储 |
| **API 契约** | 流式端点（SSE/WebSocket）；模型推理 API；工具调用回调端点 |
| **AI 技术规格** | 完整 LLM 选型矩阵；Prompt 架构与缓存策略；上下文预算计算器；RAG 设计；成本监控面板 |
| **Agent 规则** | Agent 角色定义；MCP 工具绑定；标准作业程序文档；Agent 间消息协议；安全护栏 |
| **评估体系** | LLM-as-Judge 评估；Prompt 回归测试；毒性/偏见基准；幻觉检测管线 |
| **安全与隐私** | Prompt 注入威胁模型；Agent 权限分级；数据泄露防护；模型输出净化 |
| **实施计划** | Agent 分阶段上线计划；MCP 服务部署；向量数据库资源申请；LLM API Key 轮换时间表 |

### 自动探测

向导会读取项目根目录中以下文件（如存在），并自动预填相关字段：

- **`.mcp.json`** —— 提取 MCP 服务名称、启动命令、环境变量与工具数量。自动填充 Agent 工具矩阵和 MCP 拓扑部分。
- **`CLAUDE.md`** —— 提取项目描述、技术栈提及项、约定规范、已知注意事项。用真实的项目上下文预填项目章程、架构技术栈和 Agent 规则。
- **`pyproject.toml` / `package.json` / `go.mod` / `Cargo.toml`** —— 探测项目语言、依赖项和构建系统。自动预填架构模块中的技术栈。

### 条件模板块

模板使用 HTML 注释标记来控制 AI 原生内容的包含与排除：

```markdown
<!-- AI-NATIVE:START -->
## Agent Pool 拓扑
| Agent | 角色 | MCP 服务 | 最大并发 |
|-------|------|----------|----------|
| {{ AGENT_ORCHESTRATOR_ROLE }} | 编排器 | {{ AGENT_ORCHESTRATOR_MCP_SERVERS }} | {{ AGENT_ORCHESTRATOR_CONCURRENCY }} |
<!-- AI-NATIVE:END -->
```

在标准模式下，`init.py` 会删除这些块。在 AI 原生模式下，保留它们并提示用户填写其中每个 `{{ 占位符 }}`。

---

## 功能特性

### 模板引擎

- **零外部依赖** —— `init.py` 向导仅使用 Python 3.10+ 标准库（`pathlib`、`json`、`re`、`datetime`），无需 `pip install`。
- **兼容 Jinja2 的 `{{ PLACEHOLDER }}` 语法** —— 如果你的团队已在用 Jinja2 或 Ansible，语法完全一致。
- **YAML 前置元数据** —— 每个模板均以 YAML frontmatter 开头：标题、版本、依赖（引用了哪些其他模块）、预计完成时间、是否必填。
- **AI 原生条件块** —— `<!-- AI-NATIVE:START -->` / `<!-- AI-NATIVE:END -->` 标记让同一份模板同时服务两种模式。
- **智能默认值** —— 约 60% 的占位符有智能默认值，大部分可以按 Enter 接受。
- **上下文感知提示** —— 向导会记住你之前的回答。如果你在项目章程中将项目命名为"FilesInan"，后续所有模块的项目名称字段都会自动填充。

### 校验器

- **完整性检查** —— `validate.py` 扫描每个 `.md` 文件，寻找残留的 `{{ PLACEHOLDER }}` 模式（大写字母 + 下划线命名约定）。
- **代码块感知** —— 自动忽略围栏代码块（三个反引号或三个波浪线）内的 `{{ patterns }}`，避免文档中的示例模板产生误报。
- **GitHub CI 集成** —— 项目自带的 `.github/workflows/validate.yml` 在每次推送和 PR 时自动运行校验。红色 Badge 意味着你遗漏了占位符。
- **退出码语义** —— 全部模板干净时返回 0，存在残留占位符时返回 1。完美适配 CI 流水线。

### 项目结构

```
awesome-project-template/
├── templates/                          # 10 份架构模板（Markdown）
│   ├── 01-charter.md                   # 项目章程
│   ├── 02-prd.md                       # 产品需求文档
│   ├── 03-architecture.md              # 系统架构（C4 图、ADR）
│   ├── 04-data-model.md                # 数据模型（ER 图、实体、索引）
│   ├── 05-api-contract.md              # API 契约（端点、认证、版本管理）
│   ├── 06-ai-spec.md                   # AI 技术规格（LLM、Prompt、RAG）
│   ├── 07-agent-rules.md               # Agent 规则（角色、工具、SOP）
│   ├── 08-evaluation.md                # 评估体系（测试、基准、CI/CD）
│   ├── 09-security-privacy.md          # 安全与隐私（威胁、合规）
│   └── 10-implementation-plan.md       # 实施计划（里程碑、风险）
├── scripts/
│   ├── __init__.py                     # 包标记
│   ├── init.py                         # 交互式 CLI 向导（约 8,500 行）
│   └── validate.py                     # 占位符完整性校验器
├── examples/                           # 真实项目填写示例
│   ├── semiotic-eye/                   # Python/Streamlit AI 分析工具
│   └── filesinan/                      # 多 Agent 编排平台
├── .claude/
│   └── skills/
│       └── arch-wizard/                # Claude Code Skill 定义
│           ├── SKILL.md                # Skill 指令
│           └── references/             # Skill 参考文档
├── .github/
│   └── workflows/
│       └── validate.yml                # CI：推送/PR 时自动校验
├── docs/                               # 项目自身文档
├── README.md                           # 英文 README
├── README_zh.md                        # 中文 README（本文件）
└── LICENSE                             # MIT 许可证
```

---

## 为什么选择 ARCH？

大多数软件项目在启动时没有架构文档。理由千篇一律：

- "后面再写。"（你不会的。）
- "大家都清楚，没必要。"（新人加入时并不清楚。）
- "我们进度太快了，来不及写。"（你正在积累技术债，迟早要还。）

两周后，没人记得当初为什么选 PostgreSQL 而不是 MongoDB。三个月后，新同事入职需要两周的口述历史才能上手。六个月后，你开始做架构决策，却忘了之前决策的上下文——因为理由从未被记录下来。

**ARCH 强制你把架构对话提前。** 用几个小时的结构化思考（分散到团队，而不是压在一个人身上），你将得到以下问题的书面答案：

**做什么、为什么做**
- 我们要做什么，为什么重要？（项目章程）
- 为谁而做，他们需要什么？（产品需求文档）

**怎么做**
- 各部分如何协作？（系统架构、数据模型）
- 外部系统如何与之交互？（API 契约）

**AI 专项（如适用）**
- 用哪些大模型，为什么是这些？（AI 技术规格）
- 哪些 Agent 做什么，如何协同？（Agent 规则）
- 安全边界在哪里？（Agent 规则：权限分级）

**有没有信心**
- 怎么知道它能用？（评估体系）
- 怎么保证它安全？（安全与隐私）

**怎么落地**
- 从起点到终点的路径是什么？（实施计划）
- 可能出什么问题，我们有什么预案？（风险登记册）

### ARCH 不是什么

- **不是项目管理工具** —— ARCH 输出的是 Markdown 文件，不是甘特图。请自行集成 Linear、Jira 或飞书多维表格。
- **不是思考的替代品** —— 模板会提出正确的问题，但你仍需诚实地回答它们。把所有占位符填成"待定"毫无意义。
- **不是一次性操作** —— 架构文档不维护就会腐烂。ARCH 模板特意在 frontmatter 中设有 `last_reviewed` 字段。请每季度回顾一次。
- **不是万能银弹** —— 如果项目只是一个要扔掉的一周原型，你大概率不需要全部 10 个模块。只填项目章程（模块 1）和实施计划（模块 10），其余跳过。

### 适用场景

| 项目类型 | 推荐模块 | 理由 |
|----------|----------|------|
| **周末黑客松项目** | 1（章程）、10（实施计划） | 定义目标和粗略计划即可，其余跳过 |
| **早期创业 MVP** | 1、2、3、9、10 | 章程、PRD、高层架构、基本安全、计划。非 AI 原生项目跳过 AI 模块 |
| **成长期产品** | 全部标准模块（1-5、8-10） | 加入数据模型、API 契约和评估体系 |
| **AI 原生产品** | 全部 10 模块 | 需要完整的 AI 技术规格、Agent 规则和 AI 专项评估 |
| **企业/强合规项目** | 全部 10 模块 + 额外合规附录 | 所有模块必填。在模块 9 中补充等保/GDPR/SOC2/HIPAA 专项内容 |

---

## 模板格式

每个模板遵循统一的结构：

```markdown
---
title: "项目章程"
module: 1
version: "1.0.0"
required: true
dependencies: []
estimated_time: "5 分钟"
last_reviewed: "{{ DATE }}"
---

# 项目章程：{{ PROJECT_NAME }}

## 1. 愿景
{{ PROJECT_VISION }}

## 2. SMART 目标
| 目标 | 具体 (S) | 可衡量 (M) | 可实现 (A) | 相关 (R) | 有时限 (T) |
|------|----------|------------|------------|----------|------------|
| {{ GOAL_1_NAME }} | {{ GOAL_1_SPECIFIC }} | {{ GOAL_1_MEASURABLE }} | ... | ... | ... |
...
```

主要约定：

- **`{{ PLACEHOLDER }}`** —— 全大写 + 下划线。向导会依次提示填写，校验器会检查是否有残留。
- **`<!-- AI-NATIVE:START -->` / `<!-- AI-NATIVE:END -->`** —— 条件包含块。标准模式下删除，AI 原生模式下保留并填写。
- **YAML frontmatter** —— 机器可读的元数据。向导用来决定提问顺序（按依赖关系排序）和预估总耗时。
- **Mermaid 图表** —— 架构（C4）、数据模型（ER）和部署拓扑图均使用 Mermaid 语法编写。在 GitHub、VS Code（安装插件后）和大多数 Markdown 阅读器中都能直接渲染。

---

## 同类工具对比

| 工具 | ARCH | ADR 工具（adr-tools、log4brains） | C4 模型（Structurizr） | 飞书/Notion 模板 |
|------|------|----------------------------------|------------------------|-----------------|
| **覆盖范围** | 全架构文档套件（10 模块） | 仅架构决策记录 | 仅系统架构图 | 通用 |
| **AI 原生支持** | 内置（Agent 规则、AI 规格、MCP 拓扑） | 无 | 无 | 无 |
| **校验** | CLI 校验器 + CI | 人工审查 | DSL 编译器 | 人工审查 |
| **格式** | Markdown（Git 友好） | Markdown | DSL（Structurizr） | 私有格式 |
| **离线使用** | 支持（本地文件） | 支持 | 取决于工具 | 不支持（云端） |
| **费用** | 免费，MIT 协议 | 免费 | 免费（开源版）/ 付费（云端） | 免费/付费 |
| **依赖** | Python 3.10+（仅标准库） | Shell + 编辑器 | Java / Docker | 浏览器 |

ARCH 并不是比这些工具"更好"——而是有不同的定位。ADR 工具擅长决策记录。Structurizr 擅长 C4 图表。飞书文档擅长多人协作编辑。ARCH 擅长的是：从零开始，一次搞定一套完整的架构文档，附赠自动校验。

---

## 中国 AI 生态集成指南

ARCH 的 AI 原生模式在设计时就考虑了中国 AI 开发生态的特殊性。以下是针对国内常用 AI 平台和工具的集成说明。

### 支持的国产大模型平台

| 平台 | API 兼容接口 | 模型示例 | ARCH 模块 6 中的配置建议 |
|------|-------------|----------|------------------------|
| **阿里云百炼 (DashScope)** | OpenAI 兼容 (`dashscope.aliyuncs.com/compatible-mode/v1`) | Qwen-VL-Plus, Qwen-Max, Qwen-Turbo | 配置 `base_url` 为 DashScope 端点；`VISION_MODEL` 推荐 `qwen-vl-plus` |
| **DeepSeek** | OpenAI 兼容 (`api.deepseek.com/v1`) | DeepSeek-V3, DeepSeek-R1 | 配置 `reasoning_effort` 参数；注意 `max_tokens` 设置较大值以利用长上下文 |
| **Moonshot (月之暗面)** | OpenAI 兼容 (`api.moonshot.cn/v1`) | Kimi (moonshot-v1-8k/32k/128k) | 利用超长上下文窗口（128K）；适合全量文档分析场景 |
| **智谱 AI (ZhipuAI)** | OpenAI 兼容 + 自有 SDK | GLM-4-Plus, GLM-4V | 注意 `temperature` 范围与 OpenAI 略有差异（0.01-0.99） |
| **百度文心 (Qianfan)** | 自有 API (`qianfan.baidubce.com`) | ERNIE-4.0, ERNIE-Speed | 需使用 Baidu SDK 或配置兼容层；注意 token 计费单位差异 |
| **字节豆包 (Doubao)** | 自有 API (火山引擎) | Doubao-Pro, Doubao-Lite | 需通过火山引擎 ARK 平台接入；使用 Ark SDK |
| **MiniMax** | OpenAI 兼容 (`api.minimax.chat/v1`) | abab6.5s, abab6.5 | 支持 `role_meta` 扩展参数；支持音视频多模态 |

### 国内 MCP 生态

ARCH 的 Agent 规则模块（模块 7）支持以下国内常用的 MCP 服务配置：

- **阿里云 MCP 服务** —— OSS 对象存储操作、Tablestore 表格存储、日志服务 SLS、函数计算 FC
- **DeepSeek MCP 社区工具** —— 代码审查、文档生成、知识库检索
- **飞书开放平台** —— 文档读写、多维表格操作、消息推送、审批流程
- **微信生态** —— 公众号素材管理、小程序云开发
- **私有化部署** —— 内网 API 网关、自建向量数据库（Milvus/Weaviate）、企业内部知识库

在模板中，MCP 服务配置示例如下：

```json
{
  "mcpServers": {
    "dashscope": {
      "command": "npx",
      "args": ["-y", "@anthropic/mcp-server-dashscope"],
      "env": {
        "DASHSCOPE_API_KEY": "{{ DASHSCOPE_API_KEY }}",
        "DASHSCOPE_BASE_URL": "https://dashscope.aliyuncs.com/compatible-mode/v1"
      }
    },
    "deepseek": {
      "command": "npx",
      "args": ["-y", "@anthropic/mcp-server-deepseek"],
      "env": {
        "DEEPSEEK_API_KEY": "{{ DEEPSEEK_API_KEY }}"
      }
    }
  }
}
```

### Claude Code 在国内的使用

ARCH 的 `/arch-wizard` Skill 完全兼容 Claude Code 在中国大陆的使用场景：

- **API 代理配置** —— 如果你的 Claude Code 通过代理访问 Anthropic API，ARCH 向导会自动检测并记录代理配置到模块 3（系统架构）中的部署拓扑。
- **中国区镜像加速** —— 克隆仓库时可使用 Gitee 镜像（如有）或 GitHub 加速服务。
- **混合模型策略** —— 模块 6（AI 技术规格）支持"海外 Claude + 国内 Qwen/DeepSeek"的混合模型架构：Claude 处理复杂推理，国产模型处理高频低成本请求。模板中提供了现成的路由策略配置示例。
- **合规注意事项** —— 模块 9（安全与隐私）包含中国特有的合规章节：
  - 《个人信息保护法》（PIPL）数据本地化要求
  - 等保 2.0 三级测评关键控制点
  - 《数据安全法》数据分级分类要求
  - 《生成式人工智能服务管理暂行办法》算法备案与安全评估
  - 跨境数据传输安全评估

### 国产技术栈适配

ARCH 模板对中国开发者常用的技术栈做了针对性适配：

| 技术领域 | 国际主流 | 国内常用替代 | ARCH 模板适配情况 |
|----------|----------|-------------|------------------|
| 前端框架 | React, Next.js | Vue, Nuxt, Ant Design | 模块 3 中对 Vue 生态有独立的技术栈表格 |
| 后端框架 | Express, FastAPI | Spring Boot, Gin, Koa | 模板预填示例覆盖 Java/Go/Node 三大生态 |
| 数据库 | PostgreSQL | OceanBase, PolarDB, TiDB | 模块 4 中有分布式数据库特殊考量（分片、多活） |
| 部署平台 | Vercel, AWS | 阿里云, 腾讯云, 华为云 | 模块 3 和模块 10 中有国内云厂商的部署架构示例 |
| 消息队列 | RabbitMQ, Kafka | RocketMQ, Pulsar | 模块 3 中消息队列选型填写了国内常见选项 |
| CI/CD | GitHub Actions | 云效, Jenkins, 蓝盾 | 模块 8 中有国内 DevOps 平台的流水线示例 |
| 监控告警 | Datadog, Grafana Cloud | ARMS, Prometheus + Grafana, 夜莺 | 模块 3 和模块 8 中收录了国产可观测性方案 |

---

## 贡献指南

欢迎贡献。方式如下：

### 报告问题

提交 GitHub Issue。请包含：
- 你在做什么（使用的命令和模式）
- 你期望发生什么
- 实际发生了什么
- Python 版本（`python --version`）和操作系统

### 提交 PR

1. Fork 本仓库。
2. 创建功能分支（`git checkout -b feat/my-feature`）。
3. 进行修改。
4. 如有必要，添加或更新测试。
5. 对模板运行校验器，确保没有破坏任何内容：
   ```bash
   python scripts/validate.py --path templates/
   ```
6. 提交 PR，附上清晰的变更说明和理由。

### PR 质量标准

- **模板变更**：在 `examples/` 中附带一份展示了真实使用场景的填写示例。
- **脚本变更**：保持零依赖原则（仅标准库）。
- **新模块**：遵循现有模板格式（YAML frontmatter、`{{ PLACEHOLDER }}` 约定、相关位置添加 AI-NATIVE 块）。

### 贡献示例

真实项目示例存放在 `examples/` 目录中，展示了一套完整填写后的 ARCH 文档是什么样子。贡献示例的步骤：

1. 创建目录：`examples/你的项目名/`
2. 从 `templates/` 复制全部 10 个模板到该目录。
3. 用真实（或逼真）的数据填写它们。
4. 运行 `python scripts/validate.py --path examples/你的项目名/`，确认零残留占位符。
5. 提交 PR。

当前示例：
- **semiotic-eye** —— 一个基于 Python/Streamlit 的多模态符号学分析工具，使用 DashScope Qwen-VL。展示了一个独立开发者主导的 AI 原生项目，采用插件化架构。
- **filesinan** —— 一个多 Agent 并行文件处理编排平台。展示了一个团队协作的 AI 原生项目，具有复杂的 Agent 拓扑和 MCP 服务集成。

---

## 常见问题

### 我必须填写全部 10 个模块吗？

不需要。4 个模块是必填的（1、2、3、9、10）。其余为条件必填或可选。向导会询问你要启用哪些模块。你也可以在生成后删除不需要的 `.md` 文件——校验器只检查存在的文件。

### 能跳过某些模块，之后再补吗？

可以。用同样的 `--output` 目录再次运行 `python scripts/init.py`。它会检测已有文件，只提示缺失的模块。多轮运行请保持一致地使用（或不使用）`--ai-native` 标志。

### 我的项目不用 AI，怎么办？

使用标准模式（不加 `--ai-native`）。AI-NATIVE 块会从输出中剥离，你不会被提示填写 AI 相关字段。模块 6（AI 技术规格）和模块 7（Agent 规则）会被完全跳过。

### ARCH 能用于非 Python 项目吗？

可以。ARCH 输出的只是 Markdown 文件，模板是语言无关的。运行向导（`init.py`）需要 Python 3.10+，但生成的产物只是 `.md` 文件，任何项目都可以使用。

### 能自定义模板吗？

可以。直接编辑 `templates/` 中的文件。向导在运行时读取它们，任何修改（新增章节、删除占位符、添加 AI-NATIVE 块）都会自动生效。如果你维护了一个 Fork，请按照团队规范更新 `templates/`。

### 如何将 ARCH 集成到已有项目？

```bash
# 在你的项目根目录下
git clone https://github.com/azrael/awesome-project-template.git /tmp/arch-templates
python /tmp/arch-templates/scripts/init.py --output ./docs/architecture/
# 回答提示
rm -rf /tmp/arch-templates
```

或者使用 Claude Code Skill（`/arch-wizard`），它会就地处理一切。

### ARCH 和 CONTRIBUTING.md 有什么区别？

CONTRIBUTING.md 告诉人们如何贡献代码。ARCH 告诉人们代码是什么、为什么存在、如何组织、如何构建。它们是互补的。一个成熟的项目两者都有。

### ARCH 只适用于新项目吗？

不是。ARCH 同样适用于从未有过架构文档的存量项目。填写模板的过程会强制你将之前隐含做出的决策显式表达出来。这个过程可能很痛苦——但它很有价值，会暴露出不一致和未被记录的前提假设。

---

## 路线图

计划中的改进（暂无时间表，社区驱动）：

- **`arch-diff` 工具** —— 比较两个版本的 ARCH 文档套件，生成架构决策变更日志。
- **模板变体** —— 移动端 App 变体、游戏开发变体、数据管线变体（在通用模板集之外的行业专用模板）。
- **`arch-update` 工具** —— 交互式更新单个模块，无需重新运行完整向导。已填写的答案作为默认值保留。
- **多语言向导** —— CLI 向导支持中文、日文、西班牙文等（目前仅英文，但模板和本文档已是中英双语）。
- **Git Hooks 集成** —— Pre-commit Hook，在提交前运行 `validate.py` 并阻止含未填充占位符的提交。
- **导出格式** —— 将 ARCH 文档套件渲染为 PDF（通过 Pandoc）或 HTML（静态站点）。

---

## 许可证

MIT —— 详见 [LICENSE](LICENSE) 文件。

---

## 致谢

ARCH 受以下思想启发：

- **C4 模型**（Simon Brown） —— 架构文档应该是分层的、人人都能看懂的。
- **架构决策记录 (ADR)**（Michael Nygard, ThoughtWorks） —— 架构决策应该被捕获为结构化的、不可变的记录。
- **The Twelve-Factor App** —— 一个架构良好的应用遵循一组明确的原则。
- **Claude Code** 与 **MCP 协议**（Anthropic） —— 创造了一个 AI Agent 自己也需要架构文档的平台。
- 每一位加入项目时问"文档在哪里"却被告知"没有"的开发者。
