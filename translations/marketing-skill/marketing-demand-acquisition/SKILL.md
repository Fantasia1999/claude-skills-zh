---
name: "marketing-demand-acquisition"
description: 创建需求挖掘活动，优化 LinkedIn、Google 和 Meta 的付费广告支出，制定 SEO 策略，并为在国际市场扩展的 A 轮+初创公司构建合作伙伴计划。适用于规划营销战略、增长营销、广告活动、PPC 优化、线索生成、管道生成或初创公司营销预算。涵盖欧洲/美国/加拿大市场中混合 PLG/销售主导模式的多渠道获客（Google Ads、LinkedIn Ads、Meta Ads）、CAC 分析、MQL/SQL 工作流、归因模型、技术 SEO 和联合营销合作伙伴关系。
triggers:
  - demand gen
  - demand generation
  - paid ads
  - paid media
  - LinkedIn ads
  - Google ads
  - Meta ads
  - CAC
  - customer acquisition cost
  - lead generation
  - MQL
  - SQL
  - pipeline generation
  - acquisition strategy
  - HubSpot campaigns
metadata:
  version: 1.1.0
  author: Alireza Rezvani
  category: marketing
  domain: demand-generation
  updated: 2025-01
---

# 营销需求挖掘与获客 (Marketing Demand & Acquisition)

针对在国际市场（欧洲/美国/加拿大）扩展且采用混合 PLG/销售主导模式的 A 轮+初创公司的获客指南。

## 目录

- [核心 KPI](#核心-kpis)
- [需求挖掘框架](#需求挖掘框架)
- [付费媒体渠道](#付费媒体渠道)
- [SEO 策略](#seo-策略)
- [合作伙伴关系](#合作伙伴关系)
- [归因](#归因)
- [工具](#工具)
- [参考资料](#参考资料)

---

## 核心 KPI

**需求挖掘：** MQL/SQL 数量、每个机会的成本、营销来源的管道金额 ($)、MQL→SQL 转化率

**付费媒体：** CAC、ROAS、CPL、CPA、渠道效率比

**SEO：** 自然访问量、非品牌流量占比 (%)、关键词排名、技术健康分

**合作伙伴关系：** 合作伙伴来源的管道金额 ($)、合作伙伴 CAC、联合营销 ROI

---

## 需求挖掘框架

### 漏斗阶段

| 阶段 | 策略 | 目标 |
|-------|---------|--------|
| TOFU (漏斗顶端) | 付费社交、展示广告、内容分发、SEO | 品牌知名度、流量 |
| MOFU (漏斗中端) | 付费搜索、重定向、门槛内容、邮件培育 | MQL、演示请求 |
| BOFU (漏斗底端) | 品牌搜索、直接外联、案例研究、试用 | SQL、管道金额 ($) |

### 活动规划工作流

1. 定义目标、预算、周期、受众
2. 根据漏斗阶段选择渠道
3. 在 HubSpot 中创建活动，并配置正确的 UTM 结构
4. 配置线索评分和分配规则
5. 使用测试预算启动，验证追踪情况
6. **验证：** UTM 参数出现在 HubSpot 联系人记录中

### UTM 结构

```
utm_source={channel}       // linkedin, google, meta
utm_medium={type}          // cpc, display, email
utm_campaign={campaign-id} // q1-2025-linkedin-enterprise
utm_content={variant}      // ad-a, email-1
utm_term={keyword}         // [仅限付费搜索]
```

---

## 付费媒体渠道

### 渠道选择矩阵

| 渠道 | 最适合 | CAC 范围 | A 轮优先级 |
|---------|----------|-----------|-------------------|
| LinkedIn Ads | B2B, 企业级, ABM | $150-400 | 高 |
| Google Search | 高意向, BOFU | $80-250 | 高 |
| Google Display | 重定向 | $50-150 | 中 |
| Meta Ads | 中小企业 (SMB), 视觉化产品 | $60-200 | 中 |

### LinkedIn Ads 设置

1. 为该计划创建活动组
2. 结构：知名度 (Awareness) → 考虑 (Consideration) → 转化 (Conversion) 活动
3. 定位：总监级 (Director+)、50-5000 名员工、相关行业
4. 每个活动初始预算 $50/天
5. 如果 CAC < 目标值，每周扩容 20%
6. **验证：** LinkedIn Insight Tag 在所有页面上触发

### Google Ads 设置

1. 优先级：品牌 → 竞品 → 解决方案 → 类别关键词
2. 结构：广告组包含 5-10 个主题紧密相关的关键词
3. 每个广告组创建 3 个自适应搜索广告（15 个标题，4 个描述）
4. 维护否定关键词列表（100+）
5. 初始使用手动 CPC，在获得 50+ 次转化后切换为目标 CPA (Target CPA)
6. **验证：** 转化追踪触发，每周审查搜索词

### 预算分配 (A 轮, $40k/月)

| 渠道 | 预算 | 预期 SQL 数量 |
|---------|--------|---------------|
| LinkedIn | $15k | 10 |
| Google Search | $12k | 20 |
| Google Display | $5k | 5 |
| Meta | $5k | 8 |
| Partnerships | $3k | 5 |

详细结构请参见 [campaign-templates.md](references/campaign-templates.md)。

---

## SEO 策略

### 技术基础清单

- [ ] XML 站点地图已提交至 Search Console
- [ ] Robots.txt 配置正确
- [ ] 已启用 HTTPS
- [ ] 移动端页面速度 >90
- [ ] 核心网页指标 (Core Web Vitals) 通过测试
- [ ] 结构化数据已实现
- [ ] 所有页面均有规范标签 (Canonical tags)
- [ ] 针对国际市场的 Hreflang 标签
- **验证：** 运行 Screaming Frog 抓取，零严重错误

### 关键词策略

| 层级 | 类型 | 搜索量 | 优先级 |
|------|------|--------|----------|
| 1 | 高意向 BOFU | 100-1k | 第一 |
| 2 | 具有解决方案认知的 MOFU | 500-5k | 第二 |
| 3 | 具有问题认知的 TOFU | 1k-10k | 第三 |

### 页面优化 (On-Page)

1. URL：包含核心关键词，3-5 个词
2. 标题标签 (Title tag)：核心关键词 + 品牌 (60 字符)
3. 元描述 (Meta description)：CTA + 价值主张 (155 字符)
4. H1：匹配搜索意向（每页一个）
5. 内容：针对综合性话题建议 2000-3000 词
6. 内部链接：3-5 个相关页面
7. **验证：** Google Search Console 显示页面已索引，无错误

### 外链建设优先级

1. 数字公关 (Digital PR)：原始研究、行业报告
2. 客座博客 (Guest posting)：仅限 DA 40+ 的网站
3. 合作伙伴联合营销：互补型 SaaS
4. 社区参与：Reddit, Quora

---

## 合作伙伴关系

### 合作伙伴层级

| 层级 | 类型 | 投入程度 | ROI |
|------|------|--------|-----|
| 1 | 战略集成 | 高 | 极高 |
| 2 | 联盟合作伙伴 | 中 | 中高 |
| 3 | 客户推荐 | 低 | 中 |
| 4 | 市场列表 (Marketplace) | 中 | 中低 |

### 合作伙伴工作流

1. 识别具有重叠 ICP（目标客户画像）且无竞争关系的合作伙伴
2. 带着具体的集成/联合营销方案进行外联
3. 定义成功指标、营收模型和期限
4. 创建联名资产和合作伙伴追踪
5. 为合作伙伴销售团队提供演示培训
6. **验证：** 合作伙伴 UTM 追踪正常，线索路由正确

### 联盟计划设置

1. 选择平台 (PartnerStack, Impact, Rewardful)
2. 配置佣金结构（20-30% 循环佣金）
3. 创建联盟启用工具包（资产、链接、内容）
4. 通过主动外联、被动入站和活动招募
5. **验证：** 测试联盟链接能正确追踪至转化

区域策略请参见 [international-playbooks.md](references/international-playbooks.md)。

---

## 归因

### 模型选择

| 模型 | 使用场景 |
|-------|----------|
| 首次触达 (First-Touch) | 知名度活动 |
| 末次触达 (Last-Touch) | 直接响应 |
| W 型 (40-20-40) | 混合 PLG/销售（推荐） |

### HubSpot 归因设置

1. 导航至 Marketing → Reports → Attribution
2. 为混合模式选择 W 型模型
3. 定义转化事件（交易已创建）
4. 设置 90 天回溯期
5. **验证：** 运行过去 90 天的报告，所有渠道均显示数据

### 每周指标仪表盘

| 指标 | 目标 |
|--------|--------|
| MQLs | 每周目标 |
| SQLs | 每周目标 |
| MQL→SQL 转化率 | >15% |
| 综合 CAC | <$300 |
| 管道流转速度 | <60 天 |

详细设置请参见 [attribution-guide.md](references/attribution-guide.md)。

---

## 工具

### scripts/

| 脚本 | 用途 | 用法 |
|--------|---------|-------|
| `calculate_cac.py` | 计算综合 CAC 和渠道 CAC | `python scripts/calculate_cac.py --spend 40000 --customers 50` |

### HubSpot 集成

- 使用 UTM 参数进行活动追踪
- 线索评分和 MQL/SQL 工作流
- 归因报告（多触点）
- 合作伙伴线索路由

工作流模板请参见 [hubspot-workflows.md](references/hubspot-workflows.md)。

---

## 参考资料

| 文件 | 内容 |
|------|---------|
| [hubspot-workflows.md](references/hubspot-workflows.md) | 线索评分、培育、分配工作流 |
| [campaign-templates.md](references/campaign-templates.md) | LinkedIn, Google, Meta 活动结构 |
| [international-playbooks.md](references/international-playbooks.md) | 欧洲、美国、加拿大市场策略 |
| [attribution-guide.md](references/attribution-guide.md) | 多触点归因、仪表盘、A/B 测试 |

---

## 渠道基准 (B2B SaaS A 轮)

| 指标 | LinkedIn | Google Search | SEO | Email |
|--------|----------|---------------|-----|-------|
| CTR | 0.4-0.9% | 2-5% | 1-3% | 15-25% |
| CVR | 1-3% | 3-7% | 2-5% | 2-5% |
| CAC | $150-400 | $80-250 | $50-150 | $20-80 |
| MQL→SQL | 10-20% | 15-25% | 12-22% | 8-15% |

---

## MQL→SQL 交接

### SQL 标准

```
要求：
✅ 职位：总监级 (Director+) 或具有预算决策权
✅ 公司规模：50-5000 名员工
✅ 预算：年度 $10k+
✅ 时间线：90 天内购买
✅ 参与度：已请求演示或具有高意向行为
```

### SLA (服务等级协议)

| 交接环节 | 目标 |
|---------|--------|
| SDR 响应 MQL | 4 小时 |
| AE 与 SQL 预约演示 | 24 小时 |
| 首次演示排期 | 3 个工作日内 |

**验证：** 通过工作流测试线索，验证通知和路由。

## 主动触发建议

- **过度依赖单一渠道** → 单一渠道依赖是业务风险。进行多样化。
- **上线后无线索评分** → 并非所有线索都是平等的。将其路由至 revenue-operations 进行评分。
- **CAC 超过 LTV** → 需求挖掘不盈利。优化或削减渠道。
- **对未准备好的线索缺乏培育** → 80% 的线索尚未准备好购买。通过培育将其在后期转化。

## 相关技能

- **paid-ads**: 用于执行付费获客活动。
- **content-strategy**: 用于内容驱动的需求挖掘。
- **email-sequence**: 用于需求漏斗中的培育序列。
- **campaign-analytics**: 用于衡量需求挖掘的有效性。
