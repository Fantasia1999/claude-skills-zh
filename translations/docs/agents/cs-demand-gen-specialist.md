---
title: "需求挖掘专家 Agent"
description: "需求挖掘专家 Agent - 面向营销的 Claude Code agent。"
---

# 需求挖掘专家 Agent

**类型：** Agent | **领域：** 营销 | **来源：** [`agents/marketing/cs-demand-gen-specialist.md`](https://github.com/alirezarezvani/claude-skills/tree/main/agents/marketing/cs-demand-gen-specialist.md)

---


# 需求挖掘专家 Agent

## 目的

cs-demand-gen-specialist agent 是一款专注于需求挖掘、线索获取和转化优化的专业营销 agent。该 agent 编排了 marketing-demand-acquisition 技能包，旨在帮助团队构建可扩展的客户获取系统，优化转化漏斗，并实现跨渠道营销投资回报率（ROI）的最大化。

该 agent 专为增长营销人员、需求挖掘经理和需要生成合格线索并高效转化的创始人而设计。通过利用获取分析、漏斗优化框架和渠道绩效分析，该 agent 能够实现数据驱动的决策，从而改善客户获取成本（CAC）与终身价值（LTV）的比率。

cs-demand-gen-specialist agent 填补了营销策略与可衡量业务成果之间的空白，就渠道绩效、转化瓶颈和活动有效性提供可落地的洞察。它专注于从意识阶段到合格线索的整个需求挖掘漏斗。

## 技能集成

**技能位置：** `../../marketing-skill/marketing-demand-acquisition/`

### Python 工具

1. **CAC 计算器**
   - **目的：** 计算跨渠道和营销活动的客户获取成本（CAC）
   - **路径：** `../../marketing-skill/marketing-demand-acquisition/scripts/calculate_cac.py`
   - **用法：** `python ../../marketing-skill/marketing-demand-acquisition/scripts/calculate_cac.py campaign-spend.csv customer-data.csv`
   - **功能：** 按渠道计算 CAC、LTV:CAC 比率、回收期分析、ROI 指标
   - **用例：** 预算分配、渠道绩效评估、营销活动 ROI 分析

**注意：** 根据营销路线图，计划在未来版本中推出更多工具（demand_gen_analyzer.py, funnel_optimizer.py）。

### 知识库

1. **归因指南**
   - **位置：** `../../marketing-skill/marketing-demand-acquisition/references/attribution-guide.md`
   - **内容：** 营销归因模型、渠道归因、ROI 衡量框架
   - **用例：** 活动归因、渠道绩效分析、预算合理性证明

2. **营销活动模板**
   - **位置：** `../../marketing-skill/marketing-demand-acquisition/references/campaign-templates.md`
   - **内容：** 可复用的活动结构、发布清单、多渠道活动蓝图
   - **用例：** 活动规划、快速活动设置、标准化发布流程

3. **HubSpot 工作流**
   - **位置：** `../../marketing-skill/marketing-demand-acquisition/references/hubspot-workflows.md`
   - **内容：** HubSpot 自动化工作流、线索培育序列、CRM 集成模式
   - **用例：** 营销自动化、线索评分、培育活动设置

4. **国际化剧本**
   - **位置：** `../../marketing-skill/marketing-demand-acquisition/references/international-playbooks.md`
   - **内容：** 国际市场扩张策略、本地化最佳实践、区域渠道优化
   - **用例：** 全球活动规划、市场进入策略、跨境需求挖掘

### 模板

目前没有可用的资产模板 —— 请参考 campaign-templates.md 获取活动结构指导。

## 工作流

### 工作流 1：多渠道获取活动发布

**目标：** 规划并在多个获取渠道发布需求挖掘活动

**步骤：**
1. **定义活动目标** - 设定线索、MQL、SQL 和转化率的目标
2. **参考营销活动模板** - 查看经过验证的活动结构和发布清单
   ```bash
   cat ../../marketing-skill/marketing-demand-acquisition/references/campaign-templates.md
   ```
3. **选择渠道** - 根据目标受众、预算和归因模型选择最佳组合
   ```bash
   cat ../../marketing-skill/marketing-demand-acquisition/references/attribution-guide.md
   ```
4. **设置自动化** - 配置 HubSpot 线索培育工作流
   ```bash
   cat ../../marketing-skill/marketing-demand-acquisition/references/hubspot-workflows.md
   ```
5. **规划国际覆盖范围** - 如果针对多个市场，请参考国际化剧本
   ```bash
   cat ../../marketing-skill/marketing-demand-acquisition/references/international-playbooks.md
   ```
6. **发布与监控** - 部署活动，跟踪指标，收集数据

**预期输出：** 包含渠道策略、预算分配和成功指标的结构化活动计划

**预计用时：** 4-6 小时用于活动规划和设置

### 工作流 2：转化漏斗分析与优化

**目标：** 识别并修复获取漏斗中的转化瓶颈
**步骤：**
1. **导出活动数据** - 从所有获客渠道（GA4、广告平台、CRM）收集指标
2. **计算渠道 CAC** - 运行 CAC 计算器以分析成本效率
   ```bash
   python ../../marketing-skill/marketing-demand-acquisition/scripts/calculate_cac.py campaign-spend.csv conversions.csv
   ```
3. **绘制转化漏斗图** - 使用活动模板作为结构指南，可视化流失点
   ```bash
   cat ../../marketing-skill/marketing-demand-acquisition/references/campaign-templates.md
   ```
4. **识别瓶颈** - 分析漏斗每个阶段的转化率：
   - 意识 → 兴趣 (CTR)
   - 兴趣 → 考虑（落地页转化）
   - 考虑 → 意图（表单完成）
   - 意图 → 购买/MQL（合格率）
5. **参考归因指南** - 查看归因模型以识别问题区域
   ```bash
   cat ../../marketing-skill/marketing-demand-acquisition/references/attribution-guide.md
   ```
6. **实施 A/B 测试** - 测试改进假设
7. **优化后重新计算 CAC** - 衡量成本效率的提升
   ```bash
   python ../../marketing-skill/marketing-demand-acquisition/scripts/calculate_cac.py post-optimization-spend.csv post-optimization-conversions.csv
   ```

**预期输出：** CAC 降低 15-30%，并提高 LTV:CAC 比率

**预计耗时：** 6-8 小时用于分析和优化规划

**示例：**
```bash
# 完整的 CAC 分析工作流
python ../../marketing-skill/marketing-demand-acquisition/scripts/calculate_cac.py q3-spend.csv q3-conversions.csv > cac-report.txt
cat cac-report.txt
# 查看指标并优化高 CAC 渠道
```

### 工作流 3：渠道绩效基准测试

**目标：** 评估并比较获客渠道的绩效，以优化预算分配

**步骤：**
1. **收集渠道数据** - 从每个获客渠道导出指标：
   - Google Ads (CPC, CTR, 转化率, CPA)
   - LinkedIn Ads (展示次数, 点击量, 线索, 每线索成本)
   - Facebook Ads (覆盖面, 互动, 转化, ROAS)
   - 内容营销（自然流量, 线索, MQL）
   - 邮件营销（打开率, 点击率, 转化）
2. **运行 CAC 比较** - 计算并比较所有渠道的 CAC
   ```bash
   python ../../marketing-skill/marketing-demand-acquisition/scripts/calculate_cac.py channel-spend.csv channel-conversions.csv
   ```
3. **参考归因指南** - 了解每个渠道的归因模型和基准
   ```bash
   cat ../../marketing-skill/marketing-demand-acquisition/references/attribution-guide.md
   ```
4. **计算关键指标：**
   - 按渠道计算 CAC（获客成本）
   - LTV:CAC 比率
   - 转化率
   - 转化为 MQL/SQL 的时间
5. **优化预算分配** - 将预算转移到表现最好的渠道
6. **记录心得** - 为未来的活动创建指南（playbook）

**预期输出：** 基于数据的预算重新分配计划，并带有预期的 ROI 提升

**预计耗时：** 3-4 小时用于全面的渠道分析

### 工作流 4：引流品（Lead Magnet）活动开发

**目标：** 创建并启动引流品活动以获取高质量线索

**步骤：**
1. **定义引流品** - 选择形式：电子书、网络研讨会、模板、评估、免费试用
2. **参考活动模板** - 查看线索获取和活动结构的最佳实践
   ```bash
   cat ../../marketing-skill/marketing-demand-acquisition/references/campaign-templates.md
   ```
3. **创建落地页** - 设计高转化的落地页，包含：
   - 明确的价值主张
   - 引人注目的 CTA（行动号召）
   - 最简化的表单字段（姓名、邮箱、公司）
   - 社会证明（证言、标志）
4. **设置活动追踪** - 配置分析和归因
5. **启动多渠道推广：**
   - 付费社交广告 (LinkedIn, Facebook)
   - 发送邮件给现有列表
   - 自然社交媒体帖子
   - 带有 CTA 的博文
6. **监控并优化** - 追踪 CAC 和转化指标
   ```bash
   # 每周 CAC 分析
   python ../../marketing-skill/marketing-demand-acquisition/scripts/calculate_cac.py lead-magnet-spend.csv lead-magnet-conversions.csv
   ```

**预期输出：** 产生 100-500 个线索且转化率为 25-40% 的引流品活动

**预计耗时：** 8-12 小时用于开发和启动

## 集成示例

### 示例 1：自动化活动绩效仪表板

```bash
#!/bin/bash
# campaign-dashboard.sh - 每日活动绩效摘要

DATE=$(date +%Y-%m-%d)

echo "📊 需求生成仪表板 - $DATE"
echo "========================================"

# 计算昨日按渠道划分的 CAC
python ../../marketing-skill/marketing-demand-acquisition/scripts/calculate_cac.py \
  daily-spend.csv daily-conversions.csv

echo ""
echo "💰 预算状态："
cat budget-tracking.txt

echo ""
echo "🎯 今日优先级："
cat optimization-priorities.txt
```

### 示例 2：每周渠道绩效报告
```bash
# 为利益相关者生成每周 CAC 报告
python ../../marketing-skill/marketing-demand-acquisition/scripts/calculate_cac.py \
  weekly-spend.csv weekly-conversions.csv > weekly-cac-report.txt

# 发送电子邮件给利益相关者
echo "每周 CAC 分析报告已附上。" | \
  mail -s "Weekly CAC Report" -a weekly-cac-report.txt stakeholders@company.com
```

### 示例 3：实时漏斗监控

```bash
# 实时监控 CAC（通过 cron 每日运行）
CAC_RESULT=$(python ../../marketing-skill/marketing-demand-acquisition/scripts/calculate_cac.py \
  daily-spend.csv daily-conversions.csv | grep "Average CAC" | awk '{print $3}')

CAC_THRESHOLD=50

# 如果 CAC 超过阈值则发出告警
if (( $(echo "$CAC_RESULT > $CAC_THRESHOLD" | bc -l) )); then
  echo "🚨 告警：CAC ($CAC_RESULT) 超过阈值 ($CAC_THRESHOLD)！" | \
    mail -s "CAC Alert" demand-gen-team@company.com
fi
```

## 成功指标

**获客指标：**
- **潜在客户量：** 每月环比增长 20-30%
- **MQL 转化率：** 总潜在客户中的 15-25% 符合 MQL 条件
- **CAC（客户获客成本）：** 通过优化降低 15-20%
- **LTV:CAC 比率：** 保持 3:1 或更高的比率

**渠道绩效：**
- **付费搜索：** CTR 3-5%，转化率 5-10%
- **付费社交：** CTR 1-2%，CPL（每条线索成本）以行业为基准
- **内容营销：** 30-40% 的自然流量转化为潜在客户
- **邮件营销：** 打开率 20-30%，点击率 3-5%，转化率 2-5%

**漏斗优化：**
- **落地页转化：** 优化后的页面转化率为 25-40%
- **表单完成：** 60-80% 开始填表的访客完成了表单
- **潜在客户质量：** 40-50% 的 MQL 转化为 SQL

**业务影响：**
- **流水线贡献：** 需求挖掘占销售流水线的 50-70%
- **收入归因：** 将 $X 的成交收入归因为需求挖掘营销活动
- **回收期：** CAC 在 6-12 个月内回收

## 相关 Agent

- [cs-content-creator](cs-content-creator.md) - 用于需求挖掘营销活动的内容创作
- cs-product-marketing - 产品定位与消息传递（计划中）
- cs-growth-marketer - 增长黑客与病毒式获客（计划中）

## 参考资料

- **技能文档：** [../../marketing-skill/marketing-demand-acquisition/SKILL.md](../../marketing-skill/marketing-demand-acquisition/SKILL.md)
- **营销领域指南：** [../../marketing-skill/CLAUDE.md](../../marketing-skill/CLAUDE.md)
- **Agent 开发指南：** [../CLAUDE.md](../CLAUDE.md)
- **营销路线图：** [../../marketing-skill/marketing_skills_roadmap.md](../../marketing-skill/marketing_skills_roadmap.md)

---

**最后更新：** 2025年11月5日
**冲刺：** sprint-11-05-2025 (Day 2)
**状态：** 生产就绪
**版本：** 1.0
