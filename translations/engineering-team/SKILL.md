---
name: "engineering-skills"
description: "23 个生产就绪的工程技能，涵盖架构、前端、后端、全栈、QA、DevOps、安全、AI/ML、数据工程、计算机视觉以及 Playwright Pro、Stripe 集成、AWS 和 MS365 等专用工具。30+ Python 自动化工具（全部仅限标准库）。适用于 Claude Code、Codex CLI 和 OpenClaw。"
version: 1.1.0
author: Alireza Rezvani
license: MIT
tags:
  - engineering
  - frontend
  - backend
  - devops
  - security
  - ai-ml
  - data-engineering
agents:
  - claude-code
  - codex-cli
  - openclaw
---

# 工程团队技能

23 个生产就绪的工程技能，分为核心工程、AI/ML/数据和专用工具。

## 快速入门

### Claude Code
```
/read engineering-team/senior-fullstack/SKILL.md
```

### Codex CLI
```bash
npx agent-skills-cli add alirezarezvani/claude-skills/engineering-team
```

## 技能概览

### 核心工程（13 个技能）

| 技能 | 目录 | 核心领域 |
|-------|--------|-------|
| 资深架构师 | `senior-architect/` | 系统设计、架构模式 |
| 资深前端 | `senior-frontend/` | React、Next.js、TypeScript、Tailwind |
| 资深后端 | `senior-backend/` | API 设计、数据库优化 |
| 资深全栈 | `senior-fullstack/` | 项目脚手架、代码质量 |
| 资深 QA | `senior-qa/` | 测试生成、覆盖率分析 |
| 资深 DevOps | `senior-devops/` | CI/CD、基础设施、容器 |
| 资深 SecOps | `senior-secops/` | 安全运营、漏洞管理 |
| 代码审查员 | `code-reviewer/` | PR 审查、代码质量分析 |
| 资深安全 | `senior-security/` | 威胁建模、STRIDE、渗透测试 |
| AWS 解决方案架构师 | `aws-solution-architect/` | 无服务器、CloudFormation、成本优化 |
| MS365 租户管理器 | `ms365-tenant-manager/` | Microsoft 365 管理 |
| TDD 指南 | `tdd-guide/` | 测试驱动开发工作流 |
| 技术栈评估员 | `tech-stack-evaluator/` | 技术比较、TCO 分析 |

### AI/ML/数据（5 个技能）

| 技能 | 目录 | 核心领域 |
|-------|--------|-------|
| 资深数据科学家 | `senior-data-scientist/` | 统计建模、实验 |
| 资深数据工程师 | `senior-data-engineer/` | 流水线、ETL、数据质量 |
| 资深 ML 工程师 | `senior-ml-engineer/` | 模型部署、MLOps、LLM 集成 |
| 资深提示词工程师 | `senior-prompt-engineer/` | 提示词优化、RAG、Agent |
| 资深计算机视觉 | `senior-computer-vision/` | 目标检测、分割 |

### 专用工具（5 个技能）

| 技能 | 目录 | 核心领域 |
|-------|--------|-------|
| Playwright Pro | `playwright-pro/` | E2E 测试（9 个子技能） |
| 自我提升 Agent | `self-improving-agent/` | 记忆整理（5 个子技能） |
| Stripe 集成专家 | `stripe-integration-expert/` | 支付集成、Webhooks |
| 事件指挥官 | `incident-commander/` | 事件响应工作流 |
| 邮件模板构建器 | `email-template-builder/` | HTML 邮件生成 |

## Python 工具

30+ 脚本，全部仅限标准库。直接运行：

```bash
python3 <skill>/scripts/<tool>.py --help
```

无需 pip 安装。脚本包含用于演示模式的嵌入式示例。

## 规则

- 仅加载您需要的特定技能 SKILL.md —— 不要批量加载全部 23 个
- 使用 Python 工具进行分析和脚手架搭建，而不是人工判断
- 查看 CLAUDE.md 以获取工具使用示例和工作流
