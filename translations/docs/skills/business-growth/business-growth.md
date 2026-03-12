---
title: "业务与增长技能"
description: "业务与增长技能 - 来自业务与增长领域的 Claude Code 技能。"
---

# 业务与增长技能

**领域：** 业务与增长 | **技能：** `business-growth` | **来源：** [`business-growth/SKILL.md`](https://github.com/alirezarezvani/claude-skills/tree/main/business-growth/SKILL.md)

---


# 业务与增长技能

4 个面向生产环境的技能，涵盖客户成功、销售和营收运营。

## 快速开始

### Claude Code
```
/read business-growth/customer-success-manager/SKILL.md
```

### Codex CLI
```bash
npx agent-skills-cli add alirezarezvani/claude-skills/business-growth
```

## 技能概览

| 技能 | 文件夹 | 重点 |
|-------|--------|-------|
| 客户成功经理 | `customer-success-manager/` | 健康评分、流失预测、业务扩张 |
| 销售工程师 | `sales-engineer/` | RFP 分析、竞争矩阵、PoC 规划 |
| 营收运营 | `revenue-operations/` | 管线分析、预测准确性、GTM 指标 |
| 合同与提案撰写 | `contract-and-proposal-writer/` | 提案生成、合同模板 |

## Python 工具

9 个脚本，全部仅限标准库：

```bash
python3 customer-success-manager/scripts/health_score_calculator.py --help
python3 revenue-operations/scripts/pipeline_analyzer.py --help
```

## 规则

- 仅加载您需要的特定技能的 SKILL.md
- 使用 Python 工具进行评分和指标计算，而非手动估算
