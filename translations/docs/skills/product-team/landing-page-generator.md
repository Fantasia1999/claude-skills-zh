---
title: "落地页生成器 (Landing Page Generator)"
description: "落地页生成器 (Landing Page Generator) - 来自产品领域的 Claude Code 技能。"
---

# 落地页生成器 (Landing Page Generator)

**领域：** 产品 | **技能：** `landing-page-generator` | **来源：** [`product-team/landing-page-generator/SKILL.md`](https://github.com/alirezarezvani/claude-skills/tree/main/product-team/landing-page-generator/SKILL.md)

---


# 落地页生成器 (Landing Page Generator)

根据产品描述生成高转化率的落地页。输出完整的 Next.js/React 组件，包含多个区块变体、经过验证的文案框架、SEO 优化和性能优先的模式。不是填充占位符（lorem ipsum）——而是真正的转化文案。

**目标：** LCP < 1s · CLS < 0.1 · FID < 100ms  
**输出：** TSX 组件 + Tailwind 样式 + SEO 元标签 + 文案变体

---

## 核心能力

- 5 种英雄区（hero section）变体（居中、分栏、渐变、视频背景、极简）
- 特性区块（网格、交替布局、带图标的卡片）
- 价格表（2–4 档，包含特性列表和切换开关）
- 带有结构化数据标记的常见问题（FAQ）手风琴
- 客户证言（网格、轮播图、单句引用）
- CTA 区块（横幅、全屏、行内）
- 页脚（简单、巨型、极简）
- 带有 Tailwind 类集的 4 种设计风格

---

## 生成工作流

对于每个落地页请求，请按顺序执行以下步骤：

1. **收集输入** —— 使用下方的触发格式收集产品名称、标语、受众、痛点、核心利益、定价档位、设计风格和文案框架。仅询问缺失的字段。
2. **分析品牌语调**（推荐）—— 如果用户已有品牌内容（网站文案、博客文章、营销材料），请通过 `marketing-skill/content-production/scripts/brand_voice_analyzer.py` 运行以获取语调画像（正式度、语气、视角）。根据画像来选择设计风格和文案框架：
   - 正式 + 专业 → **enterprise** 风格，**AIDA** 框架
   - 随性 + 友好 → **bold-startup** 风格，**BAB** 框架
   - 专业 + 权威 → **dark-saas** 风格，**PAS** 框架
   - 随性 + 对话式 → **clean-minimal** 风格，**BAB** 框架
3. **选择设计风格** —— 将用户的选择（或从品牌语调分析中推断出的选择）映射到“设计风格参考”中的四个 Tailwind 类集之一。
4. **应用文案框架** —— 在生成组件之前，使用所选框架（PAS / AIDA / BAB）编写所有标题和正文文案。全程匹配语调画像的正式度和语气。
5. **按顺序生成区块** —— 英雄区 → 特性 → 定价 → 常见问题 → 证言 → CTA → 页脚。跳过与产品不相关的区块。
6. **对照 SEO 清单进行验证** —— 在输出最终代码前，逐项检查 SEO 清单。在行内修复任何遗漏。
7. **输出最终组件** —— 交付完整的、可直接粘贴使用的 TSX 文件，包含所有 Tailwind 类、SEO 元标签和结构化数据。

---

## 触发此技能

```
Product: [名称]
Tagline: [一句话价值主张]
Target audience: [受众群体]
Key pain point: [解决什么问题]
Key benefit: [核心成果]
Pricing tiers: [免费/专业/企业版 或 描述]
Design style: dark-saas | clean-minimal | bold-startup | enterprise
Copy framework: PAS | AIDA | BAB
```

---

## 设计风格参考

| 风格 | 背景 | 强调色 | 卡片 | CTA 按钮 |
|---|---|---|---|---|
| **Dark SaaS** | `bg-gray-950 text-white` | `violet-500/400` | `bg-gray-900 border border-gray-800` | `bg-violet-600 hover:bg-violet-500` |
| **Clean Minimal** | `bg-white text-gray-900` | `blue-600` | `bg-gray-50 border border-gray-200 rounded-2xl` | `bg-blue-600 hover:bg-blue-700` |
| **Bold Startup** | `bg-white text-gray-900` | `orange-500` | `shadow-xl rounded-3xl` | `bg-orange-500 hover:bg-orange-600 text-white` |
| **Enterprise** | `bg-slate-50 text-slate-900` | `slate-700` | `bg-white border border-slate-200 shadow-sm` | `bg-slate-900 hover:bg-slate-800 text-white` |

> **Bold Startup** 标题：为所有 `<h1>`/`<h2>` 元素添加 `font-black tracking-tight`。

---

## 文案框架

**PAS (问题 Problem → 刺激 Agitate → 解决方案 Solution)**
- H1：他们所处的痛苦状态
- Sub：如果不解决会发生什么
- CTA：你提供的方案
- *示例 —— H1:* “您的团队每天在手动报表上浪费 3 小时” / *Sub:* “在电子表格上花费的每一小时都是未成交的一小时。您的竞争对手已经实现了自动化。” / *CTA:* “10 分钟内实现报表自动化 →”

**AIDA (注意 Attention → 兴趣 Interest → 欲望 Desire → 行动 Action)**
- H1：大胆引人注目的陈述 → Sub：有趣的事实或利益 → 特性：建立欲望的证据点 → CTA：明确的行动

**BAB (之前 Before → 之后 After → 桥梁 Bridge)**
- H1：“[之前状态] → [之后状态]” → Sub："[产品] 如何弥合这一差距" → 特性：如何运作（桥梁）

---

## 代表性组件：英雄区 (居中渐变 — Dark SaaS)

将其作为所有英雄区变体的结构模板。对于分栏、视频背景和极简变体，请更换布局类、渐变方向和图像位置。
```tsx
export function HeroCentered() {
  return (
    <section className="relative flex min-h-screen flex-col items-center justify-center overflow-hidden bg-gray-950 px-4 text-center">
      <div className="absolute inset-0 bg-gradient-to-b from-violet-900/20 to-transparent" />
      <div className="pointer-events-none absolute -top-40 left-1/2 h-[600px] w-[600px] -translate-x-1/2 rounded-full bg-violet-600/20 blur-3xl" />
      <div className="relative z-10 max-w-4xl">
        <div className="mb-6 inline-flex items-center gap-2 rounded-full border border-violet-500/30 bg-violet-500/10 px-4 py-1.5 text-sm text-violet-300">
          <span className="h-1.5 w-1.5 rounded-full bg-violet-400" />
          目前处于公测阶段
        </div>
        <h1 className="mb-6 text-5xl font-bold tracking-tight text-white md:text-7xl">
          交付更快。<br />
          <span className="bg-gradient-to-r from-violet-400 to-pink-400 bg-clip-text text-transparent">
            错误更少。
          </span>
        </h1>
        <p className="mx-auto mb-10 max-w-2xl text-xl text-gray-400">
          在用户发现错误之前将其捕获的部署平台。零配置。即时回滚。实时监控。
        </p>
        <div className="flex flex-col items-center gap-4 sm:flex-row sm:justify-center">
          <Button size="lg" className="bg-violet-600 text-white hover:bg-violet-500 px-8">
            开始免费试用
          </Button>
          <Button size="lg" variant="outline" className="border-gray-700 text-gray-300">
            查看工作原理 →
          </Button>
        </div>
        <p className="mt-4 text-sm text-gray-500">无需信用卡 · 14 天免费试用</p>
      </div>
    </section>
  )
}
```

---

## 其他区块模式

### 功能区块（交替式）

遍历 `features` 数组，包含 `{ title, description, image, badge }`。使用 `i % 2 === 1 ? "lg:flex-row-reverse" : ""` 切换布局方向。使用具有明确 `width`/`height` 和 `rounded-2xl shadow-xl` 的 `<Image>` 组件。将其包装在具有 `max-w-6xl` 容器的 `<section className="py-24">` 中。

### 价格表

遍历 `plans` 数组，包含 `{ name, price, description, features[], cta, highlighted }`。突出显示的方案使用 `border-2 border-violet-500 bg-violet-950/50 ring-4 ring-violet-500/20`；其他方案使用 `border border-gray-800 bg-gray-900`。将 `null` 价格渲染为“定制”。每个功能行使用 `<Check>` 图标。布局采用 `grid gap-8 lg:grid-cols-3`。

### 带有 Schema 标记的常见问题解答 (FAQ)

在区块内部通过 `<script type="application/ld+json" dangerouslySetInnerHTML={{ __html: JSON.stringify(schema) }} />` 注入 `FAQPage` JSON-LD。将包含 `{ q, a }` 的 FAQ 映射到 shadcn 的 `<Accordion>` 组件中，设置 `type="single" collapsible`。容器设置为 `max-w-3xl`。

### 客户证言、行动呼吁 (CTA)、页脚

- **客户证言：** 网格布局（`grid-cols-1 md:grid-cols-3`）或带有头像、姓名、职位和证言文本的单句引文 Hero 块。
- **CTA 横幅：** 全宽区块，包含标题、副标题和两个按钮（primary + ghost）。在下方立即添加信任信号（退款保证、Logo 栏）。
- **页脚：** Logo + 导航列 + 社交链接 + 法律信息。使用 `border-t border-gray-800` 分隔线。

---

## SEO 检查清单

- [ ] `<title>` 标签：主要关键词 + 品牌（50–60 个字符）
- [ ] Meta 描述：益处 + 行动呼吁 (CTA)（150–160 个字符）
- [ ] OG 图像：1200×630px，包含产品名称和标语
- [ ] H1：每页一个，包含主要关键词
- [ ] 结构化数据：FAQPage、Product 或 Organization schema
- [ ] 已设置 Canonical URL
- [ ] 所有 `<Image>` 组件均包含图像 alt 文本
- [ ] 已配置 robots.txt 和 sitemap.xml
- [ ] 核心 Web 指标：LCP < 1s，CLS < 0.1
- [ ] 存在移动端视口 meta 标签
- [ ] 内部链接到价格页和文档

> **验证步骤：** 在输出最终代码之前，验证上述每个检查项是否均已满足。就地修复任何缺失项 —— 请勿跳过任何项目。

---

## 性能目标

| 指标 | 目标 | 技术/方法 |
|---|---|---|
| LCP | < 1s | 预加载 Hero 图像，在 Next/Image 上使用 `priority` |
| CLS | < 0.1 | 为所有图像设置明确的宽度/高度 |
| FID/INP | < 100ms | 延迟非关键 JS，使用 `loading="lazy"` |
| TTFB | < 200ms | 对落地页使用 ISR 或静态生成 |
| Bundle | < 100KB JS | 使用 `@next/bundle-analyzer` 进行审计 |

---

## 常见陷阱

- Hero 图像未预加载 —— 为第一个 `<Image>` 添加 `priority` 属性
- 缺少移动端断点 —— 始终使用 `sm:` 前缀进行移动优先设计
- 行动呼吁 (CTA) 文案过于模糊 —— “开始使用”优于“了解更多”；“开始免费试用”优于“注册”
- 价格页缺少信任信号 —— 在行动呼吁 (CTA) 附近添加退款保证和客户证言
- 移动端首屏无行动呼吁 (CTA) —— 确保按钮在 375px 视口内无需滚动即可见

---

## 相关技能
- **品牌语调分析器** (`marketing-skill/content-production/scripts/brand_voice_analyzer.py`) — 在生成前运行以建立语调概况，并确保文案一致性
- **UI 设计系统** (`product-team/ui-design-system/`) — 在构建页面之前从品牌颜色生成设计令牌 (design tokens)
- **竞品拆解** (`product-team/competitive-teardown/`) — 竞争定位为落地页的信息传达和差异化提供参考
