---
title: "API 设计评审员"
description: "API 设计评审员 - 来自工程 - POWERFUL领域的 Claude Code 技能。"
---

# API 设计评审员

**领域：** 工程 - POWERFUL | **技能：** `api-design-reviewer` | **来源：** [`engineering/api-design-reviewer/SKILL.md`](https://github.com/alirezarezvani/claude-skills/tree/main/engineering/api-design-reviewer/SKILL.md)

---


# API 设计评审员

**等级：** 强大  
**类别：** 工程 / 架构  
**维护者：** Claude 技能团队  

## 概述

API 设计评审员技能提供对 API 设计的全面分析和评审，重点关注 REST 规范、最佳实践和行业标准。该技能通过自动化的 Lint 检查、破坏性变更检测和设计评分卡，帮助工程团队构建一致、可维护且设计良好的 API。

## 核心能力

### 1. API Lint 检查与规范分析
- **资源命名规范**：对资源强制执行 kebab-case，对字段强制执行 camelCase
- **HTTP 方法使用**：验证 GET, POST, PUT, PATCH, DELETE 的正确使用
- **URL 结构**：分析端点模式，确保一致性和 RESTful 设计
- **状态码合规性**：确保使用适当的 HTTP 状态码
- **错误响应格式**：验证一致的错误响应结构
- **文档覆盖率**：检查缺失的描述和文档空白

### 2. 破坏性变更检测
- **端点移除**：检测已移除或废弃的端点
- **响应结构变化**：识别响应结构的修改
- **字段移除**：跟踪 API 响应中移除或重命名的字段
- **类型变更**：捕获可能导致客户端崩溃的字段类型修改
- **新增必填字段**：标记可能破坏现有集成的新增必填字段
- **状态码变更**：检测预期状态码的变化

### 3. API 设计评分与评估
- **一致性分析** (30%)：评估命名规范、响应模式和结构一致性
- **文档质量** (20%)：评估 API 文档的完整性和清晰度
- **安全实现** (20%)：评审身份验证、授权和安全标头
- **可用性设计** (15%)：分析易用性、可发现性和开发者体验
- **性能模式** (15%)：评估缓存、分页和效率模式

## REST 设计原则

### 资源命名规范
```
✅ 正确示例：
- /api/v1/users
- /api/v1/user-profiles
- /api/v1/orders/123/line-items

❌ 错误示例：
- /api/v1/getUsers
- /api/v1/user_profiles
- /api/v1/orders/123/lineItems
```

### HTTP 方法使用
- **GET**：检索资源（安全、幂等）
- **POST**：创建新资源（非幂等）
- **PUT**：替换整个资源（幂等）
- **PATCH**：局部更新资源（不一定幂等）
- **DELETE**：移除资源（幂等）

### URL 结构最佳实践
```
集合资源：/api/v1/users
单个资源：/api/v1/users/123
嵌套资源：/api/v1/users/123/orders
动作：/api/v1/users/123/activate (POST)
过滤：/api/v1/users?status=active&role=admin
```

## 版本控制策略

### 1. URL 版本控制（推荐）
```
/api/v1/users
/api/v2/users
```
**优点**：清晰、显式、易于路由  
**缺点**：URL 激增、缓存复杂性

### 2. Header 版本控制
```
GET /api/users
Accept: application/vnd.api+json;version=1
```
**优点**：URL 简洁、支持内容协商  
**缺点**：不够直观、手动测试较难

### 3. 媒体类型版本控制
```
GET /api/users
Accept: application/vnd.myapi.v1+json
```
**优点**：符合 RESTful 风格、支持多种表现形式  
**缺点**：复杂、实现较难

### 4. 查询参数版本控制
```
/api/users?version=1
```
**优点**：实现简单  
**缺点**：非 RESTful 风格、可能被忽略

## 分页模式

### 基于偏移量的分页 (Offset-Based)
```json
{
  "data": [...],
  "pagination": {
    "offset": 20,
    "limit": 10,
    "total": 150,
    "hasMore": true
  }
}
```

### 基于游标的分页 (Cursor-Based)
```json
{
  "data": [...],
  "pagination": {
    "nextCursor": "eyJpZCI6MTIzfQ==",
    "hasMore": true
  }
}
```

### 基于页码的分页 (Page-Based)
```json
{
  "data": [...],
  "pagination": {
    "page": 3,
    "pageSize": 10,
    "totalPages": 15,
    "totalItems": 150
  }
}
```

## 错误响应格式

### 标准错误结构
```json
{
  "error": {
    "code": "VALIDATION_ERROR",
    "message": "The request contains invalid parameters",
    "details": [
      {
        "field": "email",
        "code": "INVALID_FORMAT",
        "message": "Email address is not valid"
      }
    ],
    "requestId": "req-123456",
    "timestamp": "2024-02-16T13:00:00Z"
  }
}
```

### HTTP 状态码用法
- **400 Bad Request**：无效的请求语法或参数
- **401 Unauthorized**：需要身份验证
- **403 Forbidden**：拒绝访问（已验证但未授权）
- **404 Not Found**：资源未找到
- **409 Conflict**：资源冲突（重复、版本不匹配）
- **422 Unprocessable Entity**：语法正确但存在语义错误
- **429 Too Many Requests**：超出速率限制
- **500 Internal Server Error**：服务器内部非预期错误

## 身份验证与授权模式

### Bearer Token 身份验证
```
Authorization: Bearer <token>
```

### API Key 身份验证
```
X-API-Key: <api-key>
Authorization: Api-Key <api-key>
```

### OAuth 2.0 流程
```
Authorization: Bearer <oauth-access-token>
```

### 基于角色的访问控制 (RBAC)
```json
{
  "user": {
    "id": "123",
    "roles": ["admin", "editor"],
    "permissions": ["read:users", "write:orders"]
  }
}
```

## 速率限制实现

### 响应头
```
X-RateLimit-Limit: 1000
X-RateLimit-Remaining: 999
X-RateLimit-Reset: 1640995200
```

### 超过限制时的响应
```json
{
  "error": {
    "code": "RATE_LIMIT_EXCEEDED",
    "message": "Too many requests",
    "retryAfter": 3600
  }
}
```

## HATEOAS (超媒体作为应用状态引擎)

### 示例实现
```json
{
  "id": "123",
  "name": "John Doe",
  "email": "john@example.com",
  "_links": {
    "self": { "href": "/api/v1/users/123" },
    "orders": { "href": "/api/v1/users/123/orders" },
    "profile": { "href": "/api/v1/users/123/profile" },
    "deactivate": { 
      "href": "/api/v1/users/123/deactivate",
      "method": "POST"
    }
  }
}
```

## 幂等性

### 幂等方法
- **GET**：始终安全且幂等
- **PUT**：应当幂等（替换整个资源）
- **DELETE**：应当幂等（结果相同）
- **PATCH**：可能幂等，也可能不幂等

### 幂等键
```
POST /api/v1/payments
Idempotency-Key: 123e4567-e89b-12d3-a456-426614174000
```

## 后向兼容性指南

### 安全变更（非破坏性）
- 向请求中添加可选字段
- 向响应中添加字段
- 添加新端点
- 将必填字段改为可选
- 添加新的枚举值（需具备优雅处理机制）

### 破坏性变更（需要升级版本）
- 从响应中移除字段
- 将可选字段改为必填
- 修改字段类型
- 移除端点
- 修改 URL 结构
- 修改错误响应格式

## OpenAPI/Swagger 验证

### 必要组件
- **API 信息**：标题、描述、版本
- **服务器信息**：基础 URL 及描述
- **路径定义**：所有带有方法的端点
- **参数定义**：查询参数、路径参数、Header 参数
- **请求/响应架构**：完整的数据模型
- **安全定义**：身份验证方案
- **错误响应**：标准错误格式

### 最佳实践
- 使用一致的命名规范
- 为所有组件提供详细描述
- 为复杂对象包含示例
- 定义可重用的组件和架构
- 针对 OpenAPI 规范进行验证

## 性能考量

### 缓存策略
```
Cache-Control: public, max-age=3600
ETag: "123456789"
Last-Modified: Wed, 21 Oct 2015 07:28:00 GMT
```

### 高效数据传输
- 使用适当的 HTTP 方法
- 实现字段选择 (`?fields=id,name,email`)
- 支持压缩 (gzip)
- 实现高效分页
- 使用 ETag 进行条件请求

### 资源优化
- 避免 N+1 查询
- 实现批量操作
- 对耗时操作使用异步处理
- 支持局部更新 (PATCH)

## 安全最佳实践

### 输入验证
- 验证所有输入参数
- 过滤和清理用户数据
- 使用参数化查询
- 实现请求大小限制

### 身份验证安全
- 全站使用 HTTPS
- 实现安全的 Token 存储
- 支持 Token 过期和刷新
- 使用强身份验证机制

### 授权控制
- 遵循最小权限原则
- 使用基于资源的权限
- 支持细粒度访问控制
- 审计访问模式

## 工具与脚本

### api_linter.py
分析 API 规范是否符合 REST 规范和最佳实践。

**功能：**
- OpenAPI/Swagger 规范验证
- 命名规范检查
- HTTP 方法使用验证
- 错误格式一致性
- 文档完整性分析

### breaking_change_detector.py
比较 API 规范版本以识别破坏性变更。

**功能：**
- 端点比较
- 架构变更检测
- 字段移除/修改跟踪
- 迁移指南生成
- 影响严重程度评估

### api_scorecard.py
提供 API 设计质量的全面评分。

**功能：**
- 多维度评分
- 详细的改进建议
- 字母等级评估 (A-F)
- 基准测试对比
- 进度跟踪

## 集成示例

### CI/CD 集成
```yaml
- name: "api-linting"
  run: python scripts/api_linter.py openapi.json

- name: "breaking-change-detection"
  run: python scripts/breaking_change_detector.py openapi-v1.json openapi-v2.json

- name: "api-scorecard"
  run: python scripts/api_scorecard.py openapi.json
```

### Pre-commit 钩子
```bash
#!/bin/bash
python engineering/api-design-reviewer/scripts/api_linter.py api/openapi.json
if [ $? -ne 0 ]; then
  echo "API linting failed. Please fix the issues before committing."
  exit 1
fi
```

## 最佳实践总结

1. **一致性优先**：保持一致的命名、响应格式和模式
2. **文档化**：提供全面、及时的 API 文档
3. **版本控制**：通过明确的版本控制策略为演进做计划
4. **错误处理**：实现一致且包含丰富信息的错误响应
5. **安全**：将安全融入 API 的每一层
6. **性能**：从一开始就为可扩展性和效率而设计
7. **后向兼容性**：尽量减少破坏性变更并提供迁移路径
8. **测试**：实现包括契约测试在内的全面测试
9. **监控**：为 API 使用情况和性能添加可观测性
10. **开发者体验**：优先考虑易用性和清晰的文档

## 需避免的常见反模式

1. **基于动词的 URL**：对资源使用名词，而非动作
2. **不一致的响应格式**：保持标准的响应结构
3. **过度嵌套**：避免过深的资源层次结构
4. **忽略 HTTP 状态码**：根据不同场景使用适当的状态码
5. **糟糕的错误信息**：提供可操作、具体的错误信息
6. **缺失分页**：始终对列表端点进行分页
7. **缺乏版本策略**：从第一天起就规划 API 演进
8. **暴露内部结构**：为外部消费设计 API，而非为了内部方便
9. **缺失速率限制**：保护你的 API 免受滥用和过载
10. **测试不充分**：测试所有方面，包括错误情况和边缘条件

## 结论

API 设计评审员技能为构建、评审和维护高质量的 REST API 提供了全面框架。通过遵循这些指南并使用提供的工具，开发团队可以创建一致、文档齐全、安全且可维护的 API。

定期使用 Lint 检查、破坏性变更检测和评分工具，可以确保持续改进，并在整个开发生命周期中保持 API 质量。
