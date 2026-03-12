---
title: "财务分析师技能"
description: "财务分析师技能 - 来自财务领域的 Claude Code 技能。"
---

# 财务分析师技能

**领域：** 财务 | **技能：** `financial-analyst` | **来源：** [`finance/financial-analyst/SKILL.md`](https://github.com/alirezarezvani/claude-skills/tree/main/finance/financial-analyst/SKILL.md)

---


# 财务分析师技能

## 概述

生产就绪的财务分析工具包，提供比率分析、DCF 估值、预算偏差分析和滚动预测构建。专为财务建模、预测与预算、管理报告、业务绩效分析和投资分析而设计。

## 五阶段工作流

### 第 1 阶段：范围界定
- 定义分析目标和利益相关者需求
- 确定数据源和时间段
- 建立重要性阈值和准确性目标
- 选择合适的分析框架

### 第 2 阶段：数据分析与建模
- 收集并验证财务数据（利润表、资产负债表、现金流量表）
- 在运行比率计算前**验证输入数据的完整性**（检查缺失字段、空值或不合理数值）
- 计算 5 个类别的财务比率（盈利能力、流动性、杠杆、效率、估值）
- 构建包含 WACC 和终值计算的 DCF 模型；**对照合理性范围交叉检查 DCF 输出**（例如，隐含倍数与可比公司对比）
- 构建包含有利/不利分类的预算偏差分析
- 开发基于驱动因素的场景建模预测

### 第 3 阶段：洞察生成
- 解读比率趋势并对照行业标准进行基准分析
- 识别重大偏差及其根本原因
- 通过敏感性分析评估估值范围
- 评估预测场景（基准/牛市/熊市）以支持决策

### 第 4 阶段：报告
- 生成包含关键发现的执行摘要
- 按部门和类别生成详细的偏差报告
- 交付带有敏感性分析表的 DCF 估值报告
- 展示带有趋势分析的滚动预测

### 第 5 阶段：后续跟进
- 跟踪预测准确性（目标：收入 +/-5%，费用 +/-3%）
- 监控报告交付的及时性（目标：100% 按时）
- 随着实际数据可用，使用实际值更新模型
- 根据偏差分析精炼假设

## 工具

### 1. 比率计算器 (`scripts/ratio_calculator.py`)

从财务报表数据中计算并解读财务比率。

**比率类别：**
- **盈利能力：** ROE、ROA、毛利率、营业利润率、净利率
- **流动性：** 流动比率、速动比率、现金比率
- **杠杆：** 资产负债率、利息保障倍数、DSCR
- **效率：** 资产周转率、存货周转率、应收账款周转率、DSO
- **估值：** P/E、P/B、P/S、EV/EBITDA、PEG 比率

```bash
python scripts/ratio_calculator.py sample_financial_data.json
python scripts/ratio_calculator.py sample_financial_data.json --format json
python scripts/ratio_calculator.py sample_financial_data.json --category profitability
```

### 2. DCF 估值 (`scripts/dcf_valuation.py`)

带有敏感性分析的现金流量折现（DCF）企业和股权估值。

**功能：**
- 通过 CAPM 计算 WACC
- 收入和自由现金流预测（默认 5 年）
- 通过永续增长法和退出倍数法计算终值
- 推导企业价值和股权价值
- 双向敏感性分析（折现率 vs 增长率）

```bash
python scripts/dcf_valuation.py valuation_data.json
python scripts/dcf_valuation.py valuation_data.json --format json
python scripts/dcf_valuation.py valuation_data.json --projection-years 7
```

### 3. 预算偏差分析器 (`scripts/budget_variance_analyzer.py`)

分析实际值 vs 预算值 vs 上年同期业绩，并带有重要性过滤。

**功能：**
- 金额和百分比偏差计算
- 重要性阈值过滤（默认：10% 或 $50K）
- 带有收入/费用逻辑的有利/不利分类
- 部门和类别细分
- 执行摘要生成

```bash
python scripts/budget_variance_analyzer.py budget_data.json
python scripts/budget_variance_analyzer.py budget_data.json --format json
python scripts/budget_variance_analyzer.py budget_data.json --threshold-pct 5 --threshold-amt 25000
```

### 4. 预测构建器 (`scripts/forecast_builder.py`)

基于驱动因素的收入预测，带有滚动现金流预测和场景建模。

**功能：**
- 基于驱动因素的收入预测模型
- 13 周滚动现金流预测
- 场景建模（基准/牛市/熊市案例）
- 使用简单线性回归进行趋势分析（标准库）

```bash
python scripts/forecast_builder.py forecast_data.json
python scripts/forecast_builder.py forecast_data.json --format json
python scripts/forecast_builder.py forecast_data.json --scenarios base,bull,bear
```

## 知识库

| 参考资料 | 用途 |
|-----------|---------|
| `references/financial-ratios-guide.md` | 比率公式、解读、行业基准 |
| `references/valuation-methodology.md` | DCF 方法论、WACC、终值、可比公司 |
| `references/forecasting-best-practices.md` | 基于驱动因素的预测、滚动预测、准确性 |
| `references/industry-adaptations.md` | 特定行业的指标和考虑因素（SaaS、零售、制造、金融服务、医疗保健） |

## 模板

| 模板 | 用途 |
|----------|---------|
| `assets/variance_report_template.md` | 预算偏差报告模板 |
| `assets/dcf_analysis_template.md` | DCF 估值分析模板 |
| `assets/forecast_report_template.md` | 收入预测报告模板 |

## 关键指标与目标

| 指标 | 目标 |
|--------|--------|
| 预测准确性（收入） | +/-5% |
| 预测准确性（费用） | +/-3% |
| 报告交付 | 100% 按时 |
| 模型文档 | 所有假设均有完整记录 |
| 偏差说明 | 100% 的重大偏差均有说明 |

## 输入数据格式

所有脚本均接受 JSON 输入文件。有关涵盖所有四个工具的完整输入模式，请参见 `assets/sample_financial_data.json`。

## 依赖项

**无** - 所有脚本仅使用 Python 标准库（`math`、`statistics`、`json`、`argparse`、`datetime`）。不需要 numpy、pandas 或 scipy。
