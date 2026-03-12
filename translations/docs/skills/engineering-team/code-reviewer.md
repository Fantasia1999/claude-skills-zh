---
title: "代码审查助手 (Code Reviewer)"
description: "代码审查助手 (Code Reviewer) - 来自工程（核心）领域的 Claude Code 技能。"
---

# 代码审查助手 (Code Reviewer)

**领域：** 工程（核心） | **技能：** `code-reviewer` | **来源：** [`engineering-team/code-reviewer/SKILL.md`](https://github.com/alirezarezvani/claude-skills/tree/main/engineering-team/code-reviewer/SKILL.md)

---


# 代码审查助手 (Code Reviewer)

用于分析拉取请求、检测代码质量问题并生成审查报告的自动化代码审查工具。

---

## 目录

- [工具](#tools)
  - [PR 分析器](#pr-analyzer)
  - [代码质量检查器](#code-quality-checker)
  - [审查报告生成器](#review-report-generator)
- [参考指南](#reference-guides)
- [支持的语言](#languages-supported)

---

## 工具

### PR 分析器 (PR Analyzer)

分析分支之间的 git diff，以评估审查复杂性并识别风险。

```bash
# 分析当前分支与 main 的差异
python scripts/pr_analyzer.py /path/to/repo

# 比较特定分支
python scripts/pr_analyzer.py . --base main --head feature-branch

# 用于集成的 JSON 输出
python scripts/pr_analyzer.py /path/to/repo --json
```

**检测内容：**
- 硬编码密钥（密码、API 密钥、令牌）
- SQL 注入模式（查询中的字符串拼接）
- 调试语句（debugger、console.log）
- 禁用 ESLint 规则
- TypeScript `any` 类型
- TODO/FIXME 注释

**输出包括：**
- 复杂度评分 (1-10)
- 风险分类（严重、高、中、低）
- 建议审查的文件优先级顺序
- 提交信息验证

---

### 代码质量检查器 (Code Quality Checker)

分析源代码是否存在结构性问题、代码异味和违反 SOLID 原则的情况。

```bash
# 分析目录
python scripts/code_quality_checker.py /path/to/code

# 分析特定语言
python scripts/code_quality_checker.py . --language python

# JSON 输出
python scripts/code_quality_checker.py /path/to/code --json
```

**检测内容：**
- 过长函数（>50 行）
- 过大文件（>500 行）
- 上帝类（>20 个方法）
- 过深嵌套（>4 层）
- 参数过多（>5 个）
- 过高的圈复杂度
- 缺失错误处理
- 未使用的导入
- 幻数 (Magic numbers)

**阈值：**

| 问题 | 阈值 |
|-------|-----------|
| 过长函数 | >50 行 |
| 过大文件 | >500 行 |
| 上帝类 | >20 个方法 |
| 参数过多 | >5 个 |
| 过深嵌套 | >4 层 |
| 复杂度过高 | >10 个分支 |

---

### 审查报告生成器 (Review Report Generator)

将 PR 分析和代码质量发现结果汇总为结构化的审查报告。

```bash
# 为当前仓库生成报告
python scripts/review_report_generator.py /path/to/repo

# Markdown 输出
python scripts/review_report_generator.py . --format markdown --output review.md

# 使用预计算的分析结果
python scripts/review_report_generator.py . \
  --pr-analysis pr_results.json \
  --quality-analysis quality_results.json
```

**报告包括：**
- 审查结论（批准、请求更改、阻断）
- 评分 (0-100)
- 优先处理的事项
- 按严重程度分类的问题摘要
- 建议的审查顺序

**结论判定：**

| 分数 | 结论 |
|-------|---------|
| 90+ 且无高级别问题 | 批准 (Approve) |
| 75+ 且高级别问题 ≤2 个 | 批准并提出建议 (Approve with suggestions) |
| 50-74 | 请求更改 (Request changes) |
| <50 或存在严重问题 | 阻断 (Block) |

---

## 参考指南

### 代码审查清单
`references/code_review_checklist.md`

系统的清单，涵盖：
- 审查前检查（构建、测试、PR 规范性）
- 正确性（逻辑、数据处理、错误处理）
- 安全性（输入验证、防注入）
- 性能（效率、缓存、可扩展性）
- 可维护性（代码质量、命名、结构）
- 测试（覆盖率、质量、Mocking）
- 特定语言的检查项

### 编码标准
`references/coding_standards.md`

特定语言的标准，包括：
- TypeScript（类型注解、空安全、async/await）
- JavaScript（声明、模式、模块）
- Python（类型提示、异常、类设计）
- Go（错误处理、结构体、并发）
- Swift（可选类型、协议、错误）
- Kotlin（空安全、数据类、协程）

### 常见反模式
`references/common_antipatterns.md`

包含示例和修复方案的反模式目录：
- 结构型（上帝类、过长方法、深层嵌套）
- 逻辑型（布尔盲区、字符串类型化代码）
- 安全性（SQL 注入、硬编码凭证）
- 性能（N+1 查询、无界集合）
- 测试（重复、测试实现细节）
- 异步（浮动 Promise、回调地狱）

---

## 支持的语言

| 语言 | 扩展名 |
|----------|------------|
| Python | `.py` |
| TypeScript | `.ts`, `.tsx` |
| JavaScript | `.js`, `.jsx`, `.mjs` |
| Go | `.go` |
| Swift | `.swift` |
| Kotlin | `.kt`, `.kts` |
