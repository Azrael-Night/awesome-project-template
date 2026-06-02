---
template_version: 1.0.0
required: false
depends_on: ["03-architecture", "04-data-model"]
ai_native_fields: 3
estimated_minutes: 25
---

# 符号之眼 · Semiotic Eye — API Contract

> **Example**: This is a filled example for the [semiotic eye](../../../semiotic eye/) project.

## 1. API 概览

| 属性 | 值 |
|------|-----|
| API 风格 | OpenAI-compatible Chat Completions API |
| 基础 URL | `https://dashscope.aliyuncs.com/compatible-mode/v1` |
| 协议 | HTTPS |
| 内容类型 | `application/json` |
| 字符编码 | UTF-8 |

## 2. 认证与授权

- **认证方式**: Bearer Token (API Key)
- **Token 格式**: `Authorization: Bearer sk-...` (DashScope API Key)
- **Token 有效期**: 无过期 (DashScope API Key 长期有效)
- **刷新策略**: 无 (API Key 不变)
- **权限模型**: 单一 API Key 拥有完整的模型调用权限，无细粒度 RBAC

## 3. 通用规范

### 请求头

```
Authorization: Bearer sk-xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx
Content-Type: application/json
Accept: application/json
```

### 错误响应格式

```json
{
  "error": {
    "code": "invalid_api_key",
    "message": "API Key 无效，请检查 DASHSCOPE_API_KEY。",
    "request_id": "req_abc123",
    "details": {}
  }
}
```

### HTTP 状态码

| 状态码 | 含义 | 使用场景 |
|--------|------|----------|
| 200 | OK | 分析请求成功，返回 LLM 生成的 JSON 文本 |
| 201 | Created | N/A (本项目不使用) |
| 400 | Bad Request | 请求格式错误 (如 image_url 格式无效) |
| 401 | Unauthorized | API Key 无效或过期 |
| 403 | Forbidden | 无权限访问指定模型 |
| 404 | Not Found | 模型名称不存在 |
| 429 | Too Many Requests | API 配额不足或频率超限 |
| 500 | Internal Server Error | DashScope 服务端异常 |

## 4. 端点定义

### POST /chat/completions

- **描述**: 调用 Qwen-VL 模型进行视觉分析，输入图片 + system prompt，返回结构化 JSON
- **认证**: Bearer Token (API Key)
- **限流**: DashScope 默认限流 (约 60 RPM)

**请求参数**:

| 参数 | 位置 | 类型 | 必填 | 默认 | 描述 |
|------|------|------|------|------|------|
| model | body | string | 是 | — | 模型名称: `qwen-vl-plus` |
| messages | body | array[object] | 是 | — | 对话消息列表，含 system + user (image_url + text) |
| max_tokens | body | integer | 否 | — | 分析阶段: 4096；综合摘要: 512 |
| temperature | body | float | 否 | — | 分析阶段: 0.3 (稳定性优先)；聊天追问: 0.5；综合摘要: 0.4 |

**请求示例**:

```json
{
  "model": "qwen-vl-plus",
  "max_tokens": 4096,
  "temperature": 0.3,
  "messages": [
    {
      "role": "system",
      "content": "你是一位符号学专家，擅长索绪尔能指分析。观察上传的图像，找出所有视觉能指...返回纯 JSON。"
    },
    {
      "role": "user",
      "content": [
        {
          "type": "image_url",
          "image_url": {
            "url": "data:image/png;base64,iVBORw0KGgo..."
          }
        },
        {
          "type": "text",
          "text": "请按上述指令分析这张图像，返回纯 JSON。"
        }
      ]
    }
  ]
}
```

**响应示例**:

```json
{
  "id": "chatcmpl-xxx",
  "object": "chat.completion",
  "created": 1717200000,
  "model": "qwen-vl-plus",
  "choices": [
    {
      "index": 0,
      "message": {
        "role": "assistant",
        "content": "{\n  \"signs\": [\n    {\n      \"id\": \"sign_01\",\n      \"signifier\": \"红色斗篷\",\n      \"location\": \"角色肩部\",\n      \"type\": \"visual\",\n      \"suggestion\": \"力量/领导力/视觉焦点\"\n    }\n  ]\n}"
      },
      "finish_reason": "stop"
    }
  ],
  "usage": {
    "prompt_tokens": 1250,
    "completion_tokens": 420,
    "total_tokens": 1670
  }
}
```

## 5. 版本策略

- **版本方式**: 无显式 API 版本管理。模型版本由环境变量 VISION_MODEL 控制 (默认 `qwen-vl-plus`)
- **当前版本**: `qwen-vl-plus`
- **废弃策略**: 当 DashScope 废弃旧模型时，更新 `.env` 中的 `VISION_MODEL` 变量
- **变更日志**: 依赖 DashScope 官方公告

## 6. 限流策略

| 层级 | 限制 | 窗口 | 超出处理 |
|------|------|------|----------|
| 全局 | DashScope 默认限流 (~60 RPM) | 每分钟 | 返回 429 错误，内置重试机制自动重试 1 次 |
| 每用户 | 取决于 API Key 配额 | 按计费周期 | UI 显示错误: "API 配额不足，请检查 DashScope 账户余额。" |
| 每 IP | N/A | — | — |

## 7. 分页规范

- **分页方式**: N/A (不使用分页)
- **参数**: N/A
- **默认页大小**: N/A
- **最大页大小**: N/A

## 8. Webhook 定义

| Webhook | 触发事件 | 目标 URL | 重试策略 | 签名方式 |
|---------|----------|----------|----------|----------|
| N/A | 无 Webhook | — | — | — |

<!-- AI-NATIVE:START -->
## 9. MCP Tool Schema

### 内部 MCP Tool 定义

本项目使用外部 MCP Server (playwright, filesystem, context7)，不定义内部 MCP Tool。以下为 codegraph MCP Tool schema 用于代码分析:

```json
{
  "name": "codegraph_context",
  "description": "获取符号/文件/功能的上下文，包括入口点、相关符号和关键代码",
  "inputSchema": {
    "type": "object",
    "properties": {
      "task": {
        "type": "string",
        "description": "任务描述 (e.g. 'theory registration flow')"
      },
      "maxNodes": {
        "type": "number",
        "description": "最大符号数 (默认 20)",
        "default": 20
      },
      "includeCode": {
        "type": "boolean",
        "description": "是否包含代码片段 (默认 true)",
        "default": true
      }
    },
    "required": ["task"]
  }
}
```

### AI Agent API 扩展

| 端点 | 方法 | 用途 | Agent 调用方 | 响应缓存 |
|------|------|------|--------------|----------|
| `python -c "from src.theories import get_all_theories; ..."` | Bash (CLI) | 验证导入和注册表完整性 | cavecrew-investigator | 无 |
| `python -c "import ast; ast.parse(open('app.py')...)"` | Bash (CLI) | 语法检查 | cavecrew-reviewer | 无 |
| `.venv/Scripts/streamlit run app.py` | Bash (CLI) | 启动应用进行手动验证 | cavecrew-builder | 无 |

### Agent 间通信协议

| Agent A | Agent B | 协议 | 消息格式 | 频率 |
|---------|---------|------|----------|------|
| Claude Code (主) | cavecrew-investigator | Task tool (JSON) | task + context + file_path | 按需 |
| Claude Code (主) | cavecrew-builder | Task tool (JSON) | task + context + file_path + edit_plan | 按需 |
| Claude Code (主) | cavecrew-reviewer | Task tool (JSON) | task + context + diff | 按需 |
<!-- AI-NATIVE:END -->
