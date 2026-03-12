# 工程技能集合 (Engineering Skills Collection)

包含 18 种针对您的技术栈（ReactJS, NextJS, NodeJS, Express, React Native, Swift, Kotlin, Flutter, Postgres, GraphQL, Go, Python）量身定制的工程角色技能全集。

## ⚡ 安装

### 快速安装（推荐）

使用一条命令安装所有工程技能：

```bash
# 将所有工程技能安装到所有支持的 agent
npx ai-agent-skills install alirezarezvani/claude-skills/engineering-team

# 仅安装到 Claude Code
npx ai-agent-skills install alirezarezvani/claude-skills/engineering-team --agent claude

# 仅安装到 Cursor
npx ai-agent-skills install alirezarezvani/claude-skills/engineering-team --agent cursor
```

### 安装单个技能

```bash
# 核心工程 (Core Engineering)
npx ai-agent-skills install alirezarezvani/claude-skills/engineering-team/senior-architect
npx ai-agent-skills install alirezarezvani/claude-skills/engineering-team/senior-frontend
npx ai-agent-skills install alirezarezvani/claude-skills/engineering-team/senior-backend
npx ai-agent-skills install alirezarezvani/claude-skills/engineering-team/senior-fullstack
npx ai-agent-skills install alirezarezvani/claude-skills/engineering-team/senior-qa
npx ai-agent-skills install alirezarezvani/claude-skills/engineering-team/senior-devops
npx ai-agent-skills install alirezarezvani/claude-skills/engineering-team/senior-secops
npx ai-agent-skills install alirezarezvani/claude-skills/engineering-team/code-reviewer
npx ai-agent-skills install alirezarezvani/claude-skills/engineering-team/senior-security

# 云与企业级 (Cloud & Enterprise)
npx ai-agent-skills install alirezarezvani/claude-skills/engineering-team/aws-solution-architect
npx ai-agent-skills install alirezarezvani/claude-skills/engineering-team/ms365-tenant-manager

# 开发工具 (Development Tools)
npx ai-agent-skills install alirezarezvani/claude-skills/engineering-team/tdd-guide
npx ai-agent-skills install alirezarezvani/claude-skills/engineering-team/tech-stack-evaluator

# AI/机器学习/数据 (AI/ML/Data)
npx ai-agent-skills install alirezarezvani/claude-skills/engineering-team/senior-data-scientist
npx ai-agent-skills install alirezarezvani/claude-skills/engineering-team/senior-data-engineer
npx ai-agent-skills install alirezarezvani/claude-skills/engineering-team/senior-ml-engineer
npx ai-agent-skills install alirezarezvani/claude-skills/engineering-team/senior-prompt-engineer
npx ai-agent-skills install alirezarezvani/claude-skills/engineering-team/senior-computer-vision
```

**支持的 Agent:** Claude Code, Cursor, VS Code, Copilot, Goose, Amp, Codex

**完整安装指南：** 请参阅 [../INSTALLATION.md](../INSTALLATION.md) 以获取详细说明、故障排除和手动安装方法。

---

## 📦 技能包

所有技能都遵循您的 fullstack-engineer 示例的精确结构：

```
skill-name/
├── SKILL.md                  # 主技能文档
├── references/               # 3 份详细参考指南
│   ├── [topic]_patterns.md
│   ├── [topic]_guide.md
│   └── [topic]_practices.md
└── scripts/                  # 3 个自动化脚本
    ├── [tool]_generator.py
    ├── [tool]_analyzer.py
    └── [tool]_scaffolder.py
```

## 🎯 技能概览

### 1. 高级软件架构师 (`senior-architect.zip`)

**用途：** 系统架构设计、技术栈决策、架构图绘制

**核心能力：**
- 架构图生成 (C4, 时序图, 组件图)
- 依赖分析与可视化
- 架构决策记录 (ADR) 创建
- 系统设计模式 (单体, 微服务, Serverless)
- 集成模式模板
- 技术栈决策框架

**脚本：**
- `architecture_diagram_generator.py` - 生成专业的架构图
- `project_architect.py` - 构建架构文档脚手架
- `dependency_analyzer.py` - 分析依赖并检测问题

**参考资料：**
- `architecture_patterns.md` - 全面的架构模式
- `system_design_workflows.md` - 逐步设计流程
- `tech_decision_guide.md` - 技术栈选择指南

**适用场景：**
- 设计新的系统架构
- 进行技术栈决策
- 创建技术文档
- 权衡架构利弊

---

### 2. 高级前端工程师 (`senior-frontend.zip`)

**用途：** 使用 React, Next.js, TypeScript 进行前端开发

**核心能力：**
- React 组件脚手架
- 包体积分析与优化
- 性能优化
- Next.js App Router 模式
- 状态管理 (Zustand, Context)
- UI/UX 最佳实践

**脚本：**
- `component_generator.py` - 生成 React 组件
- `bundle_analyzer.py` - 分析并优化包体积
- `frontend_scaffolder.py` - 构建前端项目脚手架

**参考资料：**
- `react_patterns.md` - React 最佳实践与模式
- `nextjs_optimization_guide.md` - Next.js 性能指南
- `frontend_best_practices.md` - 现代前端实践

**适用场景：**
- 构建 React/Next.js 应用程序
- 优化前端性能
- 实现 UI 组件
- 管理应用程序状态

---

### 3. 高级后端工程师 (`senior-backend.zip`)

**用途：** 使用 Node.js, Express, GraphQL, Go, Python 进行后端开发

**核心能力：**
- REST & GraphQL API 设计
- 数据库优化 (PostgreSQL)
- 身份验证/授权
- API 负载测试
- 微服务模式
- 错误处理策略

**脚本：**
- `api_scaffolder.py` - 生成 API 端点
- `database_migration_tool.py` - 数据库迁移管理
- `api_load_tester.py` - API 性能测试

**参考资料：**
- `api_design_patterns.md` - API 设计最佳实践
- `database_optimization_guide.md` - 数据库性能指南
- `backend_security_practices.md` - 安全实现

**适用场景：**
- 设计 API (REST/GraphQL)
- 优化数据库查询
- 实现身份验证
- 构建微服务

---

### 4. 高级全栈工程师 (`senior-fullstack.zip`)

**用途：** 端到端应用程序开发

**核心能力：**
- 完整项目脚手架
- 代码质量分析
- 全栈架构
- 前后端集成
- 测试策略
- 部署工作流

**脚本：**
- `fullstack_scaffolder.py` - 生成完整项目
- `project_scaffolder.py` - 项目结构创建
- `code_quality_analyzer.py` - 全面的代码分析

**参考资料：**
- `tech_stack_guide.md` - 完整技术栈参考
- `architecture_patterns.md` - 全栈架构模式
- `development_workflows.md` - 开发最佳实践

**适用场景：**
- 启动新的全栈项目
- 分析代码质量
- 实现完整功能
- 搭建开发环境

---

### 5. 高级 QA 测试工程师 (`senior-qa.zip`)

**用途：** 为 React/Next.js 应用程序提供质量保证和测试自动化

**技术栈重点：**
- Jest + React Testing Library (单元/集成测试)
- Playwright (E2E 测试)
- Istanbul/NYC (覆盖率分析)
- MSW (API 模拟)

**核心能力：**
- 带有辅助功能检查的组件测试生成
- 带有关键路径检测的覆盖率缺口分析
- 带有页面对象模型 (Page Object Model) 的 E2E 测试脚手架
- 测试金字塔实现 (70/20/10 比例)
- CI/CD 集成模式

**脚本：**
- `test_suite_generator.py` - 扫描 React 组件，生成带有辅助功能断言的 Jest + RTL 测试
- `coverage_analyzer.py` - 解析 Istanbul/LCOV 报告，识别未测试的关键路径，生成 HTML 报告
- `e2e_test_scaffolder.py` - 扫描 Next.js 路由，生成带有页面对象模型类的 Playwright 测试

**参考资料：**
- `testing_strategies.md` - 测试金字塔、覆盖率目标、CI/CD 集成模式
- `test_automation_patterns.md` - 页面对象模型、fixtures、模拟策略、异步测试
- `qa_best_practices.md` - 测试命名、隔离、不稳定测试处理、调试策略

**适用场景：**
- 搭建 React/Next.js 测试基础设施
- 使用 RTL 生成组件测试套件
- 分析关键路径中的覆盖率缺口
- 为 Next.js 路由构建 Playwright E2E 测试脚手架

---

### 6. 高级 DevOps 工程师 (`senior-devops.zip`)

**用途：** CI/CD、基础设施自动化、部署

**核心能力：**
- CI/CD 流水线设置 (GitHub Actions, CircleCI)
- 基础设施即代码 (Terraform)
- Docker 容器化
- Kubernetes 编排
- 部署自动化
- 监控设置

**脚本：**
- `pipeline_generator.py` - 生成 CI/CD 流水线
- `terraform_scaffolder.py` - 创建 IaC 模板
- `deployment_manager.py` - 管理部署

**参考资料：**
- `cicd_pipeline_guide.md` - 流水线设置与最佳实践
- `infrastructure_as_code.md` - IaC 模式与示例
- `deployment_strategies.md` - 蓝绿部署、金丝雀部署

**适用场景：**
- 设置 CI/CD 流水线
- 自动化部署
- 管理基础设施
- 应用程序容器化

---

### 7. 高级 SecOps 工程师 (`senior-secops.zip`)

**用途：** 安全运营与合规

**核心能力：**
- 安全扫描自动化
- 漏洞评估
- 合规性检查 (GDPR, SOC2)
- 安全审计自动化
- 事件响应
- 安全指标

**脚本：**
- `security_scanner.py` - 扫描漏洞
- `vulnerability_assessor.py` - 评估安全风险
- `compliance_checker.py` - 检查合规状态

**参考资料：**
- `security_standards.md` - OWASP Top 10，安全标准
- `vulnerability_management_guide.md` - 漏洞处理
- `compliance_requirements.md` - 合规框架

**适用场景：**
- 实施安全控制
- 进行安全审计
- 管理漏洞
- 确保合规

---

### 8. 代码审查员 (`code-reviewer.zip`)

**用途：** 代码审查自动化与质量检查

**核心能力：**
- 自动化 PR 分析
- 代码质量指标
- 安全扫描
- 最佳实践检查
- 审查清单生成
- 反模式检测

**脚本：**
- `pr_analyzer.py` - 分析拉取请求 (PR)
- `code_quality_checker.py` - 检查代码质量
- `review_report_generator.py` - 生成审查报告

**参考资料：**
- `code_review_checklist.md` - 全面的审查清单
- `coding_standards.md` - 特定语言的标准
- `common_antipatterns.md` - 需要避免的事项

**适用场景：**
- 审查拉取请求
- 确保代码质量
- 识别问题
- 提供反馈

---

### 9. 高级安全工程师 (`senior-security.zip`)

**用途：** 安全架构与渗透测试

**核心能力：**
- 威胁建模
- 安全架构设计
- 渗透测试自动化
- 密码学实现
- 安全审计
- 零信任架构

**脚本：**
- `threat_modeler.py` - 创建威胁模型
- `security_auditor.py` - 执行安全审计
- `pentest_automator.py` - 自动化渗透测试

**参考资料：**
- `security_architecture_patterns.md` - 安全设计模式
- `penetration_testing_guide.md` - 渗透测试方法论
- `cryptography_implementation.md` - 密码学最佳实践

**适用场景：**
- 设计安全架构
- 进行渗透测试
- 实现密码学
- 执行安全审计

---

## 🚀 快速入门指南

### 安装

1. 从上述文件中**下载您需要的技能**
2. **解压** zip 文件
3. **安装依赖**（如果需要）：
   ```bash
   # 针对 Python 脚本
   pip install -r requirements.txt
   
   # 针对 Node.js 工具
   npm install
   ```

### 使用技能

每个技能都遵循相同的模式：

```bash
# 1. 阅读 SKILL.md 文件
cat SKILL.md

# 2. 检查参考文档
ls references/

# 3. 运行脚本
python scripts/[script-name].py --help

# 示例：生成架构图
cd senior-architect
python scripts/architecture_diagram_generator.py --type c4 --output ./docs
```

### 技能选择指南

**正在启动新项目？**
→ 使用 `senior-fullstack` 或 `senior-architect`

**正在开发前端功能？**
→ 使用 `senior-frontend`

**正在设计 API？**
→ 使用 `senior-backend`

**正在设置 CI/CD？**
→ 使用 `senior-devops`

**有安全顾虑？**
→ 使用 `senior-secops` 或 `senior-security`

**进行代码审查？**
→ 使用 `code-reviewer`

**制定测试策略？**
→ 使用 `senior-qa`

---

## 📚 常用工作流

### 工作流 1：启动新项目

```bash
# 第 1 步：设计架构
cd senior-architect
python scripts/project_architect.py my-app --pattern microservices

# 第 2 步：构建项目脚手架
cd ../senior-fullstack
python scripts/project_scaffolder.py my-app --type nextjs-graphql

# 第 3 步：设置 CI/CD
cd ../senior-devops
python scripts/pipeline_generator.py my-app --platform github
```

### 工作流 2：代码审查流程

```bash
# 第 1 步：分析 PR
cd code-reviewer
python scripts/pr_analyzer.py ../my-app

# 第 2 步：检查质量
python scripts/code_quality_checker.py ../my-app

# 第 3 步：生成报告
python scripts/review_report_generator.py ../my-app --output review.md
```

### 工作流 3：安全审计

```bash
# 第 1 步：扫描漏洞
cd senior-secops
python scripts/security_scanner.py ../my-app

# 第 2 步：评估风险
python scripts/vulnerability_assessor.py ../my-app

# 第 3 步：检查合规
python scripts/compliance_checker.py ../my-app --standard soc2
```

---

## 🛠 技术栈支持

所有技能都针对您的技术栈进行了优化：

**前端：**
- React 18+
- Next.js 14+ (App Router)
- TypeScript
- Tailwind CSS
- React Native
- Flutter

**后端：**
- Node.js 20+
- Express 4+
- GraphQL (Apollo Server)
- Go (Gin/Echo)
- Python (FastAPI)

**数据库：**
- PostgreSQL 16+
- Prisma ORM
- NeonDB
- Supabase

**移动端：**
- Swift (iOS)
- Kotlin (Android)
- React Native
- Flutter

**DevOps：**
- Docker
- Kubernetes
- Terraform
- GitHub Actions
- CircleCI
- AWS/GCP/Azure

**工具：**
- Git (GitHub/GitLab/Bitbucket)
- Jira
- Confluence
- Figma
- Miro

---

## 📖 最佳实践

### 使用脚本

1. **务必先阅读帮助**：`python script.py --help`
2. **在开发环境中测试**：先在示例项目上运行
3. **审查输出**：在使用前检查生成的文件
4. **根据需要进行定制**：脚本只是起点

### 使用参考资料

1. **从模式开始**：先阅读模式指南
2. **遵循工作流**：使用逐步工作流
3. **根据上下文调整**：针对您的需求调整建议
4. **记录决策**：跟踪哪些方法奏效

### 技能组合

技能组合使用效果最佳：
- **架构师** + **全栈**：先设计后构建
- **DevOps** + **SecOps**：安全部署
- **后端** + **QA**：构建并测试 API
- **前端** + **代码审查员**：构建高质量 UI

---

## 🔄 迭代与更新

这些技能旨在不断进化：

1. 在真实项目上**使用技能**
2. **记录需要改进的地方**
3. **更新脚本**和参考资料
4. 与团队**分享心得**

---

## 📝 定制

每个技能都可以定制：

### 更新脚本

编辑 Python 脚本以添加：
- 公司特定的规范
- 自定义模板
- 额外的检查
- 与您的工具集成

### 更新参考资料

编辑 markdown 文件以添加：
- 您的模式和实践
- 团队标准
- 项目示例
- 经验教训

---

## 🎯 总结

您现在拥有 **9 项全面的工程技能**，完美匹配您的技术栈：

1. ✅ **高级架构师 (Senior Architect)** - 系统设计与架构
2. ✅ **高级前端 (Senior Frontend)** - React/Next.js 开发
3. ✅ **高级后端 (Senior Backend)** - API 与后端开发
4. ✅ **高级全栈 (Senior Fullstack)** - 端到端开发
5. ✅ **高级 QA (Senior QA)** - 测试与质量保证
6. ✅ **高级 DevOps (Senior DevOps)** - CI/CD 与基础设施
7. ✅ **高级 SecOps (Senior SecOps)** - 安全运营
8. ✅ **代码审查员 (Code Reviewer)** - 代码审查自动化
9. ✅ **高级安全 (Senior Security)** - 安全架构

每项技能都包含：
- 带有快速入门指南的**全面 SKILL.md**
- **3 份参考指南**，包含模式和最佳实践
- **3 个自动化脚本**，用于处理常见任务

---

## 🚀 后续步骤

1. **下载**您最需要的技能
2. **解压**并探索结构
3. **阅读**每项技能的 SKILL.md
4. **运行**示例脚本以了解其功能
5. 针对您的特定需求进行**定制**
6. **集成**到您的开发工作流中

---

## 💡 提示

- **从小处着手**：从 2-3 个核心技能开始
- **测试脚本**：先在示例项目上运行
- **阅读参考资料**：它们包含宝贵的模式
- **迭代**：根据使用情况更新技能
- **分享**：作为团队知识库使用

---

**祝工程开发顺利！🎉**
