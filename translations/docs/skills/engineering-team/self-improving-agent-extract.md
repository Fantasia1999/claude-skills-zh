---
title: "/si:extract — 从模式创建技能"
description: "/si:extract — 从模式创建技能 - 来自工程（核心）领域的 Claude Code 技能。"
---

# /si:extract — 从模式创建技能

**领域：** 工程（核心） | **技能：** `extract` | **来源：** [`engineering-team/self-improving-agent/skills/extract/SKILL.md`](https://github.com/alirezarezvani/claude-skills/tree/main/engineering-team/self-improving-agent/skills/extract/SKILL.md)

---


# /si:extract — 从模式创建技能

将重复出现的模式或调试方案转换为可安装在任何项目中的独立、便携式技能。

## 用法

```
/si:extract <pattern description>                  # 交互式提取
/si:extract <pattern> --name docker-m1-fixes       # 指定技能名称
/si:extract <pattern> --output ./skills/            # 自定义输出目录
/si:extract <pattern> --dry-run                     # 在不创建文件的情况下预览
```

## 何时进行提取

当满足以下任何条件时，一项学习成果即可进行技能提取：

| 标准 | 信号 |
|---|---|
| **重复出现** | 在 2 个以上项目中出现相同问题 |
| **非显而易见** | 需要实际调试才能发现 |
| **广泛适用** | 不局限于特定代码库 |
| **复杂方案** | 容易遗忘的多步骤修复 |
| **用户标记** | "将此保存为技能"、"我想重复使用这个" |

## 工作流

### 步骤 1：识别模式

阅读用户描述。在自动记忆（auto-memory）中搜索相关条目：

```bash
MEMORY_DIR="$HOME/.claude/projects/$(pwd | sed 's|/|%2F|g; s|%2F|/|; s|^/||')/memory"
grep -rni "<keywords>" "$MEMORY_DIR/"
```

如果在自动记忆中找到，请使用这些条目作为素材。如果没有，则直接使用用户的描述。

### 步骤 2：确定技能范围

提问（最多 2 个问题）：
- "这解决了什么问题？"（如果不清楚）
- "是否应包含代码示例？"（如果适用）

### 步骤 3：生成技能名称

命名规则：
- 小写，单词之间用连字符连接
- 具描述性但简洁（2-4 个单词）
- 示例：`docker-m1-fixes`, `api-timeout-patterns`, `pnpm-workspace-setup`

### 步骤 4：创建技能文件

**生成 `skill-extractor` agent** 以进行实际的文件生成。

该 agent 会创建：

```
<skill-name>/
├── SKILL.md            # 带有 frontmatter 的主要技能文件
├── README.md           # 人类可读的概览
└── reference/          # （可选）配套文档
    └── examples.md     # 具体示例和边缘情况
```

### 步骤 5：SKILL.md 结构

生成的 SKILL.md 必须遵循以下格式：

```markdown
---
name: "skill-name"
description: "<one-line description>. Use when: <trigger conditions>."
---

# <技能标题>

> 关于此技能所解决问题的一句话摘要。

## 快速参考

| 问题 | 解决方案 |
|---------|----------|
| {{problem 1}} | {{solution 1}} |
| {{problem 2}} | {{solution 2}} |

## 问题描述

{{用 2-3 句话解释出了什么问题以及为什么它不显而易见。}}

## 解决方案

### 选项 1：{{名称}}（推荐）

{{带有代码示例的分步说明。}}

### 选项 2：{{替代方案}}

{{适用于选项 1 不适用的情况。}}

## 权衡

| 方法 | 优点 | 缺点 |
|----------|------|------|
| 选项 1 | {{pros}} | {{cons}} |
| 选项 2 | {{pros}} | {{cons}} |

## 边缘情况

- {{边缘情况 1 及其处理方法}}
- {{边缘情况 2 及其处理方法}}
```

### 步骤 6：质量门禁

在最终确定之前，请验证：

- [ ] SKILL.md 具有包含 `name` 和 `description` 的有效 YAML frontmatter
- [ ] `name` 与文件夹名称匹配（小写，连字符）
- [ ] 描述中包含 "Use when:" 触发条件
- [ ] 解决方案是自包含的（无需外部上下文）
- [ ] 代码示例完整且可复制粘贴
- [ ] 没有项目特定的硬编码值（路径、URL、凭据）
- [ ] 没有不必要的依赖项

### 步骤 7：报告

```
✅ 已提取技能：{{skill-name}}

创建的文件：
  {{path}}/SKILL.md          ({{lines}} 行)
  {{path}}/README.md         ({{lines}} 行)
  {{path}}/reference/examples.md  ({{lines}} 行)

安装：/plugin install (复制到您的 skills 目录)
发布：clawhub publish {{path}}

来源：MEMORY.md 在第 {{n, m, ...}} 行的条目（已保留 —— 技能是便携的，记忆是项目特定的）
```

## 示例

### 提取调试模式

```
/si:extract "Fix for Docker builds failing on Apple Silicon with platform mismatch"
```

创建 `docker-m1-fixes/SKILL.md`，包含：
- 平台不匹配错误消息
- 三个解决方案（构建标志、Dockerfile、docker-compose）
- 权衡表
- 关于 Rosetta 2 模拟的性能说明

### 提取工作流模式

```
/si:extract "Always regenerate TypeScript API client after modifying OpenAPI spec"
```

创建 `api-client-regen/SKILL.md`，包含：
- 为什么需要手动重新生成
- 准确的命令序列
- CI 集成代码片段
- 常见失败模式

## 提示

- 提取能在*不同*项目中节省时间的模式
- 保持技能专注 —— 每个技能解决一个问题
- 包含人们会搜索的错误消息
- 在没有原始上下文的情况下阅读该技能以进行测试 —— 是否逻辑通顺？
