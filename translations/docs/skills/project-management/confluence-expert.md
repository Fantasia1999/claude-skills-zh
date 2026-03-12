---
title: "Atlassian Confluence 专家"
description: "Atlassian Confluence 专家 - 来自项目管理领域的 Claude Code 技能。"
---

# Atlassian Confluence 专家

**领域：** 项目管理 | **技能：** `confluence-expert` | **来源：** [`project-management/confluence-expert/SKILL.md`](https://github.com/alirezarezvani/claude-skills/tree/main/project-management/confluence-expert/SKILL.md)

---


# Atlassian Confluence 专家

在 Confluence 空间管理、文档架构、内容创建、宏、模板和协作知识管理方面拥有大师级专业知识。

## Atlassian MCP 集成

**主要工具**：Confluence MCP Server

**关键操作**：

```
// 创建新空间
create_space({ key: "TEAM", name: "工程团队", description: "工程团队知识库" })

// 在父级下创建页面
create_page({ spaceKey: "TEAM", title: "Sprint 42 笔记", parentId: "123456", body: "<p>存储格式为 HTML 的会议记录</p>" })

// 更新现有页面（版本必须递增）
update_page({ pageId: "789012", version: 4, body: "<p>更新后的内容</p>" })

// 删除页面
delete_page({ pageId: "789012" })

// 使用 CQL 搜索
search({ cql: 'space = "TEAM" AND label = "meeting-notes" ORDER BY lastModified DESC' })

// 获取子页面以进行层级检查
get_children({ pageId: "123456" })

// 为页面添加标签
add_label({ pageId: "789012", label: "archived" })
```

**集成点**：
- 为 Senior PM 项目创建文档
- 使用仪式模板支持 Scrum Master
- 为 Jira Expert 链接 Jira 问题
- 为 Template Creator 提供模板

> **另请参阅**：`MACROS.md` 获取宏语法参考，`TEMPLATES.md` 获取完整模板库，`PERMISSIONS.md` 获取权限方案详情。

## 工作流

### 空间创建
1. 确定空间类型（团队、项目、知识库、个人）
2. 创建具有清晰名称和描述的空间
3. 设置带有概览的空间主页
4. 配置空间权限：
   - 查看、编辑、创建、删除
   - 管理员权限
5. 创建初始页面树结构
6. 添加用于导航的空间快捷方式
7. **验证**：导航至空间 URL 并确认主页加载；检查非管理员测试用户是否看到正确的权限级别
8. **移交给**：团队进行内容填充

### 页面架构
**最佳实践**：
- 使用页面层级（父子关系）
- 导航深度最大为 3 层
- 统一的命名规范
- 为会议记录标注日期

**推荐结构**：
```
空间主页
├── 概览与入门
├── 团队信息
│   ├── 团队成员与角色
│   ├── 沟通渠道
│   └── 工作协议
├── 项目
│   ├── 项目 A
│   │   ├── 概览
│   │   ├── 需求
│   │   └── 会议记录
│   └── 项目 B
├── 流程与工作流
├── 会议记录 (归档)
└── 资源与参考
```

### 模板创建
1. 识别可重复的内容模式
2. 创建带有结构和占位符的页面
3. 在占位符中添加指令
4. 使用适当的宏进行格式化
5. 保存为模板
6. 在空间内共享或设为全局
7. **验证**：从模板创建一个测试页面，并在与团队共享前确认所有占位符都能正确渲染
8. **使用**：参考高级模板模式

### 文档策略
1. **评估** 当前文档状态
2. **定义** 文档目标和受众
3. **组织** 内容分类和结构
4. **创建** 模板和指南
5. **迁移** 现有文档
6. **培训** 团队掌握最佳实践
7. **监控** 使用情况和采纳率
8. **汇报给**：Senior PM 文档健康状况

### 知识库管理
**文章类型**：
- 操作指南
- 故障排除文档
- 常见问题 (FAQs)
- 参考文档
- 流程文档

**质量标准**：
- 清晰的标题和描述
- 使用标题构建结构
- 更新日期可见
- 明确所有者
- 每季度复审

## 常用宏

> 带有所有参数的完整宏参考：请参阅 `MACROS.md`。

### 内容宏
**信息 (Info), 笔记 (Note), 警告 (Warning), 提示 (Tip)**：
```
{info}
此处为重要信息
{info}
```

**展开 (Expand)**：
```
{expand:title=点击展开}
此处为隐藏内容
{expand}
```

**目录 (Table of Contents)**：
```
{toc:maxLevel=3}
```

**摘录 (Excerpt) & 摘录包含 (Excerpt Include)**：
```
{excerpt}
可重用的内容
{excerpt}

{excerpt-include:页面名称}
```

### 动态内容
**Jira 问题**：
```
{jira:JQL=project = PROJ AND status = "In Progress"}
```

**Jira 图表**：
```
{jirachart:type=pie|jql=project = PROJ|statType=statuses}
```

**最近更新**：
```
{recently-updated:spaces=@all|max=10}
```

**按标签排列的内容**：
```
{contentbylabel:label=meeting-notes|maxResults=20}
```

### 协作宏
**状态 (Status)**：
```
{status:colour=Green|title=已批准}
```

**任务列表**：
```
{tasks}
- [ ] 任务 1
- [x] 任务 2 已完成
{tasks}
```

**用户提到**：
@username

**日期**：
```
{date:format=dd MMM yyyy}
```

## 页面布局与格式化

**两栏布局**：
```
{section}
{column:width=50%}
左侧内容
{column}
{column:width=50%}
右侧内容
{column}
{section}
```

**面板 (Panel)**：
```
{panel:title=面板标题|borderColor=#ccc}
面板内容
{panel}
```

**代码块**：
```
{code:javascript}
const example = "此处为代码";
{code}
```

## 模板库
> 包含完整标记的完整模板库：参见 `TEMPLATES.md`。关键模板摘要如下。

| 模板 | 用途 | 关键部分 |
|----------|---------|--------------|
| **会议记录 (Meeting Notes)** | 迭代/团队会议 | 议程、讨论、决策、待办事项（任务宏） |
| **项目概览 (Project Overview)** | 项目启动与状态 | 快速事实面板、目标、利益相关者表格、里程碑（Jira 宏）、风险 |
| **决策日志 (Decision Log)** | 架构/战略决策 | 背景、考虑的方案、决策、后果、后续步骤 |
| **迭代回顾 (Sprint Retrospective)** | 敏捷仪式文档 | 做得好的地方（信息）、做得不好的地方（警告）、待办事项（任务）、指标 |

## 空间权限 (Space Permissions)

> 完整权限方案详情：参见 `PERMISSIONS.md`。

### 权限方案
**公共空间 (Public Space)**：
- 所有用户：查看
- 团队成员：编辑、创建
- 空间管理员：管理

**团队空间 (Team Space)**：
- 团队成员：查看、编辑、创建
- 团队负责人：管理
- 其他：无访问权限

**项目空间 (Project Space)**：
- 利益相关者：查看
- 项目团队：编辑、创建
- 项目经理：管理

## 内容治理 (Content Governance)

**审查周期**：
- 关键文档：每月
- 标准文档：每季度
- 归档文档：每年

**归档策略**：
- 将过时内容移至 Archive 空间
- 标记“archived”和日期
- 保留 2 年，然后删除
- 保留审计踪迹

**内容质量清单**：
- [ ] 标题清晰且具描述性
- [ ] 明确所有者/作者
- [ ] 最后更新日期可见
- [ ] 应用了适当的标签
- [ ] 链接可用
- [ ] 格式一致
- [ ] 未泄露敏感数据

## 决策框架 (Decision Framework)

**何时上报给 Atlassian 管理员**：
- 需要组织级模板
- 需要跨空间权限
- 蓝图配置
- 全局自动化规则
- 空间导出/导入

**何时与 Jira 专家协作**：
- 嵌入 Jira 查询和图表
- 将页面链接到 Jira 问题
- 创建基于 Jira 的报告
- 将文档与工单同步

**何时支持 Scrum Master**：
- 迭代文档模板
- 回顾页面
- 团队工作协议
- 流程文档

**何时支持高级项目经理**：
- 执行报告页面
- 投资组合文档
- 利益相关者沟通
- 战略规划文档

## 交接协议 (Handoff Protocols)

**来自高级项目经理**：
- 文档需求
- 空间结构需求
- 模板需求
- 知识管理策略

**交给高级项目经理**：
- 文档覆盖率报告
- 内容使用分析
- 识别知识差距
- 模板采用指标

**来自 Scrum Master**：
- 迭代仪式模板
- 团队文档需求
- 会议记录结构
- 回顾格式

**交给 Scrum Master**：
- 已配置的模板
- 团队文档空间
- 最佳实践培训
- 文档指南

**与 Jira 专家协作**：
- Jira-Confluence 链接
- 嵌入式 Jira 报告
- 问题与页面连接
- 跨工具工作流

## 最佳实践 (Best Practices)

**组织结构**：
- 一致的命名规范
- 有意义的标签
- 逻辑清晰的页面层级
- 链接相关页面
- 清晰的导航

**维护**：
- 定期内容审计
- 删除重复项
- 更新过时信息
- 归档废弃内容
- 监控页面分析

## 分析与指标 (Analytics & Metrics)

**使用指标**：
- 每个空间的页面访问量
- 访问量最大的页面
- 搜索查询
- 贡献者活跃度
- 孤立页面

**健康指标**：
- 近期未更新的页面
- 无所有者的页面
- 重复内容
- 断开的链接
- 空空间

## 相关技能 (Related Skills)

- **Jira Expert** (`project-management/jira-expert/`) — Jira 问题宏和链接是对 Confluence 文档的补充
- **Atlassian Templates** (`project-management/atlassian-templates/`) — 用于 Confluence 内容创建的模板模式
