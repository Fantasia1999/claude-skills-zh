---
title: "财务技能"
description: "财务技能 - 来自财务领域的 Claude Code 技能。"
---

# 财务技能

**领域：** 财务 | **技能：** `finance` | **来源：** [`finance/SKILL.md`](https://github.com/alirezarezvani/claude-skills/tree/main/finance/SKILL.md)

---


# 财务技能

用于战略决策的生产就绪型财务分析技能。

## 快速开始

### Claude Code
```
/read finance/financial-analyst/SKILL.md
```

### Codex CLI
```bash
npx agent-skills-cli add alirezarezvani/claude-skills/finance
```

## 技能概览

| 技能 | 文件夹 | 重点 |
|-------|--------|-------|
| 财务分析师 | `financial-analyst/` | 比率分析、DCF、预算差异、预测 |

## Python 工具

4 个脚本，全部仅限标准库：

```bash
python3 financial-analyst/scripts/ratio_calculator.py --help
python3 financial-analyst/scripts/dcf_valuation.py --help
python3 financial-analyst/scripts/budget_variance_analyzer.py --help
python3 financial-analyst/scripts/forecast_builder.py --help
```

## 规则

- 仅加载您需要的特定技能 SKILL.md
- 始终根据源数据验证财务输出结果
