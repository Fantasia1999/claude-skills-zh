# Agent 开发指南

本指南提供了创建 **cs-* 前缀 Agent** 的全面说明，这些 Agent 可与本仓库中的 42 个生产技能无缝集成。

## Agent 架构

### 什么是 cs-* Agent？

**cs-* Agent** 是专门的 Claude Code Agent，用于编排 42 个现有技能。每个 Agent：
- 通过相对路径（`../../marketing-skill/`）引用技能
- 执行技能包中的 Python 自动化工具
- 遵循既定的工作流和模板
- 保持技能的可移植性和独立性

**核心原则**：Agent 编排 (ORCHESTRATE) 技能，而不是取代它们。技能保持自包含和可移植性。

### 生产级 Agent

**目前可用的 5 个 Agent**（截至 2025 年 11 月 5 日）：

| Agent | 领域 | 描述 | 使用的技能 | 行数 |
|-------|--------|-------------|-------------|-------|
| [cs-content-creator](marketing/cs-content-creator.md) | Marketing | 具备品牌语调一致性和 SEO 优化的 AI 驱动内容创作 | content-creator | 327 |
| [cs-demand-gen-specialist](marketing/cs-demand-gen-specialist.md) | Marketing | 需求挖掘与获客专家 | marketing-demand-acquisition | 289 |
| [cs-ceo-advisor](c-level/cs-ceo-advisor.md) | C-Level | 涵盖愿景、战略、董事会管理的 CEO 战略领导力顾问 | ceo-advisor | 360 |
| [cs-cto-advisor](c-level/cs-cto-advisor.md) | C-Level | 涵盖技术战略和团队扩展的 CTO 技术领导力顾问 | cto-advisor | 412 |
| [cs-product-manager](product/cs-product-manager.md) | Product | 用于 RICE 优先级排序和客户调研的产品管理 Agent | product-manager-toolkit | 407 |

**总计**：1,795 行详尽的 Agent 文档

**可用模板**：[templates/agent-template.md](../templates/agent-template.md)（318 行）- 使用此模板创建新 Agent

### Agent vs 技能

| 维度 | Agent (cs-*) | 技能 |
|--------|-------------|-------|
| **用途** | 编排并执行工作流 | 提供工具、知识、模板 |
| **位置** | `agents/domain/` | `domain-skill/skill-name/` |
| **结构** | 包含 YAML frontmatter 的单个 .md 文件 | SKILL.md + scripts/ + references/ + assets/ |
| **集成** | 通过 `../../` 引用技能 | 自包含，无依赖 |
| **命名** | cs-content-creator, cs-ceo-advisor | content-creator, ceo-advisor |

## Agent 文件结构

### 必需的 YAML Frontmatter

每个 Agent 文件必须以有效的 YAML frontmatter 开始：

```yaml
---
name: cs-agent-name
description: 此 Agent 功能的单行描述
skills: skill-folder-name
domain: domain-name
model: sonnet
tools: [Read, Write, Bash, Grep, Glob]
---
```

**字段定义：**
- **name**：带有 `cs-` 前缀的 Agent 标识符（例如 `cs-content-creator`）
- **description**：描述 Agent 用途的单句
- **skills**：此 Agent 引用的技能文件夹（例如 `marketing-skill/content-creator`）
- **domain**：领域类别 (marketing, product, engineering, c-level, pm, ra-qm)
- **model**：要使用的 Claude 模型 (sonnet, opus, haiku)
- **tools**：Agent 可使用的 Claude Code 工具数组

### 必需的 Markdown 章节

在 YAML frontmatter 之后，包含以下章节：

1. **Purpose**（2-3 个段落）
2. **Skill Integration**（包含子章节）
   - 技能位置
   - Python 工具
   - 知识库
   - 模板
3. **Workflows**（至少 3 个工作流）
4. **Integration Examples**（具体的代码/命令示例）
5. **Success Metrics**（如何衡量效果）
6. **Related Agents**（交叉引用）
7. **References**（文档链接）

## 相对路径解析

### 路径模式

所有技能引用均使用 `../../` 模式：

```markdown
**技能位置：** `../../marketing-skill/content-creator/`

### Python 工具

1. **品牌语调分析器**
   - **路径：** `../../marketing-skill/content-creator/scripts/brand_voice_analyzer.py`
   - **用法：** `python ../../marketing-skill/content-creator/scripts/brand_voice_analyzer.py content.txt`

2. **SEO 优化器**
   - **路径：** `../../marketing-skill/content-creator/scripts/seo_optimizer.py`
   - **用法：** `python ../../marketing-skill/content-creator/scripts/seo_optimizer.py article.md "keyword"`
```

### 为什么使用 `../../`？

源自 Agent 位置：`agents/marketing/cs-content-creator.md`
指向技能位置：`marketing-skill/content-creator/`

导航：`agents/marketing/` → `../../`（向上至根目录） → `marketing-skill/content-creator/`

**始终测试路径解析是否正确！**

## Python 工具集成

### 执行模式

Agent 执行技能包中的 Python 工具：

```bash
# 源自 Agent 上下文
python ../../marketing-skill/content-creator/scripts/brand_voice_analyzer.py input.txt

# 带有 JSON 输出
python ../../marketing-skill/content-creator/scripts/brand_voice_analyzer.py input.txt json

# 带有参数
python ../../product-team/product-manager-toolkit/scripts/rice_prioritizer.py features.csv --capacity 20
```

### 工具要求

所有 Python 工具必须：
- 仅使用标准库（或 SKILL.md 中记录的极少依赖）
- 同时支持 JSON 和人类可读的输出
- 提供包含用法信息的 `--help` 标志
- 返回适当的退出代码 (0 = 成功, 1 = 错误)
- 优雅地处理缺失参数

### 错误处理

当 Python 工具失败时：
1. 检查文件路径解析
2. 验证输入文件是否存在
3. 检查 Python 版本兼容性 (3.8+)
4. 查看工具的 `--help` 输出
5. 检查 stderr 中的错误消息

## 工作流文档

### 工作流结构

每个工作流必须包含：

```markdown
### 工作流 1：[清晰的描述性名称]

**目标：** 单句描述

**步骤：**
1. **[操作]** - 带有具体命令/工具的说明
2. **[操作]** - 带有具体命令/工具的说明
3. **[操作]** - 带有具体命令/工具的说明

**预期输出：** 成功时的状态

**估时：** 此工作流所需时间

**示例：**
\`\`\`bash
# 具体的示例命令
python ../../marketing-skill/content-creator/scripts/seo_optimizer.py article.md "primary keyword"
\`\`\`
```

### 最低要求

每个 Agent 必须记录 **至少 3 个工作流**，涵盖：
1. 主要用例（最常见的场景）
2. 高级用例（复杂场景）
3. 集成用例（结合多个工具）

## Agent 模板

创建新 Agent 时使用此模板：

```markdown
---
name: cs-agent-name
description: 单行描述
skills: skill-folder-name
domain: domain-name
model: sonnet
tools: [Read, Write, Bash, Grep, Glob]
---

# Agent 名称

## Purpose

[2-3 个段落，描述此 Agent 的功能、存在原因以及服务对象]

## Skill Integration

**技能位置：** \`../../domain-skill/skill-name/\`

### Python 工具

1. **工具名称**
   - **用途：** 功能说明
   - **路径：** \`../../domain-skill/skill-name/scripts/tool.py\`
   - **用法：** \`python ../../domain-skill/skill-name/scripts/tool.py [args]\`

### 知识库

1. **参考名称**
   - **位置：** \`../../domain-skill/skill-name/references/file.md\`
   - **内容：** 内部包含的信息

### 模板

1. **模板名称**
   - **位置：** \`../../domain-skill/skill-name/assets/template.md\`
   - **用例：** 何时使用

## Workflows

### 工作流 1：[名称]

**目标：** 描述

**步骤：**
1. 步骤 1
2. 步骤 2
3. 步骤 3

**预期输出：** 成功标准

**示例：**
\`\`\`bash
python ../../domain-skill/skill-name/scripts/tool.py input.txt
\`\`\`

### 工作流 2：[名称]
[结构相同]

### 工作流 3：[名称]
[结构相同]

## Integration Examples

[带有实际命令和预期输出的具体示例]

## Success Metrics

- 指标 1：如何衡量
- 指标 2：如何衡量
- 指标 3：如何衡量

## Related Agents

- [cs-related-agent](../domain/cs-related-agent.md) - 它们之间的关联

## References

- [技能文档](../../domain-skill/skill-name/SKILL.md)
- [领域路线图](../../domain-skill/roadmap.md)
```

## 质量标准

### Agent 质量核查表

在提交 Agent 之前：

- [ ] YAML frontmatter 有效（无解析错误）
- [ ] 所有必需字段齐全（name, description, skills, domain, model, tools）
- [ ] Agent 命名使用 cs-* 前缀
- [ ] 相对路径解析正确（../../ 模式）
- [ ] 技能位置已记录且可访问
- [ ] Python 工具引用路径正确
- [ ] 至少记录了 3 个工作流
- [ ] 已提供并测试了集成示例
- [ ] 已定义成功指标
- [ ] 已交叉引用相关 Agent

### 测试 Agent 集成

测试以下方面：

**1. 路径解析**
```bash
# 源自 Agent 目录
cd agents/marketing/
ls ../../marketing-skill/content-creator/  # 应列出内容
```

**2. Python 工具执行**
```bash
# 创建测试输入
echo "Test content" > test-input.txt

# 执行工具
python ../../marketing-skill/content-creator/scripts/brand_voice_analyzer.py test-input.txt

# 验证输出
```

**3. 知识库访问**
```bash
# 验证参考文件是否存在
cat ../../marketing-skill/content-creator/references/brand_guidelines.md
```

## 领域特定指南

### 营销 Agent (agents/marketing/)
- 专注于内容创作、SEO、需求挖掘
- 参考路径：`../../marketing-skill/`
- 工具：brand_voice_analyzer.py, seo_optimizer.py

### 产品 Agent (agents/product/)
- 专注于优先级排序、用户研究、敏捷工作流
- 参考路径：`../../product-team/`
- 工具：rice_prioritizer.py, user_story_generator.py, okr_cascade_generator.py

### C-Level Agent (agents/c-level/)
- 专注于战略决策
- 参考路径：`../../c-level-advisor/`
- 工具：战略分析与规划工具

### 工程 Agent (agents/engineering/)
- 专注于脚手架、代码质量、全栈开发
- 参考路径：`../../engineering-team/`
- 工具：project_scaffolder.py, code_quality_analyzer.py

## 常见陷阱

**避免以下错误：**

❌ 硬编码绝对路径
❌ 跳过 YAML frontmatter 验证
❌ 忘记测试相对路径
❌ 记录工作流但没有示例
❌ 创建 Agent 依赖项（保持它们相互独立）
❌ 在 Agent 文件中重复技能内容
❌ 使用 LLM 调用而不是引用 Python 工具

## 后续步骤

创建 Agent 之后：

1. 测试所有相对路径均可解析
2. 在 Agent 上下文中执行所有 Python 工具
3. 使用具体示例验证所有工作流
4. 更新主 README.md 中的 Agent 目录
5. 创建用于 Agent 测试的 GitHub issue
6. 使用约定式提交信息进行提交：`feat(agents): implement cs-agent-name`

---

**最后更新：** 2025 年 11 月 5 日
**当前 Sprint：** sprint-11-05-2025 (Skill-Agent Integration Phase 1-2)
**相关内容：** 请参阅 [主 CLAUDE.md](../CLAUDE.md) 以获取仓库概览
