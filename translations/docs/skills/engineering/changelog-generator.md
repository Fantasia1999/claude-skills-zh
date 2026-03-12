---
title: "变更日志生成器 (Changelog Generator)"
description: "变更日志生成器 (Changelog Generator) - 来自工程 - POWERFUL领域的 Claude Code 技能。"
---

# 变更日志生成器 (Changelog Generator)

**领域：** 工程 - POWERFUL | **技能：** `changelog-generator` | **来源：** [`engineering/changelog-generator/SKILL.md`](https://github.com/alirezarezvani/claude-skills/tree/main/engineering/changelog-generator/SKILL.md)

---


# 变更日志生成器 (Changelog Generator)

**层级：** POWERFUL  
**类别：** Engineering  
**领域：** 发布管理 / 文档

## 概述

使用此技能从约定式提交（Conventional Commits）中生成一致且可审计的发布说明。它将提交解析、语义化版本自增（semantic bump）逻辑和变更日志渲染分离，使团队能够在不丧失编辑控制权的情况下实现发布自动化。

## 核心能力

- 使用约定式提交（Conventional Commit）规则解析提交信息
- 从提交流中检测语义化版本提升（`major`、`minor`、`patch`）
- 渲染 Keep a Changelog 章节（`Added`、`Changed`、`Fixed` 等）
- 根据 git 范围或提供的提交输入生成发布条目
- 使用专门的 linter 脚本强制执行提交格式
- 通过机器可读的 JSON 输出支持 CI 集成

## 何时使用

- 在发布 release 标签之前
- 在 CI 过程中自动生成发布说明
- 在 PR 检查期间拦截无效的提交信息格式
- 在需要按范围过滤包变更日志的 monorepo 中
- 将原始 git 历史记录转换为面向用户的说明时

## 关键工作流

### 1. 从 Git 生成变更日志条目

```bash
python3 scripts/generate_changelog.py \
  --from-tag v1.3.0 \
  --to-tag v1.4.0 \
  --next-version v1.4.0 \
  --format markdown
```

### 2. 从标准输入 (stdin) 或文件输入生成条目

```bash
git log v1.3.0..v1.4.0 --pretty=format:'%s' | \
  python3 scripts/generate_changelog.py --next-version v1.4.0 --format markdown

python3 scripts/generate_changelog.py --input commits.txt --next-version v1.4.0 --format json
```

### 3. 更新 `CHANGELOG.md`

```bash
python3 scripts/generate_changelog.py \
  --from-tag v1.3.0 \
  --to-tag HEAD \
  --next-version v1.4.0 \
  --write CHANGELOG.md
```

### 4. 合并前校验提交格式

```bash
python3 scripts/commit_linter.py --from-ref origin/main --to-ref HEAD --strict --format text
```

或使用文件/标准输入：

```bash
python3 scripts/commit_linter.py --input commits.txt --strict
cat commits.txt | python3 scripts/commit_linter.py --format json
```

## 约定式提交规则

支持的类型：

- `feat`、`fix`、`perf`、`refactor`、`docs`、`test`、`build`、`ci`、`chore`
- `security`、`deprecated`、`remove`

破坏性变更（Breaking changes）：

- `type(scope)!: summary`
- 页脚（Footer）或正文（body）包含 `BREAKING CHANGE:`

SemVer 映射：

- breaking -> `major`
- 非破坏性的 `feat` -> `minor`
- 其他所有类型 -> `patch`

## 脚本接口

- `python3 scripts/generate_changelog.py --help`
  - 从 git 或 stdin/`--input` 读取提交
  - 渲染为 markdown 或 JSON
  - 可选：在变更日志开头原地插入内容
- `python3 scripts/commit_linter.py --help`
  - 验证提交格式
  - 在 `--strict` 模式下，若存在违规行为则返回非零退出码

## 常见陷阱

1. 在解析发布提交时混入了合并提交（merge commit）信息
2. 使用了无法转化为发布说明的模糊提交摘要
3. 未能在破坏性变更中包含迁移指南
4. 将 docs/chore 类的变更视为面向用户的特性
5. 覆盖了历史变更日志章节而不是在开头追加

## 最佳实践

1. 保持提交细颗粒度且目标明确。
2. 在多包仓库中使用提交范围（例如 `feat(api): ...`）。
3. 在 PR 流水线中强制执行 linter 检查。
4. 在发布前检查生成的 markdown。
5. 仅在变更日志生成成功后才打发布标签。
6. 必要时保留 `[Unreleased]` 章节用于手动编辑。

## 参考资料

- [references/ci-integration.md](references/ci-integration.md)
- [references/changelog-formatting-guide.md](references/changelog-formatting-guide.md)
- [references/monorepo-strategy.md](references/monorepo-strategy.md)
- [README.md](README.md)

## 发布治理

使用此发布流程以确保可预测性：

1. 针对目标发布范围校验提交历史。
2. 从提交中生成变更日志草稿。
3. 手动调整措辞以确保客户清晰易懂。
4. 验证推荐的语义化版本提升。
5. 仅在变更日志获得批准后才打发布标签。

## 输出质量检查

- 每个要点都对用户有意义，而不是实现细节的杂音。
- 破坏性变更包含迁移操作。
- 安全修复在 `Security` 章节中独立列出。
- 无内容的章节将被省略。
- 移除跨章节的重复要点。

## CI 策略

- 对所有 PR 运行 `commit_linter.py --strict`。
- 拦截无效约定式提交的合并。
- 在推送标签（tag push）时自动生成发布说明草稿。
- 在向 main 分支写入 `CHANGELOG.md` 之前需要人工批准。

## Monorepo 指南

- 优先选择与包名对齐的提交范围（scope）。
- 按范围过滤提交流，用于特定包的发布。
- 在根变更日志中保留基础架构范围的变更。
- 将包变更日志存储在包根目录附近，以明确所有权。

## 故障处理

- 如果未发现有效的约定式提交：及早失败，不要生成具有误导性的空说明。
- 如果 git 范围无效：在错误输出中明确显示该范围。
- 如果缺少写入目标：创建安全的变更日志标题脚手架。
