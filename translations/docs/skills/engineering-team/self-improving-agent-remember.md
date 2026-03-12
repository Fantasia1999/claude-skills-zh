---
title: "/si:remember — 显式保存知识"
description: "/si:remember — 显式保存知识 - 来自工程（核心）领域的 Claude Code 技能。"
---

# /si:remember — 显式保存知识

**领域：** 工程（核心） | **技能：** `remember` | **来源：** [`engineering-team/self-improving-agent/skills/remember/SKILL.md`](https://github.com/alirezarezvani/claude-skills/tree/main/engineering-team/self-improving-agent/skills/remember/SKILL.md)

---


# /si:remember — 显式保存知识

当某些内容非常重要，以至于你不希望依赖 Claude 自动识别时，向自动记忆（auto-memory）中写入一条显式条目。

## 用法

```
/si:remember <要记住的内容>
/si:remember "此项目的 CI 需要 Node 20 LTS —— v22 会破坏构建"
/si:remember "/api/auth 端点使用自定义 JWT 库，而非 passport"
/si:remember "Reza 更倾向于显式错误处理，而非 try-catch-all 模式"
```

## 何时使用

| 场景 | 示例 |
|-----------|---------|
| 艰辛调试得出的见解 | "/api/upload 上的 CORS 错误是由 CDN 引起的，而非后端" |
| CLAUDE.md 中未包含的项目规范 | "我们在 src/components/ 中使用桶导出（barrel exports）" |
| 特定工具的陷阱 | "Jest 需要 `--forceExit` 标志，否则在数据库测试时会挂起" |
| 架构决策 | "我们选择了 Drizzle 而非 Prisma 以实现类型安全的 SQL" |
| 希望 Claude 学习的偏好 | "不要为显而易见的代码添加注释" |

## 工作流

### 步骤 1：解析知识

从用户输入中提取：
- **内容（What）**：具体的事实或模式
- **重要性（Why it matters）**：上下文（如果已提供）
- **范围（Scope）**：是项目特定的还是全局的？

### 步骤 2：检查重复

```bash
MEMORY_DIR="$HOME/.claude/projects/$(pwd | sed 's|/|%2F|g; s|%2F|/|; s|^/||')/memory"
grep -ni "<keywords>" "$MEMORY_DIR/MEMORY.md" 2>/dev/null
```

如果存在类似条目：
- 向用户展示该条目
- 询问：“更新现有条目还是添加新条目？”

### 步骤 3：写入 MEMORY.md

追加到 `MEMORY.md` 末尾：

```markdown
- {{简洁的事实或模式}}
```

保持条目简洁 —— 尽可能使用单行。自动记忆条目不需要时间戳、ID 或元数据。它们是笔记，而不是数据库记录。

如果 MEMORY.md 超过 180 行，请警告用户：

```
⚠️ MEMORY.md 已达到 {{n}}/200 行。请考虑运行 /si:review 以释放空间。
```

### 步骤 4：建议提升（Promotion）

如果该知识听起来像是一条规则（祈使句、总是/从不、规范）：

```
💡 这听起来可以作为一条 CLAUDE.md 规则，而非记忆条目。
   规则的执行优先级更高。是否要改为执行 /si:promote？
```

### 步骤 5：确认

```
✅ 已保存至自动记忆

  "{{entry}}"

  MEMORY.md: {{n}}/200 行
  Claude 将在每次启动此项目会话时看到此内容。
```

## 哪些情况不应使用 /si:remember

- **临时上下文**：使用会话记忆，或直接在对话中告知 Claude
- **强制规则**：使用 `/si:promote` 直接写入 CLAUDE.md
- **跨项目知识**：使用 `~/.claude/CLAUDE.md` 存储全局规则
- **敏感数据**：切勿在记忆文件中存储凭据、令牌（token）或密钥

## 技巧

- 保持简洁 —— 一行胜过一段话
- 包含具体的命令或值，而不只是概念
  - ✅ "使用 `pnpm build` 构建，使用 `pnpm test:e2e` 测试"
  - ❌ "项目使用 pnpm 进行构建和测试"
- 如果你两次记住相同的内容，请将其提升（promote）到 CLAUDE.md
