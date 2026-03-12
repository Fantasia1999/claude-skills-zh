---
title: "API 测试套件构建器"
description: "API 测试套件构建器 - 来自工程 - POWERFUL领域的 Claude Code 技能。"
---

# API 测试套件构建器

**领域：** 工程 - POWERFUL | **技能：** `api-test-suite-builder` | **来源：** [`engineering/api-test-suite-builder/SKILL.md`](https://github.com/alirezarezvani/claude-skills/tree/main/engineering/api-test-suite-builder/SKILL.md)

---


# API 测试套件构建器

**等级：** 强大 (POWERFUL)
**类别：** 工程
**领域：** 测试 / API 质量

---

## 概览

扫描跨框架（Next.js App Router、Express、FastAPI、Django REST）的 API 路由定义，并自动生成涵盖身份验证、输入验证、错误代码、分页、文件上传和速率限制的全面测试套件。为 Vitest+Supertest (Node) 或 Pytest+httpx (Python) 输出直接可运行的测试文件。

---

## 核心能力

- **路由检测** —— 扫描源文件以提取所有 API 端点
- **身份验证覆盖** —— 有效/无效/过期令牌，缺失身份验证标头
- **输入验证** —— 缺失字段、错误类型、边界值、注入尝试
- **错误代码矩阵** —— 为每个路由提供 400/401/403/404/422/500 覆盖
- **分页** —— 第一页/最后一页/空页/超大页面
- **文件上传** —— 有效、超大、错误 MIME 类型、空文件
- **速率限制** —— 突发检测，每用户 vs 全局限制

---

## 适用场景

- 新增 API —— 在编写实现之前生成测试脚手架（TDD）
- 无测试的遗留 API —— 扫描并生成基础覆盖
- API 合约审查 —— 验证现有测试是否匹配当前的路由定义
- 发布前回归检查 —— 确保所有路由至少有冒烟测试
- 安全审计准备 —— 生成对抗性输入测试

---

## 路由检测

### Next.js App Router
```bash
# Find all route handlers
find ./app/api -name "route.ts" -o -name "route.js" | sort

# Extract HTTP methods from each route file
grep -rn "export async function\|export function" app/api/**/route.ts | \
  grep -oE "(GET|POST|PUT|PATCH|DELETE|HEAD|OPTIONS)" | sort -u

# Full route map
find ./app/api -name "route.ts" | while read f; do
  route=$(echo $f | sed 's|./app||' | sed 's|/route.ts||')
  methods=$(grep -oE "export (async )?function (GET|POST|PUT|PATCH|DELETE)" "$f" | \
    grep -oE "(GET|POST|PUT|PATCH|DELETE)")
  echo "$methods $route"
done
```

### Express
```bash
# Find all router files
find ./src -name "*.ts" -o -name "*.js" | xargs grep -l "router\.\(get\|post\|put\|delete\|patch\)" 2>/dev/null

# Extract routes with line numbers
grep -rn "router\.\(get\|post\|put\|delete\|patch\)\|app\.\(get\|post\|put\|delete\|patch\)" \
  src/ --include="*.ts" | grep -oE "(get|post|put|delete|patch)\(['\"][^'\"]*['\"]"

# Generate route map
grep -rn "router\.\|app\." src/ --include="*.ts" | \
  grep -oE "\.(get|post|put|delete|patch)\(['\"][^'\"]+['\"]" | \
  sed "s/\.\(.*\)('\(.*\)'/\U\1 \2/"
```

### FastAPI
```bash
# Find all route decorators
grep -rn "@app\.\|@router\." . --include="*.py" | \
  grep -E "@(app|router)\.(get|post|put|delete|patch)"

# Extract with path and function name
grep -rn "@\(app\|router\)\.\(get\|post\|put\|delete\|patch\)" . --include="*.py" | \
  grep -oE "@(app|router)\.(get|post|put|delete|patch)\(['\"][^'\"]*['\"]"
```

### Django REST Framework
```bash
# urlpatterns extraction
grep -rn "path\|re_path\|url(" . --include="*.py" | grep "urlpatterns" -A 50 | \
  grep -E "path\(['\"]" | grep -oE "['\"][^'\"]+['\"]" | head -40

# ViewSet router registration
grep -rn "router\.register\|DefaultRouter\|SimpleRouter" . --include="*.py"
```

---

## 测试生成模式

### 身份验证测试矩阵

为每个受保护的端点生成：

| 测试用例 | 预期状态 |
|-----------|----------------|
| 无 Authorization 标头 | 401 |
| 无效的令牌格式 | 401 |
| 有效令牌，但用户角色错误 | 403 |
| 过期的 JWT 令牌 | 401 |
| 有效令牌，角色正确 | 2xx |
| 已删除用户的令牌 | 401 |

### 输入验证测试矩阵

为每个带有请求主体的 POST/PUT/PATCH 端点生成：

| 测试用例 | 预期状态 |
|-----------|----------------|
| 空主体 `{}` | 400 或 422 |
| 缺失必要字段（逐一测试） | 400 或 422 |
| 错误类型（应为 int 时传入 string） | 400 或 422 |
| 边界：值在 min-1 | 400 或 422 |
| 边界：值在 min | 2xx |
| 边界：值在 max | 2xx |
| 边界：值在 max+1 | 400 或 422 |
| 字符串字段中的 SQL 注入 | 400 或 200 (已净化) |
| 字符串字段中的 XSS 载荷 | 400 或 200 (已净化) |
| 必要字段为 Null 值 | 400 或 422 |

---

## 示例测试文件
→ 详情请参阅 references/example-test-files.md

## 通过路由扫描生成测试

针对给定代码库，请遵循以下流程：

1. 使用上述检测命令**扫描路由**
2. **读取每个路由处理器**以了解：
   - 预期的请求主体架构 (Schema)
   - 身份验证要求（中间件、装饰器）
   - 返回类型和状态码
   - 业务规则（所有权、角色检查）
3. 使用上述模式按路由组**生成测试文件**
4. **测试命名需具有描述性**：使用 `"returns 401 when token is expired"` 而非 `"auth test 3"`
5. **使用工厂/固定装置 (factories/fixtures)** 生成测试数据 —— 切勿硬编码 ID
6. **断言响应结构**，而不仅仅是状态码

---

## 常见陷阱

- **仅测试正常路径 (happy paths)** —— 80% 的错误存在于异常路径中；应优先测试这些路径
- **硬编码测试数据 ID** —— 使用工厂/固定装置；ID 在不同环境之间会发生变化
- **测试间的状态共享** —— 务必在 afterEach/afterAll 中进行清理
- **测试实现而非行为** —— 测试 API 返回的内容，而非它是如何实现的
- **缺失边界测试** —— 差一错误 (off-by-one errors) 在分页和限制中非常常见
- **未测试令牌过期** —— 过期令牌的行为与无效令牌不同
- **忽略 Content-Type** —— 测试 API 是否拒绝错误的内型类型（例如在预期 json 时发送 xml）

---

## 最佳实践

1. 每个端点使用一个 describe 块 —— 保持失败案例的隔离性和可读性
2. 填充最小化数据 (Seed minimal data) —— 不要加载整个数据库；仅创建测试所需的数据
3. 使用 `beforeAll` 进行共享设置，`afterAll` 进行清理 —— 对于高开销操作不要使用 `beforeEach`
4. 断言具体的错误消息/字段，而不仅仅是状态码
5. 测试敏感字段（密码、密钥）绝不会出现在响应中
6. 对于身份验证测试，务必将“缺失标头”的情况与“无效令牌”分开测试
7. 最后添加速率限制测试 —— 如果并行运行，它们可能会干扰其他测试套件
