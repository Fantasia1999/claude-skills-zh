---
title: "代码库入职引导"
description: "代码库入职引导 - 来自工程 - POWERFUL领域的 Claude Code 技能。"
---

# 代码库入职引导

**领域：** 工程 - POWERFUL | **技能：** `codebase-onboarding` | **来源：** [`engineering/codebase-onboarding/SKILL.md`](https://github.com/alirezarezvani/claude-skills/tree/main/engineering/codebase-onboarding/SKILL.md)

---


# 代码库入职引导

**级别：** POWERFUL  
**类别：** 工程  
**领域：** 文档 / 开发者体验  

---

## 概览

分析代码库并生成量身定制的全面入职文档。生成架构概览、关键文件映射、本地设置指南、常用任务运行手册、调试指南和贡献指南。输出格式支持 Markdown、Notion 或 Confluence。

## 核心功能

- **架构概览** —— 技术栈、系统边界、数据流图
- **关键文件映射** —— 重点内容及其原因，包含注释
- **本地设置指南** —— 从克隆代码到运行测试的逐步说明
- **常用开发任务** —— 如何添加路由、运行迁移、创建组件
- **调试指南** —— 常见错误、日志位置、常用查询
- **贡献指南** —— 分支策略、PR 流程、代码风格
- **面向特定受众的输出** —— 初级、高级或外包模式

---

## 适用场景

- 新团队成员或外包人员入职
- 在重大重构导致现有文档过时之后
- 项目开源之前
- 为服务创建团队 Wiki 页面
- 休长假前进行自我文档整理

---

## 代码库分析命令

在生成文档前运行这些命令以收集信息：

```bash
# 项目概览
cat package.json | jq '{name, version, scripts, dependencies: (.dependencies | keys), devDependencies: (.devDependencies | keys)}'

# 目录结构（前 2 层）
find . -maxdepth 2 -not -path '*/node_modules/*' -not -path '*/.git/*' -not -path '*/.next/*' | sort | head -60

# 最大的文件（通常是核心模块）
find src/ -name "*.ts" -not -path "*/test*" -exec wc -l {} + | sort -rn | head -20

# 所有路由 (Next.js App Router)
find app/ -name "route.ts" -o -name "page.tsx" | sort

# 所有路由 (Express)
grep -rn "router\.\(get\|post\|put\|patch\|delete\)" src/routes/ --include="*.ts"

# 最近的主要变更
git log --oneline --since="90 days ago" | grep -E "feat|refactor|breaking"

# 核心贡献者
git shortlog -sn --no-merges | head -10

# 测试覆盖率摘要
pnpm test:ci --coverage 2>&1 | tail -20
```

---

## 生成的文档模板

### README.md — 完整模板

```markdown
# [项目名称]

> 一句话描述项目的功能和使用者。

[![CI](https://github.com/org/repo/actions/workflows/ci.yml/badge.svg)](https://github.com/org/repo/actions/workflows/ci.yml)
[![Coverage](https://codecov.io/gh/org/repo/branch/main/graph/badge.svg)](https://codecov.io/gh/org/repo)

## 这是什么？

[2-3 句话：解决的问题、使用者、当前状态]

**线上环境：** https://myapp.com  
**预发布环境：** https://staging.myapp.com  
**文档：** https://docs.myapp.com

---

## 快速开始

### 前置条件

| 工具 | 版本 | 安装 |
|------|---------|---------|
| Node.js | 20+ | `nvm install 20` |
| pnpm | 8+ | `npm i -g pnpm` |
| Docker | 24+ | [docker.com](https://docker.com) |
| PostgreSQL | 16+ | 通过 Docker（见下文） |

### 设置（5 分钟）

```bash
# 1. 克隆
git clone https://github.com/org/repo
cd repo

# 2. 安装依赖
pnpm install

# 3. 启动基础设施
docker compose up -d   # 启动 Postgres, Redis

# 4. 环境变量
cp .env.example .env
# 编辑 .env —— 向队友索取真实值或查看 Vault

# 5. 数据库设置
pnpm db:migrate        # 运行迁移
pnpm db:seed           # 可选：加载测试数据

# 6. 启动开发服务器
pnpm dev               # → http://localhost:3000

# 7. 验证
pnpm test              # 应该全部通过
```

### 验证是否正常工作

- [ ] `http://localhost:3000` 加载应用
- [ ] `http://localhost:3000/api/health` 返回 `{"status":"ok"}`
- [ ] `pnpm test` 通过

---

## 架构

### 系统概览

```
浏览器 / 移动端
    │
    ▼
[Next.js App] ←──── [身份验证: NextAuth]
    │
    ├──→ [PostgreSQL] (主数据存储)
    ├──→ [Redis] (会话、任务队列)
    └──→ [S3] (文件上传)
         
后台任务:
[BullMQ workers] ←── Redis 队列
    └──→ [外部 API: Stripe, SendGrid]
```

### 技术栈

| 层级 | 技术 | 原因 |
|-------|-----------|-----|
| 前端 | Next.js 14 (App Router) | SSR，基于文件的路由 |
| 样式 | Tailwind CSS + shadcn/ui | 快速 UI 开发 |
| API | Next.js Route Handlers | 与前端共存 |
| 数据库 | PostgreSQL 16 | 关系型，支持多租户的 RLS |
| ORM | Drizzle ORM | 类型安全，轻量级 |
| 身份验证 | NextAuth v5 | OAuth + 邮箱/密码 |
| 队列 | BullMQ + Redis | 后台任务 |
| 存储 | AWS S3 | 文件上传 |
| 邮件 | SendGrid | 事务性邮件 |
| 支付 | Stripe | 订阅 |
| 部署 | Vercel (app) + Railway (workers) | |
| 监控 | Sentry + Datadog | |

---

## 关键文件

| 路径 | 用途 |
|------|---------|
| `app/` | Next.js App Router —— 页面和 API 路由 |
| `app/api/` | API 路由处理程序 |
| `app/(auth)/` | 身份验证页面（登录、注册、重置） |
| `app/(app)/` | 受保护的应用页面 |
| `src/db/` | 数据库模式、迁移、客户端 |
| `src/db/schema.ts` | **Drizzle 模式 —— 唯一事实来源** |
| `src/lib/` | 共享实用工具（身份验证、邮件、stripe） |
| `src/lib/auth.ts` | **身份验证配置 —— 请先阅读此内容** |
| `src/components/` | 可重用的 React 组件 |
| `src/hooks/` | 自定义 React hooks |
| `src/types/` | 共享 TypeScript 类型 |
| `workers/` | BullMQ 后台任务处理器 |
| `emails/` | React Email 模板 |
| `tests/` | 测试辅助工具、工厂、集成测试 |
| `.env.example` | 包含说明的所有环境变量 |
| `docker-compose.yml` | 本地基础设施 |

---

## 常用开发任务

### 添加新的 API 端点

```bash
# 1. 创建路由处理程序
touch app/api/my-resource/route.ts
```

```typescript
// app/api/my-resource/route.ts
import { NextRequest, NextResponse } from 'next/server'
import { auth } from '@/lib/auth'
import { db } from '@/db/client'

export async function GET(req: NextRequest) {
  const session = await auth()
  if (!session) {
    return NextResponse.json({ error: 'Unauthorized' }, { status: 401 })
  }
  
  const data = await db.query.myResource.findMany({
    where: (r, { eq }) => eq(r.userId, session.user.id),
  })
  
  return NextResponse.json({ data })
}
```

```bash
# 2. 添加测试
touch tests/api/my-resource.test.ts

# 3. 添加到 OpenAPI 规范（如果适用）
pnpm generate:openapi
```

### 运行数据库迁移

```bash
# 创建迁移
pnpm db:generate     # 根据模式更改生成 SQL

# 查看生成的 SQL
cat drizzle/migrations/0001_my_change.sql

# 应用
pnpm db:migrate

# 回滚（手动 —— 检查生成的 SQL 并还原）
psql $DATABASE_URL -f scripts/rollback_0001.sql
```

### 添加新的邮件模板

```bash
# 1. 创建模板
touch emails/my-email.tsx

# 2. 在浏览器中预览
pnpm email:preview

# 3. 在代码中发送
import { sendEmail } from '@/lib/email'
await sendEmail({
  to: user.email,
  subject: 'Subject line',
  template: 'my-email',
  props: { name: "username"
})
```

### 添加后台任务

```typescript
// 1. 在 workers/jobs/my-job.ts 中定义任务
import { Queue, Worker } from 'bullmq'
import { redis } from '@/lib/redis'

export const myJobQueue = new Queue('my-job', { connection: redis })

export const myJobWorker = new Worker('my-job', async (job) => {
  const { userId, data } = job.data
  // 执行任务
}, { connection: redis })

// 2. 入队
await myJobQueue.add('process', { userId, data }, {
  attempts: 3,
  backoff: { type: 'exponential', delay: 1000 },
})
```

---

## 调试指南

### 常见错误

**`Error: DATABASE_URL is not set`**
```bash
# 检查 .env 文件是否存在并包含该变量
cat .env | grep DATABASE_URL

# 如果未运行，启动 Postgres
docker compose up -d postgres
```

**`PrismaClientKnownRequestError: P2002 Unique constraint failed`**
```
该邮箱的用户已存在。检查：这是否是重复注册？
运行：SELECT * FROM users WHERE email = 'test@example.com';
```

**`Error: JWT expired`**
```bash
# 开发：在 .env 中延长令牌 TTL
JWT_EXPIRES_IN=30d

# 检查服务器和客户端之间的时钟偏差
date && docker exec postgres date
```

**本地开发环境下 `500 on /api/*` 报 500 错误**
```bash
# 1. 查看终端中的堆栈跟踪
# 2. 检查数据库连接性
psql $DATABASE_URL -c "SELECT 1"
# 3. 检查 Redis
redis-cli ping
# 4. 检查日志
pnpm dev 2>&1 | grep -E "error|Error|ERROR"
```

### 常用 SQL 查询

```sql
-- 查找慢查询（需要 pg_stat_statements）
SELECT query, mean_exec_time, calls, total_exec_time
FROM pg_stat_statements
ORDER BY mean_exec_time DESC
LIMIT 20;

-- 检查活动连接
SELECT count(*), state FROM pg_stat_activity GROUP BY state;

-- 查找膨胀的表
SELECT relname, n_dead_tup, n_live_tup,
  round(n_dead_tup::numeric/nullif(n_live_tup,0)*100, 2) AS dead_pct
FROM pg_stat_user_tables
ORDER BY n_dead_tup DESC;
```

### 调试身份验证

```bash
# 解码 JWT（头部/负载不需要密钥）
echo "YOUR_JWT" | cut -d. -f2 | base64 -d | jq .

# 检查数据库中的会话
psql $DATABASE_URL -c "SELECT * FROM sessions WHERE user_id = 'usr_...' ORDER BY expires_at DESC LIMIT 5;"
```

### 日志位置

| 环境 | 日志 |
|-------------|------|
| 本地开发 | 运行 `pnpm dev` 的终端 |
| Vercel 生产环境 | Vercel 控制台 → Logs |
| Workers (Railway) | Railway 控制台 → Deployments → Logs |
| 数据库 | `docker logs postgres` (本地) |
| 后台任务 | `pnpm worker:dev` 终端 |

---

## 贡献指南

### 分支策略

```
main           → production (受保护，需要 PR + CI)
  └── feature/PROJ-123-short-desc
  └── fix/PROJ-456-bug-description
  └── chore/update-dependencies
```

### PR 要求

- [ ] 分支名称包含工单 ID (例如 `feature/PROJ-123-...`)
- [ ] PR 描述说明原因
- [ ] 所有 CI 检查通过
- [ ] 测试覆盖率未下降
- [ ] 自审（在请求复核前阅读自己的差异）
- [ ] UI 变更的截图/视频

### 提交规范

```
feat(scope): short description       → 新功能
fix(scope): short description        → 错误修复
chore: update dependencies           → 维护
docs: update API reference           → 文档
```

### 代码风格

```bash
# Lint + 格式化
pnpm lint
pnpm format

# 类型检查
pnpm typecheck

# 所有检查（推送前运行）
pnpm validate
```

---

## 特定受众说明

### 面向初级开发人员
- 从 `src/lib/auth.ts` 开始了解身份验证
- 阅读 `tests/api/` 中的现有测试 —— 它们记录了预期行为
- 在修改 `src/db/schema.ts` 中的任何内容前先询问 —— 模式更改会影响所有人
- 使用 `pnpm db:seed` 获取真实的本地数据

### 面向高级工程师 / 技术负责人
- 架构决策记录在 `docs/adr/` 中 (Architecture Decision Records)
- 性能基准测试：`pnpm bench` —— 基准线位于 `tests/benchmarks/baseline.json`
- 安全模型：`src/db/rls.sql` 中的 RLS 策略，在数据库层级强制执行
- 扩缩容说明：`docs/scaling.md`

### 面向外包人员
- 除非另行讨论，否则范围仅限于 `src/features/[your-feature]/`
- 绝不直接推送到 `main` 分支
- 所有外部 API 调用都通过 `src/lib/` 包装器（用于在测试中进行模拟）
- 工期预估：每天在 Linear 工单评论中记录

---

## 输出格式
→ 详见 references/output-format-templates.md

## 常见陷阱

- **文档写完后从未更新** —— 将文档更新添加到 PR 检查清单中
- **缺失本地设置步骤** —— 每季度在干净的机器上测试一次设置指令
- **没有错误排查指南** —— 调试部分对新员工来说是最有价值的部分
- **对外包人员来说细节过多** —— 他们需要的是特定任务的文档，而非深层架构文档
- **没有截图** —— UI 流程需要截图；虽然会过时，但仍然很有价值
- **忽略“原因”** —— 记录决策的原因，而不仅仅是决策的结果

---

## 最佳实践

1. **将设置时长控制在 10 分钟以内** —— 如果耗时更长，应修复设置流程而非文档
2. **测试文档** —— 让新员工严格按照文档操作，修复他们遇到的每一个漏洞
3. **链接，不要重复** —— 链接到 ADR、Issue 和外部文档，而不是重复内容
4. **在同一个 PR 中更新** —— 文档更改与代码更改同步进行
5. **版本特定说明** —— 标出最近版本中发生变化的内容
6. **运行手册优于理论** —— “运行此命令”胜过“系统使用 Redis 来……”
