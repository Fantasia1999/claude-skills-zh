---
title: "Monorepo 导航员"
description: "Monorepo 导航员 - 来自工程 - POWERFUL领域的 Claude Code 技能。"
---

# Monorepo 导航员

**领域：** 工程 - POWERFUL | **技能：** `monorepo-navigator` | **来源：** [`engineering/monorepo-navigator/SKILL.md`](https://github.com/alirezarezvani/claude-skills/tree/main/engineering/monorepo-navigator/SKILL.md)

---


# Monorepo 导航员

**级别：** 强大  
**类别：** 工程  
**领域：** Monorepo 架构 / 构建系统  

---

## 概览

导航、管理并优化 Monorepo。涵盖 Turborepo、Nx、pnpm workspaces 和 Lerna。支持跨包影响分析、仅对受影响的包进行选择性构建/测试、远程缓存、依赖图可视化，以及从 multi-repo 到 monorepo 的结构化迁移。包含用于工作区感知开发的 Claude Code 配置。

---

## 核心能力

- **跨包影响分析** —— 确定当共享包发生更改时哪些应用会损坏
- **选择性命令** —— 仅为受影响的包运行测试/构建（而非全部）
- **依赖图** —— 将包关系可视化为 Mermaid 图表
- **构建优化** —— 远程缓存、增量构建、并行执行
- **迁移** —— 零历史记录损失的 multi-repo → monorepo 逐步迁移
- **发布** —— 用于版本控制的 changesets、预发布频道、npm 发布工作流
- **Claude Code 配置** —— 带有每个包特定指令的工作区感知 CLAUDE.md

---

## 适用场景

在以下情况下使用：
- 多个包/应用共享代码（UI 组件、工具函数、类型、API 客户端）
- 由于任何改动都会导致全部重新构建，导致构建时间缓慢
- 从多个仓库迁移到单个仓库
- 需要以协调的版本控制方式将包发布到 npm
- 团队跨多个包工作，需要统一的工具链

在以下情况下跳过：
- 没有共享包的单应用项目
- 团队/项目边界完全隔离（polyrepo 即可）
- 共享代码极少，且复制粘贴的开销可以接受

---

## 工具选择

| 工具 | 最适合 | 核心特性 |
|---|---|---|
| **Turborepo** | JS/TS monorepos，简单的流水线配置 | 一流的远程缓存，极简配置 |
| **Nx** | 大型企业，插件生态系统 | 项目图谱，代码生成，affected 命令 |
| **pnpm workspaces** | 工作区协议，磁盘效率 | 用于本地包引用的 `workspace:*` |
| **Lerna** | npm 发布，版本控制 | 批量发布，约定式提交 (conventional commits) |
| **Changesets** | 现代版本控制（优于 Lerna） | Changelog 生成，预发布频道 |

最现代的配置：**pnpm workspaces + Turborepo + Changesets**

---

## Turborepo
→ 详情请参阅 references/monorepo-tooling-reference.md

## 常见陷阱

| 陷阱 | 修复方法 |
|---|---|
| 在每个 PR 上运行不带 `--filter` 的 `turbo run build` | 在 CI 中始终使用 `--filter=...[origin/main]` |
| `workspace:*` 引用导致发布失败 | 使用 `pnpm changeset publish` —— 它会自动将 `workspace:*` 替换为真实版本 |
| 当不相关的文件更改时所有包都会重新构建 | 调整 `turbo.json` 中的 `inputs`，从缓存键中排除文档和配置文件 |
| 共享的 `tsconfig` 导致一个包破坏所有类型检查 | 正确使用 `extends` —— 每个包继承根配置，但覆盖 `rootDir` / `outDir` |
| 迁移期间丢失 git 历史记录 | 合并前使用 `git filter-repo --to-subdirectory-filter` —— 永远不要手动移动文件 |
| 远程缓存在 CI 中不起作用 | 检查 TURBO_TOKEN 和 TURBO_TEAM 环境变量；使用 `turbo run build --summarize` 进行验证 |
| CLAUDE.md 太过通用 —— Claude 修改了错误的包 | 在每个包的 CLAUDE.md 中添加明确的“处理 X 时，仅触碰 apps/X 中的文件”规则 |

---

## 最佳实践

1. **根目录 CLAUDE.md 定义地图** —— 记录每个包及其用途和依赖规则
2. **每个包的 CLAUDE.md 定义规则** —— 允许的操作、禁止的操作、测试命令
3. **始终使用 --filter 限制命令范围** —— 每次更改都运行所有内容违背了初衷
4. **远程缓存不是可选的** —— 没有它，Monorepo 的 CI 会比 multi-repo 慢
5. **使用 Changesets 而非手动版本控制** —— 永远不要在 Monorepo 中手动编辑 package.json 版本
6. **在根目录共享配置，在包中继承** —— tsconfig.base.json, .eslintrc.base.js, jest.base.config.js
7. **合并共享包更改前进行影响分析** —— 运行 affected 检查，沟通波及范围
8. **保持 packages/types 为纯 TypeScript** —— 无运行时代码，无依赖，构建和类型检查速度快
