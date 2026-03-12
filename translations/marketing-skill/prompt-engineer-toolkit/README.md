# 提示词工程师工具包

用于评估提示词并进行版本管理的生产级工具包，提供可衡量的质量信号。包含 A/B 测试自动化和带有差异比对（diff）的提示词历史管理。

## 快速开始

```bash
# 运行 A/B 提示词评估
python3 scripts/prompt_tester.py \
  --prompt-a-file prompts/a.txt \
  --prompt-b-file prompts/b.txt \
  --cases-file testcases.json \
  --format text

# 存储提示词版本
python3 scripts/prompt_versioner.py add \
  --name support_classifier \
  --prompt-file prompts/a.txt \
  --author team
```

## 包含的工具

- `scripts/prompt_tester.py`：支持逐案例评分和综合胜出者评估的 A/B 测试
- `scripts/prompt_versioner.py`：在本地 JSONL 存储中管理提示词历史（`add`、`list`、`diff`、`changelog`）

## 参考资料

- `references/prompt-templates.md`
- `references/technique-guide.md`
- `references/evaluation-rubric.md`

## 安装

### Claude Code

```bash
cp -R marketing-skill/prompt-engineer-toolkit ~/.claude/skills/prompt-engineer-toolkit
```

### OpenAI Codex

```bash
cp -R marketing-skill/prompt-engineer-toolkit ~/.codex/skills/prompt-engineer-toolkit
```

### OpenClaw

```bash
cp -R marketing-skill/prompt-engineer-toolkit ~/.openclaw/skills/prompt-engineer-toolkit
```
