---
template_version: 1.0.0
required: true
depends_on: ["02-prd", "03-architecture", "04-data-model"]
ai_native_fields: 4
estimated_minutes: 35
---

# 符号之眼 · Semiotic Eye — Implementation Plan

> **Example**: This is a filled example for the [semiotic eye](../../../semiotic eye/) project.

## 1. 里程碑

| 里程碑 | 日期 | 交付物 | 状态 | 验收人 |
|--------|------|--------|------|--------|
| M1: 核心管线 | 2025-12-01 | app.py + orchestrator.py + parser.py + client.py 基础分析管线可运行 | ✅ Completed | Developer |
| M2: 8 个内置理论 | 2025-12-15 | 8 种符号学理论的 prompt + parse + card 实现 (saussure, peirce_barthes, hall, greimas, eco, lotman, gestalt, color_semiotics) | ✅ Completed | Developer |
| M3: Dashboard UI | 2026-01-10 | Dashboard 卡片网格 + Ink-Scholar 主题 + 导出功能 + 历史记录管理 | ✅ Completed | Developer |
| M4: 高级功能 | 2026-03-01 | 杂志视图 (MagazineRenderer) + 追问对话 (ChatSession) + 自定义理论 (theory_builder) | ✅ Completed | Developer |
| M5: 质量加固 | 2026-05-01 | 错误分类处理、4 级 JSON 容错、预设场景按钮、URL 图片加载 | ✅ Completed | Developer |
| M6: 未来规划 | TBD | 单元测试套件 + CI/CD + 性能优化 + 移动端适配 | ⬜ Not Started | Developer |

### 里程碑状态定义

| 状态 | 含义 |
|------|------|
| 🟢 On Track | 按计划进行，无明显风险 |
| 🟡 At Risk | 存在风险但可控，需关注 |
| 🔴 Blocked | 被外部依赖或未预见问题阻塞 |
| ✅ Completed | 已完成并验收通过 |
| ⬜ Not Started | 尚未开始 |

## 2. 任务分解

| Task ID | 任务名称 | 依赖 | 预估工时 (h) | 负责人 | 状态 | 备注 |
|---------|----------|------|-------------|--------|------|------|
| T-001 | 搭建项目骨架 (目录结构 + pyproject.toml + .env + .gitignore) | — | 2 | Developer | ✅ | 已完成 |
| T-002 | 实现 BaseTheory 抽象基类 + CardData/Finding dataclass | T-001 | 2 | Developer | ✅ | 已完成 |
| T-003 | 实现 DashScope API 客户端 (build_client + encode_image) | T-001 | 1 | Developer | ✅ | 已完成 |
| T-004 | 实现 4 级 JSON 容错解析器 (extract_json) | T-002 | 3 | Developer | ✅ | 已完成 |
| T-005 | 实现 Orchestrator (run_pipeline + run_pipeline_iter + run_synthesis) | T-003, T-004 | 4 | Developer | ✅ | 已完成 |
| T-006 | 实现索绪尔 + 皮尔士巴特 + 霍尔 3 种理论 | T-002 | 6 | Developer | ✅ | 已完成 |
| T-007 | 实现格雷马斯 + 艾柯 + 洛特曼 3 种理论 | T-002 | 6 | Developer | ✅ | 已完成 |
| T-008 | 实现格式塔 + 色彩符号学 2 种理论 | T-002 | 4 | Developer | ✅ | 已完成 |
| T-009 | 实现 Dashboard (inject_theme + render_card_grid) | T-002 | 4 | Developer | ✅ | 已完成 |
| T-010 | 实现 Report Renderer (render_full_report) | T-002 | 2 | Developer | ✅ | 已完成 |
| T-011 | 实现 Streamlit app.py 主 UI (侧边栏 + 主区域 + session state) | T-005 | 8 | Developer | ✅ | 已完成 |
| T-012 | 实现杂志视图 (MagazineRenderer) | T-009 | 4 | Developer | ✅ | 已完成 |

### 工时汇总

| 类型 | 总工时 |
|------|--------|
| 计划总工时 | 46 hours |
| 已消耗工时 | 46 hours (全部里程碑 M1-M5 已完成) |
| 剩余工时 | 0 hours (核心功能已完成，M6 为未来规划) |
| 缓冲 (10%) | 4.6 hours |

## 3. 风险登记册

| 风险 ID | 描述 | 概率 | 影响 | 等级 | 缓解措施 | 责任人 | 状态 |
|---------|------|------|------|------|----------|--------|------|
| R-001 | DashScope API 模型变更导致 prompt 兼容性问题 | 中 | 高 | 🟠 High | 使用环境变量 VISION_MODEL 控制模型名称，便于切换 | Developer | Active |
| R-002 | Qwen-VL JSON 输出格式不稳定，解析失败率高 | 中 | 高 | 🟠 High | 4 级容错解析器 + parse_response 字段补全 | Developer | Mitigated |
| R-003 | API 调用延迟累积导致 8 理论总耗时过长 | 高 | 中 | 🟡 Medium | 串行执行 (单个 ≤10s, 总计 ≤90s) 可接受；未来可探索并行 | Developer | Accepted |
| R-004 | Streamlit 每次交互重运行脚本导致性能问题 | 低 | 低 | 🟢 Low | 使用 st.session_state 缓存分析结果 | Developer | Mitigated |
| R-005 | 自定义理论的 system_prompt 质量参差不齐导致分析不可用 | 中 | 中 | 🟡 Medium | JSON schema 校验 + validate_theory_json() 基本验证 + UI 提示最佳实践 | Developer | Active |
| R-006 | 图片过大导致 API 调用失败或内存溢出 | 中 | 中 | 🟡 Medium | 10MB 大小限制 + MIME 类型校验 | Developer | Mitigated |

### 风险等级矩阵

| 等级 | 定义 | 响应策略 |
|------|------|----------|
| 🔴 Critical | 概率高 + 影响大 | 立即制定应急计划，每日跟踪 |
| 🟠 High | 概率高 + 影响小 或 概率低 + 影响大 | 制定预案，每周跟踪 |
| 🟡 Medium | 概率中 + 影响中 | 定期监控，月度回顾 |
| 🟢 Low | 概率低 + 影响小 | 记录备查，按需跟踪 |

## 4. 依赖图

```mermaid
flowchart TD
    T001[T-001: 搭建项目骨架]
    T002[T-002: BaseTheory 抽象基类]
    T003[T-003: API 客户端]
    T004[T-004: JSON 容错解析器]
    T005[T-005: Orchestrator 分析管线]
    T006[T-006: 索绪尔 + 皮尔士 + 霍尔]
    T007[T-007: 格雷马斯 + 艾柯 + 洛特曼]
    T008[T-008: 格式塔 + 色彩符号学]
    T009[T-009: Dashboard 卡片网格]
    T010[T-010: Report Renderer]
    T011[T-011: app.py 主 UI]
    T012[T-012: 杂志视图]

    T001 --> T002
    T001 --> T003
    T002 --> T004
    T002 --> T005
    T003 --> T005
    T002 --> T006
    T002 --> T007
    T002 --> T008
    T002 --> T009
    T002 --> T010
    T005 --> T011
    T004 --> T011
    T006 --> T011
    T007 --> T011
    T008 --> T011
    T009 --> T011
    T010 --> T011
    T009 --> T012
    T011 --> T012
```

### 关键路径

```
T-001 → T-002 → T-005 → T-011 → T-012
```

**关键路径总工时**: 2 + 2 + 4 + 8 + 4 = 20 hours

## 5. 资源计划

| 角色 | 人数 | 职责 | 技能要求 |
|------|------|------|----------|
| Full-Stack Developer | 1 | 全部设计、开发、测试、部署 | Python, Streamlit, LLM API 集成, UI/UX 设计 |
| Domain Expert (Symbolics) | 0 (自行研究) | 符号学理论知识的整理和 prompt 设计 | 符号学理论基础 |

### 团队组成

| 团队 | 成员 | 汇报对象 | 沟通渠道 |
|------|------|----------|----------|
| 全栈开发 | Solo Developer | — | 本地开发 |
| 符号学顾问 | 自行研究 + 公开教材 | — | 文献调研 |

## 6. 各阶段 Definition of Done

### M1: 核心管线

- [ ] BaseTheory 抽象基类定义完毕，3 个抽象方法明确
- [ ] API 客户端可成功调用 Qwen-VL 并返回文本
- [ ] extract_json() 4 级容错可处理常见 LLM 输出格式
- [ ] run_pipeline() 可遍历理论列表并返回结果 dict

### M2: 8 个内置理论

- [ ] 每个理论实现了 build_prompt() / parse_response() / render_card()
- [ ] 每个理论在 __init__.py 中注册，get_all_theories() 返回 8 个
- [ ] 每个理论的 parse_response() 包含字段补全逻辑 (setdefault)
- [ ] 每个理论的 render_card() 返回有效的 CardData

### M3: Dashboard UI

- [ ] app.py 启动无错误，侧边栏包含上传组件 + 理论勾选框
- [ ] 分析进度条实时更新，流式展示每个理论完成状态
- [ ] 卡片网格正确渲染 CardData，Ink-Scholar 主题字体加载成功
- [ ] JSON 和 Markdown 导出文件格式正确

### M4: 高级功能

- [ ] 杂志视图封面 + 各理论段落 + 关键词正确渲染
- [ ] ChatSession 支持多轮追问，上下文正确注入
- [ ] 自定义理论创建 → 保存 → 运行时注册 → 分析全流程可用
- [ ] 历史记录可查看、删除

### M5: 质量加固

- [ ] API 错误分类处理 (配额/认证/超时 分别中文提示)
- [ ] 4 个预设场景按钮 (动漫/摄影/广告/电影) 可一键勾选
- [ ] URL 图片加载功能可用 (含超时和错误处理)
- [ ] 图片格式/大小验证逻辑完整

## 7. 沟通计划

| 会议/活动 | 频率 | 参与者 | 目的 | 时长 |
|-----------|------|--------|------|------|
| 个人开发 Session | 按需 | Solo Developer | 编写代码 + 手动测试 | 1-3 hours |
| 代码审查 (AI) | 每次功能完成后 | Developer + cavecrew-reviewer | 审查 diff，发现 bug 和改进点 | 5-10 min (AI) |
| 规划会议 (AI) | 每个新 feature 前 | Developer + Claude Code | brainstorming + writing-plans | 5-15 min (AI) |

## 8. 进度跟踪

### 8.1 燃尽图数据 (示例)

| 周次 | 计划剩余 | 实际剩余 | 偏差 | 备注 |
|------|----------|----------|------|------|
| W1 | 44h | 44h | 0 | 项目骨架 + API 客户端 + 解析器 |
| W2 | 36h | 36h | 0 | Orchestrator + 3 种理论 |
| W3 | 26h | 26h | 0 | 剩余 5 种理论 |
| W4 | 16h | 16h | 0 | Dashboard UI + 导出功能 |

### 8.2 跟踪工具

- **项目管理**: 个人 TODO 列表 (Markdown)
- **任务看板**: 无 (单人项目)
- **时间跟踪**: 手动估算
- **文档协作**: CLAUDE.md + ARCH 模板

<!-- AI-NATIVE:START -->
## 9. AI Agent 调度策略

### 9.1 任务分配矩阵

| 任务组 | 负责 Agent | 并行/串行 | 预计耗时 | 前置条件 |
|--------|------------|-----------|----------|----------|
| 代码定位与影响分析 | cavecrew-investigator | 串行 (单 Agent) | < 30s | Read/Grep 权限 |
| 小型编辑 (1-2 文件) | cavecrew-builder | 串行 (单 Agent) | < 120s | investigator 提供上下文 |
| Diff 审查 | cavecrew-reviewer | 串行 (单 Agent) | < 60s | builder 完成编辑 |
| 8 理论并行分析 | multi-agent-workflow (并行) | 并行 (4 worker × 2 theory each) | < 45s (vs 90s 串行) | 各理论独立，无强依赖 |
| 大规模调研 | orchestrate (Research Swarm) | 并行 (10-60+ agents) | 按需 | 全新领域探索 |

### 9.2 调度模式推荐

| 模块数 | 推荐模式 | 理由 |
|--------|----------|------|
| 1-3 模块 | Claude Code 直接处理 | 开销最小，无需子 Agent 调度 |
| 4-7 模块 | multi-agent-workflow | 并行子 Agent 可显著缩短总耗时 |
| 8+ 模块 | orchestrate (Epic Parallel Build / Research Swarm) | 大规模并行，分批调度，集中集成 |

### 9.3 并行执行时间表

```mermaid
gantt
    title 8 理论并行分析计划 (multi-agent-workflow)
    dateFormat  HH:mm
    section Worker 1
    索绪尔 · 能指提取 :w1, 00:00, 10m
    皮尔士 + 巴特 · 所指分析 :w1b, after w1, 10m
    section Worker 2
    霍尔 · 编码/解码 :w2, 00:00, 10m
    格雷马斯 · 符号矩阵 :w2b, after w2, 10m
    section Worker 3
    艾柯 · 开放文本 :w3, 00:00, 10m
    洛特曼 · 符号圈 :w3b, after w3, 10m
    section Worker 4
    格式塔 · 视觉原则 :w4, 00:00, 10m
    色彩符号学 :w4b, after w4, 10m
```

### 9.4 Agent 执行规则

- **重试策略**: 单个理论分析失败自动重试 1 次 (超时/连接错误)，失败不阻塞其他理论
- **超时处理**: Qwen-VL API 默认超时 ~60s，2 次超时后返回 RuntimeError
- **结果合并**: 所有子 Agent 完成后，Orchestrator 按注册顺序合并 results dict
- **冲突解决**: 理论间无冲突 (各自独立分析)，通过 context dict 传递公共字段 (signs)
- **人工介入触发**: API 配额不足 / 认证失败时在 UI 提示用户操作

### 9.5 Agent 工作流定义

```yaml
workflow:
  name: "Semiotic Eye 分析管线"
  version: "0.3"
  stages:
    - stage: "图片验证"
      agent: "Streamlit App (主线程)"
      parallel: false
      tasks:
        - "MIME 类型校验 (PNG/JPEG/WebP)"
        - "文件大小校验 (< 10MB)"
      review_gate: "格式和大小验证通过"

    - stage: "理论分析"
      agent: "Orchestrator (run_pipeline_iter)"
      depends_on: ["图片验证"]
      parallel: false
      tasks:
        - "遍历已启用理论，依次调用 Qwen-VL"
        - "extract_json() 4 级容错解析"
        - "parse_response() 校验补全"
      review_gate: "每个理论返回 dict 或 _error"

    - stage: "结果渲染"
      agent: "Dashboard + Renderer + Magazine"
      depends_on: ["理论分析"]
      parallel: true
      tasks:
        - "render_card_grid() 卡片网格"
        - "render_full_report() Markdown 导出"
        - "MagazineRenderer 杂志视图"
        - "ChatSession 追问对话"
      review_gate: "所有渲染组件无异常"
```
<!-- AI-NATIVE:END -->
