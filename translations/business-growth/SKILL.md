---
name: "business-growth-skills"
description: "4 个生产级业务与增长技能：包含健康评分和流失预测的客户成功经理，包含 RFP 分析的销售工程师，包含管线和 GTM 指标的收入运营，以及合同与提案撰写。内置 Python 工具（全部仅限标准库）。适用于 Claude Code、Codex CLI 和 OpenClaw。"
version: 1.1.0
author: Alireza Rezvani
license: MIT
tags:
  - business
  - customer-success
  - sales
  - revenue-operations
  - growth
agents:
  - claude-code
  - codex-cli
  - openclaw
---

# 业务与增长技能

4 个适用于客户成功、销售和收入运营的生产级技能。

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

| 技能 | 目录 | 重点 |
|-------|--------|-------|
| 客户成功经理 | `customer-success-manager/` | 健康评分、流失预测、增购扩展 |
| 销售工程师 | `sales-engineer/` | RFP 分析、竞争矩阵、PoC 规划 |
| 收入运营 | `revenue-operations/` | 管线分析、预测准确度、GTM 指标 |
| 合同与提案撰写 | `contract-and-proposal-writer/` | 提案生成、合同模板 |

## Python 工具

9 个脚本，全部仅限标准库：

```bash
python3 customer-success-manager/scripts/health_score_calculator.py --help
python3 revenue-operations/scripts/pipeline_analyzer.py --help
```

## 规则

- 仅加载你需要的特定技能 SKILL.md
- 使用 Python 工具进行评分和指标计算，不要进行手动估算
