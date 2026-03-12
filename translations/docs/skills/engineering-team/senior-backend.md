---
title: "资深后端工程师 (Senior Backend Engineer)"
description: "资深后端工程师 (Senior Backend Engineer) - 来自工程（核心）领域的 Claude Code 技能。"
---

# 资深后端工程师 (Senior Backend Engineer)

**领域：** 工程（核心） | **技能：** `senior-backend` | **来源：** [`engineering-team/senior-backend/SKILL.md`](https://github.com/alirezarezvani/claude-skills/tree/main/engineering-team/senior-backend/SKILL.md)

---


# 资深后端工程师 (Senior Backend Engineer)

后端开发模式、API 设计、数据库优化和安全实践。

---

## 快速开始

```bash
# 从 OpenAPI 规范生成 API 路由
python scripts/api_scaffolder.py openapi.yaml --framework express --output src/routes/

# 分析数据库模式并生成迁移文件
python scripts/database_migration_tool.py --connection postgres://localhost/mydb --analyze

# 对 API 端点进行负载测试
python scripts/api_load_tester.py https://api.example.com/users --concurrency 50 --duration 30
```

---

## 工具概览

### 1. API 脚手架生成器 (API Scaffolder)

根据模式定义生成 API 路由处理程序、中间件和 OpenAPI 规范。

**输入：** OpenAPI 规范 (YAML/JSON) 或数据库模式
**输出：** 路由处理程序、验证中间件、TypeScript 类型

**用法：**
```bash
# 从 OpenAPI 规范生成 Express 路由
python scripts/api_scaffolder.py openapi.yaml --framework express --output src/routes/
# 输出：生成了 12 个路由处理程序、验证中间件和 TypeScript 类型

# 从数据库模式生成
python scripts/api_scaffolder.py --from-db postgres://localhost/mydb --output src/routes/

# 从现有路由生成 OpenAPI 规范
python scripts/api_scaffolder.py src/routes/ --generate-spec --output openapi.yaml
```

**支持的框架：**
- Express.js (`--framework express`)
- Fastify (`--framework fastify`)
- Koa (`--framework koa`)

---

### 2. 数据库迁移工具 (Database Migration Tool)

分析数据库模式、检测更改并生成支持回滚的迁移文件。

**输入：** 数据库连接字符串或模式文件
**输出：** 迁移文件、模式差异报告、优化建议

**用法：**
```bash
# 分析当前模式并提供优化建议
python scripts/database_migration_tool.py --connection postgres://localhost/mydb --analyze
# 输出：缺失的索引、N+1 查询风险以及建议的迁移文件

# 根据模式差异生成迁移文件
python scripts/database_migration_tool.py --connection postgres://localhost/mydb \
  --compare schema/v2.sql --output migrations/

# 模拟运行迁移
python scripts/database_migration_tool.py --connection postgres://localhost/mydb \
  --migrate migrations/20240115_add_user_indexes.sql --dry-run
```

---

### 3. API 负载测试工具 (API Load Tester)

使用可配置的并发数执行 HTTP 负载测试，测量延迟分位数和吞吐量。

**输入：** API 端点 URL 和测试配置
**输出：** 包含延迟分布、错误率、吞吐量指标的性能报告

**用法：**
```bash
# 基础负载测试
python scripts/api_load_tester.py https://api.example.com/users --concurrency 50 --duration 30
# 输出：吞吐量 (req/sec)、延迟分位数 (P50/P95/P99)、错误计数和扩容建议

# 使用自定义请求头和正文进行测试
python scripts/api_load_tester.py https://api.example.com/orders \
  --method POST \
  --header "Authorization: Bearer token123" \
  --body '{"product_id": 1, "quantity": 2}' \
  --concurrency 100 \
  --duration 60

# 比较两个端点
python scripts/api_load_tester.py https://api.example.com/v1/users https://api.example.com/v2/users \
  --compare --concurrency 50 --duration 30
```

---

## 后端开发工作流

### API 设计工作流

在设计新 API 或重构现有端点时使用。

**步骤 1：定义资源和操作**
```yaml
# openapi.yaml
openapi: 3.0.3
info:
  title: User Service API
  version: 1.0.0
paths:
  /users:
    get:
      summary: List users
      parameters:
        - name: "limit"
          in: query
          schema:
            type: integer
            default: 20
    post:
      summary: Create user
      requestBody:
        required: true
        content:
          application/json:
            schema:
              $ref: '#/components/schemas/CreateUser'
```

**步骤 2：生成路由脚手架**
```bash
python scripts/api_scaffolder.py openapi.yaml --framework express --output src/routes/
```

**步骤 3：实现业务逻辑**
```typescript
// src/routes/users.ts (生成后进行自定义)
export const createUser = async (req: Request, res: Response) => {
  const { email, name } = req.body;

  // 添加业务逻辑
  const user = await userService.create({ email, name });

  res.status(201).json(user);
};
```

**步骤 4：添加验证中间件**
```bash
# 验证代码是根据 OpenAPI 模式自动生成的
# src/middleware/validators.ts 包括：
# - 请求正文验证
# - 查询参数验证
# - 路径参数验证
```

**步骤 5：生成更新后的 OpenAPI 规范**
```bash
python scripts/api_scaffolder.py src/routes/ --generate-spec --output openapi.yaml
```

---

### 数据库优化工作流

当查询缓慢或需要提升数据库性能时使用。

**步骤 1：分析当前性能**
```bash
python scripts/database_migration_tool.py --connection $DATABASE_URL --analyze
```

**步骤 2：识别慢查询**
```sql
-- 检查查询执行计划
EXPLAIN ANALYZE SELECT * FROM orders
WHERE user_id = 123
ORDER BY created_at DESC
LIMIT 10;

-- 查找：Seq Scan (差), Index Scan (好)
```

**步骤 3：生成索引迁移文件**
```bash
python scripts/database_migration_tool.py --connection $DATABASE_URL \
  --suggest-indexes --output migrations/
```

**步骤 4：测试迁移（模拟运行）**
```bash
python scripts/database_migration_tool.py --connection $DATABASE_URL \
  --migrate migrations/add_indexes.sql --dry-run
```

**步骤 5：应用并验证**
```bash
# 应用迁移
python scripts/database_migration_tool.py --connection $DATABASE_URL \
  --migrate migrations/add_indexes.sql

# 验证改进效果
python scripts/database_migration_tool.py --connection $DATABASE_URL --analyze
```

---

### 安全加固工作流

在准备将 API 投入生产或进行安全审查后使用。

**步骤 1：审查身份验证设置**
```typescript
// 验证 JWT 配置
const jwtConfig = {
  secret: process.env.JWT_SECRET,  // 必须来自环境变量，绝不能硬编码
  expiresIn: '1h',                 // 使用短效令牌
  algorithm: 'RS256'               // 优先使用非对称加密
};
```

**步骤 2：添加速率限制**
```typescript
import rateLimit from 'express-rate-limit';

const apiLimiter = rateLimit({
  windowMs: 15 * 60 * 1000,  // 15 分钟
  max: 100,                   // 每个窗口限制 100 次请求
  standardHeaders: true,
  legacyHeaders: false,
});

app.use('/api/', apiLimiter);
```

**步骤 3：验证所有输入**
```typescript
import { z } from 'zod';

const CreateUserSchema = z.object({
  email: z.string().email().max(255),
  name: z.string().min(1).max(100),
  age: z.number().int().positive().optional()
});

// 在路由处理程序中使用
const data = CreateUserSchema.parse(req.body);
```

**步骤 4：使用攻击模式进行负载测试**
```bash
# 测试速率限制
python scripts/api_load_tester.py https://api.example.com/login \
  --concurrency 200 --duration 10 --expect-rate-limit

# 测试输入验证
python scripts/api_load_tester.py https://api.example.com/users \
  --method POST \
  --body '{"email": "not-an-email"}' \
  --expect-status 400
```

**步骤 5：审查安全响应头**
```typescript
import helmet from 'helmet';

app.use(helmet({
  contentSecurityPolicy: true,
  crossOriginEmbedderPolicy: true,
  crossOriginOpenerPolicy: true,
  crossOriginResourcePolicy: true,
  hsts: { maxAge: 31536000, includeSubDomains: true },
}));
```

---

## 参考文档

| 文件 | 内容 | 使用场景 |
|------|----------|----------|
| `references/api_design_patterns.md` | REST vs GraphQL、版本控制、错误处理、分页 | 设计新 API 时 |
| `references/database_optimization_guide.md` | 索引策略、查询优化、N+1 解决方案 | 修复慢查询时 |
| `references/backend_security_practices.md` | OWASP Top 10、身份验证模式、输入验证 | 进行安全加固时 |

---

## 常用模式快速参考

### REST API 响应格式
```json
{
  "data": { "id": 1, "name": "John" },
  "meta": { "requestId": "abc-123" }
}
```

### 错误响应格式
```json
{
  "error": {
    "code": "VALIDATION_ERROR",
    "message": "Invalid email format",
    "details": [{ "field": "email", "message": "must be valid email" }]
  },
  "meta": { "requestId": "abc-123" }
}
```

### HTTP 状态码
| 状态码 | 使用场景 |
|------|----------|
| 200 | 成功 (GET, PUT, PATCH) |
| 201 | 已创建 (POST) |
| 204 | 无内容 (DELETE) |
| 400 | 验证错误 |
| 401 | 需要身份验证 |
| 403 | 权限被拒绝 |
| 404 | 资源未找到 |
| 429 | 超过速率限制 |
| 500 | 服务器内部错误 |

### 数据库索引策略
```sql
-- 单列索引 (等值查询)
CREATE INDEX idx_users_email ON users(email);

-- 复合索引 (多列查询)
CREATE INDEX idx_orders_user_status ON orders(user_id, status);

-- 部分索引 (过滤查询)
CREATE INDEX idx_orders_active ON orders(created_at) WHERE status = 'active';

-- 覆盖索引 (避免查表)
CREATE INDEX idx_users_email_name ON users(email) INCLUDE (name);
```

---

## 常用命令

```bash
# API 开发
python scripts/api_scaffolder.py openapi.yaml --framework express
python scripts/api_scaffolder.py src/routes/ --generate-spec

# 数据库操作
python scripts/database_migration_tool.py --connection $DATABASE_URL --analyze
python scripts/database_migration_tool.py --connection $DATABASE_URL --migrate file.sql

# 性能测试
python scripts/api_load_tester.py https://api.example.com/endpoint --concurrency 50
python scripts/api_load_tester.py https://api.example.com/endpoint --compare baseline.json
```
