---
template_version: 1.0.0
required: false
depends_on: ["03-architecture", "04-data-model", "05-api-contract"]
ai_native_fields: 5
estimated_minutes: 35
---

# {{ PROJECT_NAME }} — 安全与隐私

> **填写指南**: 定义威胁模型、数据分类、合规要求和安全运营流程。

## 1. 威胁模型 (STRIDE 分析)

### 1.1 组件威胁分析

| 组件 | 威胁类型 | 威胁描述 | 严重性 | 缓解措施 |
|------|----------|----------|--------|----------|
| {{ COMPONENT_1 }} | {{ STRIDE_TYPE_1 }} | {{ THREAT_1_DESC }} | {{ THREAT_1_SEVERITY }} | {{ THREAT_1_MITIGATION }} |
| {{ COMPONENT_2 }} | {{ STRIDE_TYPE_2 }} | {{ THREAT_2_DESC }} | {{ THREAT_2_SEVERITY }} | {{ THREAT_2_MITIGATION }} |
| {{ COMPONENT_3 }} | {{ STRIDE_TYPE_3 }} | {{ THREAT_3_DESC }} | {{ THREAT_3_SEVERITY }} | {{ THREAT_3_MITIGATION }} |
| {{ COMPONENT_4 }} | {{ STRIDE_TYPE_4 }} | {{ THREAT_4_DESC }} | {{ THREAT_4_SEVERITY }} | {{ THREAT_4_MITIGATION }} |
| {{ COMPONENT_5 }} | {{ STRIDE_TYPE_5 }} | {{ THREAT_5_DESC }} | {{ THREAT_5_SEVERITY }} | {{ THREAT_5_MITIGATION }} |
| {{ COMPONENT_6 }} | {{ STRIDE_TYPE_6 }} | {{ THREAT_6_DESC }} | {{ THREAT_6_SEVERITY }} | {{ THREAT_6_MITIGATION }} |
| {{ COMPONENT_7 }} | {{ STRIDE_TYPE_7 }} | {{ THREAT_7_DESC }} | {{ THREAT_7_SEVERITY }} | {{ THREAT_7_MITIGATION }} |

### 1.2 STRIDE 分类定义

| 类型 | 全称 | 含义 | 本系统中的典型场景 |
|------|------|------|--------------------|
| S | Spoofing | 身份伪造 | {{ STRIDE_S_EXAMPLE }} |
| T | Tampering | 数据篡改 | {{ STRIDE_T_EXAMPLE }} |
| R | Repudiation | 否认操作 | {{ STRIDE_R_EXAMPLE }} |
| I | Information Disclosure | 信息泄露 | {{ STRIDE_I_EXAMPLE }} |
| D | Denial of Service | 拒绝服务 | {{ STRIDE_D_EXAMPLE }} |
| E | Elevation of Privilege | 权限提升 | {{ STRIDE_E_EXAMPLE }} |

### 1.3 威胁优先级矩阵

| 威胁 ID | 可能性 | 影响 | 风险评分 | 优先级 | 计划处理时间 |
|---------|--------|------|----------|--------|--------------|
| THR-001 | {{ THR1_LIKELIHOOD }} | {{ THR1_IMPACT }} | {{ THR1_SCORE }} | {{ THR1_PRIORITY }} | {{ THR1_TIMELINE }} |
| THR-002 | {{ THR2_LIKELIHOOD }} | {{ THR2_IMPACT }} | {{ THR2_SCORE }} | {{ THR2_PRIORITY }} | {{ THR2_TIMELINE }} |
| THR-003 | {{ THR3_LIKELIHOOD }} | {{ THR3_IMPACT }} | {{ THR3_SCORE }} | {{ THR3_PRIORITY }} | {{ THR3_TIMELINE }} |
| THR-004 | {{ THR4_LIKELIHOOD }} | {{ THR4_IMPACT }} | {{ THR4_SCORE }} | {{ THR4_PRIORITY }} | {{ THR4_TIMELINE }} |
| THR-005 | {{ THR5_LIKELIHOOD }} | {{ THR5_IMPACT }} | {{ THR5_SCORE }} | {{ THR5_PRIORITY }} | {{ THR5_TIMELINE }} |

## 2. 数据分类

| 数据类别 | 敏感度 | 存储位置 | 保留期 | 加密方式 | 访问控制 |
|----------|--------|----------|--------|----------|----------|
| {{ DATA_CAT_1 }} | {{ DATA_SENS_1 }} | {{ DATA_STORE_1 }} | {{ DATA_RETENT_1 }} | {{ DATA_ENCRYPT_1 }} | {{ DATA_ACCESS_1 }} |
| {{ DATA_CAT_2 }} | {{ DATA_SENS_2 }} | {{ DATA_STORE_2 }} | {{ DATA_RETENT_2 }} | {{ DATA_ENCRYPT_2 }} | {{ DATA_ACCESS_2 }} |
| {{ DATA_CAT_3 }} | {{ DATA_SENS_3 }} | {{ DATA_STORE_3 }} | {{ DATA_RETENT_3 }} | {{ DATA_ENCRYPT_3 }} | {{ DATA_ACCESS_3 }} |
| {{ DATA_CAT_4 }} | {{ DATA_SENS_4 }} | {{ DATA_STORE_4 }} | {{ DATA_RETENT_4 }} | {{ DATA_ENCRYPT_4 }} | {{ DATA_ACCESS_4 }} |
| {{ DATA_CAT_5 }} | {{ DATA_SENS_5 }} | {{ DATA_STORE_5 }} | {{ DATA_RETENT_5 }} | {{ DATA_ENCRYPT_5 }} | {{ DATA_ACCESS_5 }} |

### 数据分级标准

| 级别 | 标签 | 定义 | 示例 | 处理要求 |
|------|------|------|------|----------|
| {{ DATA_LEVEL_1_NAME }} | {{ DATA_LEVEL_1_LABEL }} | {{ DATA_LEVEL_1_DEF }} | {{ DATA_LEVEL_1_EXAMPLE }} | {{ DATA_LEVEL_1_REQ }} |
| {{ DATA_LEVEL_2_NAME }} | {{ DATA_LEVEL_2_LABEL }} | {{ DATA_LEVEL_2_DEF }} | {{ DATA_LEVEL_2_EXAMPLE }} | {{ DATA_LEVEL_2_REQ }} |
| {{ DATA_LEVEL_3_NAME }} | {{ DATA_LEVEL_3_LABEL }} | {{ DATA_LEVEL_3_DEF }} | {{ DATA_LEVEL_3_EXAMPLE }} | {{ DATA_LEVEL_3_REQ }} |
| {{ DATA_LEVEL_4_NAME }} | {{ DATA_LEVEL_4_LABEL }} | {{ DATA_LEVEL_4_DEF }} | {{ DATA_LEVEL_4_EXAMPLE }} | {{ DATA_LEVEL_4_REQ }} |

## 3. 认证与授权方案

### 3.1 认证流程

```mermaid
sequenceDiagram
    participant User as 用户
    participant App as {{ APP_NAME }}
    participant Auth as {{ AUTH_SERVICE }}
    participant DB as 用户存储

    User->>App: {{ AUTH_FLOW_STEP_1 }}
    App->>Auth: {{ AUTH_FLOW_STEP_2 }}
    Auth->>DB: {{ AUTH_FLOW_STEP_3 }}
    DB-->>Auth: {{ AUTH_FLOW_STEP_4 }}
    Auth-->>App: {{ AUTH_FLOW_STEP_5 }}
    App-->>User: {{ AUTH_FLOW_STEP_6 }}
```

### 3.2 授权模型

| 角色 | 权限范围 | 继承 | 最大会话时长 |
|------|----------|------|--------------|
| {{ ROLE_1 }} | {{ ROLE_1_PERMISSIONS }} | {{ ROLE_1_INHERIT }} | {{ ROLE_1_SESSION }} |
| {{ ROLE_2 }} | {{ ROLE_2_PERMISSIONS }} | {{ ROLE_2_INHERIT }} | {{ ROLE_2_SESSION }} |
| {{ ROLE_3 }} | {{ ROLE_3_PERMISSIONS }} | {{ ROLE_3_INHERIT }} | {{ ROLE_3_SESSION }} |
| {{ ROLE_4 }} | {{ ROLE_4_PERMISSIONS }} | {{ ROLE_4_INHERIT }} | {{ ROLE_4_SESSION }} |

### 3.3 会话管理

- **会话存储**: {{ SESSION_STORAGE }}
- **会话超时**: {{ SESSION_TIMEOUT }}
- **并发会话策略**: {{ SESSION_CONCURRENCY }}
- **强制下线机制**: {{ SESSION_FORCE_LOGOUT }}

## 4. 合规要求

### 4.1 适用法规

| 法规 | 适用范围 | 关键要求 | 合规负责人 | 审计频率 |
|------|----------|----------|------------|----------|
| {{ REGULATION_1 }} | {{ REG1_SCOPE }} | {{ REG1_REQUIREMENT }} | {{ REG1_OWNER }} | {{ REG1_AUDIT_FREQ }} |
| {{ REGULATION_2 }} | {{ REG2_SCOPE }} | {{ REG2_REQUIREMENT }} | {{ REG2_OWNER }} | {{ REG2_AUDIT_FREQ }} |
| {{ REGULATION_3 }} | {{ REG3_SCOPE }} | {{ REG3_REQUIREMENT }} | {{ REG3_OWNER }} | {{ REG3_AUDIT_FREQ }} |

### 4.2 GDPR 检查清单

| 条款 | 要求 | 实施状态 | 证据 |
|------|------|----------|------|
| 数据最小化 | {{ GDPR_MINIMIZE }} | {{ GDPR_MINIMIZE_STATUS }} | {{ GDPR_MINIMIZE_EVIDENCE }} |
| 知情同意 | {{ GDPR_CONSENT }} | {{ GDPR_CONSENT_STATUS }} | {{ GDPR_CONSENT_EVIDENCE }} |
| 数据可携带 | {{ GDPR_PORTABILITY }} | {{ GDPR_PORTABILITY_STATUS }} | {{ GDPR_PORTABILITY_EVIDENCE }} |
| 被遗忘权 | {{ GDPR_ERASURE }} | {{ GDPR_ERASURE_STATUS }} | {{ GDPR_ERASURE_EVIDENCE }} |
| 数据保护官 | {{ GDPR_DPO }} | {{ GDPR_DPO_STATUS }} | {{ GDPR_DPO_EVIDENCE }} |
| 泄露通知 | {{ GDPR_BREACH }} | {{ GDPR_BREACH_STATUS }} | {{ GDPR_BREACH_EVIDENCE }} |

### 4.3 CCPA 检查清单

| 条款 | 要求 | 实施状态 | 证据 |
|------|------|----------|------|
| 知情权 | {{ CCPA_RIGHT_TO_KNOW }} | {{ CCPA_RTK_STATUS }} | {{ CCPA_RTK_EVIDENCE }} |
| 删除权 | {{ CCPA_RIGHT_TO_DELETE }} | {{ CCPA_RTD_STATUS }} | {{ CCPA_RTD_EVIDENCE }} |
| 退出权 | {{ CCPA_OPT_OUT }} | {{ CCPA_OO_STATUS }} | {{ CCPA_OO_EVIDENCE }} |
| 非歧视 | {{ CCPA_NON_DISCRIM }} | {{ CCPA_ND_STATUS }} | {{ CCPA_ND_EVIDENCE }} |

### 4.4 ISO 27001 检查清单

| 控制域 | 要求 | 实施状态 | 证据 |
|--------|------|----------|------|
| A.5 信息安全策略 | {{ ISO27001_A5 }} | {{ ISO27001_A5_STATUS }} | {{ ISO27001_A5_EVIDENCE }} |
| A.6 信息安全组织 | {{ ISO27001_A6 }} | {{ ISO27001_A6_STATUS }} | {{ ISO27001_A6_EVIDENCE }} |
| A.8 资产管理 | {{ ISO27001_A8 }} | {{ ISO27001_A8_STATUS }} | {{ ISO27001_A8_EVIDENCE }} |
| A.9 访问控制 | {{ ISO27001_A9 }} | {{ ISO27001_A9_STATUS }} | {{ ISO27001_A9_EVIDENCE }} |
| A.12 操作安全 | {{ ISO27001_A12 }} | {{ ISO27001_A12_STATUS }} | {{ ISO27001_A12_EVIDENCE }} |
| A.14 系统获取开发 | {{ ISO27001_A14 }} | {{ ISO27001_A14_STATUS }} | {{ ISO27001_A14_EVIDENCE }} |
| A.16 事件管理 | {{ ISO27001_A16 }} | {{ ISO27001_A16_STATUS }} | {{ ISO27001_A16_EVIDENCE }} |
| A.18 合规性 | {{ ISO27001_A18 }} | {{ ISO27001_A18_STATUS }} | {{ ISO27001_A18_EVIDENCE }} |

## 5. 密钥管理

| 密钥类型 | 存储方式 | 轮换周期 | 轮换方式 | 备份策略 |
|----------|----------|----------|----------|----------|
| {{ SECRET_TYPE_1 }} | {{ SECRET_STORE_1 }} | {{ SECRET_ROTATE_1 }} | {{ SECRET_ROTATE_METHOD_1 }} | {{ SECRET_BACKUP_1 }} |
| {{ SECRET_TYPE_2 }} | {{ SECRET_STORE_2 }} | {{ SECRET_ROTATE_2 }} | {{ SECRET_ROTATE_METHOD_2 }} | {{ SECRET_BACKUP_2 }} |
| {{ SECRET_TYPE_3 }} | {{ SECRET_STORE_3 }} | {{ SECRET_ROTATE_3 }} | {{ SECRET_ROTATE_METHOD_3 }} | {{ SECRET_BACKUP_3 }} |
| {{ SECRET_TYPE_4 }} | {{ SECRET_STORE_4 }} | {{ SECRET_ROTATE_4 }} | {{ SECRET_ROTATE_METHOD_4 }} | {{ SECRET_BACKUP_4 }} |

### 密钥管理工具

| 工具 | 用途 | 集成方式 | 访问控制 |
|------|------|----------|----------|
| {{ VAULT_TOOL }} | {{ VAULT_PURPOSE }} | {{ VAULT_INTEGRATION }} | {{ VAULT_ACCESS }} |

### 密钥泄露响应

1. **检测**: {{ LEAK_DETECTION }}
2. **隔离**: {{ LEAK_ISOLATION }}
3. **轮换**: {{ LEAK_ROTATION }}
4. **审计**: {{ LEAK_AUDIT }}
5. **修复**: {{ LEAK_REMEDIATION }}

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
| **检测** | {{ IR_DETECT_ACTIVITY }} | {{ IR_DETECT_SLA }} | {{ IR_DETECT_OWNER }} | {{ IR_DETECT_OUTPUT }} |
| **遏制** | {{ IR_CONTAIN_ACTIVITY }} | {{ IR_CONTAIN_SLA }} | {{ IR_CONTAIN_OWNER }} | {{ IR_CONTAIN_OUTPUT }} |
| **根除** | {{ IR_ERADICATE_ACTIVITY }} | {{ IR_ERADICATE_SLA }} | {{ IR_ERADICATE_OWNER }} | {{ IR_ERADICATE_OUTPUT }} |
| **恢复** | {{ IR_RECOVER_ACTIVITY }} | {{ IR_RECOVER_SLA }} | {{ IR_RECOVER_OWNER }} | {{ IR_RECOVER_OUTPUT }} |
| **复盘** | {{ IR_POSTMORTEM_ACTIVITY }} | {{ IR_POSTMORTEM_SLA }} | {{ IR_POSTMORTEM_OWNER }} | {{ IR_POSTMORTEM_OUTPUT }} |

### 事件等级定义

| 等级 | 描述 | 示例 | 通知范围 | 上报要求 |
|------|------|------|----------|----------|
| SEV-1 | {{ SEV1_DESC }} | {{ SEV1_EXAMPLE }} | {{ SEV1_NOTIFY }} | {{ SEV1_ESCALATE }} |
| SEV-2 | {{ SEV2_DESC }} | {{ SEV2_EXAMPLE }} | {{ SEV2_NOTIFY }} | {{ SEV2_ESCALATE }} |
| SEV-3 | {{ SEV3_DESC }} | {{ SEV3_EXAMPLE }} | {{ SEV3_NOTIFY }} | {{ SEV3_ESCALATE }} |
| SEV-4 | {{ SEV4_DESC }} | {{ SEV4_EXAMPLE }} | {{ SEV4_NOTIFY }} | {{ SEV4_ESCALATE }} |

## 7. 依赖扫描

| 层级 | 扫描工具 | 频率 | 自动化 | 阻断策略 |
|------|----------|------|--------|----------|
| 代码依赖 | {{ DEP_SCAN_CODE_TOOL }} | {{ DEP_SCAN_CODE_FREQ }} | {{ DEP_SCAN_CODE_AUTO }} | {{ DEP_SCAN_CODE_BLOCK }} |
| 容器镜像 | {{ DEP_SCAN_CONTAINER_TOOL }} | {{ DEP_SCAN_CONTAINER_FREQ }} | {{ DEP_SCAN_CONTAINER_AUTO }} | {{ DEP_SCAN_CONTAINER_BLOCK }} |
| 基础设施 | {{ DEP_SCAN_INFRA_TOOL }} | {{ DEP_SCAN_INFRA_FREQ }} | {{ DEP_SCAN_INFRA_AUTO }} | {{ DEP_SCAN_INFRA_BLOCK }} |
| SAST | {{ DEP_SCAN_SAST_TOOL }} | {{ DEP_SCAN_SAST_FREQ }} | {{ DEP_SCAN_SAST_AUTO }} | {{ DEP_SCAN_SAST_BLOCK }} |
| DAST | {{ DEP_SCAN_DAST_TOOL }} | {{ DEP_SCAN_DAST_FREQ }} | {{ DEP_SCAN_DAST_AUTO }} | {{ DEP_SCAN_DAST_BLOCK }} |

### CVE 响应策略

- **严重 (Critical)**: {{ CVE_CRITICAL_RESPONSE }}
- **高危 (High)**: {{ CVE_HIGH_RESPONSE }}
- **中危 (Medium)**: {{ CVE_MEDIUM_RESPONSE }}
- **低危 (Low)**: {{ CVE_LOW_RESPONSE }}

<!-- AI-NATIVE:START -->
## 8. AI Agent 安全

### 8.1 Agent 权限分级

| 级别 | 名称 | 权限范围 | 需要人工确认 | 示例 Agent |
|------|------|----------|--------------|------------|
| L0 | {{ AGENT_L0_NAME }} | {{ AGENT_L0_SCOPE }} | {{ AGENT_L0_HUMAN }} | {{ AGENT_L0_EXAMPLE }} |
| L1 | {{ AGENT_L1_NAME }} | {{ AGENT_L1_SCOPE }} | {{ AGENT_L1_HUMAN }} | {{ AGENT_L1_EXAMPLE }} |
| L2 | {{ AGENT_L2_NAME }} | {{ AGENT_L2_SCOPE }} | {{ AGENT_L2_HUMAN }} | {{ AGENT_L2_EXAMPLE }} |
| L3 | {{ AGENT_L3_NAME }} | {{ AGENT_L3_SCOPE }} | {{ AGENT_L3_HUMAN }} | {{ AGENT_L3_EXAMPLE }} |
| L4 | {{ AGENT_L4_NAME }} | {{ AGENT_L4_SCOPE }} | {{ AGENT_L4_HUMAN }} | {{ AGENT_L4_EXAMPLE }} |

### 8.2 Agent 审计日志

```sql
CREATE TABLE agent_audit_log (
    id              {{ AUDIT_ID_TYPE }} PRIMARY KEY,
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

### 8.3 命令注入防护规则

| 规则 ID | 描述 | 检测模式 | 动作 | 优先级 |
|---------|------|----------|------|--------|
| {{ INJ_RULE_1_ID }} | {{ INJ_RULE_1_DESC }} | {{ INJ_RULE_1_PATTERN }} | {{ INJ_RULE_1_ACTION }} | {{ INJ_RULE_1_PRIORITY }} |
| {{ INJ_RULE_2_ID }} | {{ INJ_RULE_2_DESC }} | {{ INJ_RULE_2_PATTERN }} | {{ INJ_RULE_2_ACTION }} | {{ INJ_RULE_2_PRIORITY }} |
| {{ INJ_RULE_3_ID }} | {{ INJ_RULE_3_DESC }} | {{ INJ_RULE_3_PATTERN }} | {{ INJ_RULE_3_ACTION }} | {{ INJ_RULE_3_PRIORITY }} |
| {{ INJ_RULE_4_ID }} | {{ INJ_RULE_4_DESC }} | {{ INJ_RULE_4_PATTERN }} | {{ INJ_RULE_4_ACTION }} | {{ INJ_RULE_4_PRIORITY }} |
| {{ INJ_RULE_5_ID }} | {{ INJ_RULE_5_DESC }} | {{ INJ_RULE_5_PATTERN }} | {{ INJ_RULE_5_ACTION }} | {{ INJ_RULE_5_PRIORITY }} |

### 8.4 Agent 操作白名单 / 黑名单

**白名单**:

| 操作 | Agent 等级要求 | 速率限制 | 日配额 | 备注 |
|------|---------------|----------|--------|------|
| {{ ALLOW_ACTION_1 }} | {{ ALLOW_LEVEL_1 }} | {{ ALLOW_RATE_1 }} | {{ ALLOW_QUOTA_1 }} | {{ ALLOW_NOTE_1 }} |
| {{ ALLOW_ACTION_2 }} | {{ ALLOW_LEVEL_2 }} | {{ ALLOW_RATE_2 }} | {{ ALLOW_QUOTA_2 }} | {{ ALLOW_NOTE_2 }} |
| {{ ALLOW_ACTION_3 }} | {{ ALLOW_LEVEL_3 }} | {{ ALLOW_RATE_3 }} | {{ ALLOW_QUOTA_3 }} | {{ ALLOW_NOTE_3 }} |
| {{ ALLOW_ACTION_4 }} | {{ ALLOW_LEVEL_4 }} | {{ ALLOW_RATE_4 }} | {{ ALLOW_QUOTA_4 }} | {{ ALLOW_NOTE_4 }} |
| {{ ALLOW_ACTION_5 }} | {{ ALLOW_LEVEL_5 }} | {{ ALLOW_RATE_5 }} | {{ ALLOW_QUOTA_5 }} | {{ ALLOW_NOTE_5 }} |

**黑名单**:

| 操作 | 原因 | 检测方式 | 违规处理 |
|------|------|----------|----------|
| {{ BLOCK_ACTION_1 }} | {{ BLOCK_REASON_1 }} | {{ BLOCK_DETECT_1 }} | {{ BLOCK_PUNISH_1 }} |
| {{ BLOCK_ACTION_2 }} | {{ BLOCK_REASON_2 }} | {{ BLOCK_DETECT_2 }} | {{ BLOCK_PUNISH_2 }} |
| {{ BLOCK_ACTION_3 }} | {{ BLOCK_REASON_3 }} | {{ BLOCK_DETECT_3 }} | {{ BLOCK_PUNISH_3 }} |

### 8.5 Agent 安全沙箱

| 配置项 | 值 |
|--------|-----|
| 网络隔离 | {{ SANDBOX_NETWORK }} |
| 文件系统限制 | {{ SANDBOX_FILESYSTEM }} |
| 进程隔离 | {{ SANDBOX_PROCESS }} |
| 资源限制 (CPU) | {{ SANDBOX_CPU }} |
| 资源限制 (内存) | {{ SANDBOX_MEMORY }} |
| 超时 | {{ SANDBOX_TIMEOUT }} |
<!-- AI-NATIVE:END -->
