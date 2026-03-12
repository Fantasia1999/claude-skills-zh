---
name: "engineering-advanced-skills"
description: "25 项高级 POWERFUL 级别工程技能，涵盖智能体设计、RAG 架构、MCP 服务端、CI/CD 流水线、数据库设计、可观测性、安全审计、发布管理和平台运营。适用于 Claude Code、Codex CLI 和 OpenClaw。"
version: 1.1.0
author: Alireza Rezvani
license: MIT
tags:
  - engineering
  - architecture
  - agents
  - rag
  - mcp
  - ci-cd
  - observability
agents:
  - claude-code
  - codex-cli
  - openclaw
---

# 高级工程技能 (POWERFUL 级别)

25 项用于复杂架构、自动化和平台运营的高级工程技能。

## 快速开始

### Claude Code
```
/read engineering/agent-designer/SKILL.md
```

### Codex CLI
```bash
npx agent-skills-cli add alirezarezvani/claude-skills/engineering
```

## 技能概览

| 技能 | 文件夹 | 重点 |
|-------|--------|-------|
| 智能体设计师 (Agent Designer) | `agent-designer/` | 多智能体架构模式 |
| 智能体工作流设计师 (Agent Workflow Designer) | `agent-workflow-designer/` | 工作流编排 |
| API 设计审查员 (API Design Reviewer) | `api-design-reviewer/` | REST/GraphQL lint 检查、破坏性变更 |
| API 测试套件构建器 (API Test Suite Builder) | `api-test-suite-builder/` | API 测试生成 |
| 更新日志生成器 (Changelog Generator) | `changelog-generator/` | 自动化更新日志 |
| CI/CD 流水线构建器 (CI/CD Pipeline Builder) | `ci-cd-pipeline-builder/` | 流水线生成 |
| 代码库入门 (Codebase Onboarding) | `codebase-onboarding/` | 新开发人员入职指南 |
| 数据库设计师 (Database Designer) | `database-designer/` | Schema 设计、迁移 |
| 数据库 Schema 设计师 (Database Schema Designer) | `database-schema-designer/` | ERD、范式化 |
| 依赖项审计员 (Dependency Auditor) | `dependency-auditor/` | 依赖项安全扫描 |
| 环境密钥管理器 (Env Secrets Manager) | `env-secrets-manager/` | 密钥轮换、库 (Vault) |
| Git 工作树管理器 (Git Worktree Manager) | `git-worktree-manager/` | 并行分支工作流 |
| 面试系统设计师 (Interview System Designer) | `interview-system-designer/` | 招聘流程设计 |
| MCP 服务端构建器 (MCP Server Builder) | `mcp-server-builder/` | MCP 工具创建 |
| 迁移架构师 (Migration Architect) | `migration-architect/` | 系统迁移规划 |
| Monorepo 导航员 (Monorepo Navigator) | `monorepo-navigator/` | Monorepo 工具链 |
| 可观测性设计师 (Observability Designer) | `observability-designer/` | SLO、告警、仪表板 |
| 性能剖析器 (Performance Profiler) | `performance-profiler/` | CPU、内存、负载剖析 |
| PR 审查专家 (PR Review Expert) | `pr-review-expert/` | 拉取请求分析 |
| RAG 架构师 (RAG Architect) | `rag-architect/` | RAG 系统设计 |
| 发布经理 (Release Manager) | `release-manager/` | 发布编排 |
| 运行手册生成器 (Runbook Generator) | `runbook-generator/` | 运营运行手册 |
| 技能安全审计员 (Skill Security Auditor) | `skill-security-auditor/` | 技能漏洞扫描 |
| 技能测试员 (Skill Tester) | `skill-tester/` | 技能质量评估 |
| 技术债追踪器 (Tech Debt Tracker) | `tech-debt-tracker/` | 技术债管理 |

## 规则

- 仅加载您需要的特定技能 SKILL.md
- 这些是高级技能 —— 根据需要与 engineering-team/ 核心技能结合使用
