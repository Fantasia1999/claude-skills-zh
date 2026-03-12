---
title: "自我改进型 Agent (Self-Improving Agent)"
description: "自我改进型 Agent (Self-Improving Agent) - 来自工程（核心）领域的 Claude Code 技能。"
---

# 自我改进型 Agent (Self-Improving Agent)

**领域：** 工程（核心） | **技能：** `self-improving-agent` | **来源：** [`engineering-team/self-improving-agent/SKILL.md`](https://github.com/alirezarezvani/claude-skills/tree/main/engineering-team/self-improving-agent/SKILL.md)

---


# 自我改进型 Agent (Self-Improving Agent)

> 自动记忆负责捕获。本插件负责整理。

Claude Code 的自动记忆 (v2.1.32+) 会自动在 `MEMORY.md` 中记录项目模式、调试见解和用户偏好。本插件为其添加了智能层：它能分析 Claude 学到的内容，将经过验证的模式晋升为项目规则，并将重复出现的解决方案提取为可重用的技能。

## 快速参考

| 命令 | 功能 |
|---------|-------------|
| `/si:review` | 分析 MEMORY.md —— 寻找晋升候选、陈旧条目及合并机会 |
| `/si:promote` | 将模式从 MEMORY.md 晋升至 CLAUDE.md 或 `.claude/rules/` |
| `/si:extract` | 将经过验证的模式转化为独立技能 |
| `/si:status` | 记忆健康仪表盘 —— 行数、主题文件及建议 |
| `/si:remember` | 显式地将重要知识保存到自动记忆中 |

## 运作原理

```
┌─────────────────────────────────────────────────────────┐
│                  Claude Code 记忆栈                      │
├─────────────┬──────────────────┬────────────────────────┤
│  CLAUDE.md  │   自动记忆 (Auto)  │   会话记忆 (Session)    │
│  (用户编写)  │   (Claude 编写)   │   (Claude 编写)        │
│  规则与标准   │   MEMORY.md      │   对话日志              │
│             │   + 主题文件      │   + 连贯性              │
│  全量加载    │   前 200 行       │   上下文加载            │
├─────────────┴──────────────────┴────────────────────────┤
│              ↑ /si:promote        ↑ /si:review          │
│         自我改进型 Agent (本插件)                          │
│              ↓ /si:extract    ↓ /si:remember            │
├─────────────────────────────────────────────────────────┤
│  .claude/rules/    │    新技能        │   错误日志       │
│  (限定作用域规则)    │    (已提取)      │   (自动捕获)      │
└─────────────────────────────────────────────────────────┘
```

## 安装

### Claude Code (插件)
```
/plugin marketplace add alirezarezvani/claude-skills
/plugin install self-improving-agent@claude-code-skills
```

### OpenClaw
```bash
clawhub install self-improving-agent
```

### Codex CLI
```bash
./scripts/codex-install.sh --skill self-improving-agent
```

## 记忆架构

### 文件位置

| 文件 | 编写者 | 作用域 | 加载方式 |
|------|-----------|-------|--------|
| `./CLAUDE.md` | 用户 (+ `/si:promote`) | 项目规则 | 全量文件，每次会话 |
| `~/.claude/CLAUDE.md` | 用户 | 全局偏好 | 全量文件，每次会话 |
| `~/.claude/projects/<path>/memory/MEMORY.md` | Claude (自动) | 项目经验 | 前 200 行 |
| `~/.claude/projects/<path>/memory/*.md` | Claude (溢出) | 特定主题笔记 | 按需加载 |
| `.claude/rules/*.md` | 用户 (+ `/si:promote`) | 限定作用域规则 | 打开匹配文件时加载 |

### 晋升生命周期

```
1. Claude 发现模式 → 存入自动记忆 (MEMORY.md)
2. 模式重复出现 2-3 次 → /si:review 将其标记为晋升候选
3. 用户批准 → /si:promote 将其升级至 CLAUDE.md 或 rules/
4. 模式成为强制规则，而不仅仅是笔记
5. MEMORY.md 条目被移除 → 为新学习内容释放空间
```

## 核心概念

### 自动记忆重在捕获，而非整理

自动记忆非常擅长记录 Claude 学到的内容，但它缺乏以下判断：
- 哪些经验是暂时的，哪些是永久的
- 哪些模式应该成为强制执行的规则
- 200 行限制何时因为陈旧条目而浪费空间
- 哪些解决方案足以转化为可重用的技能

这就是本插件的用途。

### 晋升 = 结业 (Promotion = graduation)

当你晋升一条经验时，它会从 Claude 的草稿本 (`MEMORY.md`) 移动到项目的规则系统（`CLAUDE.md` 或 `.claude/rules/`）。这种区别至关重要：

- **MEMORY.md**: "我注意到这个项目使用 pnpm"（背景上下文）
- **CLAUDE.md**: "使用 pnpm，不要用 npm"（强制指令）

晋升后的规则具有更高的优先级，并且会全量加载（不会在 200 行处截断）。

### 针对限定作用域知识的规则目录

并非所有内容都属于 `CLAUDE.md`。对于仅适用于特定文件类型的模式，请使用 `.claude/rules/`：

```yaml
# .claude/rules/api-testing.md
---
paths:
  - "src/api/**/*.test.ts"
  - "tests/api/**/*"
---
- 使用 supertest 进行 API 端点测试
- 使用 msw 模拟外部服务
- 务必测试错误响应，而不仅仅是正常路径
```

这些规则仅在 Claude 处理 API 测试文件时加载 —— 否则零开销。

## Agent 角色

### memory-analyst
分析 `MEMORY.md` 和主题文件以识别：
- 跨会话重复出现的条目（晋升候选）
- 引用已删除文件或旧模式的陈旧条目
- 应该合并的相关条目
- `MEMORY.md` 已知内容与 `CLAUDE.md` 强制执行内容之间的差异

### skill-extractor
提取经过验证的模式并生成完整的技能：
- 带有正确 frontmatter 的 `SKILL.md`
- 参考文档
- 示例和边界情况
- 准备好通过 `/plugin install` 或 `clawhub publish` 发布

## 钩子 (Hooks)

### error-capture (PostToolUse → Bash)
监控命令输出中的错误。检测到错误时，会向自动记忆追加一条结构化条目，包含：
- 失败的命令
- 错误输出（已截断）
- 时间戳和上下文
- 建议的类别

**Token 开销：** 成功时为零。仅在检测到错误时产生约 30 tokens 的开销。

## 平台支持

| 平台 | 记忆系统 | 插件是否可用？ |
|----------|--------------|---------------|
| Claude Code | 自动记忆 (MEMORY.md) | ✅ 完全支持 |
| OpenClaw | workspace/MEMORY.md | ✅ 已适配 (读取工作区记忆) |
| Codex CLI | AGENTS.md | ✅ 已适配 (读取 AGENTS.md 模式) |
| GitHub Copilot | `.github/copilot-instructions.md` | ⚠️ 仅支持手动晋升 |

## 相关内容

- [Claude Code 记忆文档](https://code.claude.com/docs/en/memory)
- [pskoett/self-improving-agent](https://clawhub.ai/pskoett/self-improving-agent) — 灵感来源
- [playwright-pro](../playwright-pro/) — 本仓库中的兄弟插件
