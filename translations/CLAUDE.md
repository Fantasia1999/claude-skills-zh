# CLAUDE.md

本文件为在当前仓库中工作的 Claude Code (claude.ai/code) 提供指导。

## 项目宗旨

这是一个面向 Claude AI 和 Claude Code 的**综合技能库** —— 包含了领域专业知识、最佳实践、分析工具和战略框架的、可重用的生产级技能包。本仓库提供模块化技能，团队可以直接下载并应用于其工作流中。

**当前规模：** 分布在 9 个领域的 171 个生产就绪技能，包含 240 个 Python 自动化工具、343 个参考指南、14 个 agents 和 14 个 slash commands。

**关键区别**：这并非传统的应用程序。它是一个技能包库，旨在由用户提取并部署到他们自己的 Claude 工作流中。

## 导航图

本仓库采用**模块化文档**。有关特定领域的指导，请参阅：

| 领域 | CLAUDE.md 位置 | 重点 |
|--------|-------------------|-------|
| **智能体开发** | [agents/CLAUDE.md](agents/CLAUDE.md) | cs-* agent 创建、YAML frontmatter、相对路径 |
| **营销技能** | [marketing-skill/CLAUDE.md](marketing-skill/CLAUDE.md) | 内容创作、SEO、ASO、需求挖掘、活动分析 |
| **产品团队** | [product-team/CLAUDE.md](product-team/CLAUDE.md) | RICE、OKRs、用户故事、UX 研究、SaaS 脚手架 |
| **工程（核心）** | [engineering-team/CLAUDE.md](engineering-team/CLAUDE.md) | 全栈、AI/ML、DevOps、安全、数据、QA 工具 |
| **工程（进阶）** | [engineering/](engineering/) | Agent 设计、RAG、MCP、CI/CD、数据库、可观测性 |
| **C-Level 咨询** | [c-level-advisor/CLAUDE.md](c-level-advisor/CLAUDE.md) | CEO/CTO 战略决策 |
| **项目管理** | [project-management/CLAUDE.md](project-management/CLAUDE.md) | Atlassian MCP、Jira/Confluence 集成 |
| **RA/QM 合规** | [ra-qm-team/CLAUDE.md](ra-qm-team/CLAUDE.md) | ISO 13485、MDR、FDA、GDPR、ISO 27001 合规 |
| **业务与增长** | [business-growth/CLAUDE.md](business-growth/CLAUDE.md) | 客户成功、销售工程、收入运营 |
| **财务** | [finance/CLAUDE.md](finance/CLAUDE.md) | 财务分析、DCF 估值、预算、预测、SaaS 指标 |
| **标准库** | [standards/CLAUDE.md](standards/CLAUDE.md) | 沟通、质量、git、安全标准 |
| **模板** | [templates/CLAUDE.md](templates/CLAUDE.md) | 模板系统使用 |

## 架构概览

### 仓库结构

```
claude-code-skills/
├── .claude-plugin/            # 插件注册表 (marketplace.json)
├── agents/                    # 分布在所有领域的 14 个 cs-* 前缀 agents
├── commands/                  # 14 个 slash commands (changelog, tdd, saas-health 等)
├── engineering-team/          # 23 个核心工程技能 + Playwright Pro + 自我进化 Agent
├── engineering/               # 25 个 POWERFUL 级高级技能
├── product-team/              # 8 个产品技能 + Python 工具
├── marketing-skill/           # 42 个营销技能 (7 个 pod) + Python 工具
├── c-level-advisor/           # 28 个 C-level 咨询技能 (10 个角色 + 编排)
├── project-management/        # 6 个 PM 技能 + Atlassian MCP
├── ra-qm-team/                # 12 个 RA/QM 合规技能
├── business-growth/           # 4 个业务与增长技能 + Python 工具
├── finance/                   # 2 个财务技能 + Python 工具
├── eval-workspace/            # 技能评估结果 (Tessl)
├── standards/                 # 5 个标准库文件
├── templates/                 # 可重用模板
├── docs/                      # MkDocs Material 文档站点
├── scripts/                   # 构建脚本 (文档生成)
└── documentation/             # 实施计划、冲刺、交付
```

### 技能包模式

每个技能遵循以下结构：
```
skill-name/
├── SKILL.md              # 主文档
├── scripts/              # Python CLI 工具（无 ML/LLM 调用）
├── references/           # 专家知识库
└── assets/               # 用户模板
```

**设计哲学**：技能是自包含的包。每个包都包含可执行工具（Python 脚本）、知识库（markdown 参考资料）和面向用户的模板。团队可以提取技能文件夹并立即使用。

**关键模式**：知识从 `references/` 流向 → `SKILL.md` 工作流 → 通过 `scripts/` 执行 → 使用 `assets/` 模板应用。

## Git 工作流

**分支策略：** feature → dev → main (仅限 PR)

**分支保护已启用：** Main 分支需要 PR 批准。禁止直接推送。

### 快速开始

```bash
# 1. 始终从 dev 开始
git checkout dev
git pull origin dev

# 2. 创建特性分支
git checkout -b feature/agents-{name}

# 3. 工作并提交（采用约定式提交）
feat(agents): implement cs-{agent-name}
fix(tool): correct calculation logic
docs(workflow): update branch strategy

# 4. 推送并创建指向 dev 的 PR
git push origin feature/agents-{name}
gh pr create --base dev --head feature/agents-{name}

# 5. 获得批准后，PR 合并至 dev
# 6. 定期地，dev 通过 PR 合并至 main
```

**分支保护规则：**
- ✅ Main: 需要 PR 批准，禁止直接推送
- ✅ Dev: 未受保护，但建议使用 PR
- ✅ 所有分支: 强制执行约定式提交 (Conventional commits)

完整工作流指南请参阅 [documentation/WORKFLOW.md](documentation/WORKFLOW.md)。
提交标准请参阅 [standards/git/git-workflow-standards.md](standards/git/git-workflow-standards.md)。

## 开发环境

**不使用构建系统或测试框架** —— 这是为了可移植性而刻意设计的。

**Python 脚本：**
- 仅使用标准库（最小依赖）
- 采用 CLI 优先设计，便于自动化
- 同时支持 JSON 和人类可读的输出
- 无 ML/LLM 调用（保持技能的可移植性和速度）

**如果添加依赖：**
- 保持脚本在最小设置下可运行（最多执行 `pip install package`）
- 在 SKILL.md 中记录所有依赖
- 优先选择标准库实现

## 当前版本

**版本：** v2.1.2 (最新)

**v2.1.2 亮点：**
- 落地页生成器现在默认输出 **Next.js TSX + Tailwind CSS**（包含 4 种设计风格，7 个区块生成器）
- **品牌语调集成** —— 落地页工作流使用营销品牌语调分析器，使文案语气与设计风格相匹配
- 修复了所有领域的 25 个 Python 脚本（语法、依赖、argparse）
- 237/237 个脚本已通过 `--help` 验证
- 修复了竞争对手拆解 (Competitive teardown) SKILL.md（修复 6 个损坏的文件引用）
- 记录了跨领域工作流（产品 + 营销技能集成）

**v2.1.1 (2026-03-07)：**
- 通过 Tessl 质量审查，将 18 个技能从 66-83% 优化至 85-100%
- 为所有 SKILL.md 文件添加了 YAML frontmatter (name + description)
- 新增 6 个 agents + 5 个 slash commands，支持 Gemini CLI，上线 MkDocs 文档站点

**v2.0.0 (2026-02-16)：**
- 新增 25 个 POWERFUL 级工程技能 (engineering/ 文件夹)
- 插件市场基础设施 (.claude-plugin/marketplace.json)
- 多平台支持：Claude Code, OpenAI Codex, OpenClaw

**往期冲刺：** 历史记录请参阅 [documentation/delivery/](documentation/delivery/) 和 [CHANGELOG.md](CHANGELOG.md)。

## 路线图

**阶段 1-2 已完成：** 9 个领域共部署了 171 个生产就绪技能
- 工程核心 (23)、工程进阶 (25)、产品 (8)、营销 (42)、项目管理 (6)、C-Level (28)、RA/QM (12)、业务与增长 (4)、财务 (2)
- 240 个 Python 自动化工具、343 个参考指南、14 个 agents、14 个 commands
- 完成了从工程到合规、销售、客户成功及财务的企业级全覆盖
- MkDocs Material 文档站点上线，包含 206 个已索引页面以优化 SEO

请参阅每个技能文件夹的 README.md 或路线图文件中的领域特定路线图。

## 核心原则

1. **技能即产品** —— 每个技能都可作为独立包部署
2. **文档驱动** —— 成功取决于清晰、可操作的文档
3. **算法优于 AI** —— 优先使用确定性分析（代码）而非 LLM 调用
4. **模板导向** —— 提供供用户自定义的现成模板
5. **平台特定** —— 具体的最佳实践 > 通用建议

## 应避免的反面模式

- 在技能之间创建依赖关系（保持每个技能自包含）
- 添加复杂的构建系统或测试框架（保持简单）
- 提供泛泛的建议（专注于具体的、可操作的框架）
- 在脚本中进行 LLM 调用（会破坏可移植性和速度）
- 过度记录文件结构（技能的设计初衷是简单的）

## 使用本仓库

**创建新技能：** 遵循相应领域的路线图和 CLAUDE.md 指南（参见上文导航图）。

**编辑现有技能：** 保持 markdown 文件之间的一致性。使用相同的语调、格式和结构模式。

**质量标准：** 每个技能应能为用户节省 40% 以上的时间，同时提高 30% 以上的一致性/质量。

## 其他资源

- **.gitignore:** 排除 .vscode/, .DS_Store, AGENTS.md, PROMPTS.md, .env*
- **插件注册表:** [.claude-plugin/marketplace.json](.claude-plugin/marketplace.json) —— 市场分发
- **标准库:** [standards/](standards/) —— 沟通、质量、git、文档、安全
- **实施计划:** [documentation/implementation/](documentation/implementation/)
- **冲刺交付:** [documentation/delivery/](documentation/delivery/)

---

**最近更新：** 2026年3月10日
**版本：** v2.1.2
**状态：** 9 个领域部署 171 个技能，19 个市场插件，文档站点已上线
