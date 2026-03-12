---
name: financial-health
description: 运行财务比率分析、DCF 估值、预算偏差分析和滚动预测。用法：/financial-health <ratios|dcf|budget|forecast> <data.json>
---

# /financial-health

分析财务报表，构建估值模型，评估预算偏差，并制定预测。

## 用法

```
/financial-health ratios <financial_data.json> [--format json|text]
/financial-health dcf <valuation_data.json> [--format json|text]
/financial-health budget <budget_data.json> [--format json|text]
/financial-health forecast <forecast_data.json> [--format json|text]
```

## 示例

```
/financial-health ratios quarterly_financials.json --format json
/financial-health dcf acme_valuation.json
/financial-health budget q1_budget.json --format json
/financial-health forecast revenue_history.json
```

## 脚本
- `finance/financial-analyst/scripts/ratio_calculator.py` — 盈利能力、流动性、杠杆、效率及估值比率
- `finance/financial-analyst/scripts/dcf_valuation.py` — 包含敏感性分析的 DCF 企业及股权估值
- `finance/financial-analyst/scripts/budget_variance_analyzer.py` — 实际值 vs 预算 vs 上年同期偏差分析
- `finance/financial-analyst/scripts/forecast_builder.py` — 包含场景建模的驱动因素型收入预测

## 技能参考
→ `finance/financial-analyst/SKILL.md`

## 相关命令
- `/saas-health` — SaaS 特定指标 (ARR, MRR, churn, CAC, LTV, Quick Ratio)
