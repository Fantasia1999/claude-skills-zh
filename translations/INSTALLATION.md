# 安装指南 - Claude 技能库

针对跨多个 AI Agent 和平台的 170 个生产级技能的完整安装指南。

## 目录

- [快速开始](#quick-start)
- [Claude Code 原生市场](#claude-code-native-marketplace-new)
- [通用安装程序](#universal-installer)
- [OpenAI Codex 安装](#openai-codex-installation)
- [Gemini CLI 安装](#gemini-cli-installation)
- [OpenClaw 安装](#openclaw-installation)
- [逐个技能安装](#per-skill-installation)
- [多 Agent 设置](#multi-agent-setup)
- [手动安装](#manual-installation)
- [验证与测试](#verification--testing)
- [故障排除](#troubleshooting)
- [卸载](#uninstallation)

---

## 快速开始

**选择你的 Agent：**

### 针对 Claude Code 用户（推荐）

```bash
# 在 Claude Code 中运行：
/plugin marketplace add alirezarezvani/claude-skills
/plugin install marketing-skills@claude-code-skills
```

原生集成，支持自动更新和版本管理。

### 针对 OpenAI Codex 用户

```bash
# 选项 1：通用安装程序
npx agent-skills-cli add alirezarezvani/claude-skills --agent codex

# 选项 2：直接安装脚本
git clone https://github.com/alirezarezvani/claude-skills.git
cd claude-skills
./scripts/codex-install.sh
```

### 针对 Gemini CLI 用户

```bash
# Gemini CLI 设置脚本
git clone https://github.com/alirezarezvani/claude-skills.git
cd claude-skills
./scripts/gemini-install.sh
```

技能安装至 `.gemini/skills/`，并通过 `activate_skill(name="skill-name")` 激活。

技能安装至 `~/.codex/skills/`。详见 [OpenAI Codex 安装](#openai-codex-installation)。

### 针对 OpenClaw 用户

```bash
# 从 ClawHub 安装
clawhub install alirezarezvani/claude-skills

# 或手动安装
git clone https://github.com/alirezarezvani/claude-skills.git
cp -r claude-skills/engineering-team ~/.openclaw/skills/
```

技能通过 YAML frontmatter 触发器加载。详见 [OpenClaw 安装](#openclaw-installation)。

### 针对所有其他 Agent（Cursor, VS Code, Goose 等）

```bash
npx agent-skills-cli add alirezarezvani/claude-skills
```

此单一命令会自动将所有技能安装到所有受支持的 Agent。

**该操作的作用：**
- ✅ 自动检测全部 170 个技能
- ✅ 安装至 Claude、Cursor、Copilot、Windsurf、Cline 以及其他 37 多个 AI Agent
- ✅ 适用于所有技能格式

了解更多：https://www.agentskills.in

---

## Claude Code 原生市场（新！）

**Claude Code 用户最佳选择** - 与 Claude Code 插件系统原生集成。

### 添加市场

```bash
# 在 Claude Code 中运行：
/plugin marketplace add alirezarezvani/claude-skills
```

这将把技能库添加到你的可用市场中。

### 安装技能包

```bash
# 按领域安装（技能集合包）
/plugin install marketing-skills@claude-code-skills     # 42 个营销技能
/plugin install engineering-skills@claude-code-skills   # 23 个工程技能
/plugin install engineering-advanced-skills@claude-code-skills  # 25 个高级工程技能
/plugin install product-skills@claude-code-skills       # 8 个产品技能
/plugin install c-level-skills@claude-code-skills       # 28 个 C-level 顾问技能
/plugin install pm-skills@claude-code-skills            # 6 个项目管理技能
/plugin install ra-qm-skills@claude-code-skills         # 12 个监管/质量技能
/plugin install business-growth-skills@claude-code-skills  # 4 个业务与增长技能
/plugin install finance-skills@claude-code-skills       # 1 个财务技能
```

### 安装单个技能

```bash
# 营销 (Marketing)
/plugin install content-creator@claude-code-skills
/plugin install demand-gen@claude-code-skills

# 工程 (Engineering)
/plugin install fullstack-engineer@claude-code-skills
/plugin install aws-architect@claude-code-skills

# 产品 (Product)
/plugin install product-manager@claude-code-skills

# 项目管理 (Project Management)
/plugin install scrum-master@claude-code-skills
```

### 更新技能

```bash
# 更新所有已安装的插件
/plugin update

# 更新特定插件
/plugin update marketing-skills
```

### 移除技能

```bash
# 移除特定插件
/plugin remove marketing-skills

# 移除市场
/plugin marketplace remove claude-code-skills
```

**优势：**
- ✅ 原生 Claude Code 集成
- ✅ 通过 `/plugin update` 自动更新
- ✅ 通过 git 标签进行版本管理
- ✅ 技能安装至 `~/.claude/skills/`
- ✅ 通过 Claude Code UI 进行管理

---

## 通用安装程序

通用安装程序使用 [Agent Skills CLI](https://github.com/Karanjot786/agent-skills-cli) 包同时跨多个 Agent 安装技能。

### 安装所有技能

```bash
# 安装到所有受支持的 Agent
npx agent-skills-cli add alirezarezvani/claude-skills
```

**这将安装至：**
- Claude Code → `~/.claude/skills/`
- Cursor → `.cursor/skills/`
- VS Code/Copilot → `.github/skills/`
- Goose → `~/.config/goose/skills/`
- Amp → 平台特定位置
- Codex → 平台特定位置
- Letta → 平台特定位置
- OpenCode → 平台特定位置

### 安装到特定 Agent

```bash
# 仅 Claude Code
npx agent-skills-cli add alirezarezvani/claude-skills --agent claude

# 仅 Cursor
npx agent-skills-cli add alirezarezvani/claude-skills --agent cursor

# 仅 VS Code/Copilot
npx agent-skills-cli add alirezarezvani/claude-skills --agent vscode

# 仅 Goose
npx agent-skills-cli add alirezarezvani/claude-skills --agent goose

# 项目特定安装（便携式）
npx agent-skills-cli add alirezarezvani/claude-skills --agent project
```

### 安装前预览

```bash
# 空运行以查看将安装的内容
npx agent-skills-cli add alirezarezvani/claude-skills --dry-run
```

---

## 逐个技能安装

安装单个技能而非整个库：

### 营销技能 (Marketing Skills)

```bash
# 内容创作 (Content Creator)
npx agent-skills-cli add alirezarezvani/claude-skills/marketing-skill/content-creator

# 需求生成与获取 (Demand Generation & Acquisition)
npx agent-skills-cli add alirezarezvani/claude-skills/marketing-skill/marketing-demand-acquisition

# 产品营销策略 (Product Marketing Strategy)
npx agent-skills-cli add alirezarezvani/claude-skills/marketing-skill/marketing-strategy-pmm

# 应用商店优化 (App Store Optimization)
npx agent-skills-cli add alirezarezvani/claude-skills/marketing-skill/app-store-optimization

# 社交媒体分析器 (Social Media Analyzer)
npx agent-skills-cli add alirezarezvani/claude-skills/marketing-skill/social-media-analyzer
```

### C-Level 咨询技能

```bash
# CEO 顾问
npx agent-skills-cli add alirezarezvani/claude-skills/c-level-advisor/ceo-advisor

# CTO 顾问
npx agent-skills-cli add alirezarezvani/claude-skills/c-level-advisor/cto-advisor
```

### 产品团队技能 (Product Team Skills)

```bash
# 产品经理工具箱 (Product Manager Toolkit)
npx agent-skills-cli add alirezarezvani/claude-skills/product-team/product-manager-toolkit

# 敏捷产品负责人 (Agile Product Owner)
npx agent-skills-cli add alirezarezvani/claude-skills/product-team/agile-product-owner

# 产品战略师 (Product Strategist)
npx agent-skills-cli add alirezarezvani/claude-skills/product-team/product-strategist

# UX 研究员设计师 (UX Researcher Designer)
npx agent-skills-cli add alirezarezvani/claude-skills/product-team/ux-researcher-designer

# UI 设计系统 (UI Design System)
npx agent-skills-cli add alirezarezvani/claude-skills/product-team/ui-design-system
```

### 项目管理技能 (Project Management Skills)

```bash
# 资深项目管理专家 (Senior PM Expert)
npx agent-skills-cli add alirezarezvani/claude-skills/project-management/senior-pm-expert

# Scrum Master 专家 (Scrum Master Expert)
npx agent-skills-cli add alirezarezvani/claude-skills/project-management/scrum-master-expert

# Atlassian Jira 专家
npx agent-skills-cli add alirezarezvani/claude-skills/project-management/atlassian-jira-expert

# Atlassian Confluence 专家
npx agent-skills-cli add alirezarezvani/claude-skills/project-management/atlassian-confluence-expert

# Atlassian 管理员
npx agent-skills-cli add alirezarezvani/claude-skills/project-management/atlassian-administrator

# Atlassian 模板创作者
npx agent-skills-cli add alirezarezvani/claude-skills/project-management/atlassian-template-creator
```

### 工程团队技能 (Engineering Team Skills)

```bash
# 核心工程 (Core Engineering)
npx agent-skills-cli add alirezarezvani/claude-skills/engineering-team/senior-architect
npx agent-skills-cli add alirezarezvani/claude-skills/engineering-team/senior-frontend
npx agent-skills-cli add alirezarezvani/claude-skills/engineering-team/senior-backend
npx agent-skills-cli add alirezarezvani/claude-skills/engineering-team/senior-fullstack
npx agent-skills-cli add alirezarezvani/claude-skills/engineering-team/senior-qa
npx agent-skills-cli add alirezarezvani/claude-skills/engineering-team/senior-devops
npx agent-skills-cli add alirezarezvani/claude-skills/engineering-team/senior-secops
npx agent-skills-cli add alirezarezvani/claude-skills/engineering-team/code-reviewer
npx agent-skills-cli add alirezarezvani/claude-skills/engineering-team/senior-security

# 云与企业 (Cloud & Enterprise)
npx agent-skills-cli add alirezarezvani/claude-skills/engineering-team/aws-solution-architect
npx agent-skills-cli add alirezarezvani/claude-skills/engineering-team/ms365-tenant-manager

# 开发工具 (Development Tools)
npx agent-skills-cli add alirezarezvani/claude-skills/engineering-team/tdd-guide
npx agent-skills-cli add alirezarezvani/claude-skills/engineering-team/tech-stack-evaluator

# AI/ML/数据
npx agent-skills-cli add alirezarezvani/claude-skills/engineering-team/senior-data-scientist
npx agent-skills-cli add alirezarezvani/claude-skills/engineering-team/senior-data-engineer
npx agent-skills-cli add alirezarezvani/claude-skills/engineering-team/senior-ml-engineer
npx agent-skills-cli add alirezarezvani/claude-skills/engineering-team/senior-prompt-engineer
npx agent-skills-cli add alirezarezvani/claude-skills/engineering-team/senior-computer-vision
```

### 监管事务与质量管理技能 (Regulatory Affairs & Quality Management Skills)

```bash
# 监管与质量领导力 (Regulatory & Quality Leadership)
npx agent-skills-cli add alirezarezvani/claude-skills/ra-qm-team/regulatory-affairs-head
npx agent-skills-cli add alirezarezvani/claude-skills/ra-qm-team/quality-manager-qmr
npx agent-skills-cli add alirezarezvani/claude-skills/ra-qm-team/quality-manager-qms-iso13485

# 质量流程 (Quality Processes)
npx agent-skills-cli add alirezarezvani/claude-skills/ra-qm-team/capa-officer
npx agent-skills-cli add alirezarezvani/claude-skills/ra-qm-team/quality-documentation-manager
npx agent-skills-cli add alirezarezvani/claude-skills/ra-qm-team/risk-management-specialist

# 安全与隐私 (Security & Privacy)
npx agent-skills-cli add alirezarezvani/claude-skills/ra-qm-team/information-security-manager-iso27001
npx agent-skills-cli add alirezarezvani/claude-skills/ra-qm-team/gdpr-dsgvo-expert

# 区域合规 (Regional Compliance)
npx agent-skills-cli add alirezarezvani/claude-skills/ra-qm-team/mdr-745-specialist
npx agent-skills-cli add alirezarezvani/claude-skills/ra-qm-team/fda-consultant-specialist

# 审计与评估 (Audit & Assessment)
npx agent-skills-cli add alirezarezvani/claude-skills/ra-qm-team/qms-audit-expert
npx agent-skills-cli add alirezarezvani/claude-skills/ra-qm-team/isms-audit-expert
```

---

## 多 Agent 设置

在不同 Agent 之间安装相同的技能以保持团队一致性：

### 示例：营销团队设置

```bash
# 为内容战略师在 Claude Code 中安装营销技能
npx agent-skills-cli add alirezarezvani/claude-skills/marketing-skill/content-creator --agent claude

# 为处理内容的开发者在 Cursor 中安装相同的技能
npx agent-skills-cli add alirezarezvani/claude-skills/marketing-skill/content-creator --agent cursor

# 为 SEO 专家在 VS Code 中安装
npx agent-skills-cli add alirezarezvani/claude-skills/marketing-skill/content-creator --agent vscode
```

### 示例：工程团队设置

```bash
# 在 Claude Code 中安装全套工程组件
npx agent-skills-cli add alirezarezvani/claude-skills/engineering-team --agent claude

# 在 Cursor 中安装相同的组件
npx agent-skills-cli add alirezarezvani/claude-skills/engineering-team --agent cursor
```

---

## 手动安装

适用于开发、自定义或离线使用：

### 前提条件

- **Python 3.7+** (用于运行分析脚本)
- **Git** (用于克隆仓库)
- **Claude AI 账号** 或 **Claude Code** (用于使用技能)

### 步骤 1：克隆仓库

```bash
git clone https://github.com/alirezarezvani/claude-skills.git
cd claude-skills
```

### 步骤 2：安装依赖（可选）

大多数脚本仅使用 Python 标准库：

```bash
# 未来功能的可选依赖
pip install pyyaml
```

### 步骤 3：手动复制到 Agent 目录

#### 针对 Claude Code

```bash
# 复制所有技能
cp -r marketing-skill ~/.claude/skills/
cp -r c-level-advisor ~/.claude/skills/
cp -r product-team ~/.claude/skills/
cp -r project-management ~/.claude/skills/
cp -r engineering-team ~/.claude/skills/
cp -r ra-qm-team ~/.claude/skills/

# 或复制单个技能
cp -r marketing-skill/content-creator ~/.claude/skills/content-creator
```

#### 针对 Cursor

```bash
# 复制到项目目录
mkdir -p .cursor/skills
cp -r marketing-skill .cursor/skills/
```

#### 针对 VS Code/Copilot

```bash
# 复制到项目目录
mkdir -p .github/skills
cp -r engineering-team .github/skills/
```

### 步骤 4：验证 Python 工具

```bash
# 测试营销工具
python marketing-skill/content-creator/scripts/brand_voice_analyzer.py --help
python marketing-skill/content-creator/scripts/seo_optimizer.py --help

# 测试 C-level 工具
python c-level-advisor/cto-advisor/scripts/tech_debt_analyzer.py --help
python c-level-advisor/ceo-advisor/scripts/strategy_analyzer.py --help

# 测试产品工具
python product-team/product-manager-toolkit/scripts/rice_prioritizer.py --help
python product-team/ui-design-system/scripts/design_token_generator.py --help
```

---

## 验证与测试

### 验证通用安装程序的安装

```bash
# 检查 Claude Code 安装情况
ls ~/.claude/skills/

# 检查 Cursor 安装情况
ls .cursor/skills/

# 检查 VS Code 安装情况
ls .github/skills/

# 检查 Goose 安装情况
ls ~/.config/goose/skills/
```

### 测试技能使用

#### 在 Claude Code 中

1. 打开 Claude Code
2. 开始新对话
3. 测试技能：
   ```
   使用 content-creator 技能，分析这段文字的品牌语调：
   "我们的平台彻底改变了数据分析..."
   ```

#### 在 Cursor 中

1. 打开 Cursor
2. 使用 Cmd+K 或 Ctrl+K
3. 引用技能：
   ```
   @content-creator analyze brand voice for this file
   ```

### 在本地测试 Python 工具

```bash
# 创建测试文件
echo "Sample content for analysis" > test-article.txt

# 运行品牌语调分析
python ~/.claude/skills/content-creator/scripts/brand_voice_analyzer.py test-article.txt

# 运行 SEO 优化
python ~/.claude/skills/content-creator/scripts/seo_optimizer.py test-article.txt "sample keyword"
```

---

## 故障排除

### 通用安装程序问题

#### 问题：“Command not found: npx”

**解决方案：** 安装 Node.js 和 npm

```bash
# macOS
brew install node

# Ubuntu/Debian
sudo apt-get install nodejs npm

# Windows
# 从 https://nodejs.org/ 下载
```

#### 问题：安装领域包时提示“Skill not found”

**解决方案：** 使用 `agent-skills-cli` (而非 `ai-agent-skills`) 并指定正确的路径：

```bash
# 安装整个领域包
npx agent-skills-cli add alirezarezvani/claude-skills/engineering-team

# 或安装单个技能
npx agent-skills-cli add alirezarezvani/claude-skills/engineering-team/senior-frontend
```

注意：旧版的 `ai-agent-skills` 包可能不支持包安装。请改用 `agent-skills-cli`。

#### 问题：“Failed to install skills”

**解决方案：** 检查网络连接和权限

```bash
# 检查网络
curl https://github.com/alirezarezvani/claude-skills

# 检查写入权限
ls -la ~/.claude/
```

#### 问题：“Skills not showing in agent”

**解决方案：** 重启 Agent 并验证安装位置

```bash
# 验证安装
ls -R ~/.claude/skills/

# 重启 Claude Code
# 关闭并重新打开应用程序
```

### 手动安装问题

#### 问题：Python 脚本不可执行

**解决方案：** 添加执行权限

```bash
chmod +x marketing-skill/content-creator/scripts/*.py
chmod +x c-level-advisor/*/scripts/*.py
chmod +x product-team/*/scripts/*.py
```

#### 问题：“Module not found” 错误

**解决方案：** 安装所需的依赖项

```bash
# 安装 Python 依赖
pip install pyyaml

# 或明确使用 Python 3
pip3 install pyyaml
```

#### 问题：Agent 无法识别技能

**解决方案：** 验证 SKILL.md 格式和位置

```bash
# 检查 SKILL.md 是否存在
ls ~/.claude/skills/content-creator/SKILL.md

# 验证 YAML frontmatter
head -20 ~/.claude/skills/content-creator/SKILL.md
```

### 特定 Agent 问题

#### Claude Code

```bash
# 重置技能目录
rm -rf ~/.claude/skills/
mkdir -p ~/.claude/skills/

# 重新安装
npx agent-skills-cli add alirezarezvani/claude-skills --agent claude
```

#### Cursor

```bash
# Cursor 使用项目本地技能
# 验证项目目录中是否存在 .cursor/skills/

ls .cursor/skills/
```

#### VS Code/Copilot

```bash
# GitHub Copilot 使用 .github/skills/
# 验证目录结构

ls .github/skills/
```

---

## 卸载

### 通用安装程序（所有 Agent）

```bash
# 从 Claude Code 中移除
rm -rf ~/.claude/skills/alirezarezvani/claude-skills/

# 从 Cursor 中移除
rm -rf .cursor/skills/alirezarezvani/claude-skills/

# 从 VS Code 中移除
rm -rf .github/skills/alirezarezvani/claude-skills/

# 从 Goose 中移除
rm -rf ~/.config/goose/skills/alirezarezvani/claude-skills/
```

### 手动安装

```bash
# 克隆目录
rm -rf claude-skills/

# 已复制的技能
rm -rf ~/.claude/skills/marketing-skill/
rm -rf ~/.claude/skills/engineering-team/
# 等等。
```

### 移除单个技能

```bash
# 示例：从 Claude Code 中移除 content-creator
rm -rf ~/.claude/skills/content-creator/

# 示例：从 Cursor 中移除 fullstack-engineer
rm -rf .cursor/skills/fullstack-engineer/
```

---

## Gemini CLI 安装

Gemini CLI 用户可以使用下面的设置脚本安装技能。本仓库通过 `.gemini/skills/` 目录提供 Gemini CLI 兼容性，其中包含指向所有 170 多个技能、Agent 和命令的符号链接。

### 设置指令

1.  **克隆仓库：**
    ```bash
    git clone https://github.com/alirezarezvani/claude-skills.git
    cd claude-skills
    ```

2.  **运行 Gemini 设置脚本：**
    ```bash
    ./scripts/gemini-install.sh
    ```
    此脚本执行以下操作：
    - 扫描全部 9 个领域文件夹中的 `SKILL.md` 文件。
    - 扫描 `agents/` 文件夹中的多 Agent 人设定义。
    - 扫描 `commands/` 文件夹中的预定义 slash command 工作流。
    - 创建包含标准化子文件夹的 `.gemini/skills/` 目录。
    - 生成用于搜索的 `skills-index.json` 清单文件。

3.  **在 Gemini CLI 中激活技能：**
    Gemini CLI 现在可以按名称激活这 170 多个技能中的任何一个。使用 `activate_skill` 工具：
    ```javascript
    // 激活核心技能
    activate_skill(name="senior-architect")

    // 激活营销专家
    activate_skill(name="content-creator")

    // 激活 C-level 顾问
    activate_skill(name="cto-advisor")

    // 激活多 Agent 人设
    activate_skill(name="cs-engineering-lead")

    // 激活 slash command 工作流
    activate_skill(name="tdd")
    ```

### Python CLI 工具

每个技能在其 `scripts/` 文件夹中都包含确定性的 Python CLI 工具。这些工具仅使用标准库，可以直接从你的终端或通过 Gemini CLI 运行。

示例：
```bash
python3 marketing-skill/content-production/scripts/brand_voice_analyzer.py article.txt
```

---

## OpenClaw 安装

OpenClaw 通过 `SKILL.md` 文件中的 YAML frontmatter 加载技能。本仓库中的每个技能都包含符合 OpenClaw 兼容性的 frontmatter，具有 `name`、`description` 和 `tags` 字段。

### 方法 1：ClawHub（推荐）

```bash
# 从 ClawHub 注册表安装
clawhub install alirezarezvani/claude-skills

# 安装特定技能
clawhub install alirezarezvani/claude-skills/engineering-team/senior-frontend
```

### 方法 2：手动安装

```bash
# 克隆仓库
git clone https://github.com/alirezarezvani/claude-skills.git
cd claude-skills

# 将技能复制到你的 OpenClaw 技能目录
cp -r engineering-team/senior-frontend ~/.openclaw/skills/senior-frontend

# 或复制整个领域
cp -r engineering-team ~/.openclaw/skills/engineering-team
```

### 技能如何在 OpenClaw 中加载

OpenClaw 读取每个 `SKILL.md` 的 YAML frontmatter 以确定何时激活技能：

```yaml
---
name: "senior-frontend"
description: "Frontend development skill for React, Next.js, TypeScript..."
tags:
  - frontend
  - react
  - nextjs
---
```

`description` 字段触发技能激活 —— 当你的提示词与描述的使用场景匹配时，OpenClaw 会自动加载该技能。

### 验证安装

```bash
# 列出已安装技能
ls ~/.openclaw/skills/

# 验证技能的 frontmatter
head -20 ~/.openclaw/skills/senior-frontend/SKILL.md
```

### 可用领域

| 领域 | 文件夹 | 技能数量 |
|--------|--------|--------|
| 工程（核心） | `engineering-team/` | 23 |
| 工程（高级） | `engineering/` | 25 |
| 营销 | `marketing-skill/` | 42 |
| C-Level 咨询 | `c-level-advisor/` | 28 |
| 产品团队 | `product-team/` | 8 |
| 项目管理 | `project-management/` | 6 |
| RA/QM 合规 | `ra-qm-team/` | 12 |
| 业务与增长 | `business-growth/` | 4 |
| 财务 | `finance/` | 1 |

### Python 工具

所有 Python 脚本都独立于 OpenClaw 运行 —— 直接运行即可：

```bash
python3 engineering-team/senior-security/scripts/threat_modeler.py --help
python3 finance/financial-analyst/scripts/dcf_valuation.py --help
```

---

## OpenAI Codex 安装

OpenAI Codex 用户可以使用以下方法安装技能。本仓库通过 `.codex/skills/` 目录提供全套 Codex 兼容性，其中包含指向所有技能的符号链接。

### 方法 1：通用安装程序（推荐）

```bash
# 将所有技能安装到 Codex
npx agent-skills-cli add alirezarezvani/claude-skills --agent codex

# 安装前预览
npx agent-skills-cli add alirezarezvani/claude-skills --agent codex --dry-run
```

### 方法 2：直接安装脚本

使用提供的脚本进行手动安装：

**macOS/Linux：**
```bash
# 克隆仓库
git clone https://github.com/alirezarezvani/claude-skills.git
cd claude-skills

# 生成符号链接（如果尚不存在）
python scripts/sync-codex-skills.py

# 将所有技能安装到 ~/.codex/skills/
./scripts/codex-install.sh

# 或安装特定分类
./scripts/codex-install.sh --category marketing
./scripts/codex-install.sh --category engineering

# 或安装单个技能
./scripts/codex-install.sh --skill content-creator

# 列出可用技能
./scripts/codex-install.sh --list
```

**Windows：**
```cmd
REM 克隆仓库
git clone https://github.com/alirezarezvani/claude-skills.git
cd claude-skills

REM 生成结构（如果尚不存在）
python scripts\sync-codex-skills.py

REM 将所有技能安装到 %USERPROFILE%\.codex\skills\
scripts\codex-install.bat

REM 或安装单个技能
scripts\codex-install.bat --skill content-creator

REM 列出可用技能
scripts\codex-install.bat --list
```

### 方法 3：手动安装

```bash
# 克隆仓库
git clone https://github.com/alirezarezvani/claude-skills.git
cd claude-skills

# 复制技能（跟随符号链接）到 Codex 目录
mkdir -p ~/.codex/skills
cp -rL .codex/skills/* ~/.codex/skills/
```

### 验证

```bash
# 检查已安装技能
ls ~/.codex/skills/

# 验证技能结构
ls ~/.codex/skills/content-creator/
# 应显示：SKILL.md, scripts/, references/, assets/

# 检查总技能数量
ls ~/.codex/skills/ | wc -l
```

### 可用分类

| 分类 | 技能数量 | 示例 |
|----------|--------|----------|
| **c-level** | 28 | ceo-advisor, cto-advisor, cfo-advisor, executive-mentor |
| **engineering** | 23 | senior-fullstack, aws-solution-architect, senior-ml-engineer, playwright-pro |
| **engineering-advanced** | 25 | agent-designer, rag-architect, mcp-server-builder, performance-profiler |
| **marketing** | 42 | content-creator, seo-audit, campaign-analytics, content-strategy |
| **product** | 8 | product-manager-toolkit, agile-product-owner, saas-scaffolder |
| **project-management** | 6 | scrum-master, senior-pm, jira-expert, confluence-expert |
| **ra-qm** | 12 | regulatory-affairs-head, quality-manager-qms-iso13485, gdpr-dsgvo-expert |
| **business-growth** | 4 | customer-success-manager, sales-engineer, revenue-operations |
| **finance** | 1 | financial-analyst |

完整的清单及其描述见 `.codex/skills-index.json`。

---

## 高级：安装位置参考

| Agent | 默认位置 | 标志位 (Flag) | 备注 |
|-------|------------------|------|-------|
| **Claude Code** | `~/.claude/skills/` | `--agent claude` | 用户级安装 |
| **Cursor** | `.cursor/skills/` | `--agent cursor` | 项目级安装 |
| **VS Code/Copilot** | `.github/skills/` | `--agent vscode` | 项目级安装 |
| **Goose** | `~/.config/goose/skills/` | `--agent goose` | 用户级安装 |
| **Amp** | 平台特定 | `--agent amp` | 因平台而异 |
| **Codex** | `~/.codex/skills/` | `--agent codex` | 用户级安装 |
| **Letta** | 平台特定 | `--agent letta` | 因平台而异 |
| **OpenCode** | 平台特定 | `--agent opencode` | 因平台而异 |
| **OpenClaw** | `~/.openclaw/skills/` | `clawhub install` | YAML frontmatter 触发 |
| **Gemini CLI** | `.gemini/skills/` | `gemini-install.sh` | 基于符号链接的搜索 |
| **Project** | `.skills/` | `--agent project` | 便携式、项目特定 |

---

## 支持

**安装问题？**
- 查看上方的 [故障排除](#troubleshooting) 部分
- 查阅 [Agent Skills CLI 文档](https://github.com/Karanjot786/agent-skills-cli)
- 提交 issue：https://github.com/alirezarezvani/claude-skills/issues

**功能请求：**
- 通过 GitHub Issues 提交并标记 `enhancement` 标签

**一般问题：**
- 访问：https://alirezarezvani.com
- 博客：https://medium.com/@alirezarezvani

---

**最后更新：** 2026年3月
**技能版本：** 2.1.1（涵盖 9 个领域的 170 个生产级技能）
**通用安装程序：** [Agent Skills CLI](https://github.com/Karanjot786/agent-skills-cli)
