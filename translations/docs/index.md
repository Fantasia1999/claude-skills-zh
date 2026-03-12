---
title: Claude Code 技能与插件
description: "为 Claude Code、OpenAI Codex、Gemini CLI 和 OpenClaw 提供 171 个生产就绪的技能、14 个 Agent 以及 14 个命令。"
hide:
  - toc
  - edit
---

<style>
.md-content__inner > .md-typeset > h1:first-child { display: none; }
</style>

<div class="hero" markdown>

# Claude Code 技能库

171 个生产就绪的技能，将 AI 编程 Agent 转化为专业领域的专家。
{ .hero-subtitle }

**Claude Code** | **OpenAI Codex** | **Gemini CLI** | **OpenClaw**
{ .hero-platforms }

[开始使用](getting-started.md){ .md-button .md-button--primary }
[GitHub :fontawesome-brands-github:](https://github.com/alirezarezvani/claude-skills){ .md-button }

</div>

<div class="grid cards" markdown>

-   :material-counter:{ .lg .middle } **171**

    ---

    生产就绪的技能

-   :material-language-python:{ .lg .middle } **240**

    ---

    Python CLI 工具（仅限标准库，全部经过验证）

-   :material-robot:{ .lg .middle } **14**

    ---

    [多技能 Agent](agents/)

-   :material-console:{ .lg .middle } **14**

    ---

    [Slash 命令](commands/)

</div>

---

## 按领域划分的技能

<div class="grid cards" markdown>

-   :material-cog:{ .lg .middle } **工程 — 核心**

    ---

    架构、前端、后端、全栈、质量保证 (QA)、DevOps、SecOps、AI/ML、数据工程、Playwright 测试、自我进化 Agent

    [:octicons-arrow-right-24: 23 个技能](skills/engineering-team/)

-   :material-lightning-bolt:{ .lg .middle } **工程 — 进阶 (POWERFUL)**

    ---

    Agent 设计师、RAG 架构师、数据库设计师、CI/CD 构建器、MCP 服务构建器、安全审计员、技术债追踪器

    [:octicons-arrow-right-24: 25 个技能](skills/engineering/)

-   :material-bullseye-arrow:{ .lg .middle } **产品**

    ---

    产品经理、敏捷 PO、战略家、UX 研究员、UI 设计系统、落地页 (TSX + Tailwind)、SaaS 脚手架

    [:octicons-arrow-right-24: 8 个技能](skills/product-team/)

-   :material-bullhorn:{ .lg .middle } **营销**

    ---

    内容、SEO、CRO、渠道、增长、情报、销售 —— 包含 7 个专业小组和 27 个 Python 工具

    [:octicons-arrow-right-24: 42 个技能](skills/marketing-skill/)

-   :material-clipboard-check:{ .lg .middle } **项目管理**

    ---

    高级 PM、Scrum Master、Jira 专家、Confluence 专家、Atlassian 管理员、模板

    [:octicons-arrow-right-24: 6 个技能](skills/project-management/)

-   :material-star-circle:{ .lg .middle } **首席高管 (C-Level) 顾问**

    ---

    全套 C-Suite 高管角色（10 个角色）、协调、董事会会议、文化框架、战略对齐

    [:octicons-arrow-right-24: 28 个技能](skills/c-level-advisor/)

-   :material-shield-check:{ .lg .middle } **法规与质量**

    ---

    ISO 13485、MDR 2017/745、FDA、ISO 27001、GDPR、CAPA、风险管理、质量文档

    [:octicons-arrow-right-24: 12 个技能](skills/ra-qm-team/)

-   :material-trending-up:{ .lg .middle } **业务与增长**

    ---

    客户成功、销售工程师、收入运营、合同与提案

    [:octicons-arrow-right-24: 4 个技能](skills/business-growth/)

-   :material-currency-usd:{ .lg .middle } **财务**

    ---

    财务分析师、SaaS 指标教练 —— DCF 估值、预算、预测、比率分析、ARR/MRR/流失率/LTV

    [:octicons-arrow-right-24: 2 个技能](skills/finance/)

</div>

---

## 为什么选择这些技能？

<div class="grid cards" markdown>

-   :material-clock-fast:{ .lg .middle } **零配置**

    ---

    所有 Python 工具仅使用标准库。无需 pip 安装，无需 API 密钥，无需配置文件。

-   :material-shield-lock:{ .lg .middle } **安全第一**

    ---

    内置安全审计员在安装前会扫描任何技能是否存在恶意代码。

-   :material-rocket-launch:{ .lg .middle } **一键安装**

    ---

    插件市场让您只需一条 slash 命令即可安装整个技能包。

-   :material-puzzle:{ .lg .middle } **独立解耦**

    ---

    每个技能都是独立的。无交叉依赖，无冲突，可隔离运行。

-   :material-devices:{ .lg .middle } **多平台支持**

    ---

    原生支持 Claude Code、OpenAI Codex 和 OpenClaw —— 同样的技能，适配任何 Agent。

-   :material-check-decagram:{ .lg .middle } **生产级标准**

    ---

    经受实战检验的工作流，而非空泛的建议。每个技能可在领域任务中节省 40% 以上的时间。

</div>

---

## 快速安装

```bash
# 添加市场
/plugin marketplace add alirezarezvani/claude-skills

# 安装任意技能包
/plugin install engineering-skills@claude-code-skills
```

[完整安装指南](getting-started.md){ .md-button .md-button--primary }
[在 GitHub 上查看 :fontawesome-brands-github:](https://github.com/alirezarezvani/claude-skills){ .md-button }
