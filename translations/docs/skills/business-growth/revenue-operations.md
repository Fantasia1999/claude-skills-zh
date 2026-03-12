---
title: "收入运营"
description: "收入运营 - 来自业务与增长领域的 Claude Code 技能。"
---

# 收入运营

**领域：** 业务与增长 | **技能：** `revenue-operations` | **来源：** [`business-growth/revenue-operations/SKILL.md`](https://github.com/alirezarezvani/claude-skills/tree/main/business-growth/revenue-operations/SKILL.md)

---


# 收入运营

为 SaaS 收入团队提供销售漏斗分析、预测准确性跟踪和 GTM 效率衡量。

> **输出格式：** 所有脚本均支持 `--format text`（人类可读）和 `--format json`（仪表板/集成）。

---

## 快速开始

```bash
# 分析销售漏斗健康状况和覆盖率
python scripts/pipeline_analyzer.py --input assets/sample_pipeline_data.json --format text

# 跟踪多个时期的预测准确性
python scripts/forecast_accuracy_tracker.py assets/sample_forecast_data.json --format text

# 计算 GTM 效率指标
python scripts/gtm_efficiency_calculator.py assets/sample_gtm_data.json --format text
```

---

## 工具概览

### 1. 销售漏斗分析器 (Pipeline Analyzer)

分析销售漏斗健康状况，包括覆盖率、阶段转化率、成交速度、账龄风险和集中度风险。

**输入：** 包含交易、配额和阶段配置的 JSON 文件
**输出：** 覆盖率、转化率、速度指标、账龄标识、风险评估

**用法：**

```bash
python scripts/pipeline_analyzer.py --input pipeline.json --format text
```

**计算的核心指标：**
- **销售漏斗覆盖率 (Pipeline Coverage Ratio)** -- 销售漏斗总价值 / 配额目标（健康范围：3-4 倍）
- **阶段转化率 (Stage Conversion Rates)** -- 各阶段之间的转化率
- **销售速度 (Sales Velocity)** -- （商机数 x 平均交易规模 x 胜率）/ 平均销售周期
- **交易账龄 (Deal Aging)** -- 标记超过各阶段平均周期时间 2 倍的交易
- **集中度风险 (Concentration Risk)** -- 当单笔交易占据销售漏斗 40% 以上时发出预警
- **覆盖缺口分析 (Coverage Gap Analysis)** -- 识别销售漏斗不足的季度

**输入 Schema：**

```json
{
  "quota": 500000,
  "stages": ["Discovery", "Qualification", "Proposal", "Negotiation", "Closed Won"],
  "average_cycle_days": 45,
  "deals": [
    {
      "id": "D001",
      "name": "Acme Corp",
      "stage": "Proposal",
      "value": 85000,
      "age_days": 32,
      "close_date": "2025-03-15",
      "owner": "rep_1"
    }
  ]
}
```

### 2. 预测准确性跟踪器 (Forecast Accuracy Tracker)

使用 MAPE 跟踪各时期的预测准确性，检测系统性偏差，分析趋势并提供类别层面的细分。

**输入：** 包含预测期间和可选类别细分的 JSON 文件
**输出：** MAPE 分数、偏差分析、趋势、类别细分、准确性评级

**用法：**

```bash
python scripts/forecast_accuracy_tracker.py forecast_data.json --format text
```

**计算的核心指标：**
- **MAPE** -- mean(|实际 - 预测| / |实际|) x 100
- **预测偏差 (Forecast Bias)** -- 过度预测（正值）与预测不足（负值）的倾向
- **加权准确性 (Weighted Accuracy)** -- 根据交易价值加权的 MAPE，用于衡量重要性
- **时期趋势 (Period Trends)** -- 准确性随时间推移是处于提高、稳定还是下降状态
- **类别细分 (Category Breakdown)** -- 按代表、产品、细分市场或任何自定义维度分析准确性

**准确性评级：**
| 评级 | MAPE 范围 | 解释 |
|--------|-----------|----------------|
| 优秀 (Excellent) | <10% | 高度可预测，数据驱动流程 |
| 良好 (Good) | 10-15% | 预测可靠，存在较小偏差 |
| 一般 (Fair) | 15-25% | 需要改进流程 |
| 较差 (Poor) | >25% | 预测方法论存在显著缺陷 |

**输入 Schema：**

```json
{
  "forecast_periods": [
    {"period": "2025-Q1", "forecast": 480000, "actual": 520000},
    {"period": "2025-Q2", "forecast": 550000, "actual": 510000}
  ],
  "category_breakdowns": {
    "by_rep": [
      {"category": "Rep A", "forecast": 200000, "actual": 210000},
      {"category": "Rep B", "forecast": 280000, "actual": 310000}
    ]
  }
}
```

### 3. GTM 效率计算器 (GTM Efficiency Calculator)

计算核心 SaaS GTM 效率指标，并提供行业基准测试、评级和改进建议。

**输入：** 包含收入、成本和客户指标的 JSON 文件
**输出：** Magic Number、LTV:CAC、CAC 回本周期、烧钱倍数、40 法则、NDR 及其评级

**用法：**

```bash
python scripts/gtm_efficiency_calculator.py gtm_data.json --format text
```

**计算的核心指标：**

| 指标 | 公式 | 目标 |
|--------|---------|--------|
| Magic Number | 新增净 ARR / 上一期销售与市场支出 | >0.75 |
| LTV:CAC | (ARPA x 毛利率 / 流失率) / CAC | >3:1 |
| CAC 回本周期 (CAC Payback) | CAC / (ARPA x 毛利率) 月数 | <18 个月 |
| 烧钱倍数 (Burn Multiple) | 净烧钱额 / 新增净 ARR | <2x |
| 40 法则 (Rule of 40) | 营收增长率 % + FCF 利润率 % | >40% |
| 净金额留存率 (NDR) | (期初 ARR + 扩张 - 收缩 - 流失) / 期初 ARR | >110% |

**输入 Schema：**
```json
{
  "revenue": {
    "current_arr": 5000000,
    "prior_arr": 3800000,
    "net_new_arr": 1200000,
    "arpa_monthly": 2500,
    "revenue_growth_pct": 31.6
  },
  "costs": {
    "sales_marketing_spend": 1800000,
    "cac": 18000,
    "gross_margin_pct": 78,
    "total_operating_expense": 6500000,
    "net_burn": 1500000,
    "fcf_margin_pct": 8.4
  },
  "customers": {
    "beginning_arr": 3800000,
    "expansion_arr": 600000,
    "contraction_arr": 100000,
    "churned_arr": 300000,
    "annual_churn_rate_pct": 8
  }
}
```

---

## 营收运营（Revenue Operations）工作流

### 每周管线评审

使用此工作流进行每周的销售管线检查。

1. **验证输入数据：** 在继续之前，确认管线导出数据为最新，且所有必填字段（stage、value、close_date、owner）均已填写。

2. **生成管线报告：**
   ```bash
   python scripts/pipeline_analyzer.py --input current_pipeline.json --format text
   ```

3. **交叉检查输出总量：** 对比 CRM 源系统，确认数据的完整性。

4. **评审关键指标：**
   - 管线覆盖率（是否高于配额的 3 倍？）
   - 超过阈值的陈旧交易（哪些交易需要干预？）
   - 集中度风险（我们是否过度依赖少数大额交易？）
   - 阶段分布（漏斗形状是否健康？）

5. **使用模板记录：** 使用 `assets/pipeline_review_template.md`

6. **行动项：** 处理陈旧交易、分散管线集中度、填补覆盖缺口

### 预测准确性评审

每月或每季度使用此工作流来评估和提高预测纪律。

1. **验证输入数据：** 在运行之前，确认所有预测周期都有对应的实际值，且没有缺失周期。

2. **生成准确性报告：**
   ```bash
   python scripts/forecast_accuracy_tracker.py forecast_history.json --format text
   ```

3. **交叉检查实际值：** 在得出结论之前，对比 CRM 中的已赢单（closed-won）记录。

4. **分析模式：**
   - MAPE（平均绝对百分比误差）是否呈下降趋势（正在改善）？
   - 哪些销售代表或细分市场的错误率最高？
   - 是否存在系统性的过度预测或预测不足？

5. **使用模板记录：** 使用 `assets/forecast_report_template.md`

6. **改进行动：** 指导高偏差的销售代表、调整预测方法、改善数据卫生

### GTM 效率审计

每季度或在董事会准备期间使用此工作流来评估市场进入（GTM）效率。

1. **验证输入数据：** 在运行之前，确认收入、成本和客户数据与财务记录一致。

2. **计算效率指标：**
   ```bash
   python scripts/gtm_efficiency_calculator.py quarterly_data.json --format text
   ```

3. **交叉检查计算出的 ARR 和支出总量：** 在分享结果之前，对比财务系统。

4. **以目标为基准进行对标：**
   - 魔力数字（Magic Number > 0.75）
   - LTV:CAC (> 3:1)
   - CAC 回本周期（< 18 个月）
   - 40 法则（Rule of 40 > 40%）

5. **使用模板记录：** 使用 `assets/gtm_dashboard_template.md`

6. **战略决策：** 调整支出分配、优化渠道、提高留存率

### 季度业务评审 (QBR)

结合所有三个工具进行全面的 QBR 分析。

1. 运行管线分析工具以获取前瞻性覆盖范围
2. 运行预测跟踪工具以获取回顾性准确性
3. 运行 GTM 计算工具以获取效率基准
4. 将管线健康状况与预测准确性进行交叉参考
5. 将 GTM 效率指标与增长目标对齐

---

## 参考文档

| 参考资料 | 描述 |
|-----------|-------------|
| [RevOps 指标指南](references/revops-metrics-guide.md) | 完整的指标层级、定义、公式和解释 |
| [管线管理框架](references/pipeline-management-framework.md) | 管线最佳实践、阶段定义、转化基准 |
| [GTM 效率基准](references/gtm-efficiency-benchmarks.md) | 按阶段划分的 SaaS 基准、行业标准、改进策略 |

---

## 模板

| 模板 | 使用场景 |
|----------|----------|
| [管线评审模板](assets/pipeline_review_template.md) | 每周/每月管线检查文档 |
| [预测报告模板](assets/forecast_report_template.md) | 预测准确性报告和趋势分析 |
| [GTM 仪表板模板](assets/gtm_dashboard_template.md) | 供管理层审阅的 GTM 效率仪表板 |
| [示例管线数据](assets/sample_pipeline_data.json) | pipeline_analyzer.py 的示例输入 |
| [预期输出](assets/expected_output.json) | pipeline_analyzer.py 的参考输出 |
