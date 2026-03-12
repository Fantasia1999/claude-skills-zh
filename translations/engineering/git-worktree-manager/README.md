# Git Worktree Manager

用于并行分支开发的生产工作流，具备隔离端口、环境同步和清理安全检查功能。该技能为多工作区团队封装了实用的 CLI 工具和操作指南。

## 快速开始

```bash
# 创建并准备工作区
python scripts/worktree_manager.py \
  --repo . \
  --branch feature/api-hardening \
  --name wt-api-hardening \
  --base-branch main \
  --install-deps \
  --format text

# 查看陈旧的工作区
python scripts/worktree_cleanup.py --repo . --stale-days 14 --format text
```

## 包含的工具

- `scripts/worktree_manager.py`：创建/列表准备工作流、确定性端口、`.env*` 同步、可选的依赖安装
- `scripts/worktree_cleanup.py`：陈旧/脏/已合并分析，支持可选的安全移除

两者均支持 `--input <json-file>` 和标准输入 JSON，以便进行自动化操作。

## 参考资料

- `references/port-allocation-strategy.md`
- `references/docker-compose-patterns.md`

## 安装

### Claude Code

```bash
cp -R engineering/git-worktree-manager ~/.claude/skills/git-worktree-manager
```

### OpenAI Codex

```bash
cp -R engineering/git-worktree-manager ~/.codex/skills/git-worktree-manager
```

### OpenClaw

```bash
cp -R engineering/git-worktree-manager ~/.openclaw/skills/git-worktree-manager
```
