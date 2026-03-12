---
title: "内容创作者 (Content Creator) → 已重定向"
description: "内容创作者 (Content Creator) → 已重定向 - 来自营销领域的 Claude Code 技能。"
---

# 内容创作者 (Content Creator) → 已重定向

**领域：** 营销 | **技能：** `content-creator` | **来源：** [`marketing-skill/content-creator/SKILL.md`](https://github.com/alirezarezvani/claude-skills/tree/main/marketing-skill/content-creator/SKILL.md)

---


# 内容创作者 (Content Creator) → 已重定向

> **该技能已拆分为两个专业技能。** 请根据您的意图使用对应的技能：

| 您想要... | 请改为使用 |
|----------------|-----------------|
| **撰写** 博客文章、文章或指南 | [content-production](../content-production/) |
| **规划** 创作内容、主题集群、日历 | [content-strategy](../content-strategy/) |
| **分析品牌语调** | [content-production](../content-production/) (包含 `brand_voice_analyzer.py`) |
| 针对现有内容进行 **SEO 优化** | [content-production](../content-production/) (包含 `seo_optimizer.py`) |
| **创作社交媒体内容** | [social-content](../social-content/) |

## 变更原因

原始的 `content-creator` 试图涵盖所有内容：规划、写作、SEO、社交媒体、品牌语调。这使其成了“杂而不精”的工具。现在的专业化技能在各自领域表现更好：

- **content-production** — 完整流程：研究 → 简报 → 草案 → 优化 → 发布。包含原始 content-creator 中的所有 Python 工具。
- **content-strategy** — 战略规划：主题集群、关键词研究、内容日历、优先级框架。

## 主动触发器

- **用户询问 "content creator"** → 路由至 content-production（最可能的意图是写作）。
- **用户询问 "content plan" 或 "what should I write"** → 路由至 content-strategy。

## 输出产物

| 当你要求... | 路由至... |
|---------------------|-------------|
| "撰写博客文章" | content-production |
| "内容日历" | content-strategy |
| "品牌语调分析" | content-production (`brand_voice_analyzer.py`) |
| "SEO 优化" | content-production (`seo_optimizer.py`) |

## 沟通建议

这是一个重定向技能。请将用户引导至正确的专家技能——不要在此处尝试处理请求。

## 相关技能

- **content-production**: 完整的内容执行流程（继任者）。
- **content-strategy**: 内容规划和主题选择（继任者）。
- **content-humanizer**: 对 AI 生成内容进行后期处理，使其听起来更真实。
- **marketing-context**: 两个继任技能都会读取的基础上下文。
