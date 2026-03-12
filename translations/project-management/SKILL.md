---
name: "pm-skills"
description: "面向 Atlassian 用户的 6 个生产级项目管理技能：具备组合管理能力的高级项目经理、具备速率预测能力的敏捷教练 (Scrum Master)、精通 JQL 的 Jira 专家、Confluence 专家、Atlassian 管理员以及模板创建者。集成 MCP 以实现实时 Jira/Confluence 自动化。支持 Claude Code、Codex CLI 和 OpenClaw。"
version: 1.0.0
author: Alireza Rezvani
license: MIT
tags:
  - project-management
  - jira
  - confluence
  - atlassian
  - scrum
  - agile
agents:
  - claude-code
  - codex-cli
  - openclaw
---

# 项目管理技能

6 个集成了 Atlassian MCP 的生产级项目管理技能。

## 快速开始

### Claude Code
```
/read project-management/jira-expert/SKILL.md
```

### Codex CLI
```bash
npx agent-skills-cli add alirezarezvani/claude-skills/project-management
```

## 技能概览

| 技能 | 目录 | 核心任务 |
|-------|--------|-------|
| 高级项目经理 | `senior-pm/` | 组合管理、风险分析、资源规划 |
| 敏捷教练 (Scrum Master) | `scrum-master/` | 速率预测、迭代健康度、回顾会议 |
| Jira 专家 | `jira-expert/` | JQL 查询、工作流、自动化、仪表板 |
| Confluence 专家 | `confluence-expert/` | 知识库、页面布局、宏 |
| Atlassian 管理员 | `atlassian-admin/` | 用户管理、权限、集成 |
| Atlassian 模板 | `atlassian-templates/` | 蓝图、自定义布局、可复用内容 |

## Python 工具

6 个脚本，全部仅依赖标准库：

```bash
python3 senior-pm/scripts/project_health_dashboard.py --help
python3 scrum-master/scripts/velocity_analyzer.py --help
```

## 规则

- 仅加载您需要的特定技能 SKILL.md
- 如果可用，请使用 MCP 工具进行实时 Jira/Confluence 操作
