---
title: "客户成功经理"
description: "客户成功经理 - 业务与增长领域的 Claude Code 技能。"
---

# 客户成功经理

**领域：** 业务与增长 | **技能：** `customer-success-manager` | **来源：** [`business-growth/customer-success-manager/SKILL.md`](https://github.com/alirezarezvani/claude-skills/tree/main/business-growth/customer-success-manager/SKILL.md)

---


# 客户成功经理

生产级的客户成功分析工具，具备多维度健康评分、流失风险预测和增购机会识别功能。三个 Python CLI 工具提供确定性的、可重复的分析，仅使用标准库——无外部依赖，无 API 调用，无 ML 模型。

---

## 目录

- [输入要求](#input-requirements)
- [输出格式](#output-formats)
- [使用方法](#how-to-use)
- [脚本](#scripts)
- [参考指南](#reference-guides)
- [模板](#templates)
- [最佳实践](#best-practices)
- [限制](#limitations)

---

## 输入要求

所有脚本都接受一个 JSON 文件作为位置输入参数。请参阅 `assets/sample_customer_data.json` 获取完整的架构示例和样本数据。

### 健康评分计算器 (Health Score Calculator)

每个客户对象所需的字段：`customer_id`、`name`、`segment`、`arr`，以及嵌套对象 `usage`（login_frequency、feature_adoption、dau_mau_ratio）、`engagement`（support_ticket_volume、meeting_attendance、nps_score、csat_score）、`support`（open_tickets、escalation_rate、avg_resolution_hours）、`relationship`（executive_sponsor_engagement、multi_threading_depth、renewal_sentiment）和用于趋势分析的 `previous_period` 评分。

### 流失风险分析器 (Churn Risk Analyzer)

每个客户对象所需的字段：`customer_id`、`name`、`segment`、`arr`、`contract_end_date`，以及嵌套对象 `usage_decline`、`engagement_drop`、`support_issues`、`relationship_signals` 和 `commercial_factors`。

### 增购机会评分器 (Expansion Opportunity Scorer)

每个客户对象所需的字段：`customer_id`、`name`、`segment`、`arr`，以及嵌套对象 `contract`（licensed_seats、active_seats、plan_tier、available_tiers）、`product_usage`（逐模块采用标志和使用百分比）以及 `departments`（当前和潜在）。

---

## 输出格式

所有脚本都通过 `--format` 标志支持两种输出格式：

- **`text`**（默认）：用于终端查看的人类可读格式化输出
- **`json`**：用于集成和流水线的机器可读 JSON 输出

---

## 使用方法

### 快速开始

```bash
# 健康评分
python scripts/health_score_calculator.py assets/sample_customer_data.json
python scripts/health_score_calculator.py assets/sample_customer_data.json --format json

# 流失风险分析
python scripts/churn_risk_analyzer.py assets/sample_customer_data.json
python scripts/churn_risk_analyzer.py assets/sample_customer_data.json --format json

# 增购机会评分
python scripts/expansion_opportunity_scorer.py assets/sample_customer_data.json
python scripts/expansion_opportunity_scorer.py assets/sample_customer_data.json --format json
```

### 工作流集成

```bash
# 1. 对整个组合进行客户健康评分
python scripts/health_score_calculator.py customer_portfolio.json --format json > health_results.json
# 验证：在继续之前，确认 health_results.json 包含预期的客户记录数量

# 2. 识别有风险的账户
python scripts/churn_risk_analyzer.py customer_portfolio.json --format json > risk_results.json
# 验证：确认 risk_results.json 非空，并且每个客户都有风险等级

# 3. 在健康的账户中寻找增购机会
python scripts/expansion_opportunity_scorer.py customer_portfolio.json --format json > expansion_results.json
# 验证：确认 expansion_results.json 列出了按优先级排序的机会

# 4. 使用模板准备 QBR
# 参考：assets/qbr_template.md
```

**错误处理：** 如果脚本因错误退出，请检查：
- 输入的 JSON 是否匹配该脚本所需的架构（见上文输入要求）
- 所有必需字段均已存在且类型正确
- 正在使用 Python 3.7+ (`python --version`)
- 在通过管道传输到后续步骤之前，先前步骤的输出文件是否非空

---

## 脚本

### 1. health_score_calculator.py

**目的：** 具备趋势分析和细分市场基准测试的多维度客户健康评分。

**维度与权重：**
| 维度 | 权重 | 指标 |
|-----------|--------|---------|
| 使用情况 | 30% | 登录频率、功能采用、DAU/MAU 比率 |
| 参与度 | 25% | 支持工单量、会议出席率、NPS/CSAT |
| 支持 | 20% | 未解决工单、升级率、平均解决时间 |
| 关系 | 25% | 执行赞助人参与度、多线联系深度、续约情绪 |

**分类：**
- 绿色 (75-100)：健康 —— 客户正在获得价值
- 黄色 (50-74)：需要注意 —— 密切监控
- 红色 (0-49)：有风险 —— 需要立即干预
**用法：**
```bash
python scripts/health_score_calculator.py customer_data.json
python scripts/health_score_calculator.py customer_data.json --format json
```

### 2. churn_risk_analyzer.py

**目的：** 通过行为信号检测和基于分层的干预建议来识别风险账户。

**风险信号权重：**
| 信号类别 | 权重 | 指标 |
|----------------|--------|------------|
| 使用率下降 | 30% | 登录趋势、功能采用变化、DAU/MAU 变化 |
| 参与度下降 | 25% | 会议取消、响应时间、NPS 变化 |
| 支持问题 | 20% | 未结案的升级投诉、未解决的严重问题、满意度趋势 |
| 关系信号 | 15% | 关键人物离职、赞助人变更、提及竞品 |
| 商业因素 | 10% | 合同类型、价格投诉、预算削减 |

**风险层级：**
- 极高风险 (80-100)：立即进行高管层级升级处理
- 高风险 (60-79)：紧急 CSM 干预
- 中风险 (40-59)：主动接触
- 低风险 (0-39)：标准监控

**用法：**
```bash
python scripts/churn_risk_analyzer.py customer_data.json
python scripts/churn_risk_analyzer.py customer_data.json --format json
```

### 3. expansion_opportunity_scorer.py

**目的：** 通过收入预估和优先级排序，识别增购、交叉销售和扩张机会。

**扩张类型：**
- **增购 (Upsell)**：升级到更高层级或增购现有产品
- **交叉销售 (Cross-sell)**：增加新的产品模块
- **扩张 (Expansion)**：增加席位或部门

**用法：**
```bash
python scripts/expansion_opportunity_scorer.py customer_data.json
python scripts/expansion_opportunity_scorer.py customer_data.json --format json
```

---

## 参考指南

| 参考资料 | 描述 |
|-----------|-------------|
| `references/health-scoring-framework.md` | 完整的健康分计算方法论、维度定义、权重原理、阈值校准 |
| `references/cs-playbooks.md` | 针对每个风险层级的干预方案，以及入职、续约、扩张和升级流程 |
| `references/cs-metrics-benchmarks.md` | 按细分市场和行业划分的 NRR、GRR、流失率、健康分、扩张率的行业基准 |

---

## 模板

| 模板 | 用途 |
|----------|---------|
| `assets/qbr_template.md` | 季度业务复盘 (QBR) 演示结构 |
| `assets/success_plan_template.md` | 包含目标、里程碑和指标的客户成功计划 |
| `assets/onboarding_checklist_template.md` | 包含阶段关卡的 90 天入职清单 |
| `assets/executive_business_review_template.md` | 针对战略账户的高管利益相关者评审 |

---

## 最佳实践

1. **组合信号**：同时使用所有三个脚本，以获得完整的客户画像
2. **针对趋势而非快照采取行动**：一个正在下降的“绿色”账户比一个稳定的“黄色”账户更紧急
3. **校准阈值**：根据 `references/health-scoring-framework.md`，根据您的产品和行业调整细分市场基准
4. **数据先行**：在每次 QBR 和高管会议前运行脚本；参考 `references/cs-playbooks.md` 获取干预指导

---

## 局限性

- **无实时数据**：脚本分析来自 JSON 输入文件的时点快照
- **无 CRM 集成**：数据必须手动从您的 CRM/CS 平台导出
- **仅限确定性逻辑**：无预测性机器学习 —— 评分是基于加权信号的算法逻辑
- **阈值调优**：默认阈值是行业标准的，但可能需要根据您的业务进行校准
- **收入估算**：扩张收入估算值是基于使用模式的近似值

---

**最后更新：** 2026年2月
**工具：** 3 个 Python CLI 工具
**依赖项：** 仅需 Python 3.7+ 标准库
