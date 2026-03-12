---
title: "Git 工作树管理器 (Git Worktree Manager)"
description: "Git 工作树管理器 (Git Worktree Manager) - 来自工程 - POWERFUL领域的 Claude Code 技能。"
---

# Git 工作树管理器 (Git Worktree Manager)

**领域：** 工程 - POWERFUL | **技能：** `git-worktree-manager` | **来源：** [`engineering/git-worktree-manager/SKILL.md`](https://github.com/alirezarezvani/claude-skills/tree/main/engineering/git-worktree-manager/SKILL.md)

---


# Git 工作树管理器 (Git Worktree Manager)

**级别：** POWERFUL  
**类别：** 工程  
**领域：** 并行开发与分支隔离

## 概览

使用此技能通过 Git 工作树 (worktrees) 安全地运行并行功能开发。它标准化了分支隔离、端口分配、环境同步和清理工作，使每个工作树的表现都像一个独立的本地应用，而不会干扰其他分支。

此技能针对多 Agent 工作流进行了优化，其中每个 Agent 或终端会话拥有一个工作树。

## 核心能力

- 从新分支或现有分支创建具有确定性命名规则的工作树
- 为每个工作树自动分配不冲突的端口并持久化分配结果
- 将本地环境文件 (`.env*`) 从主仓库复制到新工作树
- 可选地根据 lockfile 检测安装依赖项
- 在清理前检测陈旧的工作树和未提交的更改
- 识别已合并的分支并安全地移除过时的工作树

## 适用场景

- 你需要在本地同时打开 2 个及以上并发分支
- 你希望为功能开发、热修复和 PR 验证提供隔离的开发服务器
- 你正与多个 Agent 协作，且它们绝不能共享同一个分支
- 你当前的分支被阻塞，但需要立即发布一个快速修复
- 你希望进行可重复的清理，而不是临时使用 `rm -rf` 操作

## 关键工作流

### 1. 创建一个准备就绪的工作树

1. 选择一个分支名称和工作树名称。
2. 运行管理器脚本（如果分支缺失则创建）。
3. 查看生成的端口映射。
4. 使用分配的端口启动应用。

```bash
python scripts/worktree_manager.py \
  --repo . \
  --branch feature/new-auth \
  --name wt-auth \
  --base-branch main \
  --install-deps \
  --format text
```

如果你使用 JSON 自动化输入：

```bash
cat config.json | python scripts/worktree_manager.py --format json
# 或者
python scripts/worktree_manager.py --input config.json --format json
```

### 2. 运行并行会话

推荐惯例：

- 主仓库：默认端口上的集成分支 (`main`/`develop`)
- 工作树 A：功能分支 + 偏移后的端口
- 工作树 B：热修复分支 + 下一个偏移端口

每个工作树都包含一个带有已分配端口的 `.worktree-ports.json`。

### 3. 带有安全检查的清理

1. 扫描所有工作树及其陈旧时长。
2. 检查有变动的工作树和分支合并状态。
3. 仅移除已合并且干净的工作树，或进行显式强制移除。

```bash
python scripts/worktree_cleanup.py --repo . --stale-days 14 --format text
python scripts/worktree_cleanup.py --repo . --remove-merged --format text
```

### 4. Docker Compose 模式

使用从分配端口映射的每个工作树覆盖文件。脚本会输出确定的端口映射；将其应用于 `docker-compose.worktree.yml`。

有关具体模板，请参阅 [docker-compose-patterns.md](references/docker-compose-patterns.md)。

### 5. 端口分配策略

默认策略是 `base + (index * stride)` 并带有冲突检查：

- 应用 (App): `3000`
- Postgres: `5432`
- Redis: `6379`
- 步长 (Stride): `10`

有关完整策略和边缘情况，请参阅 [port-allocation-strategy.md](references/port-allocation-strategy.md)。

## 脚本接口

- `python scripts/worktree_manager.py --help`
  - 创建/列出工作树
  - 分配/持久化端口
  - 复制 `.env*` 文件
  - 可选的依赖安装
- `python scripts/worktree_cleanup.py --help`
  - 按时长检测陈旧状态
  - 检测未提交状态 (Dirty-state)
  - 检测已合并分支
  - 可选的安全移除

这两个工具都支持标准输入 JSON 和 `--input` 文件模式，用于自动化流水线。

## 常见坑点

1. 在主仓库目录内创建工作树
2. 在所有分支中重复使用 `localhost:3000`
3. 在隔离的功能分支中共享同一个数据库 URL
4. 移除带有未提交更改的工作树
5. 分支删除后忘记清理旧的元数据
6. 在未检查目标分支的情况下假设已合并状态

## 最佳实践

1. 每个工作树一个分支，每个工作树一个 Agent。
2. 保持工作树生命周期简短；合并后移除。
3. 使用确定的命名模式 (`wt-<topic>`)。
4. 将端口映射持久化在文件中，而不是记录在内存或终端笔记里。
5. 在活跃仓库中每周运行一次清理扫描。
6. 对机器流程使用 `--format json`，对人工审核使用 `--format text`。
7. 除非有意丢弃更改，否则绝不强制移除未提交更改的工作树。

## 验证清单

在声明设置完成前：

1. `git worktree list` 显示预期的路径和分支。
2. `.worktree-ports.json` 存在且包含唯一的端口。
3. `.env` 文件成功复制（如果源仓库中存在）。
4. 依赖安装命令以退出代码 `0` 结束（如果已启用）。
5. 清理扫描报告没有非预期的陈旧且未提交的工作树。

## 参考资料

- [port-allocation-strategy.md](references/port-allocation-strategy.md)
- [docker-compose-patterns.md](references/docker-compose-patterns.md)
- [README.md](README.md) 获取快速入门和安装详情

## 决策矩阵

在创建新工作树前使用此快速选择器：

- 需要隔离的依赖和服务器端口 -> 创建新工作树
- 仅需要快速进行本地 diff 审核 -> 留在当前工作树
- 功能分支有未提交更改时需要热修复 -> 创建专用热修复工作树
- 需要临时分支进行 Bug 排查复现 -> 创建临时工作树并在当天清理

## 操作清单

### 创建前

1. 确认主仓库具有干净的基准或有意的 WIP 提交。
2. 确认目标分支命名规范。
3. 确认所需基准分支存在 (`main`/`develop`)。
4. 确认没有预留的本地端口被非仓库服务占用。

### 创建后

1. 验证 `git status` 分支与预期分支一致。
2. 验证 `.worktree-ports.json` 存在。
3. 验证应用在分配的应用端口上启动。
4. 验证数据库和缓存端点指向隔离的端口。

### 移除前

1. 验证分支已有上游并在预期时已合并。
2. 验证没有剩余的未提交文件。
3. 验证没有运行中的容器/进程依赖于此工作树路径。

## CI 与团队集成

- 使用映射到任务 ID 的工作树路径命名 (`wt-1234-auth`)。
- 在终端标题中包含工作树路径，以避免在错误的窗口提交代码。
- 在自动化设置中，将创建元数据持久化在 CI 产物/日志中。
- 在计划任务中触发清理报告，并将摘要发布到团队频道。

## 故障恢复

- 如果 `git worktree add` 因路径已存在而失败：检查路径，不要覆盖。
- 如果依赖安装失败：保留已创建的工作树，标记状态并继续手动恢复。
- 如果环境文件复制失败：继续操作并发出警告，列出明确缺失的文件列表。
- 如果端口分配与外部服务冲突：调整基准端口后重新运行。
