---
title: "/si:promote — 将学习成果转化为规则"
description: "/si:promote — 将学习成果转化为规则 - 来自工程（核心）领域的 Claude Code 技能。"
---

# /si:promote — 将学习成果转化为规则

**领域：** 工程（核心） | **技能：** `promote` | **来源：** [`engineering-team/self-improving-agent/skills/promote/SKILL.md`](https://github.com/alirezarezvani/claude-skills/tree/main/engineering-team/self-improving-agent/skills/promote/SKILL.md)

---


# /si:promote — 将学习成果转化为规则

将 Claude 自动记忆中经过验证的模式迁移到项目的规则系统中，使其从后台笔记变为强制执行的指令。

## 用法

```
/si:promote <pattern description>                    # 自动检测最佳目标
/si:promote <pattern> --target claude.md             # 晋升到 CLAUDE.md
/si:promote <pattern> --target rules/testing.md      # 晋升到特定范围的规则
/si:promote <pattern> --target rules/api.md --paths "src/api/**/*.ts"  # 带有路径范围的规则
```

## 工作流

### 第 1 步：理解模式

解析用户的描述。如果表述模糊，请提出一个澄清问题：
- "Claude 应该遵循什么样的具体行为？"
- "这适用于所有文件还是特定路径？"

### 第 2 步：在自动记忆中查找模式

```bash
# 在 MEMORY.md 中搜索相关条目
MEMORY_DIR="$HOME/.claude/projects/$(pwd | sed 's|/|%2F|g; s|%2F|/|; s|^/||')/memory"
grep -ni "<keywords>" "$MEMORY_DIR/MEMORY.md"
```

显示匹配的条目并确认它们是否是用户所指的内容。

### 第 3 步：确定合适的目标

| 模式范围 | 目标 | 示例 |
|---|---|---|
| 适用于整个项目 | `./CLAUDE.md` | "使用 pnpm，不要用 npm" |
| 适用于特定文件类型 | `.claude/rules/<topic>.md` | "API 处理器需要进行校验" |
| 适用于你所有的项目 | `~/.claude/CLAUDE.md` | "偏好显式错误处理" |

如果用户未指定目标，请根据范围推荐一个。

### 第 4 步：提炼为简洁的规则

将自动记忆的笔记格式转换为 CLAUDE.md 的指令格式：

**转换前** (MEMORY.md — 描述性):
> 该项目使用 pnpm workspaces。当我尝试使用 npm install 时失败了。锁文件是 pnpm-lock.yaml。必须使用 pnpm install 来安装依赖。

**转换后** (CLAUDE.md — 指令性):
```markdown
## 构建与依赖
- 包管理器：pnpm (非 npm)。使用 `pnpm install`。
```

**提炼规则：**
- 尽可能每条规则占用一行
- 使用祈使语气（"使用 X"，"总是 Y"，"绝不 Z"）
- 包含命令或示例，而不仅仅是概念
- 不要包含背景故事 —— 只要指令

### 第 5 步：写入目标

**对于 CLAUDE.md：**
1. 读取现有的 CLAUDE.md
2. 找到合适的章节（或创建一个）
3. 在正确的标题下追加新规则
4. 如果文件超过 200 行，建议改用 `.claude/rules/`

**对于 `.claude/rules/`：**
1. 如果文件不存在则创建
2. 如果有范围限制，添加带有 `paths` 的 YAML frontmatter
3. 编写规则内容

```markdown
---
paths:
  - "src/api/**/*.ts"
  - "tests/api/**/*"
---

# API 开发规则

- 所有端点必须使用 Zod schema 验证输入
- 使用 `ApiError` 类处理错误响应（不要使用原始 Error）
- 在处理器函数上包含 OpenAPI JSDoc 注释
```

### 第 6 步：清理自动记忆

晋升后，删除或标记 MEMORY.md 中的原始条目：

```bash
# 显示将被删除的内容
grep -n "<pattern>" "$MEMORY_DIR/MEMORY.md"
```

要求用户确认删除。然后编辑 MEMORY.md 以移除已晋升的条目。这可以为新的学习内容腾出空间。

### 第 7 步：确认

```
✅ 已晋升至 {{target}}

规则："{{distilled rule}}"
来源：MEMORY.md 第 {{n}} 行（已移除）
MEMORY.md：剩余 {{lines}}/200 行

该模式现在已成为强制指令。Claude 将在未来的所有会话中遵循它。
```

## 晋升决策指南

### 何时晋升：
- 模式在自动记忆中出现 3 次以上
- 你纠正了 Claude 不止一次
- 这是任何贡献者都应该知道的项目约定
- 它可以防止反复出现的错误

### 不要晋升的情况：
- 这是一次性的调试笔记（留在自动记忆中）
- 这是会话特定的上下文（会话记忆会处理它）
- 它可能很快就会改变（例如，在迁移期间）
- 现有的规则已经涵盖了它

### CLAUDE.md vs .claude/rules/

| 适用于 CLAUDE.md 的场景 | 适用于 .claude/rules/ 的场景 |
|---|---|
| 全局项目规则 | 特定文件类型的模式 |
| 构建命令 | 测试约定 |
| 架构决策 | API 设计规则 |
| 团队约定 | 特定框架的注意事项 |

## 提示

- 保持 CLAUDE.md 在 200 行以内 —— 超出部分使用 rules/
- 每行一条规则比段落更容易维护
- 包含具体的命令，而不仅仅是概念
- 每季度检查一次晋升的规则 —— 删除不再相关的规则
