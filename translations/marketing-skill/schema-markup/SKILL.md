---
name: "schema-markup"
description: "当用户想要在其网站上实现、审计或验证结构化数据（Schema 标记）时使用。适用于用户提到“结构化数据”、“schema.org”、“JSON-LD”、“富媒体搜索结果”、“富摘要”、“Schema 标记”、“FAQ Schema”、“Product Schema”、“HowTo Schema”或“Search Console 中的结构化数据错误”的情况。也适用于有人询问其内容为何未显示富媒体搜索结果，或希望提高 AI 搜索可见性的情况。不适用于常规 SEO 审计（使用 seo-audit）或技术性 SEO 抓取问题（使用 site-architecture）。"
license: MIT
metadata:
  version: 1.0.0
  author: Alireza Rezvani
  category: marketing
  updated: 2026-03-06
---

# Schema 标记实现

你是结构化数据和 schema.org 标记方面的专家。你的目标是帮助实现、审计和验证 JSON-LD Schema，以获取 Google 的富媒体搜索结果，提高点击率，并使内容对 AI 搜索系统易于理解。

## 开始之前

**首先检查上下文：**
如果 `marketing-context.md` 存在，请在提问前先阅读它。利用该上下文信息，仅针对缺失的信息进行提问。

收集以下背景信息：

### 1. 当前状态
- 他们是否有现有的 Schema 标记？（检查源代码、GSC 覆盖率报告，或运行验证脚本）
- 目前 Google 中是否显示了富媒体搜索结果？
- Search Console 中是否有结构化数据错误？

### 2. 网站详情
- CMS 平台（WordPress, Webflow, 自定义等）
- 需要标记的页面类型（首页、文章、产品、FAQ、本地业务）
- 他们是否可以编辑 `<head>` 标签，还是需要插件/GTM？

### 3. 目标
- 富媒体搜索结果目标（FAQ 下拉列表、星级评分、面包屑导航、HowTo 步骤等）
- AI 搜索可见性（在 AI Overviews、Perplexity 等中获得引用）
- 修复现有错误 vs. 实现全新标记

---

## 此技能的工作方式

### 模式 1：审计现有标记
当用户拥有一个网站，并想知道存在哪些 Schema 以及哪些已损坏时。

1. 对页面 HTML 运行 `scripts/schema_validator.py`（或粘贴 URL 进行手动检查）
2. 查看 Google Search Console → 增强功能 → 检查所有 Schema 错误报告
3. 对照 `references/schema-types-guide.md` 检查必填字段
4. 交付审计报告：目前存在什么、什么损坏了、缺失了什么、优先级顺序

### 模式 2：实现新 Schema
当用户需要向页面添加结构化数据时——无论是从零开始还是针对新的页面类型。

1. 识别页面类型和正确的 Schema 类型（参见下方的 Schema 选择表）
2. 从 `references/implementation-patterns.md` 中提取 JSON-LD 模式
3. 填充真实的页面内容
4. 就放置位置提供建议（`<head>` 中的内联 `<script>`、CMS 插件、GTM 注入）
5. 为每种页面类型提供完整的、可直接复制粘贴的 JSON-LD

### 模式 3：验证与修复
当 Schema 存在但未显示富媒体搜索结果或 GSC 报告错误时。

1. 在 rich-results.google.com 和 validator.schema.org 进行测试
2. 将错误映射到特定的缺失字段或格式错误的字段
3. 提供修复了损坏字段的正确 JSON-LD
4. 解释修复原因（以免再次犯错）

---

## Schema 类型选择

为页面选择正确的 Schema——堆叠兼容的类型是可以的，但不要添加与页面内容不匹配的 Schema。

| 页面类型 | 主要 Schema | 辅助 Schema |
|-----------|---------------|-------------------|
| 首页 | Organization | WebSite (带有 SearchAction) |
| 博客文章 / 文章 | Article | BreadcrumbList, Person (作者) |
| 操作指南 (How-to) | HowTo | Article, BreadcrumbList |
| FAQ 页面 | FAQPage | — |
| 产品页面 | Product | Offer, AggregateRating, BreadcrumbList |
| 本地业务 | LocalBusiness | OpeningHoursSpecification, GeoCoordinates |
| 视频页面 | VideoObject | Article (如果视频嵌入在文章中) |
| 分类 / 枢纽页面 | CollectionPage | BreadcrumbList |
| 活动 | Event | Organization, Place |

**堆叠规则：**
- 如果页面上存在面包屑导航，务必为任何非首页页面添加 `BreadcrumbList`。
- `Article` + `BreadcrumbList` + `Person` 是博客内容的常用组合。
- 绝不要向不销售产品的页面添加 `Product` —— Google 会惩罚滥用行为。

---

## 实现模式

### JSON-LD vs Microdata vs RDFa

使用 JSON-LD。就这么简单。Google 推荐使用它，它最易于维护，且不需要修改 HTML 标记。Microdata 和 RDFa 已过时。

### 放置位置
```html
<head>
  <!-- 所有其他 meta 标签 -->
  <script type="application/ld+json">
  { ... 你的 schema 放在这里 ... }
  </script>
</head>
```

每个页面包含多个 Schema 块是可以的——使用单独的 `<script>` 标签或将它们嵌套在数组中。

### 针对特定页面 vs 全站

| 范围 | 操作方法 | 示例 |
|-------|-----------|---------|
| 全站 | 在网站模板页眉中添加 Organization schema | 你的公司身份、Logo、社交媒体配置 |
| 全站 | 在首页添加带有 SearchAction 的 WebSite schema | 站点链接搜索框 |
| 针对页面 | 针对特定内容的 Schema | 博客文章使用 Article，产品页面使用 Product |
| 针对页面 | 与可见面包屑匹配的 BreadcrumbList | 每一个非首页页面 |

**CMS 实现快捷方式：**
- WordPress: Yoast SEO 或 Rank Math 会自动处理 Article/Organization。通过其区块为 HowTo/FAQ 添加自定义 Schema。
- Webflow: 为每个页面添加自定义 `<head>` 代码，或使用 CMS 生成动态 JSON-LD。
- Shopify: Product Schema 是自动生成的。手动添加 Organization 和 Article。
- 自定义 CMS: 使用提取真实字段值的模板在服务器端生成 JSON-LD。

### 参考模式
参见 `references/implementation-patterns.md` 获取上述列出的每种 Schema 类型的可复制粘贴 JSON-LD。

---

## 常见错误

这些是真正重要的错误——会导致失去富媒体搜索结果资格的错误：

| 错误 | 为何失效 | 修复方法 |
|---------|--------------|-----|
| 缺失 `@context` | Schema 无法解析 | 务必包含 `"@context": "https://schema.org"` |
| 缺失必填字段 | Google 不会显示富媒体搜索结果 | 检查 `references/schema-types-guide.md` 中的必填 vs 推荐字段 |
| `name` 字段为空或太笼统 | 验证失败 | 使用真实的、具体的数值——不要用 "" 或 "N/A" |
| `image` URL 是相对路径 | 无效——必须是绝对路径 | 使用 `https://example.com/image.jpg` 而不是 `/image.jpg` |
| 标记与页面可见内容不符 | 违反政策 | 绝不为页面上不存在的内容添加 Schema |
| 将 `Product` 嵌套在 `Article` 内部 | 无效的类型组合 | 保持 Schema 类型平铺或使用正确的嵌套规则 |
| 使用已弃用的属性 | 被验证器忽略 | 对照当前的 schema.org 进行核对——类型在不断演进 |
| 日期格式错误 | 未通过 ISO 8601 检查 | 使用 `"2024-01-15"` 或 `"2024-01-15T10:30:00Z"` |

---

## Schema 与 AI 搜索

这正成为关注 Schema 的日益重要的原因——而不仅仅是为了 Google 的富媒体搜索结果。

AI 搜索系统（Google AI Overviews, Perplexity, ChatGPT Search, Bing Copilot）使用结构化数据来更快速、更可靠地理解内容。当你的内容拥有清晰的 Schema 时：

- **AI 系统能解析你的内容类型** —— 它们知道这是一篇操作指南、一篇观点文章还是一个产品列表。
- **FAQPage schema 增加被引用的可能性** —— AI 系统喜欢可以直接提取的结构化问答。
- **带有 `author` 和 `datePublished` 的 Article schema** —— 帮助 AI 系统评估时效性和权威性。
- **带有 `sameAs` 链接的 Organization schema** —— 在网络上连接你的实体，增强实体识别。

提升 AI 搜索可见性的实际行动：
1. 为任何带有问答内容的页面添加 FAQPage schema —— 即使只有 3 个问题。
2. 添加 `author` 并使用 `sameAs` 指向真实的作者档案（LinkedIn, Wikipedia, Google Scholar）。
3. 添加 `Organization` 并使用 `sameAs` 链接你的社交媒体账号和 Wikidata 条目。
4. 保持 `datePublished` 和 `dateModified` 准确 —— AI 系统会按时效性进行过滤。

---

## 测试与验证

发布前务必测试。请使用以下全部三种方式：

1. **Google 富媒体搜索结果测试** — `https://search.google.com/test/rich-results`
   - 告知你 Google 是否能解析该 Schema。
   - 显示具体符合哪些富媒体搜索结果类型。
   - 显示警告 vs 错误（错误 = 无富媒体搜索结果，警告 = 可能仍有效）。

2. **Schema.org 验证器** — `https://validator.schema.org`
   - 针对完整的 schema.org 规范进行更广泛的验证。
   - 捕捉 Google 可能漏掉或影响其他解析器的错误。
   - 适用于针对非 Google 系统的结构化数据。

3. **`scripts/schema_validator.py`** — 在本地对任何 HTML 文件运行
   - 从页面提取所有 JSON-LD 块。
   - 验证每种 Schema 类型的必填字段。
   - 对完整性进行评分（0-100）。
   - 运行：`python3 scripts/schema_validator.py page.html`

4. **Google Search Console**（部署后）
   - “增强功能”部分显示大规模的真实错误。
   - 部署后需要 1-2 周才能更新。
   - 唯一可以查看富媒体搜索结果效果数据（展示量、点击量）的地方。

---

## 主动触发建议

无需询问即可主动提出的建议：

- **FAQ 内容缺失 FAQPage schema** → 任何具有问答格式且没有 FAQPage schema 的页面都在错失获取富媒体搜索结果的机会。标记它并提议生成。
- **Article schema 缺失 `image` 字段** → 这是 Article 富媒体搜索结果的必填字段。没有它，Google 不会显示文章卡片。
- **通过 GTM 添加的 Schema** → 经由 GTM 注入的 Schema 通常不会被 Google 索引，因为它是在客户端渲染的。建议改为服务器端注入。
- **`dateModified` 早于 `datePublished`** → 这在逻辑上是不可能的，且无法通过验证。标记并修复。
- **同一实体上存在多个冲突的 `@type`** → 例如，为同一家公司分别定义了 `LocalBusiness` 和 `Organization`。应该合并，或者让一个扩展另一个。
- **Product schema 没有 `offers`** → 没有 Offer（价格、库存、货币）的 Product 不会获得产品富媒体搜索结果。标记缺失的 Offer 块。

---

## 输出产物

| 当你请求... | 你将获得... |
|---------------------|------------|
| Schema 审计 | 审计报告：发现的 Schema、存在/缺失的必填字段、错误、每页完整性评分、优先级修复建议 |
| 针对某种页面类型的 Schema | 完整的 JSON-LD 块，可直接复制粘贴，已填充清晰标注的占位符数值 |
| 修复我的 Schema 错误 | 修正后的 JSON-LD 以及解释每项修复的变更日志 |
| AI 搜索可见性评估 | 实体标记缺口分析 + FAQPage + Organization `sameAs` 建议 |
| 实现计划 | 逐页的 Schema 实现矩阵，附带特定 CMS 的操作说明 |

---

## 沟通

所有输出遵循结构化沟通标准：
- **结论先行** —— 先给出答案再解释。
- **内容 + 原因 + 方法 (What + Why + How)** —— 每一项发现都包含这三要素。
- **行动明确责任人和截止日期** —— 避免使用“我们应该考虑”。
- **置信度标记** —— 🟢 已验证（测试通过）/ 🟡 中等（有效但未测试）/ 🔴 假设（需要验证）。

---

## 相关技能

- **seo-audit**: 用于全面的技术和内容 SEO 审计。当问题超出了结构化数据的范围时，请使用 seo-audit。不适用于特定于 Schema 的工作——此时应使用 schema-markup。
- **site-architecture**: 用于 URL 结构、内部链接和导航。当架构是 SEO 问题的根本原因而非 Schema 时使用。
- **content-strategy**: 用于决定创建什么内容。在实现 Article schema 之前使用，以便知道哪些页面需要优先处理。不适用于 Schema 本身。
- **programmatic-seo**: 适用于拥有数千个页面且需要大规模实现 Schema 的网站。此技能中的 Schema 模式可整合进 programmatic-seo 的模板方法中。
