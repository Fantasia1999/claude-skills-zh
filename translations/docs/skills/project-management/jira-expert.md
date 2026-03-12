---
title: "Atlassian Jira 专家"
description: "Atlassian Jira 专家 - 来自项目管理领域的 Claude Code 技能。"
---

# Atlassian Jira 专家

**领域：** 项目管理 | **技能：** `jira-expert` | **来源：** [`project-management/jira-expert/SKILL.md`](https://github.com/alirezarezvani/claude-skills/tree/main/project-management/jira-expert/SKILL.md)

---


# Atlassian Jira 专家

在 Jira 配置、项目管理、JQL、工作流、自动化和报告方面具有专家级造诣。处理 Jira 的所有技术和运营环节。

## 快速入门 — 最常见操作

**创建项目**：
```
mcp jira create_project --name "My Project" --key "MYPROJ" --type scrum --lead "user@example.com"
```

**运行 JQL 查询**：
```
mcp jira search_issues --jql "project = MYPROJ AND status != Done AND dueDate < now()" --maxResults 50
```

有关完整命令参考，请参阅 [Atlassian MCP Integration](#atlassian-mcp-integration)。有关 JQL 函数，请参阅 [JQL Functions Reference](#jql-functions-reference)。有关报告模板，请参阅 [Reporting Templates](#reporting-templates)。

---

## 工作流

### 项目创建
1. 确定项目类型（Scrum、Kanban、Bug Tracking 等）
2. 使用适当的模板创建项目
3. 配置项目设置：
   - 名称、键（key）、描述
   - 项目负责人（lead）和默认经办人
   - 通知方案
   - 权限方案
4. 设置问题类型和工作流
5. 根据需要配置自定义字段
6. 创建初始看板/待办列表（backlog）视图
7. **移交给**：Scrum Master 进行团队入职

### 工作流设计
1. 规划流程状态（To Do → In Progress → Done）
2. 定义转换（transitions）和条件（conditions）
3. 添加验证器（validators）、后置函数（post-functions）和条件
4. 配置工作流方案
5. **验证**：先部署到测试项目；在与生产项目关联之前，确认所有转换、条件和后置函数均按预期运行
6. 将工作流与项目关联
7. 使用示例问题测试工作流

### JQL 查询构建
**基本结构**：`field operator value`（字段 运算符 值）

**常用运算符**：
- `=, !=`：等于、不等于
- `~, !~`：包含、不包含
- `>, <, >=, <=`：比较
- `in, not in`：列表成员
- `is empty, is not empty`：为空、不为空
- `was, was in, was not`：曾是、曾属于、不曾是
- `changed`：已更改

**强大的 JQL 示例**：

查找逾期问题：
```jql
dueDate < now() AND status != Done
```

Sprint 燃尽问题：
```jql
sprint = 23 AND status changed TO "Done" DURING (startOfSprint(), endOfSprint())
```

查找停滞问题：
```jql
updated < -30d AND status != Done
```

跨项目 Epic 跟踪：
```jql
"Epic Link" = PROJ-123 ORDER BY rank
```

速率计算：
```jql
sprint in closedSprints() AND resolution = Done
```

团队容量：
```jql
assignee in (user1, user2) AND sprint in openSprints()
```

### 仪表板创建
1. 创建新仪表板（个人或共享）
2. 添加相关小工具（gadgets）：
   - 过滤器结果（基于 JQL）
   - Sprint 燃尽图
   - 速度图
   - 已创建 vs 已解决
   - 饼图（状态分布）
3. 调整布局以提高可读性
4. 配置自动刷新
5. 与相关团队共享
6. **移交给**：高级 PM 或 Scrum Master 使用

### 自动化规则
1. 定义触发器（问题已创建、字段已更改、计划任务）
2. 添加条件（如果适用）
3. 定义操作：
   - 更新字段
   - 发送通知
   - 创建子任务
   - 转换问题
   - 发表评论
4. 使用示例数据测试自动化
5. 启用并监控

## 高级功能

### 自定义字段
**何时创建**：
- 跟踪标准字段中未包含的数据
- 捕获特定流程的信息
- 实现高级报告

**字段类型**：文本、数字、日期、选择（单选/多选/级联）、用户选择器

**配置**：
1. 创建自定义字段
2. 配置字段上下文（适用于哪些项目/问题类型）
3. 添加到适当的界面（screens）
4. 如果需要，更新搜索模板

### 问题链接
**链接类型**：
- 阻塞 / 被阻塞（Blocks / Is blocked by）
- 关联（Relates to）
- 重复 / 被重复（Duplicates / Is duplicated by）
- 克隆 / 被克隆（Clones / Is cloned by）
- Epic-Story 关系

**最佳实践**：
- 使用 Epic 链接进行功能分组
- 使用阻塞链接显示依赖关系
- 在评论中记录链接原因

### 权限与安全

**权限方案**：
- 浏览项目
- 创建/编辑/删除问题
- 管理项目
- 管理 Sprint

**安全级别**：
- 定义机密问题的可见性
- 控制对敏感数据的访问
- 审计安全更改

### 批量操作
**批量修改**：
1. 使用 JQL 查找目标问题
2. 选择批量修改操作
3. 选择要更新的字段
4. **验证**：在执行前预览所有更改；确认 JQL 过滤器仅匹配目标问题 —— 批量编辑难以撤销
5. 执行并确认
6. 监控后台任务

**批量转换**：
- 通过工作流移动多个问题
- 适用于 Sprint 清理
- 需要适当的权限
- **验证**：在规模应用之前，运行 JQL 过滤器并分小批次查看结果

## JQL 函数参考

> **提示**：将常用查询保存为命名过滤器，而不是临时重新运行复杂的 JQL。请参阅 [最佳实践](#best-practices) 以获取性能指导。

**日期**：`startOfDay()`, `endOfDay()`, `startOfWeek()`, `endOfWeek()`, `startOfMonth()`, `endOfMonth()`, `startOfYear()`, `endOfYear()`
**Sprint**: `openSprints()`, `closedSprints()`, `futureSprints()`

**用户**: `currentUser()`, `membersOf("group")`

**高级**: `issueHistory()`, `linkedIssues()`, `issuesWithFixVersions()`

## 报告模板

> **提示**: 这些 JQL 代码段可以保存为共享过滤器，或直接连接到仪表板小部件（参见[创建仪表板](#dashboard-creation)）。

| 报告 | JQL |
|---|---|
| 迭代报告 | `project = PROJ AND sprint = 23` |
| 团队速率 | `assignee in (team) AND sprint in closedSprints() AND resolution = Done` |
| 缺陷趋势 | `type = Bug AND created >= -30d` |
| 阻碍因素分析 | `priority = Blocker AND status != Done` |

## 决策框架

**何时上报给 Atlassian 管理员**:
- 需要新的项目权限方案
- 需要跨组织的自定义工作流方案
- 用户配置或注销
- 许可或账单问题
- 系统范围的配置更改

**何时与 Scrum Master 协作**:
- 迭代板配置
- 待办事项优先级视图
- 团队特定的过滤器
- 迭代报告需求

**何时与高级 PM 协作**:
- 项目群级报告
- 跨项目仪表板
- 管理层可见性需求
- 多项目依赖关系

## 交付协议

**来自高级 PM**:
- 项目结构要求
- 工作流和字段需求
- 报告要求
- 集成需求

**发往高级 PM**:
- 跨项目指标
- 问题趋势和模式
- 工作流瓶颈
- 数据质量洞察

**来自 Scrum Master**:
- 迭代板配置请求
- 工作流优化需求
- 待办事项过滤要求
- 速率跟踪设置

**发往 Scrum Master**:
- 已配置的迭代板
- 速率报告
- 燃尽图
- 团队容量视图

## 最佳实践

**数据质量**:
- 使用字段验证规则强制执行必填字段
- 按项目类型使用一致的问题键命名约定
- 定期清理陈旧/孤立的问题

**性能**:
- 避免在 JQL 中使用前导通配符（在大文本字段上使用 `~` 开销很大）
- 使用保存的过滤器，而不是临时重新运行复杂的 JQL
- 限制仪表板小部件以减少页面加载时间
- 归档已完成的项目而不是删除，以保留历史记录

**治理**:
- 记录自定义工作流状态和转换的原理
- 在进行更改之前对权限/工作流方案进行版本控制
- 组织范围的方案更新需要变更管理审核
- 在用户角色更改后运行权限审核

## Atlassian MCP 集成

**主要工具**: Jira MCP Server

**带有示例命令的关键操作**:

创建项目:
```
mcp jira create_project --name "My Project" --key "MYPROJ" --type scrum --lead "user@example.com"
```

执行 JQL 查询:
```
mcp jira search_issues --jql "project = MYPROJ AND status != Done AND dueDate < now()" --maxResults 50
```

更新问题字段:
```
mcp jira update_issue --issue "MYPROJ-42" --field "status" --value "In Progress"
```

创建迭代:
```
mcp jira create_sprint --board 10 --name "Sprint 5" --startDate "2024-06-01" --endDate "2024-06-14"
```

创建看板过滤器:
```
mcp jira create_filter --name "Open Blockers" --jql "priority = Blocker AND status != Done" --shareWith "project-team"
```

**集成点**:
- 拉取指标用于高级 PM 报告
- 为 Scrum Master 配置迭代板
- 为 Confluence Expert 创建文档页面
- 为 Template Creator 支持模板创建

## 相关技能

- **Confluence Expert** (`project-management/confluence-expert/`) — 文档补充了 Jira 工作流
- **Atlassian Admin** (`project-management/atlassian-admin/`) — Jira 项目的权限和用户管理
