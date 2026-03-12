# Claude Code 技能与插件

**171 个生产就绪的技能和插件，适用于 Claude Code、OpenAI Codex、Gemini CLI 和 OpenClaw** —— 这些可重用的专业知识包可将 AI 编码 Agent 转换为工程、产品、营销、合规等领域的专业人士。

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Skills](https://img.shields.io/badge/Skills-171-brightgreen.svg)](#skills-overview)
[![Agents](https://img.shields.io/badge/Agents-14-blue.svg)](#agents)
[![Commands](https://img.shields.io/badge/Commands-14-orange.svg)](#commands)
[![Stars](https://img.shields.io/github/stars/alirezarezvani/claude-skills?style=flat)](https://github.com/alirezarezvani/claude-skills/stargazers)
[![SkillCheck Validated](https://img.shields.io/badge/SkillCheck-Validated-4c1)](https://getskillcheck.com)

> ⭐ **2,500+ GitHub stars** —— AI 编码 Agent 最全面的开源技能库。

---

## 什么是 Claude Code 技能？

技能是模块化的指令包（插件），赋予 AI 编码 Agent 它们原本不具备的领域专业知识。每个技能都包含一个 `SKILL.md`（指令 + 工作流）、Python CLI 工具和参考文档 —— 包含 Agent 像专家一样工作所需的一切。

**一个仓库，四个平台：** 原生支持 Claude Code 插件、OpenAI Codex CLI 和 Agent、Gemini CLI 技能以及 OpenClaw 技能。所有 237 个 Python 工具均仅使用标准库并经过验证。

---

## 快速安装

### Gemini CLI (新)

```bash
# 克隆仓库
git clone https://github.com/alirezarezvani/claude-skills.git
cd claude-skills

# 运行设置脚本
./scripts/gemini-install.sh

# 开始使用技能
> activate_skill(name="senior-architect")
```

### Claude Code (推荐)

```bash
# 添加市场
/plugin marketplace add alirezarezvani/claude-skills

# 按领域安装
/plugin install engineering-skills@claude-code-skills          # 23 个核心工程技能
/plugin install engineering-advanced-skills@claude-code-skills  # 25 个 POWERFUL 级别技能
/plugin install product-skills@claude-code-skills               # 8 个产品技能
/plugin install marketing-skills@claude-code-skills             # 42 个营销技能
/plugin install ra-qm-skills@claude-code-skills                 # 12 个法规/质量技能
/plugin install pm-skills@claude-code-skills                    # 6 个项目管理技能
/plugin install c-level-skills@claude-code-skills               # 28 个 C-level 顾问技能（全套 C-suite）
/plugin install business-growth-skills@claude-code-skills       # 4 个业务与增长技能
/plugin install finance-skills@claude-code-skills               # 2 个财务技能（分析师 + SaaS 指标）

# 或安装单个技能
/plugin install skill-security-auditor@claude-code-skills       # 安全扫描器
/plugin install playwright-pro@claude-code-skills                  # Playwright 测试工具包
/plugin install self-improving-agent@claude-code-skills         # 自动记忆整理
/plugin install content-creator@claude-code-skills              # 单个技能
```

### OpenAI Codex

```bash
npx agent-skills-cli add alirezarezvani/claude-skills --agent codex
# 或：git clone + ./scripts/codex-install.sh
```

### OpenClaw

```bash
bash <(curl -s https://raw.githubusercontent.com/alirezarezvani/claude-skills/main/scripts/openclaw-install.sh)
```

### 手动安装

```bash
git clone https://github.com/alirezarezvani/claude-skills.git
# 将任何技能文件夹复制到 ~/.claude/skills/ (Claude Code) 或 ~/.codex/skills/ (Codex)
```

---

## 技能概览

**涵盖 9 个领域的 171 个技能：**

| 领域 | 技能数量 | 亮点 | 详情 |
|--------|--------|------------|---------|
| **🔧 工程 — 核心** | 23 | 架构、前端、后端、全栈、QA、DevOps、SecOps、AI/ML、数据、Playwright、自我进化 Agent | [engineering-team/](engineering-team/) |
| **🎭 Playwright 专业版** | 9+3 | 测试生成、脆弱点修复、Cypress/Selenium 迁移、TestRail、BrowserStack、55 个模板 | [engineering-team/playwright-pro](engineering-team/playwright-pro/) |
| **🧠 自我进化 Agent** | 5+2 | 自动记忆整理、模式升级、技能提取、记忆健康 | [engineering-team/self-improving-agent](engineering-team/self-improving-agent/) |
| **⚡ 工程 — POWERFUL** | 25 | Agent 设计师、RAG 架构师、数据库设计师、CI/CD 构建器、安全审计员、MCP 构建器 | [engineering/](engineering/) |
| **🎯 产品** | 8 | 产品经理、敏捷 PO、战略家、UX 研究员、UI 设计、落地页 (TSX + Tailwind)、SaaS 脚手架 | [product-team/](product-team/) |
| **📣 营销** | 42 | 7 个分组：内容 (8)、SEO (5)、CRO (6)、渠道 (5)、增长 (4)、情报 (4)、销售 (2) + 上下文基础 + 编排路由器。27 个 Python 工具。 | [marketing-skill/](marketing-skill/) |
| **📋 项目管理** | 6 | 高级 PM、Scrum Master、Jira、Confluence、Atlassian 管理、模板 | [project-management/](project-management/) |
| **🏥 法规与质量管理** | 12 | ISO 13485、MDR 2017/745、FDA、ISO 27001、GDPR、CAPA、风险管理 | [ra-qm-team/](ra-qm-team/) |
| **💼 C-Level 咨询** | 28 | 全套 C-suite (10 个角色) + 编排 + 董事会会议 + 文化与协作 | [c-level-advisor/](c-level-advisor/) |
| **📈 业务与增长** | 4 | 客户成功、销售工程师、收入运营、合同与提案 | [business-growth/](business-growth/) |
| **💰 财务** | 2 | 财务分析师 (DCF、预算、预测)、SaaS 指标教练 (ARR、MRR、流失率、LTV、CAC) | [finance/](finance/) |

---

## ⚡ POWERFUL 级别

25 个具有深厚生产级能力的高级技能：

| 技能 | 功能说明 |
|-------|-------------|
| **agent-designer** | 多 Agent 编排、工具 Schema、性能评估 |
| **agent-workflow-designer** | 顺序、并行、路由、编排和评估器模式 |
| **rag-architect** | RAG 管道构建器、分块优化器、检索评估器 |
| **database-designer** | Schema 分析、ERD 生成、索引优化器、迁移生成器 |
| **database-schema-designer** | 需求 → 迁移、类型、种子数据、RLS 策略 |
| **migration-architect** | 迁移计划、兼容性检查、回滚生成器 |
| **skill-security-auditor** | 🔒 安全门禁 —— 在安装前扫描技能是否存在恶意代码 |
| **ci-cd-pipeline-builder** | 分析技术栈 → 生成 GitHub Actions / GitLab CI 配置 |
| **mcp-server-builder** | 从 OpenAPI 规范构建 MCP 服务器 |
| **pr-review-expert** | 爆炸半径分析、安全扫描、覆盖率差异分析 |
| **api-design-reviewer** | REST API Linter、破坏性变更检测、设计评分卡 |
| **api-test-suite-builder** | 扫描 API 路由 → 生成完整的测试套件 |
| **dependency-auditor** | 多语言扫描、许可证合规、升级计划 |
| **release-manager** | 变更日志生成器、语义化版本升级、就绪性检查 |
| **observability-designer** | SLO 设计、告警优化器、仪表板生成器 |
| **performance-profiler** | Node/Python/Go 性能剖析、包分析、负载测试 |
| **monorepo-navigator** | Turborepo/Nx/pnpm 工作区管理与影响分析 |
| **changelog-generator** | 约定式提交 → 结构化变更日志 |
| **codebase-onboarding** | 通过代码库分析自动生成入职文档 |
| **runbook-generator** | 代码库 → 带有命令的操作手册 |
| **git-worktree-manager** | 具有端口隔离和环境同步的并行开发 |
| **env-secrets-manager** | .env 管理、泄漏检测、轮转工作流 |
| **incident-commander** | 故障响应指南、严重程度分级、PIR 生成器 |
| **tech-debt-tracker** | 代码库债务扫描、优先级排序、趋势仪表板 |
| **interview-system-designer** | 面试流程设计、题库、校准器 |

---

## 🔒 技能安全审计员

v2.0.0 新功能 —— 在安装前审计任何技能的安全风险：

```bash
python3 engineering/skill-security-auditor/scripts/skill_security_auditor.py /path/to/skill/
```

扫描内容包括：命令注入、代码执行、数据外泄、提示词注入、依赖供应链风险、特权提升。返回 **通过 / 警告 / 失败** 以及修复指南。

**零依赖。** 可以在任何运行 Python 的地方使用。

---

## 最近增强的技能

为以下技能添加了生产级升级：

- `engineering/git-worktree-manager` —— 工作树生命周期 + 清理自动化脚本
- `engineering/mcp-server-builder` —— OpenAPI -> MCP 脚手架 + 清单验证器
- `engineering/changelog-generator` —— 发布说明生成器 + 约定式提交 Linter
- `engineering/ci-cd-pipeline-builder` —— 栈检测器 + 管道生成器
- `marketing-skill/prompt-engineer-toolkit` —— 提示词 A/B 测试器 + 提示词版本/差异管理器

每个技能现在都附带了 `scripts/`、提取出的 `references/` 以及以使用为核心的 `README.md`。

---

## 使用示例

### 架构审查
```
使用 senior-architect 技能，审查我们的微服务架构并识别前 3 个可扩展性风险。
```

### 内容创作
```
使用 content-creator 技能，撰写一篇关于 AI 辅助开发的博客文章。针对 "Claude Code 教程" 进行 SEO 优化。
```

### 合规性审计
```
使用 mdr-745-specialist 技能，审查我们的技术文档是否存在 MDR 附件 II 的合规性差距。
```

---

## Python 分析工具

随技能附带 240 个 CLI 工具（全部经过验证，仅限标准库）：

```bash
# SaaS 健康检查
python3 finance/saas-metrics-coach/scripts/metrics_calculator.py --mrr 80000 --customers 200 --churned 3 --json

# 品牌语气分析
python3 marketing-skill/content-production/scripts/brand_voice_analyzer.py article.txt

# 技术债评分
python3 c-level-advisor/cto-advisor/scripts/tech_debt_analyzer.py /path/to/codebase

# RICE 优先级排序
python3 product-team/product-manager-toolkit/scripts/rice_prioritizer.py features.csv

# 安全审计
python3 engineering/skill-security-auditor/scripts/skill_security_auditor.py /path/to/skill/

# 落地页 (TSX + Tailwind)
python3 product-team/landing-page-generator/scripts/landing_page_scaffolder.py config.json --format tsx
```

---

## 相关项目

| 项目 | 描述 |
|---------|-------------|
| [**Claude Code Skills & Agents Factory**](https://github.com/alirezarezvani/claude-code-skills-agents-factory) | 大规模构建技能的方法论 |
| [**Claude Code Tresor**](https://github.com/alirezarezvani/claude-code-tresor) | 包含 60 多个提示词模板的生产力工具包 |
| [**Product Manager Skills**](https://github.com/Digidai/product-manager-skills) | 具有 6 个知识领域、12 个模板、30 多个框架的高级 PM Agent —— 涵盖发现、战略、交付、SaaS 指标、职业教练、AI 产品工艺 |

---

## 常见问题

**如何安装 Claude Code 插件？**
使用 `/plugin marketplace add alirezarezvani/claude-skills` 添加市场，然后使用 `/plugin install <name>@claude-code-skills` 安装任何技能包。

**这些技能适用于 OpenAI Codex 吗？**
是的。这些技能原生支持 Claude Code、OpenAI Codex、Gemini CLI 和 OpenClaw。请参阅上方的快速安装部分。

**更新会破坏我的安装吗？**
不会。我们遵循语义化版本控制，并在补丁版本中保持向后兼容。在补丁版本中，现有的脚本参数、插件源路径和 SKILL.md 结构永远不会改变。有关每个版本的详细信息，请参阅 [CHANGELOG](CHANGELOG.md)。

**Python 工具是否无需依赖？**
是的。所有 240 个 Python CLI 工具仅使用标准库 —— 无需 pip 安装。每个脚本都经过验证，可以通过 `--help` 运行。

**如何创建我自己的 Claude Code 技能？**
每个技能都是一个包含 `SKILL.md`（frontmatter + 指令）、可选的 `scripts/`、`references/` 和 `assets/` 的文件夹。有关分步指南，请参阅 [Skills & Agents Factory](https://github.com/alirezarezvani/claude-code-skills-agents-factory)。

---

## 贡献

我们欢迎贡献！请参阅 [CONTRIBUTING.md](CONTRIBUTING.md) 了解指南。

**快速建议：**
- 在服务不足的领域添加新技能
- 改进现有的 Python 工具
- 为脚本添加测试覆盖
- 为非英语市场翻译技能

---

## 许可证

MIT —— 详情请参阅 [LICENSE](LICENSE)。

---

## Star 历史

[![Star History Chart](https://api.star-history.com/svg?repos=alirezarezvani/claude-skills&type=Date)](https://star-history.com/#alirezarezvani/claude-skills&Date)

---

**由 [Alireza Rezvani](https://alirezarezvani.com) 构建** · [Medium](https://alirezarezvani.medium.com) · [Twitter](https://twitter.com/nginitycloud)
