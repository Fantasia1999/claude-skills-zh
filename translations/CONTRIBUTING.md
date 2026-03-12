# 参与贡献 Claude Skills Library

感谢你对贡献 Claude Skills Library 的兴趣！本仓库旨在通过为 Claude AI 提供可重用的、生产级的技能包，使专业技能大众化。

## ⚠️ 重要提示：始终以 `dev` 为目标分支

**所有 PR 必须指向 `dev` 分支。** 指向 `main` 分支的 PR 将被自动关闭。

```bash
# 首先 Fork 仓库，然后：
git checkout -b feat/my-new-skill origin/dev
# ... 进行更改 ...
# 开启 PR → base: dev (而非 main)
```

`main` 分支仅保留用于发布，并由项目所有者维护。

## 🎯 贡献方式

### 1. 创建新技能

添加你所在领域的专业知识：
- 营销、销售、客户成功
- 工程专业化方向
- 业务职能（财务、人力资源、运营）
- 特定行业技能（金融科技、教育科技等）

### 2. 增强现有技能

通过以下方式改进现有技能：
- 更好的框架和模板
- 额外的 Python 自动化工具
- 更新的最佳实践
- 更多的参考资料
- 真实世界的示例和案例研究

### 3. 改进文档

帮助他人有效地使用技能：
- 更清晰的入门指南
- 额外的用法示例
- 更好的 README 文件
- 翻译成其他语言

### 4. 修复 Bug

报告或修复以下方面的问题：
- Python 脚本
- 文档错误
- 失效链接
- 过时信息

---

## 🚀 快速入门

### 前置条件

- Python 3.7+（用于运行/测试脚本）
- Git 和 GitHub 账号
- Claude AI 或 Claude Code 账号（用于测试技能）
- 熟悉你所贡献的技能领域

### Fork 与克隆

```bash
# 先在 GitHub 上 Fork 仓库
git clone https://github.com/YOUR_USERNAME/claude-skills.git
cd claude-skills

# 添加 upstream 远程仓库
git remote add upstream https://github.com/alirezarezvani/claude-skills.git
```

### 创建分支

```bash
# 创建功能分支
git checkout -b feature/my-new-skill

# 或用于改进的分支
git checkout -b improvement/enhance-content-creator
```

---

## 📝 技能创建指南

### 遵循 Anthropic 官方规范

所有技能必须遵循 [Anthropic's Agent Skills Specification](https://docs.anthropic.com/en/docs/agents-and-tools/agent-skills/overview)。

### 必需的结构

```
your-skill-name/
├── SKILL.md (必需)
│   ├── YAML frontmatter (name, description, license, metadata)
│   └── Markdown 内容 (instructions, examples, workflows)
├── scripts/ (可选，但推荐)
│   ├── tool1.py
│   ├── tool2.py
│   └── tool3.py
├── references/ (可选，但推荐)
│   ├── framework.md
│   ├── best-practices.md
│   └── examples.md
└── assets/ (可选)
    └── templates/
```

### SKILL.md 要求

**YAML Frontmatter (必需):**
```yaml
---
name: your-skill-name
description: 它的功能以及何时使用。包括特定的触发词和关键词。
license: MIT
metadata:
  version: 1.0.0
  author: Your Name
  category: domain-category
  updated: 2025-10-28
---
```

**Markdown 内容 (必需):**
- 清晰的标题和概述
- 用于发现的关键词章节
- 快速入门指南
- 核心工作流
- 脚本文档（如果适用）
- 参考指南（如果适用）
- 最佳实践
- 示例

**目标长度：** SKILL.md 为 100-200 行
- 保持核心指令简洁
- 将详细内容移至 references/
- 遵循渐进式披露原则

### Python 脚本标准

**质量要求：**
- 生产级代码（而非占位符）
- 优先使用标准库（尽量减少依赖）
- 命令行优先设计，支持 --help
- 提供用于自动化的 JSON 输出选项
- 清晰的 docstrings 和注释
- 错误处理和验证

**示例：**
```python
#!/usr/bin/env python3
"""
工具名称 - 简要描述

用法：
    python tool.py input.txt [--output json]
"""

def main():
    # 实现
    pass

if __name__ == "__main__":
    main()
```

### 文档标准

- 清晰、可操作的指导
- 真实世界的示例
- 具体的指标和基准
- 拒绝笼统的建议
- 专业语气
- 适当的格式化

---

## 🔄 贡献流程

### 第 1 步：先进行讨论（推荐）

对于重大贡献：
1. 开一个 issue 描述你的想法
2. 与维护者讨论方案
3. 在投入时间前获取反馈
4. 避免重复劳动

### 第 2 步：开发你的贡献

遵循上述指南进行：
- 新技能
- Python 工具
- 文档
- Bug 修复

### 第 3 步：彻底测试

**对于新技能：**
- [ ] YAML frontmatter 有效（无语法错误）
- [ ] 描述能正确触发 Claude
- [ ] 所有 Python 脚本均能配合 --help 运行
- [ ] 所有参考链接均有效
- [ ] 技能在预期时激活
- [ ] 已使用 Claude AI 或 Claude Code 进行测试

**对于 Python 工具：**
- [ ] 运行无错误
- [ ] 处理边缘情况
- [ ] 提供有用的错误消息
- [ ] JSON 输出正常（如果适用）
- [ ] 已记录依赖项

### 第 4 步：提交 Pull Request

```bash
# 提交你的更改
git add .
git commit -m "feat(domain): add new-skill with [capabilities]"

# 推送到你的 Fork 仓库
git push origin feature/my-new-skill

# 在 GitHub 上创建 pull request
```

**PR 标题格式：**
- `feat(domain): add new skill for [purpose]`
- `fix(skill-name): correct issue with [component]`
- `docs(domain): improve documentation for [topic]`
- `refactor(skill-name): optimize [component]`

**PR 描述必须包含：**
- 内容：这次增加了/更改了/修复了什么？
- 原因：为什么这很有价值？
- 测试：是如何测试的？
- 文档：更新了哪些文档？

---

## ✅ 质量标准

### 技能质量核对表

所有新技能必须符合以下标准：

**文档：**
- [ ] 清晰的 SKILL.md，包含所有必需章节
- [ ] 增强的描述，包含触发词和关键词
- [ ] 用于发现的关键词章节
- [ ] 包含 2-3 个示例的快速入门指南
- [ ] 专业的元数据（license, version, author）
- [ ] 更新了领域特定的 README（如果适用）

**Python 工具（如果包含）：**
- [ ] 生产级代码（而非占位符）
- [ ] 支持 --help 的命令行界面 (CLI)
- [ ] 正确的错误处理
- [ ] 清晰的 docstrings
- [ ] 依赖项最少且已记录

**参考资料（如果包含）：**
- [ ] 可操作的框架和模板
- [ ] 具体的指导（而非笼统建议）
- [ ] 真实世界的基准和示例
- [ ] 已从 SKILL.md 正确链接

**测试：**
- [ ] 技能能配合 Claude 正确激活
- [ ] 所有脚本执行无误
- [ ] 所有链接有效
- [ ] 无失效引用

**投资回报率 (ROI)：**
- [ ] 展示了可衡量的价值
- [ ] 量化了节省的时间
- [ ] 指明了质量改进
- [ ] 记录了清晰的使用场景

---

## 🎨 风格指南

### Python 代码

**遵循 PEP 8：**
- 使用 4 个空格缩进
- 最大行宽：100 字符
- 清晰的变量名
- 函数需包含 docstrings

**示例：**
```python
def analyze_content(text: str, keywords: list) -> dict:
    """
    分析文本内容的关键词密度和可读性。

    参数：
        text: 要分析的内容
        keywords: 要检查的关键词列表

    返回：
        dict: 包含评分和建议的分析结果
    """
    pass
```

### Markdown 文档

- 一致地使用标题（H1 用于标题，H2 用于章节）
- 包含指定语言的代码块
- 使用表格进行对比
- 少量添加表情符号以增强视觉层级
- 保持段落简洁

### 提交信息

遵循 [Conventional Commits](https://www.conventionalcommits.org/):

- `feat(domain): add new capability`
- `fix(skill): correct bug in script`
- `docs(readme): update installation guide`
- `refactor(skill): optimize SKILL.md length`
- `test(tool): add test coverage`

---

## 🏆 认可与荣誉

### 贡献者

所有贡献者将：
- 在 CHANGELOG.md 中列出其贡献
- 在发布说明中被提及
- 在 PR 合并消息中获得致谢
- 在社区中获得认可

### 重大贡献

重大贡献可能会获得：
- 提交记录中的共同作者署名
- 文档中的功能归属说明
- 在 README 中突出显示
- 社交媒体上的认可

---

## 📋 特定领域指南

### 营销技能

- 包含真实的基准（CAC, 转化率等）
- 特定平台的指导（LinkedIn, Google 等）
- 明确指出侧重 B2B 或 B2C
- 国际市场考量

### 工程技能

- 在元数据中包含技术栈
- 提供架构模式
- 增加代码质量标准
- 性能基准

### 产品技能

- 包含框架（RICE, OKR 等）
- 真实世界的指标和 KPI
- 带有示例的丰富模板
- 与工具的集成点

### 监管/质量技能

- 引用特定标准（ISO, FDA, EU MDR）
- 清晰的合规框架
- 行业特定（健康科技, 医疗科技）
- 指定监管管辖权

---

## 🚫 不接受的贡献内容

**我们不会接受：**
- 没有可操作框架的笼统建议
- 占位符脚本（必须是生产级的）
- 没有清晰使用场景的技能
- 与现有技能功能重复的内容
- 专有或机密信息
- 违反许可协议的内容
- 推广不道德行为的技能

---

## 🤝 行为准则

参与本项目即表示你同意遵守我们的[行为准则](CODE_OF_CONDUCT.md)。

预期行为：
- 尊重他人并具有包容性
- 提供建设性的反馈
- 专注于对社区最有利的事物
- 表现出同理心和友善

---

## 📞 有疑问？

- **一般问题：** 开启一个 [discussion](https://github.com/alirezarezvani/claude-skills/discussions)
- **Bug 报告：** 使用 [bug report 模板](https://github.com/alirezarezvani/claude-skills/issues/new?template=bug_report.md)
- **功能想法：** 使用 [feature request 模板](https://github.com/alirezarezvani/claude-skills/issues/new?template=feature_request.md)
- **联系方式：** [alirezarezvani.com](https://alirezarezvani.com) 或 [medium.com/@alirezarezvani](https://medium.com/@alirezarezvani)

---

## 🙏 鸣谢

你的贡献有助于通过 Claude AI 让世界一流的专业知识触手可及。添加的每一个技能、修复的每一个 Bug 或改进的每一份文档都意义重大。

**祝贡献愉快！** 🚀
