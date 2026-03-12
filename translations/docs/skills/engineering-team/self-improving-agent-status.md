---
title: "/si:status — 内存健康状况仪表盘"
description: "/si:status — 内存健康状况仪表盘 - 来自工程（核心）领域的 Claude Code 技能。"
---

# /si:status — 内存健康状况仪表盘

**领域：** 工程（核心） | **技能：** `status` | **来源：** [`engineering-team/self-improving-agent/skills/status/SKILL.md`](https://github.com/alirezarezvani/claude-skills/tree/main/engineering-team/self-improving-agent/skills/status/SKILL.md)

---


# /si:status — 内存健康状况仪表盘

快速概览所有内存系统中项目的内存状态。

## 用法

```
/si:status                    # 完整仪表盘
/si:status --brief            # 单行摘要
```

## 报告内容

### 第 1 步：定位所有内存文件

```bash
# 自动内存目录
MEMORY_DIR="$HOME/.claude/projects/$(pwd | sed 's|/|%2F|g; s|%2F|/|; s|^/||')/memory"

# 统计 MEMORY.md 的行数
wc -l "$MEMORY_DIR/MEMORY.md" 2>/dev/null || echo "0"

# 列出主题文件
ls "$MEMORY_DIR/"*.md 2>/dev/null | grep -v MEMORY.md

# CLAUDE.md
wc -l ./CLAUDE.md 2>/dev/null || echo "0"
wc -l ~/.claude/CLAUDE.md 2>/dev/null || echo "0"

# 规则目录
ls .claude/rules/*.md 2>/dev/null | wc -l
```

### 第 2 步：分析容量

| 指标 | 健康 | 警告 | 严重 |
|--------|---------|---------|----------|
| MEMORY.md 行数 | < 120 | 120-180 | > 180 |
| CLAUDE.md 行数 | < 150 | 150-200 | > 200 |
| 主题文件 | 0-3 | 4-6 | > 6 |
| 陈旧条目 | 0 | 1-3 | > 3 |

### 第 3 步：快速陈旧检查

对于每个引用文件路径的 MEMORY.md 条目：
```bash
# 验证引用的文件是否仍然存在
grep -oE '[a-zA-Z0-9_/.-]+\.(ts|js|py|md|json|yaml|yml)' "$MEMORY_DIR/MEMORY.md" | while read f; do
  [ ! -f "$f" ] && echo "STALE: $f"
done
```

### 第 4 步：输出

```
📊 内存状态

  自动内存 (MEMORY.md):
    行数：        {{n}}/200 ({{bar}}) {{emoji}}
    主题文件：    {{count}} ({{names}})
    最后更新：    {{date}}

  项目规则:
    CLAUDE.md:    {{n}} 行
    规则：        .claude/rules/ 目录下有 {{count}} 个文件
    用户全局：    {{n}} 行 (~/.claude/CLAUDE.md)

  健康状况:
    容量：        {{healthy/warning/critical}}
    陈旧引用：    {{count}} (文件已不存在)
    重复条目：    {{count}} (条目在文件间重复)

  {{if recommendations}}
  💡 建议:
    - {{recommendation}}
  {{endif}}
```

### 简洁模式

```
/si:status --brief
```

输出：`📊 内存：{{n}}/200 行 | {{count}} 条规则 | {{status_emoji}} {{status_word}}`

## 结果解读

- **绿色 (< 60%)**：空间充足。自动内存运行良好。
- **黄色 (60-90%)**：即将填满。考虑运行 `/si:review` 进行晋升或清理。
- **红色 (> 90%)**：接近容量上限。自动内存可能会开始丢弃旧条目。请立即运行 `/si:review`。

## 提示

- 随时运行 `/si:status --brief` 进行快速检查
- 如果容量处于黄色及以上，请运行 `/si:review` 以识别晋升候选对象
- 陈旧条目浪费空间 — 删除对已不存在文件的引用
- 主题文件没有问题 — Claude 创建它们是为了将 MEMORY.md 保持在 200 行以内
