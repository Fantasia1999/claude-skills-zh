# 更新日志

Claude Skills Library 的所有重大更改都将记录在此文件中。

格式基于 [Keep a Changelog](https://keepachangelog.com/en/1.0.0/)，并且本项目遵循 [语义化版本 (Semantic Versioning)](https://semver.org/spec/v2.0.0.html)。

## [2.1.2] - 2026-03-10

### Changed — 产品团队质量与跨领域集成

**落地页生成器 — TSX + 品牌语调集成：**
- 落地页脚手架现在默认输出使用 Tailwind CSS 的 **Next.js/React TSX**（通过 `--format html` 保留 HTML 格式）
- 4 种 Tailwind 设计风格：`dark-saas`、`clean-minimal`、`bold-startup`、`enterprise`，具有完整的类映射
- 7 个区块生成器：导航栏、首屏 (hero)、特性、评价、定价、CTA、页脚
- 品牌语调集成：生成工作流现在包含品牌语调分析（第 2 步），使用 `marketing-skill/content-production/scripts/brand_voice_analyzer.py` 将语调配置文件映射到设计风格和文案框架
- 在 SKILL.md 中添加了相关技能交叉引用

**文档更新：**
- `product-team/CLAUDE.md` — 添加了工作流 4（品牌对齐落地页），更新了带有 TSX 文档的脚手架章节，添加了跨领域集成章节
- `product-team/README.md` — 修复了虚假脚本引用（删除了 7 个从未存在的脚本），纠正了技能、工具、智能体及命令计数
- `product-team/.codex/instructions.md` — 添加了品牌语调跨领域工作流和 TSX 默认说明

### Fixed
- **competitive-teardown/SKILL.md** — 修复了 6 个损坏的文件引用（`DATA_COLLECTION.md` → `references/data-collection-guide.md`, `TEMPLATES.md` → `references/analysis-templates.md`）
- **saas-scaffolder/scripts/project_bootstrapper.py** — 修复了与 Python <3.12 不兼容的 f-string 反斜杠语法
- **237 个 Python 脚本已验证** — 全部通过 `--help` 且无错误（上一个会话修复了所有领域中的 25 个脚本）

### Added
- `landing-page-generator/SKILL.md` — 将品牌语调分析作为生成工作流中的先决步骤
- Codex 和 Gemini 技能索引已与更新后的 SKILL.md 内容重新同步

### Backward Compatibility
- `--format html` 仍适用于落地页脚手架（TSX 是新默认值）
- 所有现有脚本 CLI 和参数保持不变
- 未删除或重命名任何技能
- 插件源路径保持不变 — 现有安装不会损坏

---

## [2.1.1] - 2026-03-07

### Changed — Tessl 质量优化 (#287)
通过 `tessl skill review --optimize` 将 18 个技能的评分从 66-83% 优化至 85-100%：

| 技能 | 之前 | 之后 |
|-------|--------|-------|
| `project-management/confluence-expert` | 66% | 94% |
| `project-management/jira-expert` | 77% | 97% |
| `product-team/product-strategist` | 76% | 85%+ |
| `marketing-skill/campaign-analytics` | 70% | 85%+ |
| `business-growth/customer-success-manager` | 70% | 85%+ |
| `business-growth/revenue-operations` | 70% | 85%+ |
| `finance/financial-analyst` | 70% | 85%+ |
| `engineering-team/senior-secops` | 75% | 94% |
| `marketing-skill/prompt-engineer-toolkit` | 79% | 90% |
| `ra-qm-team/quality-manager-qms-iso13485` | 76% | 85%+ |
| `engineering-team/senior-security` | 80% | 93% |
| `engineering-team/playwright-pro` | 82% | 100% |
| `engineering-team/senior-backend` | 83% | 100% |
| `engineering-team/senior-qa` | 83% | 100% |
| `engineering-team/senior-ml-engineer` | 82% | 99% |
| `engineering-team/ms365-tenant-manager` | 83% | 100% |
| `engineering-team/aws-solution-architect` | 83% | 94% |
| `c-level-advisor/cto-advisor` | 82% | 99% |
| `marketing-skill/marketing-demand-acquisition` | 72% | 99% |

### Fixed
- 创建了缺失的 `finance/financial-analyst/references/industry-adaptations.md`（引用已声明但文件不存在）
- 删除了失效的 `project-management/packaged-skills/` 文件夹（zip 文件是多余的）

### Added
- `SKILL_PIPELINE.md` — 所有技能工作必须遵循的强制性 9 阶段生产流水线

### Verified
- Claude Code 合规性：18/18 通过（修复后）
- 所有 YAML frontmatter 有效
- 所有文件引用均可解析
- 所有 SKILL.md 文件均在 500 行以内

## [Unreleased]

### Added
- **skill-security-auditor** (POWERFUL 等级) — 用于 AI 智能体技能的安全审计和漏洞扫描器。扫描恶意代码、提示词注入、数据外泄、供应链风险和权限提升。零依赖，提供 通过/警告/失败 判定。
- `engineering/git-worktree-manager` 增强：
  - 添加了 `scripts/worktree_manager.py`（工作树创建、端口分配、环境同步、可选依赖安装）
  - 添加了 `scripts/worktree_cleanup.py`（带有安全清理选项的陈旧/脏/已合并分析）
  - 添加了提取的参考文献和新的技能 README
- `engineering/mcp-server-builder` 增强：
  - 添加了 `scripts/openapi_to_mcp.py`（OpenAPI -> MCP 配置清单 + 脚手架生成）
  - 添加了 `scripts/mcp_validator.py`（工具定义验证和严格检查）
  - 将模板/指南提取至参考文献并添加了技能 README
- `engineering/changelog-generator` 增强：
  - 添加了 `scripts/generate_changelog.py`（约定式提交解析 + Keep a Changelog 渲染）
  - 添加了 `scripts/commit_linter.py`（严格的约定式提交验证）
  - 将 CI/格式/单体仓库文档提取至参考文献并添加了技能 README
- `engineering/ci-cd-pipeline-builder` 增强：
  - 添加了 `scripts/stack_detector.py`（技术栈和工具检测）
  - 添加了 `scripts/pipeline_generator.py`（GitHub Actions / GitLab CI YAML 生成）
  - 将平台模板提取至参考文献并添加了技能 README
- `marketing-skill/prompt-engineer-toolkit` 增强：
  - 添加了 `scripts/prompt_tester.py`（带有逐案评分的 A/B 提示词评估）
  - 添加了 `scripts/prompt_versioner.py`（提示词历史、差异对比、变更日志管理）
  - 将提示词库/指南提取至参考文献并添加了技能 README

### Changed
- 将五个增强型技能重构为简洁、工作流优先的 `SKILL.md` 文档，符合 Anthropic 最佳实践。
- 更新了 `engineering/.claude-plugin/plugin.json` 元数据：
  - 描述现在反映了 25 个高级工程技能
  - 版本从 `1.0.0` 提升至 `1.1.0`
- 更新了根目录 `README.md`，增加了专门的 "最近增强的技能" 章节。

### Planned
- 完成 Anthropic 最佳实践重构（剩余 5/42 个技能）
- 为剩余的 RA/QM 技能提供生产级 Python 工具
- 营销领域扩展：SEO 优化器、社交媒体经理技能

---

## [2.0.0] - 2026-02-16

### ⚡ POWERFUL 等级 — 25 个新技能

一类全新的、深度工程化的技能，配备全面的工具：

- **incident-commander** — 包含严重性分类器、时间线重建器和 PIR 生成器的事件响应剧本
- **tech-debt-tracker** — 具有 AST 解析、债务优先级排序和趋势仪表板的代码库债务扫描器
- **api-design-reviewer** — REST API linter、破坏性变更检测器和 API 设计评分卡
- **interview-system-designer** — 面试环设计器、题库生成器和招聘校准器
- **migration-architect** — 迁移规划器、兼容性检查器和回滚生成器
- **observability-designer** — SLO 设计器、警报优化器和仪表板生成器
- **dependency-auditor** — 多语言依赖扫描器、许可证合规检查器和升级规划器
- **release-manager** — 自动化变更日志生成器、语义化版本提升器和发布就绪检查器
- **database-designer** — 带有 ERD 生成、索引优化器和迁移生成器的架构分析器
- **rag-architect** — RAG 流水线构建器、分块优化器和检索评估器
- **agent-designer** — 多智能体架构师、工具架构生成器和智能体性能评估器
- **skill-tester** — 元技能验证器、脚本测试器和质量评分器
- **agent-workflow-designer** — 具有顺序、并行、路由、编排和评估模式的多智能体协同系统设计器
- **api-test-suite-builder** — 跨框架（Next.js, Express, FastAPI, Django REST）的 API 路由扫描器和测试套件生成器
- **changelog-generator** — 约定式提交解析器、语义化版本提升器和结构化变更日志生成器
- **ci-cd-pipeline-builder** — 适用于 GitHub Actions、GitLab CI 等的技术栈感知型 CI/CD 流水线生成器
- **codebase-onboarding** — 代码库分析器和新团队成员入职文档生成器
- **database-schema-designer** — 具有迁移支持的数据库架构设计和建模工具
- **env-secrets-manager** — 跨开发/测试/生产生命周期的环境和机密管理
- **git-worktree-manager** — 适用于并行开发工作流的系统化 Git 工作树管理
- **mcp-server-builder** — MCP (Model Context Protocol) 服务脚手架和实现指南
- **monorepo-navigator** — 适用于 Turborepo, Nx, pnpm workspaces 和 Lerna 的单体仓库管理
- **performance-profiler** — 适用于 Node.js, Python 和 Go 应用程序的系统化性能分析
- **pr-review-expert** — 针对 GitHub PR 和 GitLab MR 具有系统化分析的结构化代码审查
- **runbook-generator** — 具有技术栈检测的生产级操作运行手册生成器

### 🆕 新领域与技能

- **business-growth** 领域 (3 个技能):
  - `customer-success-manager` — 入职、保留、扩展、健康评分（2 个 Python 工具）
  - `sales-engineer` — 技术销售、方案设计、RFP 响应（2 个 Python 工具）
  - `revenue-operations` — 漏斗分析、预测、流程优化（2 个 Python 工具）
- **finance** 领域 (1 个技能):
  - `financial-analyst` — DCF 估值、预算、预测、财务建模（3 个 Python 工具）
- **marketing** 新增:
  - `campaign-analytics` — 多触点归因、漏斗转化、活动投资回报率 (ROI)（3 个 Python 工具）

### 🔄 Anthropic 最佳实践重构 (37/42 个技能)

遵循 Anthropic 的智能体技能规范，对现有技能进行了重大重写。每个重构后的技能都包含：
- 专业元数据（许可证、版本、类别、领域、关键词）
- 用于更好激活 Claude 的触发词
- 带有适当章节导航的目录
- 带有验证检查点的编号工作流
- 渐进式披露架构 (PDA)
- 简洁的 SKILL.md（目标 <200 行），带有分层参考文献文件

**重构后的工程技能 (14):**
- `senior-architect`, `senior-frontend`, `senior-backend`, `senior-fullstack`
- `senior-qa`, `senior-secops`, `senior-security`, `code-reviewer`
- `senior-data-engineer`, `senior-computer-vision`, `senior-ml-engineer`
- `senior-prompt-engineer`, `tdd-guide`, `tech-stack-evaluator`

**重构后的产品与项目管理技能 (5):**
- `product-manager-toolkit`, `product-strategist`, `agile-product-owner`
- `ux-researcher-designer`, `ui-design-system`

**重构后的 RA/QM 技能 (12):**
- `regulatory-affairs-head`, `quality-manager-qmr`, `quality-manager-qms-iso13485`
- `capa-officer`, `quality-documentation-manager`, `risk-management-specialist`
- `information-security-manager-iso27001`, `mdr-745-specialist`, `fda-consultant-specialist`
- `qms-audit-expert`, `isms-audit-expert`, `gdpr-dsgvo-expert`

**重构后的营销技能 (4):**
- `marketing-demand-acquisition`, `marketing-strategy-pmm`
- `content-creator`, `app-store-optimization`

**其他重构技能 (2):**
- `aws-solution-architect`, `ms365-tenant-manager`

### 🔧 升级的技能
- `scrum-master` 和 `senior-pm` 升级至 POWERFUL 等级 — PR #190

### 🤖 平台支持
- **OpenAI Codex 支持** — 无需重新调整结构的完全兼容 — PR #43, #45, #47
- **Claude Code 原生市场** — `marketplace.json` 和插件支持 — PR #182, #185
- **Codex 技能同步** — 用于 Codex 集成的自动化符号链接工作流

### 📊 统计
- 横跨 9 个领域共 **86 个总技能**（从 6 个领域 42 个增加）
- **92+ Python 自动化工具**（从 20+ 增加）
- `engineering/` 领域中包含 **26 个 POWERFUL 等级技能**（包括 skill-security-auditor）
- **37/42 个原始技能已根据 Anthropic 最佳实践重构**

### Fixed
- CI 工作流 (`smart-sync.yml`, `pr-issue-auto-close.yml`) — PR #193
- 安装文档 (Issue #189) — PR #193
- 修正了具有正确计数和缺失领域的 Plugin JSON — PR #186
- 从 zip 文件提取 PM 技能至标准目录 — PR #184, #185
- 纠正了营销技能计数（共 6 个） — PR #182
- Codex 技能同步工作流修复 — PR #178, #179, #180
- `social-media-analyzer` 以正确的组织结构重新调整 — PR #147, #151

---

## [1.1.0] - 2025-10-21 - Anthropic 最佳实践重构 (第一阶段)

### Changed — 营销与 C-Level 技能

**使用 Anthropic 智能体技能规范进行增强：**

**营销技能 (3 个技能):**
- 添加了专业元数据（许可证、版本、类别、领域）
- 添加了关键词章节以更好地被发现
- 通过显式触发词增强了描述
- 添加了 python-tools 和技术栈文档

**C-Level 技能 (2 个技能):**
- 添加了带有框架的专业元数据
- 添加了关键词章节（每个技能 20+ 关键词）
- 为了更好地激活 Claude 增强了描述
- 添加了技术和战略术语

### Added
- `documentation/implementation/SKILLS_REFACTORING_PLAN.md` — 完整的 4 阶段重构路线图
- `documentation/PYTHON_TOOLS_AUDIT.md` — 全面的工具质量评估

**重构进度：** 5/42 个技能完成 (12%)

---

## [1.0.2] - 2025-10-21

### Added
- `LICENSE` 文件 — 官方 MIT 许可证
- `CONTRIBUTING.md` — 贡献指南和标准
- `CODE_OF_CONDUCT.md` — 社区标准 (Contributor Covenant 2.0)
- `SECURITY.md` — 安全政策和漏洞报告
- `CHANGELOG.md` — 版本历史追踪

### Documentation
- 完整的开源 GitHub 仓库设置
- 专业社区健康文件
- 清晰的贡献流程
- 安全漏洞处理

---

## [1.0.1] - 2025-10-21

### Added
- 在 README.md 中添加 GitHub Star History 图表
- 专业的仓库介绍

### Changed
- 修复了 README.md 目录锚点链接
- 重新组织了项目管理文件夹 (packaged-skills/ 结构)

---

## [1.0.0] - 2025-10-21

### Added — 完整初始发布

**横跨 6 个领域的 42 个生产级技能：**

#### 营销技能 (3)
- `content-creator` — 品牌语调分析器、SEO 优化器、内容框架
- `marketing-demand-acquisition` — 需求生成、付费媒体、CAC 计算器
- `marketing-strategy-pmm` — 定位、GTM、竞争情报

#### C-Level 咨询 (2)
- `ceo-advisor` — 战略分析器、财务方案建模、董事会治理
- `cto-advisor` — 技术债务分析器、团队扩展计算器、工程指标

#### 产品团队 (5)
- `product-manager-toolkit` — RICE 优先级排序器、面试分析器、PRD 模板
- `agile-product-owner` — 用户故事生成器、冲刺规划
- `product-strategist` — OKR 级联生成器、战略规划
- `ux-researcher-designer` — 用户画像生成器、用户研究
- `ui-design-system` — 设计令牌生成器、组件架构

#### 项目管理 (6)
- `senior-pm` — 投资组合管理、利益相关者对齐
- `scrum-master` — 冲刺仪式、敏捷教练
- `jira-expert` — JQL 精通、配置、仪表板
- `confluence-expert` — 知识管理、文档
- `atlassian-admin` — 系统管理、安全
- `atlassian-templates` — 模板设计、15+ 准备就绪的模板

#### 工程 — 核心 (9)
- `senior-architect` — 架构图、依赖分析、ADR
- `senior-frontend` — React 组件、打包优化
- `senior-backend` — API 脚手架、数据库迁移、负载测试
- `senior-fullstack` — 项目脚手架、代码质量分析器
- `senior-qa` — 测试套件生成器、覆盖率分析器、E2E 测试
- `senior-devops` — CI/CD 流水线、Terraform、部署自动化
- `senior-secops` — 安全扫描器、漏洞评估、合规性
- `code-reviewer` — PR 分析器、代码质量检查器
- `senior-security` — 威胁建模、安全审计、渗透测试

#### 工程 — AI/ML/数据 (5)
- `senior-data-scientist` — 实验设计器、特征工程、统计分析
- `senior-data-engineer` — 流水线编排器、数据质量验证器、ETL
- `senior-ml-engineer` — 模型部署、MLOps 设置、RAG 系统构建器
- `senior-prompt-engineer` — 提示词优化器、RAG 评估器、智能体编排器
- `senior-computer-vision` — 视觉模型训练器、推理优化器、视频处理器

#### 监管事务与质量管理 (12)
- `regulatory-affairs-head` — 监管路径分析器、提交追踪
- `quality-manager-qmr` — QMS 有效性监控、合规仪表板
- `quality-manager-qms-iso13485` — QMS 合规检查器、设计控制追踪
- `capa-officer` — CAPA 追踪器、根因分析器、趋势分析
- `quality-documentation-manager` — 文档版本控制、技术文件构建器
- `risk-management-specialist` — 风险登记簿管理器、FMEA 计算器
- `information-security-manager-iso27001` — ISMS 合规、安全风险评估
- `mdr-745-specialist` — MDR 合规检查器、UDI 生成器
- `fda-consultant-specialist` — FDA 提交打包器、QSR 合规
- `qms-audit-expert` — 审计规划器、发现追踪器
- `isms-audit-expert` — ISMS 审计规划器、安全控制评估器
- `gdpr-dsgvo-expert` — GDPR 合规检查器、DPIA 生成器

### Documentation
- 包含所有 42 个技能的综合 README.md
- 领域特定 README 文件（6 个领域）
- CLAUDE.md 开发指南
- 安装和使用指南
- 实际场景演练

### Automation
- 20+ 经验证的生产级 Python CLI 工具
- 90+ 综合参考指南
- Atlassian MCP 服务集成

---

## 版本历史摘要

| 版本 | 日期 | 技能 | 领域 | 关键更改 |
|---------|------|--------|---------|-------------|
| 2.1.2 | 2026-03-10 | 170 | 9 | 落地页 TSX 输出、品牌语调集成、25 个脚本修复 |
| 2.1.1 | 2026-03-07 | 170 | 9 | 通过 Tessl 优化了 18 个技能、YAML frontmatter、智能体及命令 |
| 2.0.0 | 2026-02-16 | 86 | 9 | 26 个 POWERFUL 等级技能、37 个已重构、Codex 支持、3 个新领域 |
| 1.1.0 | 2025-10-21 | 42 | 6 | Anthropic 最佳实践重构（5 个技能） |
| 1.0.2 | 2025-10-21 | 42 | 6 | GitHub 仓库页面（LICENSE, CONTRIBUTING 等） |
| 1.0.1 | 2025-10-21 | 42 | 6 | Star History、链接修复 |
| 1.0.0 | 2025-10-21 | 42 | 6 | 初始发布 — 42 个技能，6 个领域 |

---

## 语义化版本

- **主版本 (Major, x.0.0):** 破坏性变更、主要新领域、重大架构转变
- **次版本 (Minor, 1.x.0):** 新技能、重大增强
- **修订版本 (Patch, 1.0.x):** 错误修复、文档更新、细微改进

---

[Unreleased]: https://github.com/alirezarezvani/claude-skills/compare/v2.1.2...HEAD
[2.1.2]: https://github.com/alirezarezvani/claude-skills/compare/v2.1.1...v2.1.2
[2.1.1]: https://github.com/alirezarezvani/claude-skills/compare/v2.0.0...v2.1.1
[2.0.0]: https://github.com/alirezarezvani/claude-skills/compare/v1.0.2...v2.0.0
[1.1.0]: https://github.com/alirezarezvani/claude-skills/compare/v1.0.1...v1.1.0
[1.0.2]: https://github.com/alirezarezvani/claude-skills/compare/v1.0.1...v1.0.2
[1.0.1]: https://github.com/alirezarezvani/claude-skills/compare/v1.0.0...v1.0.1
[1.0.0]: https://github.com/alirezarezvani/claude-skills/releases/tag/v1.0.0
