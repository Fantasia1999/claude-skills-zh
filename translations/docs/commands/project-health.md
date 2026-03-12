---
title: "/project-health"
description: "/project-health — Claude Code slash command。"
---

# /project-health

**类型：** Slash Command | **源码：** [`commands/project-health.md`](https://github.com/alirezarezvani/claude-skills/tree/main/commands/project-health.md)

---


# /project-health

生成用于项目监督的项目组合健康仪表板和风险矩阵。

## Usage

```
/project-health dashboard <project_data.json>                项目组合健康仪表板
/project-health risk <risk_data.json>                        风险矩阵分析
```

## Input Format

```json
{
  "project_name": "Platform Rewrite",
  "schedule": {"planned_end": "2026-06-30", "projected_end": "2026-07-15", "milestones_hit": 4, "milestones_total": 6},
  "budget": {"allocated": 500000, "spent": 320000, "forecast": 520000},
  "scope": {"features_planned": 40, "features_delivered": 28, "change_requests": 3},
  "quality": {"defect_rate": 0.05, "test_coverage": 0.82},
  "risks": [{"description": "Key engineer leaving", "probability": 0.3, "impact": 0.8}]
}
```

## Examples

```
/project-health dashboard portfolio-q2.json
/project-health risk risk-register.json
/project-health dashboard portfolio-q2.json --format json
```

## Scripts
- `project-management/senior-pm/scripts/project_health_dashboard.py` — 健康仪表板 (`<data_file> [--format text|json]`)
- `project-management/senior-pm/scripts/risk_matrix_analyzer.py` — 风险矩阵分析器 (`<data_file> [--format text|json]`)

## Skill Reference
> `project-management/senior-pm/SKILL.md`
