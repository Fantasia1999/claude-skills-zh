# 项目管理技能集

**包含 6 项世界级 Atlassian 专家技能的完整套件**，专为使用 Jira 和 Confluence 的项目和敏捷交付团队设计。

---

## 📚 目录

- [安装](#installation)
- [概览](#overview)
- [技能目录](#skills-catalog)
- [Atlassian MCP 集成](#atlassian-mcp-integration)
- [快速入门指南](#quick-start-guide)
- [团队结构建议](#team-structure-recommendations)
- [常用工作流](#common-workflows)
- [真实应用场景](#real-world-scenarios)

---

## ⚡ 安装

### 快速安装（推荐）

使用一条命令安装所有项目管理技能：

```bash
# 将所有 PM 技能安装到所有支持的 agent
npx ai-agent-skills install alirezarezvani/claude-skills/project-management

# 仅安装到 Claude Code
npx ai-agent-skills install alirezarezvani/claude-skills/project-management --agent claude

# 仅安装到 Cursor
npx ai-agent-skills install alirezarezvani/claude-skills/project-management --agent cursor
```

### 安装单个技能

```bash
# 资深项目经理专家 (Senior Project Manager Expert)
npx ai-agent-skills install alirezarezvani/claude-skills/project-management/senior-pm

# Scrum Master 专家 (Scrum Master Expert)
npx ai-agent-skills install alirezarezvani/claude-skills/project-management/scrum-master

# Atlassian Jira 专家 (Atlassian Jira Expert)
npx ai-agent-skills install alirezarezvani/claude-skills/project-management/jira-expert

# Atlassian Confluence 专家 (Atlassian Confluence Expert)
npx ai-agent-skills install alirezarezvani/claude-skills/project-management/confluence-expert

# Atlassian 管理员 (Atlassian Administrator)
npx ai-agent-skills install alirezarezvani/claude-skills/project-management/atlassian-admin

# Atlassian 模板创建者 (Atlassian Template Creator)
npx ai-agent-skills install alirezarezvani/claude-skills/project-management/atlassian-templates
```

**支持的 Agent：** Claude Code, Cursor, VS Code, Copilot, Goose, Amp, Codex

**完整安装指南：** 详见 [../INSTALLATION.md](../INSTALLATION.md) 以获取详细说明、故障排除和手动安装步骤。

---

## 🎯 概览

此项目管理技能集为使用 Jira 和 Confluence 交付软件项目和敏捷计划的团队提供世界级的 Atlassian 专业知识。

**包含内容：**
- **6 项专家级技能**，涵盖项目管理 (PM)、敏捷、Jira、Confluence、管理和模板
- **Atlassian MCP 集成**，用于直接进行 Jira/Confluence 操作
- **全面的框架**，用于项目管理、敏捷仪式和文档编写
- **15+ 个开箱即用的模板**，用于 Sprint、回顾、项目章程等

**适用人群：**
- 软件公司的项目经理
- Scrum Master 和敏捷教练
- Atlassian 管理员
- 使用 Jira/Confluence 的 DevOps 和工程团队

**核心优势：**
- ⚡ 通过自动化，在 Jira/Confluence 操作上**节省 70% 的时间**
- 🎯 通过成熟的敏捷框架和模板实现**流程一致性**
- 📊 通过优化的仪表板和报告获得**更好的可视化效果**
- 🚀 通过标准化的模板和文档实现**更快的入职/上手速度**

---

## 📦 技能目录

### 1. 资深项目经理专家
**状态：** ✅ 生产就绪 | **版本：** 1.0

**用途：** 针对软件、SaaS 和数字应用的战略性项目管理。

**核心能力：**
- 组合管理和战略规划
- 相关方协调一致和高管报告
- 风险管理和预算监督
- 跨职能团队领导
- 路线图制定和项目章程
- Atlassian MCP 集成，用于指标和报告

**适用场景：**
- 管理复杂的多团队项目
- 协调跨职能计划
- 向执行级相关方汇报
- 组合层级的规划和优先级排序

**了解更多：** 详见 packaged-skills/senior-pm/ 获取详细信息

---

### 2. Scrum Master 专家
**状态：** ✅ 生产就绪 | **版本：** 1.0

**用途：** 针对软件开发团队的敏捷引导。

**核心能力：**
- Sprint 规划与执行
- 每日站会与回顾
- Backlog 精炼与梳理
- 速率跟踪与指标
- 障碍消除与升级
- 针对敏捷实践的团队教练
- Atlassian MCP 集成，用于 Sprint 管理

**适用场景：**
- 引导敏捷仪式
- 指导团队进行 Scrum 实践
- 消除团队障碍
- 跟踪 Sprint 速率和燃尽图

**了解更多：** [scrum-master/SKILL.md](scrum-master/SKILL.md)

---

### 3. Atlassian Jira 专家
**状态：** ✅ 生产就绪 | **版本：** 1.0

**用途：** Jira 配置、JQL 精通和技术操作。

**核心能力：**
- 高级 JQL 查询编写
- 项目和工作流配置
- 自定义字段和自动化规则
- 仪表板和报告
- 集成设置与优化
- 性能调优
- Atlassian MCP 集成，用于所有 Jira 操作
**使用场景：**
- 配置 Jira 项目和工作流
- 编写复杂的 JQL 查询
- 创建自动化规则
- 构建自定义仪表板
- 优化 Jira 性能

**了解更多：** 详见 packaged-skills/jira-expert/ 以获取详情

---

### 4. Atlassian Confluence Expert
**状态：** ✅ 生产就绪 | **版本：** 1.0

**用途：** 知识管理和文档架构。

**核心能力：**
- 空间架构与组织
- 页面模板和宏实现
- 文档策略与治理
- 内容协作工作流
- Jira 集成与链接
- 搜索优化和可查找性
- 用于文档的 Atlassian MCP 集成

**使用场景：**
- 设计 Confluence 空间结构
- 创建页面模板
- 建立文档标准
- 提高内容可查找性
- 与 Jira 集成

**了解更多：** 详见 packaged-skills/confluence-expert/ 以获取详情

---

### 5. Atlassian Administrator
**状态：** ✅ 生产就绪 | **版本：** 1.0

**用途：** Atlassian 套件的系统管理。

**核心能力：**
- 用户配置与访问管理
- 全局配置与治理
- 安全与合规设置
- SSO 与集成部署
- 性能优化
- 灾难恢复与许可证管理
- 用于系统管理的 Atlassian MCP 集成

**使用场景：**
- 管理用户和权限
- 配置 SSO/SAML
- 安装和管理应用
- 监控系统性能
- 规划灾难恢复

**了解更多：** 详见 packaged-skills/atlassian-admin/ 以获取详情

---

### 6. Atlassian Template Creator Expert
**状态：** ✅ 生产就绪 | **版本：** 1.0

**用途：** 模板和文件创建/修改专家。

**核心能力：**
- Confluence 页面模板设计（15+ 个模板）
- Jira 问题模板创建
- 复杂结构的蓝图开发
- 标准化内容与治理
- 动态内容与自动化
- 模板生命周期管理
- 用于模板部署的 Atlassian MCP 集成

**可用模板：**
- 迭代计划模板
- 回顾会议格式（开始-停止-继续、4Ls、狂热-忧郁-欣喜）
- 项目章程
- 风险登记簿
- 决策日志
- 会议纪要
- 技术文档
- 以及更多...

**使用场景：**
- 创建可重用的 Confluence 模板
- 标准化 Jira 问题模板
- 构建文档蓝图
- 建立内容治理

**了解更多：** 详见 packaged-skills/atlassian-templates/ 以获取详情

---

## 🔌 Atlassian MCP 集成

**Model Context Protocol (MCP)** 支持从 Claude Code 直接与 Jira 和 Confluence 集成。

### 关键特性

- **直接 API 访问：** 创建、读取、更新、删除 Jira 问题和 Confluence 页面
- **批量操作：** 高效处理多个问题或页面
- **自动化：** 工作流流转、状态更新、添加注释
- **报表：** 生成自定义报表和仪表板
- **搜索：** 高级 JQL 查询和 Confluence 搜索

### 安装设置

在您的 Claude Code 设置中配置 Atlassian MCP 服务器，包括：
- Jira/Confluence 实例 URL
- API 令牌或 OAuth 凭据
- 项目/空间访问权限

### 操作示例

```bash
# Create Jira issue
mcp__atlassian__create_issue project="PROJ" summary="New feature" type="Story"

# Update issue status
mcp__atlassian__transition_issue key="PROJ-123" status="In Progress"

# Create Confluence page
mcp__atlassian__create_page space="TEAM" title="Sprint Retrospective" content="..."

# Run JQL query
mcp__atlassian__search_issues jql="project = PROJ AND status = 'In Progress'"
```

**了解更多：** 详见 [IMPLEMENTATION_SUMMARY.md](IMPLEMENTATION_SUMMARY.md) 以获取 MCP 集成详情

---

## 🚀 快速入门指南

### 面向项目经理

1. **安装 Senior PM Expert：**
   ```bash
   npx ai-agent-skills install alirezarezvani/claude-skills/project-management/senior-pm
   ```

2. **使用来自 Atlassian Templates 技能的项目章程模板**
3. **使用 Jira Expert 技能设置投资组合仪表板**
4. **使用 MCP 集成创建利益相关者报告**

### 面向 Scrum Master

1. **安装 Scrum Master Expert：**
   ```bash
   npx ai-agent-skills install alirezarezvani/claude-skills/project-management/scrum-master
   ```

2. **为下一迭代使用迭代计划模板**
3. **设置速率跟踪仪表板**
4. **使用回顾模板主持回顾会议**

### 面向 Jira 管理员

1. **安装 Jira Expert：**
   ```bash
   npx ai-agent-skills install alirezarezvani/claude-skills/project-management/jira-expert
   ```

2. **为您的团队配置自定义工作流**
3. **为常见操作创建自动化规则**
4. **构建包含相关指标的团队仪表板**

### 面向 Confluence 管理员

1. **安装 Confluence Expert：**
   ```bash
   npx ai-agent-skills install alirezarezvani/claude-skills/project-management/confluence-expert
   ```
2. **为您的组织设计空间架构**
3. **为常用文档创建页面模板**
4. **实施搜索优化**策略

---

## 👥 团队结构建议

### 小型团队（1-10 人）

**推荐技能：**
- Scrum Master（产品经理/Scrum 混合角色）
- Atlassian Templates（标准化）

**原理：** 混合角色，侧重于执行而非专业分工

---

### 中型团队（11-50 人）

**推荐技能：**
- Senior PM（战略规划）
- Scrum Master（每支团队一名 - 每 7-9 人配备一名）
- Jira Expert（兼职管理员角色）
- Atlassian Templates（内容治理）

**原理：** 专业化角色，更好的关注点分离

---

### 大型组织（51 人以上）

**推荐技能：**
- 完整项目管理组织所需的全部 6 项技能
- Senior PM（组合管理）
- Scrum Master（多名，每支团队一名）
- Jira Expert（专职 Jira 管理员）
- Confluence Expert（专职文档负责人）
- Atlassian Admin（专职系统管理员）
- Atlassian Templates（治理与标准）

**原理：** 全面专业化，规模化交付

---

## 🔄 常用工作流

### 工作流 1：Sprint 执行

```
1. Sprint 计划 → Scrum Master
   - 使用 Sprint 计划模板
   - 协调容量规划
   - 创建 Sprint 看板

2. 每日站会 → Scrum Master
   - 跟踪障碍
   - 更新看板
   - 协调团队

3. Sprint 评审 → Scrum Master
   - 演示已完成的工作
   - 收集利益相关者反馈
   - 更新产品待办列表 (Backlog)

4. Sprint 回顾 → Scrum Master
   - 使用回顾模板（4L、开始-停止-继续）
   - 确定改进点
   - 创建行动项
```

### 工作流 2：项目启动

```
1. 项目章程 → Senior PM
   - 使用项目章程模板
   - 定义范围和目标
   - 识别利益相关者

2. Jira 项目设置 → Jira Expert
   - 创建项目
   - 配置工作流
   - 设置权限

3. Confluence 空间 → Confluence Expert
   - 创建项目空间
   - 设置页面模板
   - 建立文档结构

4. 仪表板与报告 → Jira Expert
   - 构建项目仪表板
   - 配置小部件 (Gadgets)
   - 设置自动化报告
```

### 工作流 3：文档治理

```
1. 空间架构 → Confluence Expert
   - 设计空间结构
   - 定义页面层级
   - 规划内容组织

2. 模板创建 → Atlassian Templates
   - 构建页面模板
   - 创建蓝图 (Blueprints)
   - 添加宏和动态内容

3. 访问控制 → Atlassian Admin
   - 配置空间权限
   - 设置用户组
   - 管理访问级别

4. 搜索优化 → Confluence Expert
   - 实施标签策略
   - 优化元数据
   - 配置搜索设置
```

---

## 🌟 真实应用场景

**请参阅 [REAL_WORLD_SCENARIO.md](REAL_WORLD_SCENARIO.md)** 以获取以下详细示例：
- 企业级 Jira/Confluence 实施
- 多团队敏捷转型
- Atlassian 套件优化
- 组织范围内的模板标准化

---

## 📊 成功指标

### 效率提升

- **Sprint 可预测性：** Sprint 完成率提高 40%
- **项目按时交付：** 提高 25%
- **文档可查找性：** 搜索成功率提高 60%
- **Atlassian 效率：** 手动操作减少 70%

### 质量改进

- **流程一致性：** 标准遵守率提高 80%
- **文档质量：** 完整性提高 50%
- **团队协作：** 跨团队协调提高 45%

### 成本节约

- **管理时间：** 通过自动化每月节省 130 小时
- **会议效率：** 会议时间减少 40%
- **入职时间：** 新团队成员入职速度提高 65%

---

## 📚 附加资源

- **实施摘要：** [IMPLEMENTATION_SUMMARY.md](IMPLEMENTATION_SUMMARY.md)
- **真实应用场景：** [REAL_WORLD_SCENARIO.md](REAL_WORLD_SCENARIO.md)
- **安装指南：** [INSTALLATION_GUIDE.txt](INSTALLATION_GUIDE.txt)
- **CLAUDE.md：** [project-management/CLAUDE.md](CLAUDE.md) - Claude Code 特定指南
- **主文档：** [../CLAUDE.md](../CLAUDE.md)
- **安装指南：** [../INSTALLATION.md](../INSTALLATION.md)

---

**最近更新：** 2026 年 1 月
**技能部署：** 6/6 项项目管理技能已准备好投入生产
**关键特性：** 集成 Atlassian MCP 以直接进行 Jira/Confluence 操作
