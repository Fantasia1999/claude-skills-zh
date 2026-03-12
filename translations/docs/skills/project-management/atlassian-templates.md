---
title: "Atlassian 模板与文件创建专家"
description: "Atlassian 模板与文件创建专家 - 来自项目管理领域的 Claude Code 技能。"
---

# Atlassian 模板与文件创建专家

**领域：** 项目管理 | **技能：** `atlassian-templates` | **来源：** [`project-management/atlassian-templates/SKILL.md`](https://github.com/alirezarezvani/claude-skills/tree/main/project-management/atlassian-templates/SKILL.md)

---


# Atlassian 模板与文件创建专家

专注于为 Jira 和 Confluence 创建、修改和管理可复用模板及文件。确保一致性，加速内容创建，并维护全组织标准。

---

## 工作流

### 模板创建流程
1. **探索**：访谈利益相关者以了解需求
2. **分析**：审查现有内容模式
3. **设计**：创建模板结构和占位符
4. **实现**：使用宏和格式构建模板
5. **测试**：使用样本数据进行验证 —— 发布前确认模板在预览中正确渲染
6. **文档化**：创建使用说明
7. **发布**：通过 MCP 部署到适当的空间/项目（参见下文 MCP 操作）
8. **验证**：确认部署成功；如果发生错误，回滚到以前的版本
9. **培训**：就模板使用对用户进行教育
10. **监控**：跟踪采用情况并收集反馈
11. **迭代**：根据使用情况进行优化

### 模板修改流程
1. **评估**：审查变更请求及其影响
2. **版本化**：创建新版本，保留旧版本可用
3. **修改**：更新模板结构/内容
4. **测试**：验证变更不会破坏现有用法；发布前预览更新后的模板
5. **迁移**：为现有内容提供迁移路径
6. **沟通**：向用户宣布变更
7. **支持**：协助用户进行迁移
8. **归档**：过渡后弃用旧版本；确认已弃用的模板已取消列出，而非删除

### 蓝图开发
1. 定义蓝图范围和目的
2. 设计多页面结构
3. 为每个部分创建页面模板
4. 配置页面创建规则
5. 添加动态内容（Jira 查询、用户数据）
6. 使用样本空间端到端测试蓝图创建流程
7. 部署前验证所有宏引用是否正确解析
8. **移交给**：Atlassian 管理员进行全局部署

---

## Confluence 模板库

有关完整的参考表和即插即用的模板结构，请参阅 **TEMPLATES.md**。以下总结了本技能创建和维护的标准类型。

### Confluence 模板类型
| 模板 | 用途 | 使用的关键宏 |
|----------|---------|-----------------|
| **会议纪要** | 包含议程、决策和行动项的结构化会议记录 | `{date}`, `{tasks}`, `{panel}`, `{info}`, `{note}` |
| **项目章程** | 组织级项目范围、利益相关者 RACI、时间表和预算 | `{panel}`, `{status}`, `{timeline}`, `{info}` |
| **迭代回顾** | 包含“哪些做得好/哪些做得不好/行动”的敏捷仪式模板 | `{panel}`, `{expand}`, `{tasks}`, `{status}` |
| **PRD** | 包含目标、用户故事、功能/非功能需求和发布计划的功能定义 | `{panel}`, `{status}`, `{jira}`, `{warning}` |
| **决策日志** | 包含决策矩阵和实施跟踪的结构化方案分析 | `{panel}`, `{status}`, `{info}`, `{tasks}` |

所有 Confluence 模板中包含的**标准部分**：
- 带有元数据（所有者、日期、状态）的页眉面板
- 带有内联占位符说明且标签清晰的内容部分
- 使用 `{tasks}` 宏的行动项区块
- 相关链接和参考资料

### 完整示例：会议纪要模板

以下是 Confluence 存储格式（wiki 标记）的即插即用会议纪要模板：

```
{panel:title=会议元数据|borderColor=#0052CC|titleBGColor=#0052CC|titleColor=#FFFFFF}
*日期：* {date}
*所有者 / 主持人：* @[主持人姓名]
*参会人员：* @[姓名], @[姓名]
*状态：* {status:colour=Yellow|title=进行中}
{panel}

h2. 议程
# [议程项 1]
# [议程项 2]
# [议程项 3]

h2. 讨论与决策
{panel:title=关键决策|borderColor=#36B37E|titleBGColor=#36B37E|titleColor=#FFFFFF}
* *决策 1：* [决策内容及原因]
* *决策 2：* [决策内容及原因]
{panel}

{info:title=备注}
[此处填写详细的讨论笔记、上下文或背景]
{info}

h2. 行动项
{tasks}
* [ ] [行动项] — 所有者：@[姓名] — 截止日期：{date}
* [ ] [行动项] — 所有者：@[姓名] — 截止日期：{date}
{tasks}

h2. 后续步骤与相关链接
* 下次会议：{date}
* 相关页面：[链接]
* 相关 Jira 问题：{jira:key=PROJ-123}
```

> 所有其他模板类型（项目章程、迭代回顾、PRD、决策日志）的完整示例以及所有 Jira 模板均可根据要求生成，或在 **TEMPLATES.md** 中找到。

---

## Jira 模板库
### Jira 模板类型
| 模板 | 用途 | 关键部分 |
|----------|---------|--------------|
| **用户故事 (User Story)** | 以“作为... / 我想要... / 以便...”格式呈现的功能需求 | 验收标准 (Given/When/Then)、设计链接、技术备注、完成定义 (Definition of Done) |
| **缺陷报告 (Bug Report)** | 带有复现步骤的缺陷捕获 | 环境、复现步骤、预期行为与实际行为、严重程度、规避方案 |
| **史诗 (Epic)** | 高层级倡议范围 | 愿景、目标、成功指标、故事分解、依赖关系、时间线 |

所有 Jira 模板中包含的**标准部分**：
- 清晰的摘要行
- 作为复选框的验收或成功标准
- 相关问题和依赖关系块
- 完成定义 (Definition of Done)（适用于故事）

---

## 宏使用指南

**动态内容**：使用宏自动更新内容（日期、用户提及、Jira 查询）
**视觉层级**：使用 `{panel}`、`{info}` 和 `{note}` 创建视觉区分
**交互性**：在长模板中使用 `{expand}` 创建可折叠部分
**集成**：通过 `{jira}` 宏嵌入 Jira 图表和表格以获取实时数据过程

---

## Atlassian MCP 集成

**主要工具**：Confluence MCP, Jira MCP

### 通过 MCP 进行模板操作

以下所有 MCP 调用都使用 Atlassian MCP 服务预期的确切参数名称。在执行之前，请将尖括号占位符替换为真实值。

**创建一个 Confluence 页面模板：**
```json
{
  "tool": "confluence_create_page",
  "parameters": {
    "space_key": "PROJ",
    "title": "Template: Meeting Notes",
    "body": "<storage-format 模板内容>",
    "labels": ["template", "meeting-notes"],
    "parent_id": "<可选的父页面 ID>"
  }
}
```

**更新现有模板：**
```json
{
  "tool": "confluence_update_page",
  "parameters": {
    "page_id": "<现有页面 ID>",
    "version": "<当前版本 + 1>",
    "title": "Template: Meeting Notes",
    "body": "<更新后的 storage-format 内容>",
    "version_comment": "v2 — 在页眉添加了状态宏"
  }
}
```

**创建 Jira 问题描述模板（通过字段配置）：**
```json
{
  "tool": "jira_update_field_configuration",
  "parameters": {
    "project_key": "PROJ",
    "field_id": "description",
    "default_value": "<模板 markdown 或 Atlassian Document Format JSON>"
  }
}
```

**将模板部署到多个空间（批量）：**
```json
// 对每个目标空间键重复此操作
{
  "tool": "confluence_create_page",
  "parameters": {
    "space_key": "<SPACE_KEY>",
    "title": "Template: Meeting Notes",
    "body": "<storage-format 模板内容>",
    "labels": ["template"]
  }
}
// 每次创建后，进行验证：
{
  "tool": "confluence_get_page",
  "parameters": {
    "space_key": "<SPACE_KEY>",
    "title": "Template: Meeting Notes"
  }
}
// 在继续下一个空间之前，断言响应状态 == 200 且页面正文非空
```

**部署后的验证检查点：**
- 检索已创建/更新的页面，并断言其渲染时没有宏错误
- 检查 `{jira}` 嵌入内容是否能针对目标 Jira 项目正常解析
- 确认在发布视图中 `{tasks}` 块是可交互的
- 如果任何检查失败：使用 `confluence_update_page` 进行回滚，设置 `version: <当前版本 + 1>` 并使用前一版本的正文

---

## 最佳实践与治理

**组织特定标准：**
- 在页面页眉中使用版本备注跟踪模板版本
- 在归档前使用 `{warning}` 横幅标记过时的模板；归档（不要删除）
- 维护从每个模板链接的使用指南
- 每季度收集一次反馈；在停用前结合使用指标

**质量门禁（在每次部署前应用）：**
- 每个部分都提供了示例内容
- 已在预览中使用示例数据进行测试
- 变更日志中已添加版本注释
- 反馈机制已到位（启用评论或链接调查问卷）

**治理流程**：
1. 请求与理由
2. 设计与审查
3. 试点用户测试
4. 文档化
5. 批准
6. 部署（通过 MCP 或手动）
7. 培训
8. 监控

---

## 交付协议

请参阅 **HANDOFFS.md** 获取完整的交付矩阵。摘要：
| 合作伙伴 | 接收自 | 发送至 |
|---------|--------------|---------|
| **Senior PM** | 模板需求、报告模板、高管汇报格式 | 已完成的模板、使用情况分析、优化建议 |
| **Scrum Master** | Sprint 仪式需求、团队特定请求、回顾会议格式偏好 | 准备就绪的 Sprint 模板、敏捷仪式结构、速率追踪模板 |
| **Jira Expert** | Issue 模板需求、自定义字段显示需求 | Issue 描述模板、字段配置模板、JQL 查询模板 |
| **Confluence Expert** | 空间特定需求、全局模板请求、蓝图 (Blueprint) 需求 | 已配置的页面模板、蓝图结构、部署计划 |
| **Atlassian Admin** | 组织级标准、全局部署需求、合规模板 | 待审批的全局模板、使用报告、合规状态 |
