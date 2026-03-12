# 变更日志生成器 (Changelog Generator)

基于约定式提交（Conventional Commits）自动化生成发布说明，支持 Keep a Changelog 输出格式及严格的提交检查（Linting）。专为 CI 友好型发布工作流设计。

## 快速入门

```bash
# 从 git 范围生成条目
python3 scripts/generate_changelog.py \
  --from-tag v1.2.0 \
  --to-tag v1.3.0 \
  --next-version v1.3.0 \
  --format markdown

# 检查提交主题
python3 scripts/commit_linter.py --from-ref origin/main --to-ref HEAD --strict --format text
```

## 包含的工具

- `scripts/generate_changelog.py`：解析提交、推断语义化版本（SemVer）升级、渲染 Markdown/JSON，支持可选的文件开头追加
- `scripts/commit_linter.py`：根据约定式提交规则验证提交主题

## 参考资料

- `references/ci-integration.md`
- `references/changelog-formatting-guide.md`
- `references/monorepo-strategy.md`

## 安装

### Claude Code

```bash
cp -R engineering/changelog-generator ~/.claude/skills/changelog-generator
```

### OpenAI Codex

```bash
cp -R engineering/changelog-generator ~/.codex/skills/changelog-generator
```

### OpenClaw

```bash
cp -R engineering/changelog-generator ~/.openclaw/skills/changelog-generator
```
