# 技能生产流水线 — claude-skills

> **生效日期：2026-03-07** | 适用于所有新技能、改进和部署。
> **负责人：** Leo (编排) + Reza (最终批准)

---

## 强制流水线

每个技能都必须经过此流水线。绝无例外。

```
意图 → 研究 → 草案 → 评估 → 迭代 → 合规 → 打包 → 部署 → 验证 → 回滚就绪
```

### 工具：Anthropic Skill Creator (v2025-03+)
**位置：** `~/.openclaw/workspace/skills/skill-creator/`
**组件：** SKILL.md、3 个 agent (grader, comparator, analyzer)、10 个脚本、eval-viewer、schemas

### 依赖项
| 工具 | 版本 | 安装 | 备选方案 |
|------|---------|---------|----------|
| Tessl CLI | v0.70.0 | `tessl login` (认证: rezarezvani) | 手动 8 点合规性检查 |
| ClawHub CLI | 最新版本 | `npm i -g @openclaw/clawhub` | 跳过 OpenClaw 发布，稍后手动执行 |
| Claude Code | 2.1+ | 已安装 | 必需，无备选方案 |
| Python | 3.10+ | 系统 | 运行脚本必需 |

### 迭代限制
- 每个技能在升级（escalation）前**最多迭代 5 次**
- 每个技能在评估循环中**最多耗时 3 小时**
- 如果卡住 → 记录问题，切换到下一个技能，在下一批次中重新审视

---

## 第一阶段：意图与研究

1. **捕获意图** — 此技能应该实现什么功能？何时触发？预期的输出格式是什么？
2. **访谈** — 边缘情况、输入/输出格式、成功标准、依赖项
3. **研究** — 检查竞争技能、市场空白、相关领域标准
4. **定义领域专业水平** — 技能必须达到 POWERFUL 等级（专家级，而非通用级）

## 第二阶段：起草 SKILL.md

使用 Anthropic 的 skill-creator 工作流：

### 要求的结构
```
skill-name/
├── SKILL.md              # 核心指令 (需要 YAML frontmatter)
│   ├── name: (kebab-case)
│   ├── description: (具有引导性的触发词，使用场景)
│   └── Body (<500 行理想)
├── scripts/              # Python CLI 工具 (禁止调用 ML/LLM，仅限标准库)
├── references/           # 专家知识库 (按需加载)
├── assets/               # 模板、示例数据、预期输出
├── agents/               # 子 agent 定义 (如果适用)
├── commands/             # Slash commands (如果适用)
└── evals/
    └── evals.json        # 测试用例 + 断言
```

### SKILL.md 规则
- YAML frontmatter：必须包含 `name` + `description`
- 描述必须具有“引导性” — 包含触发短语、边缘情况、竞争上下文
- 控制在 500 行以内；超出部分 → 使用带有清晰指针的引用文件
- 解释“为什么”，而不仅仅是“是什么” — 侧重于心理模型（theory of mind）而非生硬的“必须”
- 包含带有输入/输出模式的示例
- 显式定义输出格式

## 第三阶段：评估与基准测试

### 3a. 创建测试用例
- 2-3 个真实的测试提示词 (真实用户实际会说的话)
- 保存至 `evals/evals.json` (schema 参考：`references/schemas.md`)
- 针对依赖文件的技能，包含 `files` 字段

### 3b. 运行评估
- 并行运行“使用技能”和“基准线”（不使用技能）的测试
- 保存至 `<skill>-workspace/iteration-N/eval-<ID>/`
- 从完成通知中捕获 `timing.json`
- 使用 `agents/grader.md` 进行评分 → 生成 `grading.json`

### 3c. 汇总与评审
```bash
python -m scripts.aggregate_benchmark <workspace>/iteration-N --skill-name <name>
python <skill-creator>/eval-viewer/generate_review.py <workspace>/iteration-N \
  --skill-name "<name>" --benchmark <workspace>/iteration-N/benchmark.json --static <output.html>
```
- 分析师审核 (agents/analyzer.md)：非歧视性断言、方差、权衡
- 用户在查看器中评审输出 + 基准测试
- 阅读 `feedback.json` → 改进 → 重复

### 3d. 质量门禁
- 使用技能后的**通过率 ≥ 85%**
- 在关键断言上相对于基准线的 **Delta 增量 ≥ +30%**
- 无不稳定的评估 (方差 < 20%)

## 第四阶段：迭代直至完成
- 从反馈中归纳总结 (不要过度拟合测试用例)
- 保持提示词精简 — 移除没有实际贡献的内容
- 将重复使用的辅助脚本打包进 `scripts/`
- 重复评估循环，直到用户满意且指标通过

## 第五阶段：描述优化

技能最终确定后：

1. 生成 20 个触发词评估查询 (10 个应该触发，10 个不该触发)
2. 用户通过 `assets/eval_review.html` 进行评审
3. 运行优化循环：
   ```bash
   python -m scripts.run_loop \
     --eval-set <trigger-eval.json> --skill-path <path> \
     --model anthropic/claude-opus-4-6 --max-iterations 5 --verbose
   ```
4. 将 `best_description` 应用到 SKILL.md 的 frontmatter 中

## 第六阶段：合规性检查 (Claude Code)

**强制性。** 在合并前，每个技能都必须由 Claude Code 检查：

```bash
echo "Review this skill for Anthropic compliance:
1. No malware, exploit code, or security risks
2. No hardcoded secrets or credentials
3. Description is accurate (no surprise behavior)
4. Scripts are stdlib-only (no undeclared dependencies)
5. YAML frontmatter valid (name + description)
6. File references all resolve correctly
7. Under 500 lines SKILL.md (or justified)
8. Assets include sample data + expected output" | claude --output-format text
```

另外运行 Tessl 质量检查：
```bash
tessl skill review <skill-path>
```
**最低分数：85%**

## 第七阶段：针对所有平台打包

### 7a. Claude Code 插件
```
skill-name/
├── .claude-plugin/
│   └── plugin.json    # name, version, description, skills, commands, agents
├── SKILL.md
├── commands/          # /command-name.md 定义
├── agents/            # Agent 定义
└── (scripts, references, assets, evals)
```

**plugin.json 格式 (严格执行)：**
```json
{
  "name": "skill-name",
  "description": "单行描述",
  "version": "1.0.0",
  "author": "alirezarezvani",
  "homepage": "https://github.com/alirezarezvani/claude-skills",
  "repository": "https://github.com/alirezarezvani/claude-skills",
  "license": "MIT",
  "skills": "./"
}
```
**仅限这些字段。不得包含其他内容。**

### 7b. Codex CLI 版本
```
skill-name/
├── AGENTS.md          # 兼容 Codex 的 agent 指令
├── codex.md           # Codex CLI 技能格式
└── (相同的 scripts, references, assets)
```
- 将 SKILL.md 模式转换为 Codex 原生格式
- 使用 `codex --full-auto "test prompt"` 进行测试

### 7c. OpenClaw 技能
```
skill-name/
├── SKILL.md           # 兼容 OpenClaw (相同基础)
├── openclaw.json      # OpenClaw 技能元数据 (可选)
└── (相同的 scripts, references, assets)
```
- 确保兼容 OpenClaw 的技能加载方式 (YAML frontmatter 触发词)
- 发布到 ClawHub：`clawhub publish ./skill-name`

### 7d. Gemini CLI 技能
```
skill-name/
├── SKILL.md           # 兼容 Gemini (相同基础)
└── (相同的 scripts, references, assets)
```
- 确保兼容 Gemini CLI 的 `activate_skill` 工具。
- 运行 `./scripts/gemini-install.sh` 以更新本地 `.gemini/skills/` 索引。

## 第八阶段：部署

### 市场 (Marketplace)
```bash
# Claude Code 市场 (通过仓库中的插件)
# 用户使用以下命令安装：
/plugin marketplace add alirezarezvani/claude-skills
/plugin install skill-name@claude-code-skills
```

### Gemini CLI 设置
```bash
# 用户通过以下命令设置：
./scripts/gemini-install.sh
```

### GitHub Release
- 从 `dev` 创建功能分支 → PR 到 `dev` → 合并 → PR 到 `main`
- 规范化提交 (Conventional commits)：`feat(category): add skill-name skill`
- 更新类目下 `plugin.json` 的技能计数 + 版本号
- 如果有新插件条目，更新 `marketplace.json`

### ClawHub
```bash
clawhub publish ./category/skill-name
```

### Codex CLI 注册表
```bash
# 用户使用以下命令安装：
npx agent-skills-cli add alirezarezvani/claude-skills --skill skill-name
```

---

## Agent 与 Command 要求

### 每个技能应该（SHOULD）具备：
- **Agent 定义** (`agents/cs-<role>.md`) — 人设、能力、工作流
- **Slash command** (`commands/<action>.md`) — 简化的用户入口点

### Agent 格式：
```markdown
---
name: cs-<role-name>
description: <何时启动此 agent>
---
# cs-<role-name>
## 角色与专业知识
## 核心工作流
## 可用工具与脚本
## 输出标准
```

### Command 格式：
```markdown
---
name: <command-name>
description: <此命令的作用>
---
# /<command-name>
## 用法
## 参数
## 示例
```

---

## 第九阶段：现实环境验证 (严禁跳过)

**每个技能在合并前都必须通过现实环境测试。绝无例外。**

### 9a. 市场安装测试
```bash
# 1. 注册市场 (如果尚未注册)
# 在 Claude Code 中：
/plugin marketplace add alirezarezvani/claude-skills

# 2. 安装技能
/plugin install <skill-name>@claude-code-skills

# 3. 验证安装
/plugin list  # 技能必须出现

# 4. 加载/重载测试
/plugin reload  # 必须无错加载
```

### 9b. 触发测试
- 发送 3 个应该（SHOULD）触发技能的真实提示词
- 发送 2 个不该触发技能的提示词
- 验证触发/不触发行为是否正确

### 9c. 功能测试
- 端到端执行技能的主要工作流
- 使用示例数据运行每个脚本
- 验证输出格式是否符合规范
- 检查所有文件引用是否能正确解析

### 9d. 缺陷修复协议
- **发现的每个 bug → 立即修复** (禁止将“已知问题”搁置)
- 在 CHANGELOG.md 中记录 bug + 修复方案
- 修复后重新运行完整的评估套件
- 修复后重新验证市场安装

### 9e. 跨平台验证
- **Claude Code**：从市场安装、触发、运行工作流
- **Gemini CLI**：运行 `scripts/gemini-install.sh`，激活技能，验证指令
- **Codex CLI**：加载 AGENTS.md，运行测试提示词
- **OpenClaw**：加载技能，验证 frontmatter 触发词

---

## 文档要求 (持续更新)

**所有更改都必须更新这些文件。每次提交、每次合并。**

### 每次提交更新
| 文件 | 更新内容 |
|------|----------------|
| `CHANGELOG.md` | 每次更改、每次修复、每次改进 |
| 类目 `README.md` | 技能列表、描述、安装命令 |
| 类目 `CLAUDE.md` | 导航、技能计数、架构说明 |

### 每个技能更新
| 文件 | 更新内容 |
|------|----------------|
| `SKILL.md` | Frontmatter、正文、引用 |
| `plugin.json` | 版本号、描述 |
| `evals/evals.json` | 测试用例 + 断言 |

### 每次发布更新
| 文件 | 更新内容 |
|------|----------------|
| 根目录 `README.md` | 总技能计数、类目摘要、安装指南 |
| 根目录 `CLAUDE.md` | 导航地图、架构、技能计数 |
| `agents/CLAUDE.md` | Agent 目录 |
| `marketplace.json` | 插件条目 |
| `docs/` (GitHub Pages) | 运行 `scripts/generate-docs.py` |
| `STORE.md` | 市场列表 |

### GitHub Pages
在每次批量合并后 — 生成文档并部署：
```bash
cd ~/workspace/projects/claude-skills
# 注意：必须先创建 generate-docs.py 和 static.yml 工作流 (阶段 0 任务)
# 如果尚不可用，请手动更新 docs/ 文件夹
python scripts/generate-docs.py 2>/dev/null || echo "generate-docs.py not yet created — update docs manually"
```

---

## 版本控制

### 语义化版本 (严格执行)

| 更改类型 | 版本号提升 | 示例 |
|-------------|-------------|---------|
| **现有技能改进** (Tessl 优化、触发词修复、内容修剪) | **2.1.x** (修订号) | 2.1.0 → 2.1.1 |
| **功能增强 + 新技能** (新脚本、agent、command、新技能) | **2.7.0** (次版本号) | 2.6.x → 2.7.0 |
| **重大变更** (重构、移除技能、API 更改) | **3.0.0** (主版本号) | 2.x → 3.0.0 |

### 当前版本目标 (随发布更新)
- **v2.1.1** — 现有技能改进 (Tessl #285-#287，合规性修复)
- **v2.7.0** — 新技能 + agent + command + 多平台打包

### 回滚协议
如果已部署的技能出现故障：
1. **立即执行**：在 dev 分支执行 `git revert <commit>`，快速合并到 main
2. **市场**：用户从更新后的 main 重新安装 (自动解决)
3. **ClawHub**：如果已发布，执行 `clawhub unpublish <skill-name>@<broken-version>`
4. **通知**：更新 CHANGELOG.md，增加 `### Reverted` 部分
5. **复盘**：在技能的 evals/ 中记录故障内容及原因

### CHANGELOG.md 格式
```markdown
## [2.7.0] - YYYY-MM-DD
### Added
- 新技能：`category/skill-name` — 描述
- Agent：`cs-role-name` — 能力
- Command：`/command-name` — 用法

### Changed
- `category/skill-name` — 变更内容 (Tessl: X% → Y%)

### Fixed
- Bug 描述 — 根本原因 — 应用的修复

### Verified
- 市场安装：✅ 所有技能可加载
- 触发测试：✅ X/Y 触发正确
- 跨平台：✅ Claude Code / Codex / OpenClaw
```

---

## 质量层级

| 层级 | 分数 | 标准 |
|------|-------|----------|
| **POWERFUL** ⭐ | 85%+ | 专家级、脚本、引用、评估通过、具备现实公用价值 |
| **SOLID** | 70-84% | 知识储备良好、具备一定自动化、有用 |
| **GENERIC** | 55-69% | 过于通用、缺乏领域深度 |
| **WEAK** | <55% | 拒绝或彻底重写 |

**我们只发布 POWERFUL 等级。其他所有等级都退回迭代阶段。**

---

*此流水线对于所有 claude-skills 仓库的工作都是不可协商的。*

---

## 检查清单 (每个技能一份复印件)

### 必需项 (阻碍合并)
```
[ ] SKILL.md 已起草 (<500 行, YAML frontmatter, 引导性描述)
[ ] Scripts: Python CLI 工具 (仅限标准库) — 或有正当理由的例外
[ ] References: 专家知识库
[ ] Evals: 包含 2-3 个以上测试用例 + 断言的 evals.json (不使用技能时必须失败)
[ ] Tessl: 分数 ≥85% (如果 tessl 不可用，执行手动 8 点检查)
[ ] Claude Code 合规性: 8 点检查通过
[ ] Plugin: plugin.json (严格格式)
[ ] 市场安装: /plugin install 正常工作, /plugin reload 无错误
[ ] 触发测试: 3 个应触发 + 2 个不应触发
[ ] 功能测试: 端到端工作流验证通过
[ ] Bug 修复: 全部解决，重新测试
[ ] CHANGELOG.md 已更新
[ ] PR 已创建: dev 分支，规范化提交
```

### 推荐项 (加分项，不阻碍合并)
```
[ ] Agent: 已定义 cs-<role>.md
[ ] Command: 已定义 /<action>.md
[ ] Assets: 模板、示例数据、预期输出
[ ] 基准测试: 使用技能 vs 基准线, 通过率 ≥85%, delta ≥30%
[ ] 描述优化: 已运行 run_loop.py, 20 个触发词查询
[ ] Gemini CLI: 已验证 ./scripts/gemini-install.sh, activate_skill(name="skill-name")
[ ] Codex: AGENTS.md / codex.md
[ ] OpenClaw: frontmatter 触发词已验证
[ ] README.md 已更新 (类目 + 根目录)
[ ] CLAUDE.md 已更新
[ ] docs/ 已重新生成
```
