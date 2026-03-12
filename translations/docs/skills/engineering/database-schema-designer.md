---
title: "数据库架构设计器"
description: "数据库架构设计器 - 来自工程 - POWERFUL领域的 Claude Code 技能。"
---

# 数据库架构设计器

**领域：** 工程 - POWERFUL | **技能：** `database-schema-designer` | **来源：** [`engineering/database-schema-designer/SKILL.md`](https://github.com/alirezarezvani/claude-skills/tree/main/engineering/database-schema-designer/SKILL.md)

---


# 数据库架构设计器

**层级：** 强大  
**类别：** 工程  
**领域：** 数据架构 / 后端  

---

## 概览

根据需求设计关系型数据库架构，并生成迁移文件、TypeScript/Python 类型、种子数据、RLS 策略和索引。处理多租户、软删除、审计追踪、版本控制和多态关联。

## 核心能力

- **架构设计** — 将需求规范化为表、关系和约束
- **迁移生成** — Drizzle, Prisma, TypeORM, Alembic
- **类型生成** — TypeScript 接口、Python dataclasses/Pydantic 模型
- **RLS 策略** — 多租户应用中的行级安全性 (Row-Level Security)
- **索引策略** — 复合索引、部分索引、覆盖索引
- **种子数据** — 生成真实的测试数据
- **ERD 生成** — 从架构生成 Mermaid 图表

---

## 适用场景

- 设计需要数据库表的新功能
- 审查架构的性能或规范化问题
- 为现有架构添加多租户支持
- 从 Prisma 架构生成 TypeScript 类型
- 为破坏性变更规划架构迁移

---

## 架构设计流程

### 步骤 1：需求 → 实体

给定需求：
> “用户可以创建项目。每个项目包含任务。任务可以有标签。任务可以指派给用户。我们需要完整的审计追踪。”

提取实体：
```
User, Project, Task, Label, TaskLabel (中间表), TaskAssignment, AuditLog
```

### 步骤 2：识别关系

```
User 1──* Project         (所有者)
Project 1──* Task
Task *──* Label            (通过 TaskLabel)
Task *──* User            (通过 TaskAssignment)
User 1──* AuditLog
```

### 步骤 3：添加横切关注点

- **多租户**：为所有租户隔离的表添加 `organization_id`
- **软删除**：添加 `deleted_at TIMESTAMPTZ` 以替代物理删除
- **审计追踪**：添加 `created_by`, `updated_by`, `created_at`, `updated_at`
- **版本控制**：添加 `version INTEGER` 用于乐观锁

---

## 完整架构示例（任务管理 SaaS）
→ 详见 references/full-schema-examples.md

## 行级安全性 (RLS) 策略

```sql
-- 启用 RLS
ALTER TABLE tasks ENABLE ROW LEVEL SECURITY;
ALTER TABLE projects ENABLE ROW LEVEL SECURITY;

-- 创建应用角色
CREATE ROLE app_user;

-- 用户只能看到其所属组织项目中的任务
CREATE POLICY tasks_org_isolation ON tasks
  FOR ALL TO app_user
  USING (
    project_id IN (
      SELECT p.id FROM projects p
      JOIN organization_members om ON om.organization_id = p.organization_id
      WHERE om.user_id = current_setting('app.current_user_id')::text
    )
  );

-- 软删除：从不显示已删除的记录
CREATE POLICY tasks_no_deleted ON tasks
  FOR SELECT TO app_user
  USING (deleted_at IS NULL);

-- 仅任务创建者或管理员可以删除
CREATE POLICY tasks_delete_policy ON tasks
  FOR DELETE TO app_user
  USING (
    created_by_id = current_setting('app.current_user_id')::text
    OR EXISTS (
      SELECT 1 FROM organization_members om
      JOIN projects p ON p.organization_id = om.organization_id
      WHERE p.id = tasks.project_id
        AND om.user_id = current_setting('app.current_user_id')::text
        AND om.role IN ('owner', 'admin')
    )
  );

-- 设置用户上下文（在每个请求开始时调用）
SELECT set_config('app.current_user_id', $1, true);
```

---

## 种子数据生成

```typescript
// db/seed.ts
import { faker } from '@faker-js/faker'
import { db } from './client'
import { organizations, users, projects, tasks } from './schema'
import { createId } from '@paralleldrive/cuid2'
import { hashPassword } from '../src/lib/auth'

async function seed() {
  console.log('正在生成种子数据...')

  // 创建组织
  const [org] = await db.insert(organizations).values({
    id: createId(),
    name: "acme-corp",
    slug: 'acme',
    plan: 'growth',
  }).returning()

  // 创建用户
  const adminUser = await db.insert(users).values({
    id: createId(),
    email: 'admin@acme.com',
    name: "alice-admin",
    passwordHash: await hashPassword('password123'),
  }).returning().then(r => r[0])

  // 创建项目
  const projectsData = Array.from({ length: 3 }, () => ({
    id: createId(),
    organizationId: org.id,
    ownerId: adminUser.id,
    name: "fakercompanycatchphrase"
    description: faker.lorem.paragraph(),
    status: 'active' as const,
  }))

  const createdProjects = await db.insert(projects).values(projectsData).returning()

  // 为每个项目创建任务
  for (const project of createdProjects) {
    const tasksData = Array.from({ length: faker.number.int({ min: 5, max: 20 }) }, (_, i) => ({
      id: createId(),
      projectId: project.id,
      title: faker.hacker.phrase(),
      description: faker.lorem.sentences(2),
      status: faker.helpers.arrayElement(['todo', 'in_progress', 'done'] as const),
      priority: faker.helpers.arrayElement(['low', 'medium', 'high'] as const),
      position: i * 1000,
      createdById: adminUser.id,
      updatedById: adminUser.id,
    }))

    await db.insert(tasks).values(tasksData)
  }

  console.log(`✅ 种子数据生成完成：1 个组织, ${projectsData.length} 个项目及相关任务`)
}

seed().catch(console.error).finally(() => process.exit(0))
```

---

## ERD 生成 (Mermaid)

```
erDiagram
    Organization ||--o{ OrganizationMember : 拥有
    Organization ||--o{ Project : 属于
    User ||--o{ OrganizationMember : 加入
    User ||--o{ Task : "创建者"
    Project ||--o{ Task : 包含
    Task ||--o{ TaskAssignment : 拥有
    Task ||--o{ TaskLabel : 拥有
    Task ||--o{ Comment : 拥有
    Task ||--o{ Attachment : 拥有
    Label ||--o{ TaskLabel : "应用于"
    User ||--o{ TaskAssignment : 指派

    Organization {
        string id PK
        string name
        string slug
        string plan
    }

    Task {
        string id PK
        string project_id FK
        string title
        string status
        string priority
        timestamp due_date
        timestamp deleted_at
        int version
    }
```

从 Prisma 生成：
```bash
npx prisma-erd-generator
# 或者：npx @dbml/cli prisma2dbml -i schema.prisma | npx dbml-to-mermaid
```

---

## 常见陷阱

- **软删除缺失索引** — 在没有索引的情况下使用 `WHERE deleted_at IS NULL` 会导致全表扫描
- **缺失复合索引** — `WHERE org_id = ? AND status = ?` 需要复合索引
- **可变的代理键** — 永远不要使用 email 或 slug 作为主键 (PK)；请使用 UUID/CUID
- **非空且无默认值** — 向现有表添加 NOT NULL 列时需要提供默认值或迁移计划
- **缺少乐观锁** — 并发更新会相互覆盖；请添加 `version` 列
- **RLS 未经测试** — 务必使用非超级用户角色测试 RLS 策略

---

## 最佳实践

1. **随处使用时间戳** — 为每个表添加 `created_at` 和 `updated_at`
2. **对可审计数据使用软删除** — 使用 `deleted_at` 替代物理删除 (DELETE)
3. **为合规性保留审计日志** — 在受监管领域记录变更前后的 JSON 数据
4. **使用 UUIDs 或 CUIDs 作为主键** — 避免顺序整数导致的泄露
5. **为外键建立索引** — 每个外键 (FK) 列都应该有索引
6. **部分索引** — 对仅针对活跃数据的查询使用 `WHERE deleted_at IS NULL` 索引
7. **RLS 优于应用级过滤** — 由数据库强制执行租户隔离，而不仅仅依赖应用代码
