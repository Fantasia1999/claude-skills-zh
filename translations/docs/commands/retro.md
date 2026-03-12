---
title: "/retro"
description: "/retro — Claude Code 斜杠命令。"
---

# /retro

**类型：** 斜杠命令 | **来源：** [`commands/retro.md`](https://github.com/alirezarezvani/claude-skills/tree/main/commands/retro.md)

---


# /retro

分析回顾会议数据，识别重复出现的主题、情绪趋势以及行动项的有效性。

## 用法

```
/retro analyze <retro_data.json>                             完整的回顾分析
```

## 输入格式

```json
{
  "sprint_name": "Sprint 24",
  "went_well": ["CI pipeline improvements", "Pair programming sessions"],
  "improvements": ["Too many meetings", "Flaky integration tests"],
  "action_items": [
    {"description": "Reduce standup to 10 min", "owner": "SM", "status": "done"},
    {"description": "Fix flaky tests", "owner": "QA Lead", "status": "in_progress"}
  ],
  "participants": 8
}
```

## 示例

```
/retro analyze sprint-24-retro.json
/retro analyze sprint-24-retro.json --format json
```

## 脚本
- `project-management/scrum-master/scripts/retrospective_analyzer.py` — 回顾分析器 (`<data_file> [--format text|json]`)

## 技能参考
> `project-management/scrum-master/SKILL.md`
