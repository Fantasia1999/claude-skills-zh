---
name: "product-skills"
description: "8 个生产就绪的产品技能：包含 RICE 优先级排序的产品经理工具箱、敏捷产品负责人、带有 OKR 级联的产品策略师、UX 研究员、UI 设计系统、竞品拆解、落地页生成器以及 SaaS 脚手架。内置 Python 工具（仅限标准库）。适用于 Claude Code、Codex CLI 和 OpenClaw。"
version: 1.1.0
author: Alireza Rezvani
license: MIT
tags:
  - product
  - product-management
  - ux
  - ui
  - saas
  - agile
agents:
  - claude-code
  - codex-cli
  - openclaw
---

# 产品团队技能 (Product Team Skills)

8 个生产就绪的产品技能，涵盖产品管理、UX/UI 设计和 SaaS 开发。

## 快速开始

### Claude Code
```
/read product-team/product-manager-toolkit/SKILL.md
```

### Codex CLI
```bash
npx agent-skills-cli add alirezarezvani/claude-skills/product-team
```

## 技能概览

| 技能 | 文件夹 | 重点 |
|-------|--------|-------|
| 产品经理工具箱 (Product Manager Toolkit) | `product-manager-toolkit/` | RICE 优先级排序、客户发现、PRD |
| 敏捷产品负责人 (Agile Product Owner) | `agile-product-owner/` | 用户故事、迭代规划、待办事项列表 |
| 产品策略师 (Product Strategist) | `product-strategist/` | OKR 级联、市场分析、愿景 |
| UX 研究员与设计师 (UX Researcher Designer) | `ux-researcher-designer/` | 用户画像、旅程图、可用性测试 |
| UI 设计系统 (UI Design System) | `ui-design-system/` | 设计令牌、组件文档、响应式 |
| 竞品拆解 (Competitive Teardown) | `competitive-teardown/` | 系统性竞品分析 |
| 落地页生成器 (Landing Page Generator) | `landing-page-generator/` | 转化优化的页面 |
| SaaS 脚手架 (SaaS Scaffolder) | `saas-scaffolder/` | 生产级 SaaS 样板代码 |

## Python 工具

9 个脚本，全部仅使用标准库：

```bash
python3 product-manager-toolkit/scripts/rice_prioritizer.py --help
python3 product-strategist/scripts/okr_cascade_generator.py --help
```

## 规则

- 仅加载你需要的特定技能 SKILL.md
- 使用 Python 工具进行评分和分析，而非人工判断
