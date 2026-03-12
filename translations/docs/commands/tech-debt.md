---
title: "/tech-debt"
description: "/tech-debt — Claude Code 斜杠命令。"
---

# /tech-debt

**类型：** 斜杠命令 | **来源：** [`commands/tech-debt.md`](https://github.com/alirezarezvani/claude-skills/tree/main/commands/tech-debt.md)

---


# /tech-debt

扫描代码库中的技术债，评估严重程度，并生成优先修复计划。

## 用法

```
/tech-debt scan <project-dir>           扫描技术债指标
/tech-debt prioritize <inventory.json>  优先处理技术债积压
/tech-debt report <project-dir>         包含趋势的完整仪表板
```

## 示例

```
/tech-debt scan ./src
/tech-debt scan . --format json
/tech-debt report . --format json --output debt-report.json
```

## 脚本
- `engineering/tech-debt-tracker/scripts/debt_scanner.py` — 扫描技术债模式 (`debt_scanner.py <directory> [--format json] [--output file]`)
- `engineering/tech-debt-tracker/scripts/debt_prioritizer.py` — 优先处理技术债积压 (`debt_prioritizer.py <inventory.json> [--framework cost_of_delay|wsjf|rice] [--format json]`)
- `engineering/tech-debt-tracker/scripts/debt_dashboard.py` — 生成技术债仪表板 (`debt_dashboard.py [files...] [--input-dir dir] [--period weekly|monthly|quarterly] [--format json]`)

## 技能参考
→ `engineering/tech-debt-tracker/SKILL.md`
