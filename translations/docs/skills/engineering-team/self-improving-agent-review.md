---
title: "/si:review — 分析自动记忆"
description: "/si:review — 分析自动记忆 - 来自工程（核心）领域的 Claude Code 技能。"
---

# /si:review — 分析自动记忆

**领域：** 工程（核心） | **技能：** `review` | **来源：** [`engineering-team/self-improving-agent/skills/review/SKILL.md`](https://github.com/alirezarezvani/claude-skills/tree/main/engineering-team/self-improving-agent/skills/review/SKILL.md)

---


# /si:review — 分析自动记忆

对 Claude Code 的自动记忆进行全面审计并生成可操作的建议。

## 用法

```
/si:review                    # 全面检查
/si:review --quick            # 仅摘要（计数 + 前 3 个候选）
/si:review --stale            # 专注于陈旧/过时的条目
/si:review --candidates       # 仅显示晋升候选
```

## 功能说明

### 步骤 1：定位记忆目录

```bash
# 查找项目的自动记忆目录
MEMORY_DIR="$HOME/.claude/projects/$(pwd | sed 's|/|%2F|g; s|%2F|/|; s|^/||')/memory"

# 备用：检查常见路径模式
# ~/.claude/projects/<user>/<project>/memory/
# ~/.claude/projects/<absolute-path>/memory/

# 列出所有记忆文件
ls -la "$MEMORY_DIR"/
```

如果记忆目录不存在，报告自动记忆可能已被禁用。建议使用 `/memory` 进行检查。

### 步骤 2：读取并分析 MEMORY.md

读取完整的 `MEMORY.md` 文件。统计行数并对照 200 行的启动限制进行检查。

分析每个条目：

1. **重复性指标**
   - 同一概念出现多次（措辞不同）
   - 提到“再次”、“仍然”或“一直发生”
   - 跨主题文件的类似条目

2. **陈旧性指标**
   - 引用了不再存在的文件（通过 `find` 验证）
   - 提到过时的工具、版本或命令
   - 与当前的 `CLAUDE.md` 规则冲突

3. **合并机会**
   - 关于同一主题的多个条目（例如，关于测试的三行内容）
   - 可以合并为一个简洁规则的条目

4. **晋升候选** — 满足以下所有标准的条目：
   - 在 2 个及以上的会话中出现（检查措辞模式）
   - 非项目特定的琐碎内容（具有广泛用途）
   - 可操作（可以写成具体的规则）
   - 尚未存在于 `CLAUDE.md` 或 `.claude/rules/` 中

### 步骤 3：读取主题文件

如果 `MEMORY.md` 有引用，或者目录包含额外文件（`debugging.md`、`patterns.md` 等）：
- 读取每一个文件
- 与 `MEMORY.md` 进行交叉引用以查找重复项
- 检查属于主文件的条目（高价值）与属于主题文件的条目（细节）

### 步骤 4：与 CLAUDE.md 进行交叉引用

读取项目的 `CLAUDE.md`（如果存在）并进行比较：
- 是否存在重复 `CLAUDE.md` 规则的 `MEMORY.md` 条目？（→ 从记忆中移除）
- 是否存在与 `CLAUDE.md` 冲突的 `MEMORY.md` 条目？（→ 标记冲突）
- 是否存在尚未加入 `CLAUDE.md` 但应该加入的 `MEMORY.md` 模式？（→ 晋升候选）

同时检查 `.claude/rules/` 目录中现有的作用域规则。

### 步骤 5：生成报告

输出格式：

```
📊 自动记忆审计 (Auto-Memory Review)

记忆健康状况：
  MEMORY.md:        {{lines}}/200 行 ({{percent}}%)
  主题文件:          {{count}} ({{names}})
  CLAUDE.md:        {{lines}} 行
  规则:              .claude/rules/ 中有 {{count}} 个文件

🎯 晋升候选 ({{count}}):
  1. "{{pattern}}" — 出现 {{n}} 次，应用广泛
     → 建议: {{target}} (CLAUDE.md / .claude/rules/{{name}}.md)
  2. ...

🗑️ 陈旧条目 ({{count}}):
  1. 第 {{n}} 行: "{{entry}}" — {{reason}}
  2. ...

🔄 合并 ({{count}} 组):
  1. 第 {{a}}, {{b}}, {{c}} 行全部关于 {{topic}} → 合并为 1 个条目
  2. ...

⚠️ 冲突 ({{count}}):
  1. MEMORY.md 第 {{n}} 行与 CLAUDE.md 冲突: {{detail}}

💡 建议：
  - {{actionable suggestion}}
  - {{actionable suggestion}}
```

## 适用场景

- 完成重大功能或调试会话后
- 当 `/si:status` 显示 `MEMORY.md` 超过 150 行时
- 在活跃开发期间每周执行一次
- 在开始新的项目阶段之前
- 在新团队成员入职后（审查 Claude 学习到的内容）

## 提示

- 经常运行 `/si:review --quick`（开销低）
- 当 `MEMORY.md` 变得拥挤时，全面审计最有价值
- 及时处理晋升候选 — 它们是经过验证的模式
- 不要犹豫删除陈旧条目 — 如果需要，自动记忆会重新学习
