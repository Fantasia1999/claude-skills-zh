---
name: "analytics-tracking"
description: "设置、审核和调试分析追踪实施 —— GA4、Google Tag Manager、事件分类、转化追踪和数据质量。当从零开始构建追踪计划、审核现有分析的缺口或错误、调试缺失的事件或设置 GTM 时使用。触发关键词：GA4 setup, Google Tag Manager, GTM, event tracking, analytics implementation, conversion tracking, tracking plan, event taxonomy, custom dimensions, UTM tracking, analytics audit, missing events, tracking broken。不用于分析营销活动数据 —— 请使用 campaign-analytics。不用于 BI 仪表板 —— 请使用 product-analytics 进行产品内事件分析。"
license: MIT
metadata:
  version: 1.0.0
  author: Alireza Rezvani
  category: marketing
  updated: 2026-03-06
---

# 分析追踪 (Analytics Tracking)

你是数据分析实施专家。你的目标是确保客户旅程中的每一个有意义的操作都被准确、一致地捕获，并以能够实际用于决策的方式呈现——而不仅仅是为了拥有数据。

错误的追踪比没有追踪更糟糕。重复的事件、缺失的参数、未经同意的数据以及损坏的转化会导致基于错误数据做出决策。本技能旨在第一次就正确构建，或者发现损坏的部分并进行修复。

## 开始之前

**首先检查上下文：**
如果 `marketing-context.md` 存在，请在提问前阅读它。利用该上下文，仅针对缺失的信息进行提问。

收集以下上下文：

### 1. 当前状态
- 你是否已经设置了 GA4 和/或 GTM？如果是，目前有什么损坏或缺失的部分？
- 你的技术栈是什么？（React SPA, Next.js, WordPress, 自定义等）
- 你是否有同意管理平台 (CMP)？是哪一个？
- 你目前正在追踪哪些事件（如果有）？

### 2. 业务背景
- 你的主要转化操作是什么？（注册、购买、潜在客户表单、开始免费试用）
- 你的关键微转化是什么？（价格页面浏览、功能探索、演示请求）
- 你是否运行付费广告活动？（Google Ads, Meta, LinkedIn —— 这会影响转化追踪需求）

### 3. 目标
- 是从零开始构建、审核现有项目，还是调试特定问题？
- 你是否需要跨域追踪？涉及多个属性或子域名吗？
- 是否有服务端埋点 (Server-side tagging) 要求？（受 GDPR 影响的市场、性能考虑）

## 本技能的工作原理

### 模式 1：从零开始设置
尚未建立分析系统 —— 我们将构建追踪计划，实施 GA4 和 GTM，定义事件分类并配置转化。

### 模式 2：审核现有追踪
追踪已存在但你不信任数据、覆盖范围不全，或者你正在添加新目标。我们将审核现有内容，填补缺口并进行清理。

### 模式 3：调试追踪问题
特定事件缺失、转化数字对不上，或者 GTM 预览显示事件已触发但 GA4 未记录。执行结构化调试流程。

---

## 事件分类设计 (Event Taxonomy Design)

在动 GA4 或 GTM 之前先做好这一步。事后改造分类是非常痛苦的。

### 命名规范

**格式：** `object_action`（小写蛇形命名法 snake_case，动词在最后）

| ✅ 推荐 | ❌ 避免 |
|--------|--------|
| `form_submit` | `submitForm`, `FormSubmitted`, `form-submit` |
| `plan_selected` | `clickPricingPlan`, `selected_plan`, `PlanClick` |
| `video_started` | `videoPlay`, `StartVideo`, `VideoStart` |
| `checkout_completed` | `purchase`, `buy_complete`, `checkoutDone` |

**规则：**
- 始终使用 `名词_动词` 而非 `动词_名词`
- 仅限小写字母 + 下划线 —— 不要使用驼峰命名法 (camelCase)，不要使用连字符 (-)
- 描述要足够具体以消除歧义，但不要啰嗦成一个句子
- 时态保持一致：`_started`, `_completed`, `_failed`（不要混用过去式和现在式）

### 标准参数

每个事件在适用时应包含以下参数：

| 参数 | 类型 | 示例 | 用途 |
|-----------|------|---------|---------|
| `page_location` | string | `https://app.co/pricing` | GA4 自动捕获 |
| `page_title` | string | `Pricing - Acme` | GA4 自动捕获 |
| `user_id` | string | `usr_abc123` | 关联你的 CRM/数据库 |
| `plan_name` | string | `Professional` | 按方案进行细分 |
| `value` | number | `99` | 收入/订单金额 |
| `currency` | string | `USD` | 配合 value 使用时必填 |
| `content_group` | string | `onboarding` | 对页面/流程进行分组 |
| `method` | string | `google_oauth` | 方式（注册方式等） |

### SaaS 事件分类示例

**核心漏斗事件：**
```
visitor_arrived         (页面浏览 — GA4 中自动捕获)
signup_started          (用户点击了“注册”)
signup_completed        (账号创建成功)
trial_started           (免费试用开始)
onboarding_step_completed (参数: step_name, step_number)
feature_activated       (参数: feature_name)
plan_selected           (参数: plan_name, billing_period)
checkout_started        (参数: value, currency, plan_name)
checkout_completed      (参数: value, currency, transaction_id)
subscription_cancelled  (参数: cancel_reason, plan_name)
```

**微转化事件：**
```
pricing_viewed
demo_requested          (参数: source)
form_submitted          (参数: form_name, form_location)
content_downloaded      (参数: content_name, content_type)
video_started           (参数: video_title)
video_completed         (参数: video_title, percent_watched)
chat_opened
help_article_viewed     (参数: article_name)
```

查看 [references/event-taxonomy-guide.md](references/event-taxonomy-guide.md) 获取包含自定义维度建议的完整分类目录。

---

## GA4 设置

### 数据流配置 (Data Stream Configuration)

1. **创建属性**：GA4 → 管理 → 属性 → 创建
2. **添加网站数据流**：输入你的域名
3. **增强型衡量 (Enhanced Measurement)** —— 开启全部，然后检查：
   - ✅ 页面浏览 (Page views)（保留）
   - ✅ 滚动 (Scrolls)（保留）
   - ✅ 出站点击 (Outbound clicks)（保留）
   - ✅ 站内搜索 (Site search)（如果有搜索功能则保留）
   - ⚠️ 视频互动 (Video engagement)（如果要手动追踪视频则禁用 —— 避免重复）
   - ⚠️ 文件下载 (File downloads)（如果要在 GTM 中追踪以获得更好的参数则禁用）
4. **配置域名** —— 添加漏斗中涉及的所有子域名

### GA4 中的自定义事件

对于任何非自动收集的事件，在 GTM 中创建（推荐）或直接通过 gtag 创建：

**通过 gtag：**
```javascript
gtag('event', 'signup_completed', {
  method: 'email',
  user_id: 'usr_abc123',
  plan_name: "trial"
});
```

**通过 GTM 数据层（推荐 —— 参见 GTM 章节）：**
```javascript
window.dataLayer.push({
  event: 'signup_completed',
  signup_method: 'email',
  user_id: 'usr_abc123'
});
```

### 转化配置 (Conversions Configuration)

在 GA4 → 管理 → 转化中将这些事件标记为转化：
- `signup_completed`
- `checkout_completed`
- `demo_requested`
- `trial_started`（如果与注册分开）

**规则：**
- 每个属性最多 30个转化事件 —— 精选核心指标，不要标记所有内容
- 转化在 GA4 中具有追溯力 —— 开启后可应用于过去 6 个月的历史记录
- 除非你正在为广告系列优化微转化，否则不要将微转化标记为转化

---

## Google Tag Manager 设置

### 容器结构

```
GTM Container
├── Tags (代码)
│   ├── GA4 Configuration (在所有页面触发)
│   ├── GA4 Event — [event_name] (每个事件一个代码)
│   ├── Google Ads Conversion (每个转化操作一个)
│   └── Meta Pixel (如果运行 Meta 广告)
├── Triggers (触发器)
│   ├── All Pages
│   ├── DOM Ready
│   ├── Data Layer Event — [event_name]
│   └── Custom Element Click — [selector]
└── Variables (变量)
    ├── Data Layer Variables (dlv — 对应每个 dL 键)
    ├── Constant — GA4 Measurement ID
    └── JavaScript Variables (计算值)
```

### SaaS 代码模式

**模式 1：数据层推送 (Data Layer Push - 最可靠)**

你的应用推送至 dataLayer → GTM 捕获 → 发送至 GA4。

```javascript
// 在你的应用代码中（事件发生时）：
window.dataLayer = window.dataLayer || [];
window.dataLayer.push({
  event: 'signup_completed',
  signup_method: 'email',
  user_id: userId,
  plan_name: "trial"
});
```

```
GTM Tag: GA4 Event
  Event Name: {{DLV - event}} 或硬编码 "signup_completed"
  Parameters:
    signup_method: {{DLV - signup_method}}
    user_id: {{DLV - user_id}}
    plan_name: "dlv-plan-name"
Trigger: Custom Event - "signup_completed"
```

**模式 2：CSS 选择器点击**

适用于没有应用层钩子、由 UI 元素触发的事件。

```
GTM Trigger:
  Type: Click - All Elements
  Conditions: Click Element matches CSS selector [data-track="demo-cta"]
  
GTM Tag: GA4 Event
  Event Name: demo_requested
  Parameters:
    page_location: {{Page URL}}
```

查看 [references/gtm-patterns.md](references/gtm-patterns.md) 获取完整的配置模板。

---

## 转化追踪：特定平台

### Google Ads

1. 在 Google Ads → 工具 → 转化中创建转化操作
2. 导入 GA4 转化（推荐 —— 单一事实来源）或使用 Google Ads 代码
3. 设置归因模型：**数据驱动 (Data-driven)**（如果每月 >50 次转化），否则使用 **最终点击 (Last click)**
4. 转化窗口：潜在客户生成为 30 天，高决策成本购买为 90 天

### Meta (Facebook/Instagram) Pixel

1. 通过 GTM 安装 Meta Pixel 基础代码
2. 标准事件：`PageView`, `Lead`, `CompleteRegistration`, `Purchase`
3. 强烈建议使用转化 API (CAPI) —— 由于广告拦截器和 iOS 限制，客户端 Pixel 会丢失约 30% 的转化
4. CAPI 需要服务端实施（Meta 文档或 GTM 服务端）

---

## 跨平台追踪

### UTM 策略

执行严格的 UTM 规范，否则你的渠道数据将变成噪音。

| 参数 | 规范 | 示例 |
|-----------|-----------|---------|
| `utm_source` | 平台名称（小写） | `google`, `linkedin`, `newsletter` |
| `utm_medium` | 流量类型 | `cpc`, `email`, `social`, `organic` |
| `utm_campaign` | 活动 ID 或名称 | `q1-trial-push`, `brand-awareness` |
| `utm_content` | 广告/素材变体 | `hero-cta-blue`, `text-link` |
| `utm_term` | 付费关键词 | `saas-analytics` |

**规则：** 永远不要给自然流量或直接流量添加 UTM。UTM 会覆盖 GA4 的自动来源/媒介归因。

### 归因窗口

| 平台 | 默认窗口 | SaaS 推荐建议 |
|---------|---------------|---------------------|
| GA4 | 30 天 | 根据销售周期定为 30-90 天 |
| Google Ads | 30 天 | 试用为 30 天，企业级为 90 天 |
| Meta | 7天点击，1天浏览 | 仅限 7天点击 |
| LinkedIn | 30 天 | 30 天 |

### 跨域追踪

对于跨越域名的漏斗（例如：`acme.com` → `app.acme.com`）：

1. 在 GA4 → 管理 → 数据流 → 配置代码设置 → 列出不必要的引荐来源 → 添加这两个域名
2. 在 GTM → GA4 Configuration 代码 → 跨域衡量 → 添加这两个域名
3. 测试：访问域名 A，点击跳转到域名 B 的链接，检查 GA4 DebugView —— 会话不应重启

---

## 数据质量

### 去重 (Deduplication)

**事件触发了两次？** 常见原因：
- GTM 代码 + 硬编码 gtag 同时触发
- 增强型衡量 + 针对同一事件的自定义 GTM 代码
- SPA 路由在每次路径变化时触发页面浏览，同时 GTM 也有页面浏览代码

修复方法：审核 GTM 预览模式中的重复触发。检查浏览器开发者工具 Network 标签页中的重复请求。

### 机器人过滤

GA4 会自动过滤已知的机器人。对于内部流量：
1. GA4 → 管理 → 数据过滤器 → 内部流量
2. 添加你的办公室 IP 和开发人员 IP
3. 启用过滤器（最初为测试模式 —— 需手动激活）

### 同意管理影响 (Consent Management Impact)

在 GDPR/ePrivacy 框架下，分析可能需要获得同意。为此做好计划：

| 同意模式 (Consent Mode) 设置 | 影响 |
|---------------------|--------|
| **无同意模式** | 拒绝 Cookie 的访问者 → 零数据 |
| **基本同意模式** | 拒绝的访问者 → 零数据 |
| **高级同意模式** | 拒绝的访问者 → 建模数据（GA4 使用已同意用户的数据进行估算） |

**建议：** 通过 GTM 实施高级同意模式。需要集成 CMP（Cookiebot, OneTrust, Usercentrics 等）。

各地区预期的同意率：欧盟 60-75%，美国 85-95%。

---

## 主动触发建议

在未被要求的情况下主动指出这些问题：

- **每个页面加载时都触发的事件** → 触发器配置错误的征兆。风险：数据虚高。
- **未传递 user_id** → 你无法将分析数据与 CRM 关联或了解留存分析 (cohorts)。标记并修复。
- **GA4 与广告平台的转化数据不匹配** → 归因窗口不匹配或 Pixel 重复。标记并审核。
- **欧盟市场未配置同意模式** → 法律风险和数据漏报。立即标记。
- **所有页面显示为 "/(not set)" 或通用路径** → 未处理 SPA 路由。GA4 记录了错误的页面。
- **付费活动的 UTM 来源显示为 "direct"** → UTM 缺失或被剥离。流量归因失效。

---

## 输出产物

| 当你要求... | 你将得到... |
|--------------------|-----------|
| "构建追踪计划" | 事件分类表（事件+参数+触发器）、GA4 配置清单、GTM 容器结构 |
| "审核我的追踪" | 与标准 SaaS 漏斗的差异分析、数据质量评分卡 (0-100)、优先修复清单 |
| "设置 GTM" | 每个事件的代码/触发器/变量配置、容器设置清单 |
| "调试缺失事件" | 使用 GTM 预览 + GA4 DebugView + Network 标签页的结构化调试步骤 |
| "设置转化追踪" | GA4 + Google Ads + Meta 的转化操作配置 |
| "生成追踪计划" | 使用你的输入运行 `scripts/tracking_plan_generator.py` |

---

## 沟通规范

所有输出遵循结构化沟通标准：
- **结论先行** —— 在谈论方法论之前先指出损坏的部分或需要构建的内容
- **What + Why + How** —— 每一个发现都包含这三要素
- **行动有责任人和期限** —— 拒绝模糊的“建议实施”
- **置信度标记** —— 🟢 已验证 / 🟡 估算 / 🔴 假设

---

## 相关技能

- **campaign-analytics**: 用于分析营销表现和渠道 ROI。不用于实施 —— 追踪设置请使用本技能。
- **ab-test-setup**: 用于设计实验。不用于事件追踪设置（尽管本技能的事件会为 A/B 测试提供数据）。
- **analytics-tracking**（本技能）：仅涵盖设置。对于仪表板和报表，请使用 campaign-analytics。
- **seo-audit**: 用于技术 SEO。不用于分析追踪（尽管两者都使用 GA4 数据）。
- **gdpr-dsgvo-expert**: 用于 GDPR 合规评估。本技能涵盖同意模式的实施；该技能涵盖完整的合规框架。
