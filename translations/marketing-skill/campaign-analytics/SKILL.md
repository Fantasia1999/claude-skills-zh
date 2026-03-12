---
name: "campaign-analytics"
description: 通过多触点归因、漏斗转化分析和 ROI 计算来分析营销活动绩效，以进行营销优化。适用于分析营销活动、广告表现、归因模型、转化率，或计算跨渠道的营销 ROI、ROAS、CPA 和活动指标。
license: MIT
metadata:
  version: 1.0.0
  author: Alireza Rezvani
  category: marketing
  domain: campaign-analytics
  updated: 2026-02-06
  python-tools: attribution_analyzer.py, funnel_analyzer.py, campaign_roi_calculator.py
  tech-stack: marketing-analytics, attribution-modeling
---

# 活动分析 (Campaign Analytics)

提供生产级别的活动绩效分析，包含多触点归因建模、漏斗转化分析和 ROI 计算。三个 Python CLI 工具仅使用标准库提供确定性的、可重复的分析结果——无需外部依赖、无需 API 调用、无需 ML 模型。

---

## 输入要求 (Input Requirements)

所有脚本都接受一个 JSON 文件作为位置输入参数。完整的示例请参考 `assets/sample_campaign_data.json`。

### 归因分析器 (Attribution Analyzer)

```json
{
  "journeys": [
    {
      "journey_id": "j1",
      "touchpoints": [
        {"channel": "organic_search", "timestamp": "2025-10-01T10:00:00", "interaction": "click"},
        {"channel": "email", "timestamp": "2025-10-05T14:30:00", "interaction": "open"},
        {"channel": "paid_search", "timestamp": "2025-10-08T09:15:00", "interaction": "click"}
      ],
      "converted": true,
      "revenue": 500.00
    }
  ]
}
```

### 漏斗分析器 (Funnel Analyzer)

```json
{
  "funnel": {
    "stages": ["Awareness", "Interest", "Consideration", "Intent", "Purchase"],
    "counts": [10000, 5200, 2800, 1400, 420]
  }
}
```

### 活动 ROI 计算器 (Campaign ROI Calculator)

```json
{
  "campaigns": [
    {
      "name": "Spring Email Campaign",
      "channel": "email",
      "spend": 5000.00,
      "revenue": 25000.00,
      "impressions": 50000,
      "clicks": 2500,
      "leads": 300,
      "customers": 45
    }
  ]
}
```

### 输入验证

在运行脚本之前，请验证您的 JSON 是否有效并符合预期的 Schema。常见错误：

- **缺少必需的键**（例如 `journeys`、`funnel.stages`、`campaigns`）→ 脚本退出并显示描述性的 `KeyError`。
- **漏斗数据中的数组长度不匹配**（`stages` 和 `counts` 必须长度一致）→ 抛出 `ValueError`。
- **ROI 数据中的非数字货币值** → 抛出 `TypeError`。

在将 JSON 传递给任何脚本之前，请使用 `python -m json.tool your_file.json` 验证其语法。

---

## 输出格式 (Output Formats)

所有脚本都通过 `--format` 标志支持两种输出格式：

- `--format text`（默认）：供人工查看的易读表格和摘要。
- `--format json`：供集成和流水线使用的机器可读 JSON。

---

## 典型分析流程 (Typical Analysis Workflow)

对于完整的活动评估，请依次运行这三个脚本：

```bash
# 第 1 步 — 归因：了解哪些渠道驱动了转化
python scripts/attribution_analyzer.py campaign_data.json --model time-decay

# 第 2 步 — 漏斗：识别潜在客户在转化路径上的流失位置
python scripts/funnel_analyzer.py funnel_data.json

# 第 3 步 — ROI：计算盈利率并与行业标准进行基准测试
python scripts/campaign_roi_calculator.py campaign_data.json
```

使用归因结果识别表现最佳的渠道，然后针对这些渠道的细分市场进行漏斗分析，最后验证 ROI 指标以优化预算重新分配。

---

## 使用说明 (How to Use)

### 归因分析 (Attribution Analysis)

```bash
# 运行所有 5 种归因模型
python scripts/attribution_analyzer.py campaign_data.json

# 运行特定模型
python scripts/attribution_analyzer.py campaign_data.json --model time-decay

# 为流水线集成提供 JSON 输出
python scripts/attribution_analyzer.py campaign_data.json --format json

# 自定义时间衰减半衰期（默认：7 天）
python scripts/attribution_analyzer.py campaign_data.json --model time-decay --half-life 14
```

### 漏斗分析 (Funnel Analysis)

```bash
# 基础漏斗分析
python scripts/funnel_analyzer.py funnel_data.json

# JSON 输出
python scripts/funnel_analyzer.py funnel_data.json --format json
```

### 活动 ROI 计算 (Campaign ROI Calculation)

```bash
# 计算所有活动的 ROI 指标
python scripts/campaign_roi_calculator.py campaign_data.json

# JSON 输出
python scripts/campaign_roi_calculator.py campaign_data.json --format json
```

---

## 脚本 (Scripts)

### 1. attribution_analyzer.py

实现了五种行业标准的归因模型，用于跨营销渠道分配转化贡献：

| 模型 | 描述 | 最适用于 |
|-------|-------------|----------|
| First-Touch | 100% 贡献归功于首次互动 | 品牌知名度活动 |
| Last-Touch | 100% 贡献归功于最后一次互动 | 直接响应活动 |
| Linear | 所有触点平分贡献 | 均衡的多渠道评估 |
| Time-Decay | 越近的触点获得越多贡献 | 短销售周期 |
| Position-Based | 40/20/40 比例（首次/中间/最后） | 全漏斗营销 |

### 2. funnel_analyzer.py

分析转化漏斗，识别瓶颈和优化机会：

- 阶段到阶段的转化率和流失百分比。
- 自动识别瓶颈（最大的绝对和相对降幅）。
- 整体漏斗转化率。
- 提供多个细分市场时的细分对比。

### 3. campaign_roi_calculator.py

计算全面的 ROI 指标并进行行业基准测试：

- **ROI**: 投资回报率百分比
- **ROAS**: 广告支出回报率
- **CPA**: 单次获取成本
- **CPL**: 单次线索成本
- **CAC**: 客户获取成本
- **CTR**: 点击率
- **CVR**: 转化率（线索到客户）
- 标记低于行业基准的表现欠佳的活动

---

## 参考指南 (Reference Guides)

| 指南 | 位置 | 用途 |
|-------|----------|---------|
| 归因模型指南 | `references/attribution-models-guide.md` | 深入探讨 5 种模型，包含公式、优缺点及选择标准 |
| 活动指标基准 | `references/campaign-metrics-benchmarks.md` | 各渠道和垂直领域的 CTR、CPC、CPM、CPA、ROAS 行业基准 |
| 漏斗优化框架 | `references/funnel-optimization-framework.md` | 各阶段的优化策略、常见瓶颈及最佳实践 |

---

## 最佳实践 (Best Practices)

1. **使用多种归因模型** -- 比较至少 3 种模型以综合评估渠道价值；单一模型无法呈现全貌。
2. **设置合适的追溯期** -- 将时间衰减半衰期与您的平均销售周期长度相匹配。
3. **细分您的漏斗** -- 比较不同细分（渠道、群体、地理位置）以识别绩效驱动因素。
4. **首先与您自己的历史记录进行对比** -- 行业基准提供背景参考，但历史数据是最相关的对比标准。
5. **定期运行 ROI 分析** -- 活动期间每周运行一次，战略评估每月运行一次。
6. **包含所有成本** -- 在计算准确的 ROI 时，除了媒体支出外，还要考虑素材、工具和人工成本。
7. **严格记录 A/B 测试** -- 使用提供的模板确保统计有效性和清晰的决策标准。

---

## 局限性 (Limitations)

- **无统计显著性测试** -- 脚本仅提供描述性指标；P 值计算需要外部工具。
- **仅限标准库** -- 无高级统计库。适用于大多数规模的营销活动，但不适用于超过 10 万条路径的数据集。
- **离线分析** -- 脚本分析静态 JSON 快照；无实时数据连接或 API 集成。
- **单币种** -- 假设所有货币值均为同一币种；不支持货币转换。
- **简化版时间衰减** -- 基于可配置半衰期的指数衰减；未考虑工作日/周末或季节性模式。
- **无跨设备追踪** -- 归因基于提供的路径数据按原样运行；跨设备身份识别必须在前端处理。

## 相关技能 (Related Skills)

- **analytics-tracking**: 用于设置追踪。不用于分析数据（那是本技能的范畴）。
- **ab-test-setup**: 用于设计实验，以测试分析结果揭示的问题。
- **marketing-ops**: 用于将洞察引导至正确的执行技能。
- **paid-ads**: 用于根据分析结果优化广告支出。
