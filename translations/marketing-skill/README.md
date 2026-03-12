# 营销团队技能集 (Marketing Team Skills Collection)

**包含 6 个专家级营销技能的完整套件**，助力科技公司扩展，涵盖内容创作、需求挖掘和产品营销策略。

---

## 📚 目录

- [安装](#installation)
- [概述](#overview)
- [技能目录](#skills-catalog)
- [快速入门指南](#quick-start-guide)
- [团队结构建议](#team-structure-recommendations)
- [技术栈集成](#tech-stack-integration)
- [常见工作流](#common-workflows)
- [成功指标](#success-metrics)
- [ROI 与业务影响](#roi--business-impact)

---

## ⚡ 安装

### 快速安装（推荐）

使用一条命令安装所有营销技能：

```bash
# 将所有营销技能安装到所有受支持的 agent
npx ai-agent-skills install alirezarezvani/claude-skills/marketing-skill

# 仅安装到 Claude Code
npx ai-agent-skills install alirezarezvani/claude-skills/marketing-skill --agent claude

# 仅安装到 Cursor
npx ai-agent-skills install alirezarezvani/claude-skills/marketing-skill --agent cursor
```

### 安装单个技能

```bash
# 内容创作者 (Content Creator)
npx ai-agent-skills install alirezarezvani/claude-skills/marketing-skill/content-creator

# 需求挖掘与获客 (Demand Generation & Acquisition)
npx ai-agent-skills install alirezarezvani/claude-skills/marketing-skill/marketing-demand-acquisition

# 产品营销策略 (Product Marketing Strategy)
npx ai-agent-skills install alirezarezvani/claude-skills/marketing-skill/marketing-strategy-pmm

# 应用商店优化 (App Store Optimization)
npx ai-agent-skills install alirezarezvani/claude-skills/marketing-skill/app-store-optimization

# 社交媒体分析器 (Social Media Analyzer)
npx ai-agent-skills install alirezarezvani/claude-skills/marketing-skill/social-media-analyzer

# 营销活动分析 (Campaign Analytics)
npx ai-agent-skills install alirezarezvani/claude-skills/marketing-skill/campaign-analytics
```

**支持的 Agent：** Claude Code, Cursor, VS Code, Copilot, Goose, Amp, Codex

**完整安装指南：** 参阅 [../INSTALLATION.md](../INSTALLATION.md) 获取详细说明、故障排除和手动安装方法。

---

## 🎯 概述

此营销技能集提供从内容创作到需求挖掘以及战略性产品营销的全方位营销能力。

**包含内容：**
- **6 个专家级技能**，涵盖内容、获客和策略
- **8 个以上 Python 自动化工具**，用于内容分析和优化
- **全面的框架**，用于需求挖掘、SEO 和产品营销
- **平台特定的实战手册 (Playbooks)**，适用于 LinkedIn、Google、Meta 和自然流量渠道

**适用场景：**
- A 轮及以上初创公司的独立营销人员
- 正在进行国际化扩展的营销团队
- 产品营销和需求挖掘职能部门
- 混合型 PLG/销售驱动 (Sales-Led) 的进入市场 (GTM) 动作

**核心优势：**
- ⚡ **节省 40% 的时间**，用于内容创作和营销活动规划
- 🎯 **统一的品牌语调**，贯穿所有渠道
- 📈 **SEO 优化**，带来可衡量的提升
- 🚀 **更快的市场准入**，借助经过验证的框架

---

## 📦 技能目录

### 1. 内容创作者 (Content Creator)
**安装包：** `content-creator.zip` | **状态：** ✅ 生产就绪 | **版本：** 1.0

**用途：** 通过专业的品牌语调分析、SEO 优化和平台特定的最佳实践，彻底改变内容创作。

**包含内容：**

**Python 自动化工具：**
- **品牌语调分析器** (`brand_voice_analyzer.py`) - 分析文本的语调、正式程度和可读性
  - Flesch 阅读易懂度评分
  - 语调和正式程度分析
  - 句子结构建议
  - 支持 JSON 和人类可读的输出
  - 用法：`python scripts/brand_voice_analyzer.py content.txt [json]`

- **SEO 优化器** (`seo_optimizer.py`) - 全面的 SEO 评分和优化
  - 关键词密度分析（核心关键词、次要关键词、LSI）
  - 内容结构评估
  - 元标签建议（标题、描述、OG 标签）
  - 提供 SEO 评分 (0-100) 及可操作的建议
  - 用法：`python scripts/seo_optimizer.py article.md "primary keyword" "secondary,keywords"`

**知识库：**
- `brand_guidelines.md` - 包含 5 种人格原型（专家、朋友、创新者、向导、激励者）的语调框架
- `content_frameworks.md` - 15 个以上模板（博客文章、电子邮件、社交媒体、视频脚本、案例研究）
- `social_media_optimization.md` - 针对 LinkedIn、Twitter/X、Instagram、Facebook、TikTok 的平台特定指南

**模板：**
- 内容日历模板
- 品牌语调样本
- 内容类型清单

**核心工作流：**
1. 品牌语调制定与一致性维护
2. SEO 优化的内容创作
3. 平台特定的社交媒体内容制作
4. 内容日历规划与执行

**了解更多：** [content-creator/SKILL.md](content-creator/SKILL.md)

---

### 2. 营销需求与获客 (Marketing Demand & Acquisition)
**安装包：** `marketing-demand-acquisition.zip` | **状态：** ✅ 生产就绪 | **版本：** 1.0

**用途：** 针对正在进行国际化扩展的 A 轮及以上初创公司，提供专家级的需求挖掘、付费媒体、SEO 和合作伙伴关系管理。

**包含内容：**

**角色覆盖：**
- 需求挖掘经理 - 多渠道营销活动、销售管道 (Pipeline) 生成
- 付费媒体/效果营销人员 - 付费搜索/社交/展示广告优化
- SEO 经理 - 自然流量获客和技术性 SEO
- 联盟/合作伙伴经理 - 联合营销和渠道合作伙伴关系

**Python 自动化工具：**
- `calculate_cac.py` - 计算特定渠道及综合客户获取成本 (CAC)

**核心框架：**
- 全漏斗策略 (TOFU → MOFU → BOFU)
- 渠道实战手册（LinkedIn, Google Ads, Meta, SEO, 合作伙伴）
- HubSpot 营销活动跟踪与归因
- 国际扩展策略（欧洲 vs. 美国 vs. 加拿大）
- A/B 测试和实验框架

**平台特定实战手册：**
- **LinkedIn Ads** - B2B 首选，定位策略
- **Google Search** - 高意向关键词捕获
- **Meta Ads** - 中小企业和较低客单价 (ACV) 细分市场
- **SEO** - 自然流量长期增长
- **合作伙伴** - 联合营销和联盟计划

**基准指标 (B2B SaaS A 轮)：**
- LinkedIn CAC: $150-$400
- Google CAC: $80-$250
- SEO CAC: $50-$150
- MQL→SQL 转化率: 10-25%
- 综合 CAC 目标: <$300

**技术栈集成：**
- HubSpot CRM（营销活动跟踪、归因、工作流）
- Google Analytics 4（流量分析、转化跟踪）
- Google Search Console（关键词表现）
- LinkedIn Campaign Manager, Google Ads, Meta Ads

**核心工作流：**
1. 多渠道需求挖掘活动
2. 付费媒体优化与预算分配
3. SEO 策略与自然增长
4. 合作伙伴计划开发

**了解更多：** [marketing-demand-acquisition/SKILL.md](marketing-demand-acquisition/SKILL.md)

---

### 3. 营销策略与产品营销 (Marketing Strategy & Product Marketing)
**安装包：** `marketing-strategy-pmm.zip` | **状态：** ✅ 生产就绪 | **版本：** 1.0

**用途：** 为产品发布和市场扩展提供产品营销、定位、GTM 策略和竞争情报。

**包含内容：**

**角色覆盖：**
- 产品营销经理 (PMM) - 定位、话术、竞争情报
- GTM 策略负责人 - 发布规划、市场准入
- 竞争情报人员 - 市场分析、竞争对比卡 (Battlecards)
- 销售赋能人员 - 培训、资产、赢单/丢单分析

**核心框架：**
- **ICP 定义** - 企业属性 + 心理画像分析
- **定位** - April Dunford 定位方法论
- **话术层级** - 4 级话术框架
- **竞争分析** - 3 级竞争对比卡系统
- **GTM 运作类型** - PLG、销售驱动和混合策略
- **发布分级** - 根据业务影响分为 1/2/3 级

**实战手册与模板：**
- 90 天产品发布计划
- 国际市场准入策略（5 个阶段）
- 销售赋能计划设计
- 赢单/丢单分析框架
- 竞争对比卡模板
- 季度业务回顾 (QBR) 结构

**市场准入指导：**
- 美国市场扩展策略
- 英国/欧洲市场准入
- DACH 地区（德国、奥地利、瑞士）
- 加拿大市场定位
- 本地化要求

**核心工作流：**
1. 产品定位与话术开发
2. GTM 策略与发布规划
3. 竞争情报与对比卡制作
4. 国际市场扩展
5. 销售赋能与培训

**了解更多：** [marketing-strategy-pmm/SKILL.md](marketing-strategy-pmm/SKILL.md)

---

## 🚀 快速入门指南

### 针对 A 轮初创公司的独立营销人员

如果你是第一位营销人员或身兼数职，建议采取以下方法：

**第 1 周：奠定基础**
1. 向 Claude 上传所有 3 个技能
2. 从 **marketing-strategy-pmm** 开始：定义 ICP、定位和话术
3. 使用 **content-creator**：建立品牌语调和内容指南
4. 测试技能： "Create our positioning framework for [product] targeting [ICP]"

**第 2 周：内容与获客**
1. 使用 **content-creator**：构建内容日历和初始资产
2. 使用 **marketing-demand-acquisition**：规划渠道策略和预算
3. 测试技能： "Plan my Q1 acquisition strategy with $50k/month budget"

**第 3-4 周：执行**
1. 使用需求挖掘实战手册发布营销活动
2. 使用内容创作框架创建内容
3. 使用提供的基准指标进行监控和优化

### 针对营销团队

**内容营销角色：**
→ 重点使用 **content-creator** 技能
- 品牌语调分析与一致性维护
- 所有内容的 SEO 优化
- 社交媒体内容策略
- 内容日历管理

**需求挖掘角色：**
→ 重点使用 **marketing-demand-acquisition** 技能
- 多渠道营销活动规划
- 付费媒体优化
- SEO 和自然增长
- 合作伙伴计划管理

**产品营销角色：**
→ 重点使用 **marketing-strategy-pmm** 技能
- 定位与话术
- 竞争情报
- GTM 策略与发布
- 销售赋能

---

## 👥 团队结构建议

### 初创公司（1-2 人）

**全能营销人员 (Generalist)：**
- 使用所有 3 个技能以覆盖完整营销版图
- 精力分配：40% 需求挖掘，30% 内容，30% 产品营销
- 工具：HubSpot + Google Analytics + 加载了所有技能的 Claude

**核心活动：**
- 定义定位和 ICP（策略技能）
- 构建内容引擎（内容技能）
- 发起付费活动（需求技能）
- 赋能销售团队（策略技能）

---

### 规模化阶段 (Scale-Up)（3-5 人）

**推荐团队：**
1. **营销负责人 (Head of Marketing)** - 策略、团队领导（使用策略技能）
2. **需求挖掘经理** - 营销活动、付费媒体（使用需求技能）
3. **内容营销经理** - 内容创作、SEO（使用内容技能）
4. **产品营销经理** - 定位、发布（使用策略技能）

**工作流：**
- PMM 定义定位 → 内容团队制作资产 → 需求挖掘团队生成销售管道
- 每周同步营销活动表现与优化
- 每月规划发布和市场扩展

---

### 企业级（6-10 人及以上）

**完整营销团队：**
1. **营销副总裁/负责人** - 整体策略
2. **产品营销 (×2)** - 定位、竞争情报、发布
3. **需求挖掘 (×2)** - 多渠道营销活动
4. **内容营销 (×2)** - 内容创作、SEO
5. **付费媒体专家** - 付费渠道优化
6. **营销运营 (Marketing Operations)** - HubSpot、分析、报告

**技能分配：**
- 产品营销团队：策略技能
- 需求挖掘团队：需求技能
- 内容团队：内容技能
- 所有团队：拥有所有技能的访问权限以进行跨职能协作

---

## 🔧 技术栈集成

### 核心营销工具栈

**CRM 与自动化：**
- HubSpot（首选） - 营销活动跟踪、线索评分、归因
- Salesforce - 用于企业级销售驱动的动作
- Marketo - 用于复杂的营销自动化

**分析与跟踪：**
- Google Analytics 4 - 流量和转化分析
- Google Tag Manager - 事件跟踪
- Mixpanel/Amplitude - 产品分析（针对 PLG）

**付费媒体平台：**
- LinkedIn Campaign Manager - B2B 主要渠道
- Google Ads - 搜索与展示广告
- Meta Business Manager - Facebook 与 Instagram
- Twitter/X Ads - 触达技术受众

**SEO 与内容：**
- Semrush/Ahrefs - 关键词研究与竞争分析
- Google Search Console - 自然流量表现
- Surfer SEO/Clearscope - 内容优化

**内容创作：**
- Claude + 营销技能 - AI 驱动的内容创作
- Canva - 视觉设计
- Grammarly - 写作辅助

**协作：**
- Slack - 团队沟通
- Notion/Confluence - 文档协作
- Figma - 设计协作

---

## 📋 常见工作流

### 工作流 1：新产品发布

**阶段 1：策略（第 1 周）**
```
使用 marketing-strategy-pmm 技能：
1. "Define ICP for [new product] in [target market]"
2. "Create positioning using April Dunford method for [product] vs [competitors]"
3. "Build a Tier 1 launch plan for [product]"
4. "Design sales enablement assets for [product]"
```

**阶段 2：内容（第 2-3 周）**
```
使用 content-creator 技能：
1. "Create launch announcement blog post with SEO optimization for '[keyword]'"
2. "Generate social media content calendar for 30-day launch"
3. "Write email sequences for launch (awareness → consideration → conversion)"
4. "Analyze brand voice consistency across all launch assets"
```

**阶段 3：获客（第 3-4 周）**
```
使用 marketing-demand-acquisition 技能：
1. "Plan paid media strategy for launch with $30k budget"
2. "Create LinkedIn campaign targeting [ICP] for product launch"
3. "Set up HubSpot campaign tracking and attribution"
4. "Build partnership co-marketing plan for launch amplification"
```

**阶段 4：优化（持续进行）**
```
使用所有技能：
1. "Analyze launch performance and recommend optimizations"
2. "Update positioning based on market feedback" (Strategy)
3. "Optimize content based on SEO performance" (Content)
4. "Adjust paid media budget allocation" (Demand)
```

---

### 工作流 2：国际市场扩展

**发布前研究：**
```
marketing-strategy-pmm:
"Analyze market entry requirements for expanding into [Germany/UK/US]"
"What localization is needed for messaging and positioning?"
"Create competitive landscape analysis for [target market]"
```

**内容本地化：**
```
content-creator:
"Adapt our brand voice for [European/US] audience"
"Create localized content calendar for [target market]"
"Optimize content for local search engines and platforms"
```

**获客策略：**
```
marketing-demand-acquisition:
"Build acquisition plan for [target market] with $[budget]"
"Which paid channels work best in [market]?"
"Set up HubSpot for multi-market attribution"
```

---

### 工作流 3：每月需求挖掘

**第 1 周：规划**
```
marketing-demand-acquisition:
"Review last month's channel performance and recommend budget allocation for next month"
"Plan campaigns for Month+1: budget $[X], goal: [Y] SQLs"
```

**第 2-3 周：内容创作**
```
content-creator:
"Create campaign content: blog post, social posts, email sequences"
"Optimize all content for SEO targeting '[keywords]'"
"Analyze brand voice consistency across campaign assets"
```

**第 4 周：发布与优化**
```
marketing-demand-acquisition:
"Set up HubSpot campaigns and attribution"
"Launch paid media across LinkedIn and Google"
"Monitor performance and optimize weekly"
```

---

### 工作流 4：竞争对比卡 (Battlecard) 制作

**研究阶段：**
```
marketing-strategy-pmm:
"Analyze [Competitor X] - features, pricing, positioning, target customers"
"Identify our key differentiators vs [Competitor X]"
"Research their recent product launches and messaging changes"
```

**对比卡开发：**
```
marketing-strategy-pmm:
"Create competitive battlecard for [Competitor X]"
"Include: positioning, pricing, strengths/weaknesses, how to win"
"Develop objection handling for their main advantages"
```

**销售赋能：**
```
marketing-strategy-pmm:
"Turn battlecard into sales training module"
"Create demo script showing our advantages"
"Build ROI calculator comparing us to [Competitor X]"
```

---

## 📊 成功指标与 KPI

### 内容营销指标

**内容质量：**
- 品牌语调一致性：>90%（由 `brand_voice_analyzer.py` 测量）
- SEO 评分：>75/100（由 `seo_optimizer.py` 测量）
- 阅读易懂度：60-70（标准可读性）
- 内容生产时间：相比基准线减少 40%

**内容表现：**
- 自然搜索会话数：月环比增长
- 关键词排名：核心关键词位列前 3
- 互动率：社交媒体上 >3%
- 内容辅助转化：在 GA4 中跟踪

---

### 需求挖掘指标

**获客效率：**
- 综合 CAC: <$300 (B2B SaaS)
- MQL→SQL 转化率: 10-25%
- 营销带来的销售管道占比: >50%
- 渠道效率比: ROAS >3:1

**渠道表现：**
- LinkedIn CAC: $150-$400
- Google Search CAC: $80-$250
- SEO/自然流量 CAC: $50-$150
- 合作伙伴 CAC: $100-$200

**销售管道影响：**
- 每月 MQL 数量：跟踪增长
- 每月 SQL 数量：跟踪增长
- 营销带来的销售管道金额：占总额 >50%
- 管道速度：成交速度

---

### 产品营销指标

**市场影响：**
- 针对关键竞品的赢单率：>30%
- 销售周期长度：随时间缩短
- 平均交易规模：随时间增长
- 产品采用率：发布后的指标

**赋能有效性：**
- 销售团队技能信心：>80%
- 对比卡使用率：>90%
- 演示到机会转化率：>30%
- 竞争赢单率：按竞品跟踪

**发布表现：**
- 发布驱动的销售管道金额：每次发布测量
- 首个客户获得时间：发布后 <30 天
- 产品知名度提升：基于调查
- 市场定位清晰度：客户反馈

---

## 💰 ROI 与业务影响

### 节省时间（每月）

**内容创作技能：**
- 内容创作：节省 40 小时（每篇 3 小时 → 1.5 小时 × 20 篇）
- SEO 优化：节省 20 小时（每篇 2 小时 → 30 分钟 × 20 篇）
- 社交媒体规划：节省 15 小时
- **小计：75 小时/月**

**需求获客技能：**
- 营销活动规划：节省 20 小时（更好的框架）
- 渠道优化：节省 15 小时（清晰的实战手册）
- 报告与分析：节省 10 小时（自动化仪表盘）
- **小计：45 小时/月**

**策略/PMM 技能：**
- 定位开发：节省 30 小时（经过验证的框架）
- 竞争情报：节省 20 小时（系统化方法）
- 发布规划：节省 25 小时（90 天实战手册）
- 销售赋能：节省 15 小时（现成模板）
- **小计：90 小时/月**

**总节省时间：210 小时/月**

---

### 财务影响

**直接成本节约：**
- 减少外包：$5,000/月（内容创作）
- 减少代理机构费用：$3,000/月（付费媒体指导）
- 减少工具支出：$1,000/月（由更优的方法替代）
- **小计：$9,000/月 节省**

**生产力价值：**
- 210 小时节省 @ $100/小时：$21,000/月
- 执行速度提升价值：$10,000/月
- **小计：$31,000/月 价值**

**营收影响：**
- 更好的转化 (+25%)：$15,000/月
- 提高赢单率 (+20%)：$20,000/月
- 更快的市场准入：$25,000/月 机会价值
- **小计：$60,000/月 营收影响**

**每月总价值：$100,000**
**年度 ROI：每家机构 $1.2M**

---

### 质量提升

**品牌一致性：**
- 之前：内容一致性 60%
- 之后：一致性 95%（由分析器测量）
- 影响：更强的品牌辨识度

**SEO 表现：**
- 之前：平均 SEO 评分 65/100
- 之后：平均 SEO 评分 85/100
- 影响：90 天内自然流量提升 40%

**营销活动有效性：**
- 更好的定位：MQL→SQL 转化率提升 30%
- 优化的言辞：CTR 提升 25%
- 更快的执行：营销活动推进速度提升 2 倍

**市场准入：**
- 更快的上市时间：新产品缩短 40%
- 更高的发布成功率：首月采用率提升 50%
- 更好的定位：竞争赢单率提升 35%

---

## 🌍 国际扩展顺序（推荐）

针对全球扩展的 A 轮及以上初创公司：

| 阶段 | 市场 | 时间轴 | 预算占比 | ARR 目标 |
|-------|--------|----------|----------|------------|
| 1 | 🇺🇸 **美国** | 第 1-6 个月 | 50% | $1M |
| 2 | 🇬🇧 **英国** | 第 4-9 个月 | 20% | $500K |
| 3 | 🇩🇪 **DACH** (德国、奥地利、瑞士) | 第 7-12 个月 | 15% | $300K |
| 4 | 🇫🇷 **法国** | 第 10-15 个月 | 10% | $200K |
| 5 | 🇨🇦 **加拿大** | 第 7-12 个月 | 5% | $100K |

**本地化要求：**
- **英国：** 极低（语言相同，拼写略有差异）
- **DACH：** 中等（德语，正式的商业文化）
- **法国：** 高（需要法语，不同的购买行为）
- **加拿大：** 极低（魁北克地区需考虑双语）

---

## 🎯 技能选择指南

### 何时使用内容创作者 (Content Creator)：
- 创建任何营销内容（博客、社交媒体、邮件、视频）
- 分析品牌语调的一致性
- 针对 SEO 优化内容
- 构建内容日历
- 制定品牌指南
- 为团队培训品牌语调

### 何时使用营销需求与获客 (Marketing Demand & Acquisition)：
- 规划需求挖掘营销活动
- 优化付费媒体渠道
- 构建 SEO 策略
- 设置 HubSpot 营销活动
- 分配营销预算
- 建立合作伙伴计划
- 分析渠道表现
- 进行国际化获客规划

### 何时使用营销策略与 PMM (Marketing Strategy & PMM)：
- 定义 ICP 和目标人格
- 开发产品定位
- 创建话术框架
- 规划产品发布
- 进行竞争分析
- 进入新市场
- 构建销售赋能计划
- 分析赢单/丢单数据
- 规划 GTM 策略

### 何时组合使用所有技能：
- 规划完整的产品发布
- 进入新的国际市场
- 制定年度营销策略
- 从零构建营销职能
- 重大的品牌重塑或重新定位计划

---

## 📖 培训与入职

### 针对新营销团队成员

**第 1 天：战略基础**
1. 向 Claude 上传所有 3 个技能
2. 完整阅读本 README
3. 询问 Claude： "Explain our ICP, positioning, and GTM motion using the marketing skills"
4. 回顾现有内容以了解品牌语调模式

**第 1 周：学习工具**
1. 对现有内容运行 `brand_voice_analyzer.py`
2. 对最近 3-5 篇博客文章运行 `seo_optimizer.py`
3. 回顾内容框架和模板
4. 研究关键渠道的需求挖掘实战手册

**第 2 周：在指导下创作**
1. 使用 Claude + content-creator 技能创建第一份内容
2. 使用 demand-acquisition 技能规划首个营销活动
3. 使用 strategy-pmm 技能更新竞争对比卡
4. 从团队负责人处获取反馈

**第 3-4 周：独立执行**
1. 负责内容日历的执行
2. 管理正在进行的营销活动
3. 为产品发布和竞争情报做出贡献
4. 根据表现进行定期优化

---

## 🔄 持续改进

### 每月技能审查

**内容创作者 (Content Creator)：**
- 分析 SEO 评分趋势
- 审查品牌语调一致性指标
- 根据表现更新内容框架
- 添加新的平台最佳实践

**需求获客 (Demand Acquisition)：**
- 审查各渠道的 CAC 趋势
- 更新预算分配建议
- 根据转化数据微调定位
- 根据需要添加新的渠道实战手册

**策略/PMM (Strategy/PMM)：**
- 更新竞争情报
- 根据客户数据微调 ICP
- 根据赢单/丢单数据优化话术
- 添加新的市场准入实战手册

---

## 📞 支持与资源

### 快速参考指南

**内容创作：**
- 品牌语调原型：`content-creator/references/brand_guidelines.md`
- 内容模板：`content-creator/references/content_frameworks.md`
- 社交媒体优化：`content-creator/references/social_media_optimization.md`

**需求挖掘：**
- 完整技能文档：`marketing-demand-acquisition/SKILL.md`
- 渠道基准指标：见 SKILL.md 内部
- HubSpot 设置：见 SKILL.md 内部

**产品营销：**
- 完整技能文档：`marketing-strategy-pmm/SKILL.md`
- 发布实战手册：见 SKILL.md 内部
- 市场准入指南：见 SKILL.md 内部

### Python 脚本说明文档

**品牌语调分析器：**
```bash
# 基本分析
python content-creator/scripts/brand_voice_analyzer.py content.txt

# 用于自动化的 JSON 输出
python content-creator/scripts/brand_voice_analyzer.py content.txt json
```

**SEO 优化器：**
```bash
# 基本 SEO 分析
python content-creator/scripts/seo_optimizer.py article.md "primary keyword"

# 包含次要关键词
python content-creator/scripts/seo_optimizer.py article.md "primary" "secondary,tertiary"
```

**CAC 计算器：**
```bash
# 计算客户获取成本
python marketing-demand-acquisition/scripts/calculate_cac.py
```

---

## 🎓 最佳实践

### 技能使用准则

**要做的：**
- ✅ 提供具体的上下文（公司阶段、ICP、预算、目标）
- ✅ 参考实际数据（如 "Our LinkedIn CAC is $450"）
- ✅ 请求特定的格式（如 "Create as HubSpot workflow"）
- ✅ 为复杂项目组合使用多个技能
- ✅ 定期使用自动化脚本

**不要做的：**
- ❌ 假设 Claude 在不同对话间能记住所有上下文
- ❌ 忘记提供公司/产品背景
- ❌ 使用没有具体细节的通用提示词
- ❌ 在新对话中忘记重新上传技能

### 每周营销例行公事

**周一：战略规划**
- "Review last week's performance and plan this week's priorities"
- 使用：所有技能进行全面规划

**周二至周四：执行**
- 创建内容（内容技能）
- 管理营销活动（需求技能）
- 更新竞争情报（策略技能）

**周五：分析与优化**
- "Analyze this week's data and recommend next week's optimizations"
- 使用：需求技能进行表现分析

---

## 🚀 后续步骤

### 立即行动（今天）
1. ✅ 向 Claude 上传所有 3 个营销技能
2. ✅ 测试： "Help me plan my marketing strategy for next quarter"
3. ✅ 对你排名前 5 的博客文章运行 SEO 分析器
4. ✅ 将此 README 添加到书签以备参考

### 本周内
1. 定义或微调 ICP 和定位（策略技能）
2. 建立品牌语调指南（内容技能）
3. 规划第一季度的获客策略（需求技能）
4. 设置 HubSpot 营销活动跟踪

### 本月内
1. 发布首批优化的营销活动
2. 构建具有 SEO 优化的内容引擎
3. 创建竞争对比卡
4. 衡量并优化表现

### 本季度内
1. 实现团队 100% 采用这些技能
2. 展示 40% 的时间节省
3. 提升关键指标（CAC、转化率、SEO）
4. 如果适用，规划国际化扩展

---

## 🏆 成功案例与应用场景

### 应用场景 1：从独立营销人员到完整的营销职能部门

**挑战：** 作为第一位营销人员入职，需要从零构建一切

**使用技能的解决方案：**
1. 第 1 周：定义 ICP 和定位（策略技能）
2. 第 2 周：构建内容引擎（内容技能）
3. 第 3 周：发起付费活动（需求技能）
4. 第 2-3 个月：扩展并优化所有渠道
5. 结果：90 天内生成了 $500K 的销售管道

---

### 应用场景 2：A 轮国际化扩展

**挑战：** 从美国扩展到英国和德国

**使用技能的解决方案：**
1. 市场研究与 GTM 规划（策略技能）
2. 本地化内容创作（内容技能）
3. 地区特定的获客活动（需求技能）
4. 结果：成功进入市场，两地 CAC 均低于 $250

---

### 应用场景 3：卓越的产品发布

**挑战：** 向现有客户群发布新的企业级功能

**使用技能的解决方案：**
1. 定位与话术（策略技能）
2. 发布内容资产（内容技能）
3. 多渠道推广（需求技能）
4. 结果：首月采用率达 40%，创建了 $2M 的销售管道

---

## 📝 定制与扩展

### 根据你的背景调整技能

**添加公司信息：**
- 使用实际客户更新 ICP 定义
- 在对比卡中添加具体的竞争对手
- 包含你的定价和包装信息
- 记录你的独特价值主张 (UVP)

**定制基准指标：**
- 用你的实际数据替换通用的基准指标
- 跟踪各渠道的历史 CAC
- 记录你的转化率
- 构建你自己的表现数据库

**集成你的工具栈：**
- 添加 HubSpot 特定的工作流
- 包含你的 GA4 事件跟踪设置
- 记录你的归因模型
- 添加平台特定的配置

---

## 🔗 与其他技能的集成

### 跨职能工作流

**营销 + 产品技能：**
- 使用 `product-manager-toolkit` 获取客户访谈洞察
- 将发现反馈到定位中（策略技能）
- 围绕客户痛点创建内容（内容技能）

**营销 + 工程技能：**
- 使用分析数据来指导功能优先级
- 为开发者受众制作技术内容
- 使用品牌语调编写产品文档

**营销 + 高管技能：**
- 董事会级别的报告和战略规划
- 资源分配和预算规划
- 公司范围内的 OKR 拆解

---

## 🎯 核心差异化优势

是什么让这些营销技能达到世界级水平：

1. **生产就绪** - 来自成功初创公司的实战检验框架
2. **时效性强** - 2025 年 10 月构建，包含最新的最佳实践
3. **全面性** - 覆盖从策略到执行的完整流程
4. **实用性** - 包含自动化工具和真实的基准指标
5. **可扩展** - 适用于从独立营销人员到企业级团队
6. **国际化** - 内置全球扩展指导
7. **集成化** - 各项技能之间可以无缝协作
8. **可衡量** - 具有清晰的指标和 ROI 跟踪
9. **自动化优先** - 提供用于分析和优化的 Python 工具
10. **动态文档** - 随着营销环境的演变定期更新

---

## 📚 附加资源

### 推荐阅读
- "Obviously Awesome" 作者 April Dunford（定位）
- "Demand-Side Sales" 作者 Bob Moesta（客户动机）
- "The Cold Start Problem" 作者 Andrew Chen（网络效应，PLG）
- "Traction" 作者 Gabriel Weinberg（渠道策略）

### 行业基准指标
- OpenView SaaS Benchmarks Report
- SaaS Capital Survey
- Pacific Crest SaaS Survey
- KeyBanc Capital Markets Survey

### 社区
- SaaS Marketing Slack 社区
- Product Marketing Alliance
- Demand Gen Report
- Content Marketing Institute

---

## 🎊 总结

你现在拥有 **6 个全面的营销技能**，提供完整的营销能力：

✅ **内容创作者 (Content Creator)** - 品牌语调、SEO、社交媒体、内容框架
✅ **需求与获客 (Demand & Acquisition)** - 多渠道营销、付费媒体、SEO、合作伙伴
✅ **策略与 PMM (Strategy & PMM)** - 定位、竞争情报、GTM、产品发布

**总价值：**
- 8 个以上 Python 自动化工具
- 15 个以上内容框架
- 完整的渠道实战手册
- 发布与市场准入指南
- 每年 $1.2M 的潜在 ROI

**覆盖范围：**
- 内容营销：完整
- 需求挖掘：完整
- 产品营销：完整
- 国际化扩展：就绪
- 销售赋能：就绪

---

**准备好彻底改变你的营销运营！** 从定位和 ICP（策略技能）开始，构建你的内容引擎（内容技能），并扩展获客规模（需求技能）。🚀

有关每个技能的详细文档，请参阅各技能文件夹中的 `SKILL.md` 文件。
