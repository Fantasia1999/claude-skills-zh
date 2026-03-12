# Gemini CLI 基础

本仓库是 Gemini CLI 的**全面技能库**——包含可重用的、生产就绪的技能包，集成了领域专业知识、最佳实践、分析工具和战略框架。

## 在 Gemini CLI 中使用技能

Gemini CLI 可以使用 `activate_skill` 工具激活本仓库中的任何技能。

### 技能位置

技能按领域文件夹组织。每个技能都是一个包含 `SKILL.md` 文件的目录。

| 领域 | 文件夹 |
|--------|--------|
| **工程（核心）** | `engineering-team/` |
| **工程（进阶）** | `engineering/` |
| **产品团队** | `product-team/` |
| **营销技能** | `marketing-skill/` |
| **C-Level 咨询** | `c-level-advisor/` |
| **项目管理** | `project-management/` |
| **法规与质量管理** | `ra-qm-team/` |
| **业务与增长** | `business-growth/` |
| **财务** | `finance/` |

### 激活技能

要激活技能，请使用文件夹名称。例如：

```javascript
activate_skill(name="senior-architect")
activate_skill(name="content-creator")
activate_skill(name="cto-advisor")
```

Gemini CLI 将在仓库中搜索相应的 `SKILL.md` 文件并加载其指令。

## Agent 与命令

除了技能之外，本仓库还提供专门的 **Agent** 和**命令**。

- **Agent** (`agents/`)：用于复杂协作的多 Agent 人格（例如 `cs-engineering-lead`）。
- **命令** (`commands/`)：针对常见任务的预定义工作流（例如 `/tdd`、`/tech-debt`）。

将它们作为技能激活：
```javascript
activate_skill(name="cs-engineering-lead")
activate_skill(name="tdd")
```

## Python 自动化工具

每个技能在其 `scripts/` 文件夹中都包含确定性的 Python CLI 工具。这些工具仅使用标准库。

使用示例：
```bash
python3 marketing-skill/content-production/scripts/seo_checker.py article.txt
```

## Gemini CLI 用户设置

运行设置脚本以初始化 Gemini 特定的技能索引和符号链接：

```bash
./scripts/gemini-install.sh
```

这将创建一个 `.gemini/skills/` 目录以便于发现。
