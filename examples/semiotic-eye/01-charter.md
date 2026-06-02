---
template_version: 1.0.0
required: true
depends_on: []
ai_native_fields: 5
estimated_minutes: 15
---

# 符号之眼 · Semiotic Eye — Project Charter

> **Example**: This is a filled example for the [semiotic eye](../../../semiotic eye/) project.

## 1. 项目标识

| 属性 | 值 |
|------|-----|
| **项目名称** | 符号之眼 · Semiotic Eye |
| **代号** | semiotic-eye |
| **版本** | 0.3 |
| **创建日期** | 2025-12-01 |
| **最后更新** | 2026-06-01 |
| **作者/团队** | Solo Developer |
| **仓库 URL** | (local git repo under `semiotic eye/`) |

## 2. 项目愿景

> 一句话描述项目的核心价值。

一个多维度符号学分析工作台，让用户上传一张图片即可获得 8 种经典符号学理论的并行分析结果，支持自定义理论扩展，将复杂的符号学分析流程民主化为零门槛的 Web 体验。

## 3. 目标 (SMART)

- [ ] **Goal 1**: 实现 8 种经典符号学理论的自动分析 — 衡量标准: 每种理论独立调用 Qwen-VL 并返回结构化 JSON，解析成功率 > 90%
- [ ] **Goal 2**: 提供插件式自定义理论系统 — 衡量标准: 用户可通过 JSON 编辑器在 UI 中创建、保存、验证新理论，运行时动态注册无需重启
- [ ] **Goal 3**: 零前端成本的完整 Dashboard — 衡量标准: 纯 Streamlit 实现卡片网格、杂志视图、追问对话、历史记录管理，无需额外前端框架

## 4. 非目标 (明确不做的)

- 不做多人协作 / 用户系统 / 权限管理
- 不做实时视频流分析（仅支持静态图片 PNG/JPEG/WebP）
- 不做移动端 Native App（仅 Web 端）
- 不做离线分析（必须依赖 DashScope API）

## 5. 干系人

| 角色 | 姓名/ID | 责任 | 联系 |
|------|---------|------|------|
| Product Owner | Solo Developer | 产品方向、功能规划、用户调研 | — |
| Tech Lead | Solo Developer | 架构设计、代码实现、部署运维 | — |
| Developer | Solo Developer | 全部开发和测试 | — |

## 6. 成功指标

| 指标 | 目标值 | 测量方法 | 测量频率 |
|------|--------|----------|----------|
| 单张图片分析完成时间 | < 90 秒 (8 理论) | 端到端计时（上传 → 最终卡片渲染） | 每次运行 |
| JSON 解析成功率 | > 95% | parser.extract_json() 成功返回 dict 的比例 | 每 50 次分析 |
| 用户自定义理论可用性 | 创建 → 保存 → 分析全程 < 3 分钟 | 用户时间测量 | 功能发布时 |

## 7. 技术栈偏好

| 层级 | 首选 | 备选 | 理由 |
|------|------|------|------|
| 语言 | Python 3.x | — | Streamlit 生态 + 数据科学友好 |
| 框架 | Streamlit | Gradio | 零前端成本、原生 Python UI、部署简单 |
| 数据库 | JSON 文件 (`data/` 目录) | SQLite | 项目为单用户桌面工具，无需数据库服务器 |
| 部署 | 本地 `streamlit run` | Streamlit Cloud | 个人桌面工具，无需远程部署 |

## 8. 约束与假设

**约束**:
- 必须使用 DashScope Qwen-VL API（API Key 仅存储在本地 `.env`）
- 图片大小限制 10MB，仅支持 PNG/JPEG/WebP
- 每个理论独立调用一次 LLM（不做单次批量出所有理论结果）

**假设**:
- 用户具备一定的符号学基础知识，能理解分析结果中的学术术语
- 用户的 DashScope API Key 有足够的配额（每次完整分析约 8 次 API 调用）
- 用户使用现代浏览器，支持 Streamlit 渲染

<!-- AI-NATIVE:START -->
## 9. AI 开发环境

| 配置项 | 路径/值 |
|--------|---------|
| CLAUDE.md | `CLAUDE.md` (workspace root) |
| .mcp.json | `.mcp.json` (workspace root) |
| Skills 目录 | `.claude/skills/` (superpowers 系列 + multi-agent-workflow + orchestrate) |
| 主要 MCP Server | playwright, filesystem, context7 |
| Agent 类型 | Claude Code (主 Agent), codegraph (代码索引), cavecrew (子 Agent 池) |
| 代码索引工具 | codegraph (SQLite 知识图谱, 实时文件监听) |
<!-- AI-NATIVE:END -->
