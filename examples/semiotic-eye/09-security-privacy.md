---
template_version: 1.0.0
required: false
depends_on: ["03-architecture", "04-data-model", "05-api-contract"]
ai_native_fields: 5
estimated_minutes: 35
---

# 符号之眼 · Semiotic Eye — 安全与隐私

> **Example**: This is a filled example for the [semiotic eye](../../../semiotic eye/) project.

## 1. 威胁模型 (STRIDE 分析)

### 1.1 组件威胁分析

| 组件 | 威胁类型 | 威胁描述 | 严重性 | 缓解措施 |
|------|----------|----------|--------|----------|
| .env 文件 | I - Information Disclosure | API Key 泄露 (误提交到 Git、文件访问权限过宽) | Critical | `.gitignore` 排除 `.env`，CLAUDE.md 已记录此约定 |
| Streamlit App (app.py) | I - Information Disclosure | 错误信息可能泄露文件系统路径或 API 调用细节 | Low | 错误消息使用泛化的中文提示，不暴露内部 traceback |
| DashScope API 通信 | I - Information Disclosure | HTTPS 中间人攻击截获图片内容和分析结果 | Medium | 使用 HTTPS (DashScope API 强制加密) |
| 用户上传图片 | T - Tampering | 恶意构造的图片文件可能导致 Streamlit/Pillow 解析异常 | Low | MIME 类型校验、文件大小限制 (10MB) |
| data/*.json 历史文件 | I - Information Disclosure | 分析历史记录可能被其他本地进程读取 | Low | 本地桌面工具，信任本地环境 |
| DashScope API 调用 | D - Denial of Service | API 配额耗尽导致服务不可用 | Medium | 内置错误分类提示，引导用户检查额度 |
| 自定义理论 JSON | T - Tampering | 用户通过 JSON 编辑器注入恶意 system_prompt (prompt injection) | Low | JSON schema 校验 + 仅本地使用，无外部暴露 |

### 1.2 STRIDE 分类定义

| 类型 | 全称 | 含义 | 本系统中的典型场景 |
|------|------|------|--------------------|
| S | Spoofing | 身份伪造 | N/A (无用户系统，API Key 即为唯一定位凭据) |
| T | Tampering | 数据篡改 | 恶意构造的图片文件；自定义理论的 system_prompt 可能包含恶意指令 |
| R | Repudiation | 否认操作 | N/A (单用户桌面工具，无可审计的操作日志需求) |
| I | Information Disclosure | 信息泄露 | `.env` 误上传到 Git；图片内容通过 API 传输安全 |
| D | Denial of Service | 拒绝服务 | 客户端 API 配额耗尽；超大图片导致内存溢出 |
| E | Elevation of Privilege | 权限提升 | N/A (无权限层级，所有操作为当前用户权限) |

### 1.3 威胁优先级矩阵

| 威胁 ID | 可能性 | 影响 | 风险评分 | 优先级 | 计划处理时间 |
|---------|--------|------|----------|--------|--------------|
| THR-001 | Medium | Critical | 高 | High | 已完成 (.gitignore + CLAUDE.md 约定) |
| THR-002 | Low | Low | 低 | Low | 已完成 (错误分类处理) |
| THR-003 | Low | Medium | 低 | Low | 已完成 (HTTPS 默认) |
| THR-004 | Low | Medium | 低 | Low | 已完成 (MIME 校验 + 尺寸限制) |
| THR-005 | Medium | Low | 中 | Medium | 已缓解 (错误提示 + 重试机制) |

## 2. 数据分类

| 数据类别 | 敏感度 | 存储位置 | 保留期 | 加密方式 | 访问控制 |
|----------|--------|----------|--------|----------|----------|
| API Key | 高 (Secret) | `.env` 文件 | 永久 (直至手动更新) | 无 (明文文件) | 文件系统权限 + `.gitignore` |
| 用户上传图片 | 中 (User Content) | 内存 (不持久化) / base64 传入 API | 分析完成后丢弃 | HTTPS 传输加密 | 仅当前进程可访问 |
| 分析结果 | 低 (Derived Data) | `data/*.json` | 永久 (手动清理) | 无 (明文 JSON) | 文件系统权限 |
| LLM Prompt | 中 (IP) | 内存 (不持久化) | 每次 API 调用后丢弃 | HTTPS 传输加密 | 仅当前进程可访问 |
| 自定义理论配置 | 低 | `user_theories/*.json` | 永久 (手动删除) | 无 (明文 JSON) | 文件系统权限 |

### 数据分级标准

| 级别 | 标签 | 定义 | 示例 | 处理要求 |
|------|------|------|------|----------|
| Secret | 密钥 | 一旦泄露将导致未授权访问服务 | API Key | 不提交 Git、不硬编码、限制文件权限 |
| Internal | 内部 | 仅在本机使用的分析数据 | 分析结果、LLM Prompt | 无需额外保护，但避免通过不安全的网络传输 |
| Public | 公开 | 可公开发布的内容 | 导出的 Markdown 报告 | 无限制 |

## 3. 认证与授权方案

### 3.1 认证流程

```mermaid
sequenceDiagram
    participant User as 用户
    participant App as Streamlit App
    participant Auth as DashScope API
    participant DB as .env 文件

    User->>App: 启动应用
    App->>DB: load_dotenv() 读取 DASHSCOPE_API_KEY
    DB-->>App: API Key
    App->>Auth: POST /chat/completions + Bearer Token
    Auth-->>App: 200 OK (分析结果) 或 401 (Key 无效)
    App-->>User: 显示分析结果或认证失败提示
```

### 3.2 授权模型

| 角色 | 权限范围 | 继承 | 最大会话时长 |
|------|----------|------|--------------|
| 管理员 (本地用户) | 全部 (上传、分析、导出、创建理论、删除历史) | — | 无限制 (本地桌面应用) |

### 3.3 会话管理

- **会话存储**: Streamlit session_state (服务端内存)
- **会话超时**: 无 (Streamlit 默认不超时)
- **并发会话策略**: 单会话 (Streamlit 默认单线程)
- **强制下线机制**: 关闭浏览器标签页 = 结束会话

## 4. 合规要求

### 4.1 适用法规

| 法规 | 适用范围 | 关键要求 | 合规负责人 | 审计频率 |
|------|----------|----------|------------|----------|
| 无特定法规适用 | N/A | 本地桌面工具，不收集用户数据，不对外提供服务 | N/A | N/A |

### 4.2 GDPR 检查清单

| 条款 | 要求 | 实施状态 | 证据 |
|------|------|----------|------|
| 数据最小化 | 仅存储分析结果 JSON，不存储原始图片 | 已实施 | data/*.json 不含 image 字段 |
| 知情同意 | N/A (不上传数据到项目方服务器) | N/A | N/A |
| 数据可携带 | 用户可随时导出 JSON/Markdown 报告 | 已实施 | 下载按钮 |
| 被遗忘权 | 用户可随时删除 data/*.json 历史记录 | 已实施 | UI 提供删除按钮 |
| 数据保护官 | N/A (个人项目) | N/A | N/A |
| 泄露通知 | N/A (不持有其他用户数据) | N/A | N/A |

### 4.3 CCPA 检查清单

| 条款 | 要求 | 实施状态 | 证据 |
|------|------|----------|------|
| 知情权 | N/A (不收集个人信息) | N/A | N/A |
| 删除权 | 用户可删除历史分析记录 | 已实施 | UI 删除按钮 |
| 退出权 | N/A (不出售数据) | N/A | N/A |
| 非歧视 | N/A | N/A | N/A |

### 4.4 ISO 27001 检查清单

| 控制域 | 要求 | 实施状态 | 证据 |
|--------|------|----------|------|
| A.5 信息安全策略 | 有基本的代码安全约定 | 已实施 | CLAUDE.md + .gitignore |
| A.6 信息安全组织 | N/A (个人项目) | N/A | N/A |
| A.8 资产管理 | API Key 作为核心资产管理 | 已实施 | .env + .gitignore |
| A.9 访问控制 | 本地文件系统权限 | 已实施 | OS 默认权限 |
| A.12 操作安全 | 错误分类处理 + 重试机制 | 已实施 | orchestrator.py |
| A.14 系统获取开发 | 使用 pyproject.toml 管理依赖 | 已实施 | pyproject.toml |
| A.16 事件管理 | 错误提示 + 历史记录可审计 | 已实施 | data/*.json |
| A.18 合规性 | N/A (无外部合规要求) | N/A | N/A |

## 5. 密钥管理

| 密钥类型 | 存储方式 | 轮换周期 | 轮换方式 | 备份策略 |
|----------|----------|----------|----------|----------|
| DASHSCOPE_API_KEY | `.env` 文件 | 按需 (API Key 更新时) | 手动编辑 `.env` 文件 | 无自动备份 (建议用户自行备份) |
| VISION_MODEL | `.env` 文件 | 按需 (模型切换时) | 手动编辑 `.env` 文件 | 默认值 `qwen-vl-plus` 硬编码为 fallback |

### 密钥管理工具

| 工具 | 用途 | 集成方式 | 访问控制 |
|------|------|----------|----------|
| `python-dotenv` | 从 `.env` 文件加载环境变量 | `load_dotenv()` + `os.getenv()` | 文件系统权限 |
| `.gitignore` | 防止 API Key 提交到版本控制 | 排除 `.env` 和 `.venv/` | Git 配置 |

### 密钥泄露响应

1. **检测**: Git diff 检查 commit 内容；`git status` 检查是否有 `.env` 被 staged
2. **隔离**: 立即在 DashScope 控制台撤销泄露的 API Key
3. **轮换**: 在 DashScope 控制台生成新 Key，更新 `.env` 文件
4. **审计**: 检查 DashScope 控制台的使用记录，确认是否有未授权调用
5. **修复**: 检查 `.gitignore` 确保 `.env` 被正确排除

## 6. 事件响应流程

```mermaid
graph LR
    A[Detection] --> B[Containment]
    B --> C[Eradication]
    C --> D[Recovery]
    D --> E[Post-Mortem]
```

### 阶段详情

| 阶段 | 活动 | SLA | 负责人 | 输出物 |
|------|------|-----|--------|--------|
| **检测** | 用户发现分析异常 (全部理论失败、错误信息不明) | 即时 | 用户 + Developer | 错误截图 / 日志 |
| **遏制** | 检查 API Key 和网络连接，确认问题范围 | < 15 min | Developer | 问题定位报告 |
| **根除** | 修复根因：更新 API Key、修复 prompt、修复 parser | < 1 hour | Developer | 代码修复 + 测试通过 |
| **恢复** | 重新运行分析，验证所有理论正常工作 | < 10 min | Developer | 成功分析结果 |
| **复盘** | 记录问题原因和修复方案，更新相关文档 | 事后 | Developer | 简要记录 |

### 事件等级定义

| 等级 | 描述 | 示例 | 通知范围 | 上报要求 |
|------|------|------|----------|----------|
| SEV-1 | 核心功能完全不可用 | 所有理论分析均失败；应用无法启动 | 用户 | 立即修复 |
| SEV-2 | 部分功能异常 | 单个理论分析失败；JSON 解析失败率升高 | 用户 | 24h 内修复 |
| SEV-3 | 非关键功能异常 | 导出按钮不响应；杂志视图渲染异常 | 用户 | 下个版本修复 |
| SEV-4 | 体验问题 | UI 布局小偏移；中文提示不优雅 | 无需通知 | 按需修复 |

## 7. 依赖扫描

| 层级 | 扫描工具 | 频率 | 自动化 | 阻断策略 |
|------|----------|------|--------|----------|
| 代码依赖 | `pip list --outdated` | 按需 | 手动 | 仅记录，不阻断 |
| 容器镜像 | N/A (不使用容器) | N/A | N/A | N/A |
| 基础设施 | N/A (本地运行) | N/A | N/A | N/A |
| SAST | `ast.parse()` 语法检查 | 每次提交 | 手动 | 阻断 |
| DAST | N/A (无外部 Web 暴露) | N/A | N/A | N/A |

### CVE 响应策略

- **严重 (Critical)**: 立即更新受影响的依赖版本，运行完整导入验证
- **高危 (High)**: 24h 内评估影响，如果不是核心依赖则按需更新
- **中危 (Medium)**: 下次维护时更新
- **低危 (Low)**: 记录备查，无强制更新时间要求

<!-- AI-NATIVE:START -->
## 8. AI Agent 安全

### 8.1 Agent 权限分级

| 级别 | 名称 | 权限范围 | 需要人工确认 | 示例 Agent |
|------|------|----------|--------------|------------|
| L0 | 只读 Agent | 仅读取代码和文件 | 否 | cavecrew-investigator |
| L1 | 受限写 Agent | 可编辑 1-2 个文件 + 运行验证命令 | 编辑文件前需确认 | cavecrew-builder |
| L2 | 审查 Agent | 读 + git diff + 输出建议 | 否 (只输出建议) | cavecrew-reviewer |
| L3 | 编排 Agent | 读 + 写 + 执行 + 调度子 Agent + 删除 | 关键操作前需确认 (目前为手动审批) | Claude Code Orchestrator |
| L4 | 完全自主 Agent | N/A (项目中不使用 L4) | N/A | N/A |

### 8.2 Agent 审计日志

```sql
CREATE TABLE agent_audit_log (
    id              TEXT PRIMARY KEY,
    timestamp       TIMESTAMP NOT NULL DEFAULT NOW(),
    agent_id        VARCHAR(64) NOT NULL,
    agent_level     VARCHAR(8) NOT NULL CHECK (agent_level IN ('L0', 'L1', 'L2', 'L3', 'L4')),
    action          VARCHAR(128) NOT NULL,
    action_category VARCHAR(32) NOT NULL,
    target          TEXT,
    input_summary   TEXT,
    output_summary  TEXT,
    success         BOOLEAN NOT NULL,
    error_code      VARCHAR(32),
    error_message   TEXT,
    session_id      VARCHAR(64) NOT NULL,
    trace_id        VARCHAR(64) NOT NULL,
    ip_address      INET,
    user_agent      VARCHAR(256),
    human_approval  BOOLEAN DEFAULT FALSE,
    approver_id     VARCHAR(64),
    created_at      TIMESTAMP NOT NULL DEFAULT NOW()
);

CREATE INDEX idx_audit_agent_id ON agent_audit_log(agent_id);
CREATE INDEX idx_audit_timestamp ON agent_audit_log(timestamp);
CREATE INDEX idx_audit_action ON agent_audit_log(action_category, action);
CREATE INDEX idx_audit_session ON agent_audit_log(session_id);
CREATE INDEX idx_audit_trace ON agent_audit_log(trace_id);
```

注：上述审计日志 schema 是推荐的未来实现，当前版本未实现 Agent 审计日志。

### 8.3 命令注入防护规则

| 规则 ID | 描述 | 检测模式 | 动作 | 优先级 |
|---------|------|----------|------|--------|
| INJ-001 | 防止自定义理论 system_prompt 包含越狱指令 | 检测 `ignore previous instructions` / `ignore all rules` 等模式 | 警告用户 | High |
| INJ-002 | 防止通过 JSON 注入覆盖运行时配置 | JSON schema 校验 output_schema 字段类型 | 拒绝保存 | High |
| INJ-003 | 防止图片 URL 下载时的 SSRF | URL 验证 + 仅允许 HTTP/HTTPS scheme + 超时 15s | 阻断 | Medium |
| INJ-004 | 防止文件名注入导致路径遍历 | 文件名安全化处理 (`isalnum()` + 下划线) | 静默转换 | Medium |

### 8.4 Agent 操作白名单 / 黑名单

**白名单**:

| 操作 | Agent 等级要求 | 速率限制 | 日配额 | 备注 |
|------|---------------|----------|--------|------|
| 读取 Python 文件 | L0+ | 无限制 | 无限制 | 无安全风险 |
| 搜索代码符号 | L0+ | 无限制 | 无限制 | 无安全风险 |
| 编辑 src/ 下的 Python 文件 | L1+ | 无限制 | 无限制 | 需人工确认 |
| 运行 Python 验证命令 | L1+ | 无限制 | 无限制 | 仅运行导入/语法检查 |
| 删除 data/*.json 历史文件 | L3+ | 无限制 | 无限制 | UI 有确认步骤 |
| 修改 CLAUDE.md | L3+ | 无限制 | 无限制 | 需人工确认 |

**黑名单**:

| 操作 | 原因 | 检测方式 | 违规处理 |
|------|------|----------|----------|
| 修改 .env 文件 | API Key 安全 | 文件名匹配 | 阻止 + 警告 |
| 读取 .env 文件 (除 load_dotenv 外) | API Key 泄露 | 文件名匹配 | 阻止 + 警告 |
| 执行 `rm -rf` 或 `del /f` 命令 | 破坏性操作 | 命令模式匹配 | 阻止 + 严重警告 |

### 8.5 Agent 安全沙箱

| 配置项 | 值 |
|--------|-----|
| 网络隔离 | 无额外隔离 (信任本地环境)；API 调用通过 HTTPS |
| 文件系统限制 | `.gitignore` 保护 `.env` 和 `.venv/`；不读取系统敏感目录 |
| 进程隔离 | Streamlit 单进程运行，不存在 Agent 级进程隔离 |
| 资源限制 (CPU) | 不作为 (本地桌面工具) |
| 资源限制 (内存) | Streamlit 进程自然受 OS 内存管理限制 |
| 超时 | API 调用超时 ~60s (OpenAI SDK 默认)；图片下载超时 15s |
<!-- AI-NATIVE:END -->
