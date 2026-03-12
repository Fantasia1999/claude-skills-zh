---
title: "/saas-health"
description: "/saas-health — Claude Code slash command。"
---

# /saas-health

**类型：** Slash Command | **来源：** [`commands/saas-health.md`](https://github.com/alirezarezvani/claude-skills/tree/main/commands/saas-health.md)

---


# /saas-health

根据原始业务数据计算 SaaS 财务健康指标，对照行业标准进行基准测试，并进行前瞻性预测。

## 用法

```
/saas-health metrics --mrr <amount> [--customers <n>] [--churned <n>] [--json]
/saas-health quick-ratio --new-mrr <amount> --churned <amount> [--expansion <amount>]
/saas-health simulate --mrr <amount> --growth <pct> --churn <pct> --cac <amount> [--json]
```

## 示例

```
/saas-health metrics --mrr 80000 --customers 200 --churned 3 --new-customers 15 --sm-spend 25000
/saas-health quick-ratio --new-mrr 10000 --expansion 2000 --churned 3000 --contraction 500
/saas-health simulate --mrr 50000 --growth 10 --churn 3 --cac 2000
```

## 脚本
- `finance/saas-metrics-coach/scripts/metrics_calculator.py` — 核心 SaaS 指标（ARR、MRR、流失率、CAC、LTV、NRR、回本周期）
- `finance/saas-metrics-coach/scripts/quick_ratio_calculator.py` — 增长效率比率
- `finance/saas-metrics-coach/scripts/unit_economics_simulator.py` — 12 个月的前瞻性预测

## 技能参考
→ `finance/saas-metrics-coach/SKILL.md`

## 相关命令
- `/financial-health` — 传统财务分析（比率、DCF、预算）
