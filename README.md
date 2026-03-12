# claude-skills-zh

`alirezarezvani/claude-skills` 的中文翻译维护仓库（独立仓）。

- GitHub 仓库：`https://github.com/Fantasia1999/claude-skills-zh`
- 站点地址：`https://fantasia1999.github.io/claude-skills-zh/`

## 目录结构

- `translations/`：翻译后的上游 Markdown 内容（保留相对路径）
- `scripts/`：增量同步与索引脚本
- `INDEX_ZH.md`：中文索引（可重新生成）
- `.translation-state.json`：增量同步状态

## 默认翻译范围

- 仓库根目录下的 `*.md`
- `docs/**/*.md`
- `agents/**/*.md`
- `commands/**/*.md`
- 各主技能目录中的 `SKILL.md` 与 `README.md`

默认排除：`.gemini/`、`.claude/`、`.github/`、`.git/` 等隐藏或元数据目录。

## 快速开始

1. 准备上游仓库（本地）

```bash
git clone https://github.com/alirezarezvani/claude-skills.git /path/to/claude-skills
```

2. 增量同步翻译（基于 SHA-256 内容哈希）

```bash
bash scripts/update_from_upstream.sh --incremental --upstream /path/to/claude-skills
```

3. 生成索引

```bash
python3 scripts/build_index.py
```

## 说明

- 需要安装并登录 `gemini` CLI。
- 脚本不会传入 `--model`，由 Gemini 自动选择模型。
- 建议显式传入 `--upstream`。
- 已包含 GitHub Pages 工作流：推送到 `main` 后会自动构建 `mkdocs.yml` 并发布站点。
