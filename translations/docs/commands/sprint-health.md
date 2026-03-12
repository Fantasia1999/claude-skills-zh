---
title: "/sprint-health"
description: "/sprint-health — Claude Code 斜杠命令。"
---

# /sprint-health

**类型：** 斜杠命令 | **来源：** [`commands/sprint-health.md`](https://github.com/alirezarezvani/claude-skills/tree/main/commands/sprint-health.md)

---


# /sprint-health

通过速率趋势分析，对交付、质量和团队指标进行迭代（Sprint）健康度评分。

## 用法

```
/sprint-health analyze <sprint_data.json>                    完整的迭代健康度评分
/sprint-health velocity <sprint_data.json>                   速率趋势分析
```

## 输入格式

```json
{
  "sprint_name": "Sprint 24",
  "committed_points": 34,
  "completed_points": 29,
  "stories": {"total": 12, "completed": 10, "carried_over": 2},
  "blockers": [{"description": "API dependency", "days_blocked": 3}],
  "ceremonies": {"planning": true, "daily": true, "review": true, "retro": true}
}
```

## 示例

```
/sprint-health analyze sprint-24.json
/sprint-health velocity last-6-sprints.json
/sprint-health analyze sprint-24.json --format json
```

## 脚本
- `project-management/scrum-master/scripts/sprint_health_scorer.py` — 迭代健康度评分器 (`<data_file> [--format text|json]`)
- `project-management/scrum-master/scripts/velocity_analyzer.py` — 速率分析器 (`<data_file> [--format text|json]`)

## 技能参考
> `project-management/scrum-master/SKILL.md`
