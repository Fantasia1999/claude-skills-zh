---
title: "项目管理技能"
description: "项目管理技能 - 来自项目管理领域的 Claude Code 技能。"
---

# 项目管理技能

**领域：** 项目管理 | **技能：** `project-management` | **来源：** [`project-management/SKILL.md`](https://github.com/alirezarezvani/claude-skills/tree/main/project-management/SKILL.md)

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
