---
title: "Senior Fullstack"
description: "Senior Fullstack - 来自工程（核心）领域的 Claude Code 技能。"
---

# Senior Fullstack

**领域：** 工程（核心） | **技能：** `senior-fullstack` | **来源：** [`engineering-team/senior-fullstack/SKILL.md`](https://github.com/alirezarezvani/claude-skills/tree/main/engineering-team/senior-fullstack/SKILL.md)

---


# Senior Fullstack

具备项目脚手架和代码质量分析工具的全栈开发技能。

---

## 目录

- [触发词](#trigger-phrases)
- [工具](#tools)
- [工作流](#workflows)
- [参考指南](#reference-guides)

---

## 触发词

当听到以下内容时使用此技能：
- "scaffold a new project" (构建新项目)
- "create a Next.js app" (创建 Next.js 应用)
- "set up FastAPI with React" (使用 React 设置 FastAPI)
- "analyze code quality" (分析代码质量)
- "check for security issues in codebase" (检查代码库安全问题)
- "what stack should I use" (我该使用什么技术栈)
- "set up a fullstack project" (设置全栈项目)
- "generate project boilerplate" (生成项目样板代码)

---

## 工具

### 项目脚手架 (Project Scaffolder)

生成带有样板代码的全栈项目结构。

**支持的模板：**
- `nextjs` - 带有 App Router、TypeScript、Tailwind CSS 的 Next.js 14+
- `fastapi-react` - FastAPI 后端 + React 前端 + PostgreSQL
- `mern` - 使用 TypeScript 的 MongoDB, Express, React, Node.js
- `django-react` - Django REST Framework + React 前端

**用法：**

```bash
# 列出所有可用模板
python scripts/project_scaffolder.py --list-templates

# 创建 Next.js 项目
python scripts/project_scaffolder.py nextjs my-app

# 创建 FastAPI + React 项目
python scripts/project_scaffolder.py fastapi-react my-api

# 创建 MERN 栈项目
python scripts/project_scaffolder.py mern my-project

# 创建 Django + React 项目
python scripts/project_scaffolder.py django-react my-app

# 指定输出目录
python scripts/project_scaffolder.py nextjs my-app --output ./projects

# JSON 格式输出
python scripts/project_scaffolder.py nextjs my-app --json
```

**参数：**

| 参数 | 描述 |
|-----------|-------------|
| `template` | 模板名称 (nextjs, fastapi-react, mern, django-react) |
| `project_name` | 新项目目录的名称 |
| `--output, -o` | 输出目录（默认为当前目录） |
| `--list-templates, -l` | 列出所有可用模板 |
| `--json` | 以 JSON 格式输出 |

**输出内容包括：**
- 包含所有必要文件的项目结构
- 包配置 (package.json, requirements.txt)
- TypeScript 配置
- Docker 和 docker-compose 设置
- 环境文件模板
- 运行项目的后续步骤

---

### 代码质量分析器 (Code Quality Analyzer)

分析全栈代码库的质量问题。

**分析类别：**
- 安全漏洞（硬编码密钥、注入风险）
- 代码复杂度指标（循环复杂度、嵌套深度）
- 依赖项健康状况（过时包、已知 CVE）
- 测试覆盖率估算
- 文档质量

**用法：**

```bash
# 分析当前目录
python scripts/code_quality_analyzer.py .

# 分析特定项目
python scripts/code_quality_analyzer.py /path/to/project

# 详细输出发现的问题
python scripts/code_quality_analyzer.py . --verbose

# JSON 格式输出
python scripts/code_quality_analyzer.py . --json

# 将报告保存到文件
python scripts/code_quality_analyzer.py . --output report.json
```

**参数：**

| 参数 | 描述 |
|-----------|-------------|
| `project_path` | 项目目录路径（默认为当前目录） |
| `--verbose, -v` | 显示详细发现 |
| `--json` | 以 JSON 格式输出 |
| `--output, -o` | 将报告写入文件 |

**输出内容包括：**
- 总体评分 (0-100) 及字母等级
- 按严重程度（严重、高、中、低）分类的安全问题
- 高复杂度文件
- 带有 CVE 引用的漏洞依赖项
- 测试覆盖率估算
- 文档完整性
- 优先级排序的建议

**输出示例：**

```
============================================================
CODE QUALITY ANALYSIS REPORT (代码质量分析报告)
============================================================

Overall Score: 75/100 (Grade: C)
Files Analyzed: 45
Total Lines: 12,500

--- SECURITY (安全) ---
  Critical (严重): 1
  High (高): 2
  Medium (中): 5

--- COMPLEXITY (复杂度) ---
  Average Complexity (平均复杂度): 8.5
  High Complexity Files (高复杂度文件): 3

--- RECOMMENDATIONS (建议) ---
1. [P0] SECURITY
   Issue: Potential hardcoded secret detected (检测到潜在的硬编码密钥)
   Action: Remove or secure sensitive data at line 42 (在第 42 行删除或加密敏感数据)
```

---

## 工作流

### 工作流 1：启动新项目

1. 根据需求选择合适的技术栈（参见技术栈决策矩阵）
2. 构建项目结构脚手架
3. 验证脚手架：确认 `package.json`（或 `requirements.txt`）存在
4. 运行初始质量检查——在继续之前解决所有 P0 级问题
5. 设置开发环境

```bash
# 1. 构建项目脚手架
python scripts/project_scaffolder.py nextjs my-saas-app

# 2. 验证脚手架是否成功
ls my-saas-app/package.json

# 3. 进入目录并安装
cd my-saas-app
npm install

# 4. 配置环境
cp .env.example .env.local

# 5. 运行质量检查
python ../scripts/code_quality_analyzer.py .

# 6. 开始开发
npm run dev
```

### 工作流 2：审计现有代码库

1. 运行代码质量分析
2. 审查安全发现——立即修复所有 P0（严重）问题
3. 重新运行分析器以确认 P0 问题已解决
4. 为 P1/P2 问题创建票据/任务

```bash
# 1. 全面分析
python scripts/code_quality_analyzer.py /path/to/project --verbose

# 2. 生成详细报告
python scripts/code_quality_analyzer.py /path/to/project --json --output audit.json

# 3. 修复 P0 问题后，重新运行验证
python scripts/code_quality_analyzer.py /path/to/project --verbose
```

### 工作流 3：技术栈选择

使用技术栈指南评估选项：

1. **需要 SEO？** → 带有 SSR 的 Next.js
2. **重 API 的后端？** → 独立的 FastAPI 或 NestJS
3. **实时功能？** → 添加 WebSocket 层
4. **团队专业知识** → 将技术栈与团队技能匹配

详见 `references/tech_stack_guide.md` 进行详细对比。

---

## 参考指南

### 架构模式 (`references/architecture_patterns.md`)

- 前端组件架构（原子设计 Atomic Design、容器/展示组件 Container/Presentational）
- 后端模式（整洁架构 Clean Architecture、仓库模式 Repository Pattern）
- API 设计（REST 规范、GraphQL Schema 设计）
- 数据库模式（连接池、事务、只读副本）
- 缓存策略 (Cache-aside, HTTP 缓存头)
- 身份验证架构 (JWT + 刷新令牌, 会话/Sessions)

### 开发工作流 (`references/development_workflows.md`)

- 本地开发设置 (Docker Compose, 环境配置)
- Git 工作流 (Trunk-based, 规范提交 Conventional Commits)
- CI/CD 流水线 (GitHub Actions 示例)
- 测试策略（单元测试、集成测试、E2E 测试）
- 代码审查流程（PR 模板、检查清单）
- 部署策略（蓝绿部署、金丝雀发布、特性标志 Feature Flags）
- 监控与可观测性（日志、指标、健康检查）

### 技术栈指南 (`references/tech_stack_guide.md`)

- 前端框架对比 (Next.js, React+Vite, Vue)
- 后端框架 (Express, Fastify, NestJS, FastAPI, Django)
- 数据库选择 (PostgreSQL, MongoDB, Redis)
- ORM (Prisma, Drizzle, SQLAlchemy)
- 身份验证方案 (Auth.js, Clerk, 自定义 JWT)
- 部署平台 (Vercel, Railway, AWS)
- 按用例推荐技术栈 (MVP, SaaS, 企业级)

---

## 快速参考

### 技术栈决策矩阵

| 需求 | 推荐方案 |
|-------------|---------------|
| SEO 至关重要的网站 | 带有 SSR 的 Next.js |
| 内部仪表盘 | React + Vite |
| API 优先的后端 | FastAPI 或 Fastify |
| 企业级规模 | NestJS + PostgreSQL |
| 快速原型开发 | Next.js API 路由 |
| 文档密集型数据 | MongoDB |
| 复杂查询 | PostgreSQL |

### 常见问题

| 问题 | 解决方案 |
|-------|----------|
| N+1 查询 | 使用 DataLoader 或预加载 (eager loading) |
| 构建缓慢 | 检查包体积，使用延迟加载 (lazy load) |
| 认证复杂性 | 使用 Auth.js 或 Clerk |
| 类型错误 | 在 tsconfig 中开启严格模式 (strict mode) |
| CORS 问题 | 正确配置中间件 |
