---
template_version: 1.0.0
required: false
depends_on: ["03-architecture", "04-data-model"]
ai_native_fields: 3
estimated_minutes: 25
---

# {{ PROJECT_NAME }} — API Contract

> **填写指南**: 定义所有对外 API 端点的请求/响应格式。

## 1. API 概览

| 属性 | 值 |
|------|-----|
| API 风格 | {{ API_STYLE }} |
| 基础 URL | {{ BASE_URL }} |
| 协议 | {{ PROTOCOL }} |
| 内容类型 | {{ CONTENT_TYPE }} |
| 字符编码 | {{ CHARSET }} |

## 2. 认证与授权

- **认证方式**: {{ AUTH_METHOD }}
- **Token 格式**: {{ TOKEN_FORMAT }}
- **Token 有效期**: {{ TOKEN_EXPIRY }}
- **刷新策略**: {{ REFRESH_STRATEGY }}
- **权限模型**: {{ PERMISSION_MODEL }}

## 3. 通用规范

### 请求头

```
Authorization: {{ AUTH_HEADER }}
Content-Type: {{ CONTENT_TYPE }}
Accept: {{ ACCEPT_HEADER }}
X-Request-ID: {{ REQUEST_ID_HEADER }}
```

### 错误响应格式

```json
{
  "error": {
    "code": "{{ ERROR_CODE_PLACEHOLDER }}",
    "message": "{{ ERROR_MESSAGE_PLACEHOLDER }}",
    "request_id": "{{ REQUEST_ID_PLACEHOLDER }}",
    "details": {{ ERROR_DETAILS_PLACEHOLDER }}
  }
}
```

### HTTP 状态码

| 状态码 | 含义 | 使用场景 |
|--------|------|----------|
| 200 | OK | {{ STATUS_200_USAGE }} |
| 201 | Created | {{ STATUS_201_USAGE }} |
| 400 | Bad Request | {{ STATUS_400_USAGE }} |
| 401 | Unauthorized | {{ STATUS_401_USAGE }} |
| 403 | Forbidden | {{ STATUS_403_USAGE }} |
| 404 | Not Found | {{ STATUS_404_USAGE }} |
| 429 | Too Many Requests | {{ STATUS_429_USAGE }} |
| 500 | Internal Server Error | {{ STATUS_500_USAGE }} |

## 4. 端点定义

### {{ ENDPOINT_1_METHOD }} {{ ENDPOINT_1_PATH }}

- **描述**: {{ ENDPOINT_1_DESC }}
- **认证**: {{ ENDPOINT_1_AUTH }}
- **限流**: {{ ENDPOINT_1_RATE_LIMIT }}

**请求参数**:

| 参数 | 位置 | 类型 | 必填 | 默认 | 描述 |
|------|------|------|------|------|------|
| {{ EP1_PARAM1_NAME }} | {{ EP1_PARAM1_IN }} | {{ EP1_PARAM1_TYPE }} | {{ EP1_PARAM1_REQ }} | {{ EP1_PARAM1_DEFAULT }} | {{ EP1_PARAM1_DESC }} |

**请求示例**:

```json
{{ ENDPOINT_1_REQUEST_EXAMPLE }}
```

**响应示例**:

```json
{{ ENDPOINT_1_RESPONSE_EXAMPLE }}
```

### {{ ENDPOINT_2_METHOD }} {{ ENDPOINT_2_PATH }}

- **描述**: {{ ENDPOINT_2_DESC }}
- **认证**: {{ ENDPOINT_2_AUTH }}
- **限流**: {{ ENDPOINT_2_RATE_LIMIT }}

**请求参数**:

| 参数 | 位置 | 类型 | 必填 | 默认 | 描述 |
|------|------|------|------|------|------|
| {{ EP2_PARAM1_NAME }} | {{ EP2_PARAM1_IN }} | {{ EP2_PARAM1_TYPE }} | {{ EP2_PARAM1_REQ }} | {{ EP2_PARAM1_DEFAULT }} | {{ EP2_PARAM1_DESC }} |

**请求示例**:

```json
{{ ENDPOINT_2_REQUEST_EXAMPLE }}
```

**响应示例**:

```json
{{ ENDPOINT_2_RESPONSE_EXAMPLE }}
```

### {{ ENDPOINT_3_METHOD }} {{ ENDPOINT_3_PATH }}

- **描述**: {{ ENDPOINT_3_DESC }}
- **认证**: {{ ENDPOINT_3_AUTH }}
- **限流**: {{ ENDPOINT_3_RATE_LIMIT }}

**请求参数**:

| 参数 | 位置 | 类型 | 必填 | 默认 | 描述 |
|------|------|------|------|------|------|
| {{ EP3_PARAM1_NAME }} | {{ EP3_PARAM1_IN }} | {{ EP3_PARAM1_TYPE }} | {{ EP3_PARAM1_REQ }} | {{ EP3_PARAM1_DEFAULT }} | {{ EP3_PARAM1_DESC }} |
| {{ EP3_PARAM2_NAME }} | {{ EP3_PARAM2_IN }} | {{ EP3_PARAM2_TYPE }} | {{ EP3_PARAM2_REQ }} | {{ EP3_PARAM2_DEFAULT }} | {{ EP3_PARAM2_DESC }} |

**请求示例**:

```json
{{ ENDPOINT_3_REQUEST_EXAMPLE }}
```

**响应示例**:

```json
{{ ENDPOINT_3_RESPONSE_EXAMPLE }}
```

### 更多端点

| 方法 | 路径 | 描述 | 认证 | 限流 |
|------|------|------|------|------|
| {{ EP4_METHOD }} | {{ EP4_PATH }} | {{ EP4_DESC }} | {{ EP4_AUTH }} | {{ EP4_RATE }} |
| {{ EP5_METHOD }} | {{ EP5_PATH }} | {{ EP5_DESC }} | {{ EP5_AUTH }} | {{ EP5_RATE }} |
| {{ EP6_METHOD }} | {{ EP6_PATH }} | {{ EP6_DESC }} | {{ EP6_AUTH }} | {{ EP6_RATE }} |

## 5. 版本策略

- **版本方式**: {{ VERSIONING_STRATEGY }}
- **当前版本**: {{ CURRENT_VERSION }}
- **废弃策略**: {{ DEPRECATION_POLICY }}
- **变更日志**: {{ CHANGELOG_URL }}

## 6. 限流策略

| 层级 | 限制 | 窗口 | 超出处理 |
|------|------|------|----------|
| 全局 | {{ GLOBAL_RATE }} | {{ GLOBAL_WINDOW }} | {{ GLOBAL_OVERFLOW }} |
| 每用户 | {{ USER_RATE }} | {{ USER_WINDOW }} | {{ USER_OVERFLOW }} |
| 每 IP | {{ IP_RATE }} | {{ IP_WINDOW }} | {{ IP_OVERFLOW }} |

## 7. 分页规范

- **分页方式**: {{ PAGINATION_STYLE }}
- **参数**: `{{ PAGE_PARAM }}`, `{{ SIZE_PARAM }}`
- **默认页大小**: {{ DEFAULT_PAGE_SIZE }}
- **最大页大小**: {{ MAX_PAGE_SIZE }}

**响应格式**:

```json
{
  "data": {{ PAGINATION_DATA }},
  "pagination": {
    "page": {{ PAGINATION_PAGE }},
    "size": {{ PAGINATION_SIZE }},
    "total": {{ PAGINATION_TOTAL }},
    "has_next": {{ PAGINATION_HAS_NEXT }}
  }
}
```

## 8. Webhook 定义

| Webhook | 触发事件 | 目标 URL | 重试策略 | 签名方式 |
|---------|----------|----------|----------|----------|
| {{ WEBHOOK_1_NAME }} | {{ WEBHOOK_1_EVENT }} | {{ WEBHOOK_1_URL }} | {{ WEBHOOK_1_RETRY }} | {{ WEBHOOK_1_SIGNATURE }} |
| {{ WEBHOOK_2_NAME }} | {{ WEBHOOK_2_EVENT }} | {{ WEBHOOK_2_URL }} | {{ WEBHOOK_2_RETRY }} | {{ WEBHOOK_2_SIGNATURE }} |

<!-- AI-NATIVE:START -->
## 9. MCP Tool Schema

### 内部 MCP Tool 定义

```json
{
  "name": "{{ MCP_TOOL_NAME }}",
  "description": "{{ MCP_TOOL_DESC }}",
  "inputSchema": {
    "type": "object",
    "properties": {{ MCP_TOOL_PROPERTIES }},
    "required": {{ MCP_TOOL_REQUIRED }}
  }
}
```

### AI Agent API 扩展

| 端点 | 方法 | 用途 | Agent 调用方 | 响应缓存 |
|------|------|------|--------------|----------|
| {{ AGENT_API_1_PATH }} | {{ AGENT_API_1_METHOD }} | {{ AGENT_API_1_PURPOSE }} | {{ AGENT_API_1_CALLER }} | {{ AGENT_API_1_CACHE }} |
| {{ AGENT_API_2_PATH }} | {{ AGENT_API_2_METHOD }} | {{ AGENT_API_2_PURPOSE }} | {{ AGENT_API_2_CALLER }} | {{ AGENT_API_2_CACHE }} |
| {{ AGENT_API_3_PATH }} | {{ AGENT_API_3_METHOD }} | {{ AGENT_API_3_PURPOSE }} | {{ AGENT_API_3_CALLER }} | {{ AGENT_API_3_CACHE }} |

### Agent 间通信协议

| Agent A | Agent B | 协议 | 消息格式 | 频率 |
|---------|---------|------|----------|------|
| {{ AGENT_A_1 }} | {{ AGENT_B_1 }} | {{ COM_PROTO_1 }} | {{ COM_FORMAT_1 }} | {{ COM_FREQ_1 }} |
| {{ AGENT_A_2 }} | {{ AGENT_B_2 }} | {{ COM_PROTO_2 }} | {{ COM_FORMAT_2 }} | {{ COM_FREQ_2 }} |
<!-- AI-NATIVE:END -->
