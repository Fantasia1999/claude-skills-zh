---
title: "Prompt Engineer Toolkit"
description: "Prompt Engineer Toolkit - 来自营销领域的 Claude Code 技能。"
---

# Prompt Engineer Toolkit

**领域：** 营销 | **技能：** `prompt-engineer-toolkit` | **来源：** [`marketing-skill/prompt-engineer-toolkit/SKILL.md`](https://github.com/alirezarezvani/claude-skills/tree/main/marketing-skill/prompt-engineer-toolkit/SKILL.md)

---


# Prompt Engineer Toolkit

## 概览

使用此技能将提示词从临时草稿转变为具有可重复测试、版本控制和回归安全性的生产级资产。它强调可衡量的质量而非直觉。适用于以下场景：发布需要可靠输出的新 LLM 功能；模型或指令更改后提示词质量下降；多名团队成员编辑提示词并需要历史记录/差异对比；为生产部署提供基于证据的提示词选择；或者希望在不同环境中实现一致的提示词治理。

## 核心功能

- 针对结构化测试用例进行 A/B 提示词评估
- 针对合规性、相关性和安全性检查进行定量评分
- 具有不可变历史记录和变更日志的提示词版本跟踪
- 通过提示词差异对比（diffs）审查影响行为的编辑
- 可重用的提示词模板及选择指南
- 适用于模型/提示词更新的回归友好型工作流

## 关键工作流

### 1. 运行提示词 A/B 测试

准备 JSON 测试用例并运行：

```bash
python3 scripts/prompt_tester.py \
  --prompt-a-file prompts/a.txt \
  --prompt-b-file prompts/b.txt \
  --cases-file testcases.json \
  --runner-cmd 'my-llm-cli --prompt {prompt} --input {input}' \
  --format text
```

输入也可以来自标准输入（stdin）或 `--input` JSON 负载。

### 2. 依据证据选择获胜方案

测试工具会为每个用例的输出评分并汇总：

- 预期内容覆盖率
- 禁用内容违规情况
- 正则表达式/格式合规性
- 输出长度合理性

使用评分较高的提示词作为候选基准，然后运行回归测试套件。

### 3. 提示词版本管理

```bash
# 添加版本
python3 scripts/prompt_versioner.py add \
  --name support_classifier \
  --prompt-file prompts/support_v3.txt \
  --author alice

# 对比版本差异
python3 scripts/prompt_versioner.py diff --name support_classifier --from-version 2 --to-version 3

# 查看变更日志
python3 scripts/prompt_versioner.py changelog --name support_classifier
```

### 4. 回归循环

1. 存储基准版本。
2. 提出提示词编辑方案。
3. 重新运行 A/B 测试。
4. 仅在评分和安全约束得到改进时才进行晋升。

## 脚本接口

- `python3 scripts/prompt_tester.py --help`
  - 从标准输入或 `--input` 读取提示词/用例
  - 可选的外部运行命令
  - 输出文本或 JSON 指标
- `python3 scripts/prompt_versioner.py --help`
  - 管理提示词历史记录（`add`, `list`, `diff`, `changelog`）
  - 在本地存储元数据和内容快照

## 陷阱、最佳实践与复核清单

**避免以下错误：**
1. 仅根据单个用例的输出选择提示词 —— 应使用真实的、包含丰富边缘案例的测试套件。
2. 同时更改提示词和模型 —— 始终保持变量单一。
3. 在评估标准中遗漏 `must_not_contain`（禁用内容）检查。
4. 编辑提示词时缺少版本元数据、作者或变更理由。
5. 在部署新提示词版本前跳过语义差异对比。
6. 仅优化一个基准指标而损害了边缘案例 —— 跟踪完整的测试套件。
7. 在更换模型时未重新运行基准 A/B 套件。

**在晋升任何提示词之前，请确认：**
- [ ] 任务意图明确且无歧义。
- [ ] 输出架构/格式明确。
- [ ] 安全性和排除约束明确。
- [ ] 没有相互矛盾的指令。
- [ ] 没有不必要的冗余 token。
- [ ] A/B 评分有所提高，且违规计数保持为零。

## 参考资料

- [references/prompt-templates.md](references/prompt-templates.md)
- [references/technique-guide.md](references/technique-guide.md)
- [references/evaluation-rubric.md](references/evaluation-rubric.md)
- [README.md](README.md)

## 评估设计

每个测试用例应定义：

- `input`: 真实的类生产环境输入
- `expected_contains`: 必需的标记/内容
- `forbidden_contains`: 禁用的短语或不安全内容
- `expected_regex`: 必需的结构模式

这使得在不同的提示词变体之间进行确定性评分成为可能。

## 版本控制策略

- 为每个功能使用语义化的提示词标识符（如 `support_classifier`, `ad_copy_shortform`）。
- 为每次修订记录作者和变更说明。
- 永远不要覆盖历史版本。
- 在将新提示词推向生产环境前进行差异对比（Diff）。

## 发布策略

1. 创建基准提示词版本。
2. 提出候选提示词。
3. 针对相同的用例运行 A/B 测试套件。
4. 仅当获胜方案提高了平均分且违规计数保持为零时才进行晋升。
5. 跟踪发布后的反馈，并将新的失败案例反馈到测试套件中。
