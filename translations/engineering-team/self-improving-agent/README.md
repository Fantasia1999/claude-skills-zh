# 自我改进代理 (Self-Improving Agent)

> 自动记忆捕获。本插件负责策展。

一个 Claude Code 插件，将自动记忆转变为结构化的自我改进循环。分析 Claude 学到的内容，将经过验证的模式提升为强制规则，并将重复出现的解决方案提取为可重用的技能。

## 为什么 (Why)

Claude Code 的自动记忆（v2.1.32+）会自动在 `MEMORY.md` 中记录项目模式。但它无法判断该保留什么、提升什么，或者条目何时失效。本插件为其添加了智能层。

**区别在于：**
- **MEMORY.md**: "我注意到这个项目使用 pnpm"（背景笔记，截断至 200 行）
- **CLAUDE.md**: "使用 pnpm，而不是 npm"（强制指令，全文加载）

将模式从记忆提升为规则会从根本上改变 Claude 处理它的方式。

## 命令 (Commands)

| 命令 | 作用 |
|---------|-------------|
| `/si:review` | 分析自动记忆 —— 发现提升候选、过期条目、健康指标 |
| `/si:promote` | 将模式从 MEMORY.md → CLAUDE.md 或 `.claude/rules/` 提升 |
| `/si:extract` | 将重复出现的模式转变为独立的、可重用的技能 |
| `/si:status` | 记忆健康仪表板 —— 行数、容量、建议 |
| `/si:remember` | 明确地将重要知识保存到自动记忆中 |

## 安装 (Install)

### Claude Code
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

## 工作原理 (How It Works)

```
Claude 发现模式 → 自动记忆 (MEMORY.md)
         ↓
模式重复出现 2-3 次 → /si:review 标记该模式
         ↓
您批准 → /si:promote 将其提升至 CLAUDE.md
         ↓
模式成为强制规则，记忆条目被移除
         ↓
为新学习内容腾出空间
```

## 包含内容 (What's Included)

| 组件 | 数量 | 描述 |
|-----------|-------|-------------|
| 技能 (Skills) | 5 | review, promote, extract, status, remember |
| 代理 (Agents) | 2 | memory-analyst, skill-extractor |
| 钩子 (Hooks) | 1 | PostToolUse 错误捕获（成功时零开销） |
| 参考文档 | 3 | 记忆架构、提升规则、规则目录模式 |
| 模板 (Templates) | 2 | 规则模板、技能模板 |

## 设计原则 (Design Principles)

1. **不要对抗自动记忆 —— 编排它。** 自动记忆负责捕获。本插件负责策展。
2. **无重复存储。** 直接从 `~/.claude/projects/` 读取。无 `.learnings/` 目录。
3. **零捕获开销。** 自动记忆处理捕获。钩子仅在错误时触发。
4. **提升 = 晋升。** 将模式从 MEMORY.md 移动到 CLAUDE.md 会改变其优先级。
5. **遵守 200 行限制。** 主动管理 MEMORY.md 容量。

## 平台支持 (Platform Support)

| 平台 | 记忆系统 | 支持情况 |
|----------|--------------|---------|
| Claude Code | 自动记忆 (MEMORY.md) | ✅ 完全支持 |
| OpenClaw | workspace/MEMORY.md | ✅ 已适配 |
| Codex CLI | AGENTS.md | ✅ 已适配 |
| GitHub Copilot | copilot-instructions.md | ⚠️ 手动 |

## 致谢 (Credits)

灵感来自 [pskoett/self-improving-agent](https://clawhub.ai/pskoett/self-improving-agent) —— 一个为 AI 编程代理设计的结构化学习循环。本插件通过与 Claude Code 的自动记忆系统原生集成，对该概念进行了扩展。

## 许可证 (License)

MIT — 详见 [LICENSE](LICENSE)
