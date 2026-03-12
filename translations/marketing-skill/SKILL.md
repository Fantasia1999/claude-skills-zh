---
name: "marketing-skills"
description: "专为 AI 编程智能体设计的 42 项营销技能分支。包含 7 个专家小组，涵盖内容、SEO、CRO、渠道、增长、情报和销售。配备基础上下文系统 + 编排路由器。27 个 Python 工具（均仅限标准库）。适用于 Claude Code、Codex CLI 和 OpenClaw。"
version: 2.0.0
author: Alireza Rezvani
license: MIT
tags:
  - marketing
  - seo
  - content
  - copywriting
  - cro
  - analytics
  - ai-seo
agents:
  - claude-code
  - codex-cli
  - openclaw
---

# 营销技能部门 (Marketing Skills Division)

42 个生产就绪的营销技能，组织为 7 个专家小组（Pods），配备上下文基础层和编排层。

## 快速入门

### Claude Code
```
/read marketing-skill/marketing-ops/SKILL.md
```
路由器会将您引导至正确的专家技能。

### Codex CLI
```bash
codex --full-auto "Read marketing-skill/marketing-ops/SKILL.md, then help me write a blog post about [topic]"
```

### OpenClaw
技能从仓库中自动发现。向您的智能体寻求营销帮助 —— 它将通过 `marketing-ops` 进行路由。

## 架构

```
marketing-skill/
├── marketing-context/     ← 基础：品牌语调、受众、目标
├── marketing-ops/         ← 路由器：调度至正确的技能
│
├── 内容小组 (8)            ← 策略 → 生产 → 编辑 → 社交
├── SEO 小组 (5)            ← 传统 + AI SEO + Schema + 架构
├── CRO 小组 (6)            ← 页面、表单、注册、引导、弹窗、付费墙
├── 渠道小组 (5)            ← 邮件、广告、冷启动邮件、广告创意、社交管理
├── 增长小组 (4)            ← A/B 测试、推荐计划、免费工具、流失防护
├── 情报小组 (4)            ← 竞品、心理学、分析、营销活动
└── 销售与 GTM 小组 (2)     ← 定价、发布策略
```

## 初次设置

运行 `marketing-context` 来创建您的 `marketing-context.md` 文件。所有其他技能都会读取此文件以获取品牌语调、受众画像和竞争格局。只需执行一次 —— 这会让一切变得更好。

## 小组概览

| 小组 | 技能数 | Python 工具 | 核心能力 |
|-----|--------|-------------|-----------------|
| **基础 (Foundation)** | 2 | 2 | 品牌上下文捕获、技能路由 |
| **内容 (Content)** | 8 | 5 | 策略 → 生产 → 编辑 → 人性化 |
| **SEO** | 5 | 2 | 技术 SEO、AI SEO (AEO/GEO)、Schema、架构 |
| **CRO** | 6 | 0 | 页面、表单、注册、引导、弹窗、付费墙优化 |
| **渠道 (Channels)** | 5 | 2 | 邮件序列、付费广告、冷启动邮件、广告创意 |
| **增长 (Growth)** | 4 | 2 | A/B 测试、推荐计划、免费工具、流失预防 |
| **情报 (Intelligence)** | 4 | 4 | 竞品分析、营销心理学、分析、营销活动 |
| **销售与 GTM** | 2 | 1 | 定价策略、发布规划 |
| **独立技能** | 4 | 9 | ASO、品牌指南、PMM 策略、提示工程 |

## Python 工具 (27 个脚本)

所有脚本均为纯标准库实现（无需 pip 安装），CLI 优先并提供 JSON 输出，且包含用于演示模式的内嵌样本数据。

```bash
# 内容评分
python3 marketing-skill/content-production/scripts/content_scorer.py article.md

# AI 写作检测
python3 marketing-skill/content-humanizer/scripts/humanizer_scorer.py draft.md

# 品牌语调分析
python3 marketing-skill/content-production/scripts/brand_voice_analyzer.py copy.txt

# 广告文案验证
python3 marketing-skill/ad-creative/scripts/ad_copy_validator.py ads.json

# 定价场景建模
python3 marketing-skill/pricing-strategy/scripts/pricing_modeler.py

# 跟踪计划生成
python3 marketing-skill/analytics-tracking/scripts/tracking_plan_generator.py
```

## 独特功能

- **AI SEO (AEO/GEO/LLMO)** — 针对 AI 引用进行优化，而不仅仅是排名
- **内容人性化工具 (Content Humanizer)** — 检测并修复具有评分机制的 AI 写作模式
- **上下文基础 (Context Foundation)** — 一个品牌上下文文件即可供所有 42 个技能使用
- **编排路由器 (Orchestration Router)** — 通过关键词 + 复杂度评分进行智能路由
- **零依赖 (Zero Dependencies)** — 所有 Python 工具仅使用标准库
