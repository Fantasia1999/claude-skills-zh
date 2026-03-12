# CI/CD 流水线构建器

自动检测您的仓库技术栈，并为 GitHub Actions 和 GitLab CI 生成实用的 CI 流水线模板。旨在作为一个快速基准，您可以利用部署控制对其进行扩展。

## 快速开始

```bash
# 检测技术栈
python3 scripts/stack_detector.py --repo . --format json > stack.json

# 生成 GitHub Actions 工作流
python3 scripts/pipeline_generator.py \
  --input stack.json \
  --platform github \
  --output .github/workflows/ci.yml \
  --format text
```

## 包含的工具

- `scripts/stack_detector.py`：支持 JSON/文本输出的仓库信号检测
- `scripts/pipeline_generator.py`：根据检测到的有效负载生成 GitHub/GitLab CI YAML

## 参考资料

- `references/github-actions-templates.md`
- `references/gitlab-ci-templates.md`
- `references/deployment-gates.md`

## 安装

### Claude Code

```bash
cp -R engineering/ci-cd-pipeline-builder ~/.claude/skills/ci-cd-pipeline-builder
```

### OpenAI Codex

```bash
cp -R engineering/ci-cd-pipeline-builder ~/.codex/skills/ci-cd-pipeline-builder
```

### OpenClaw

```bash
cp -R engineering/ci-cd-pipeline-builder ~/.openclaw/skills/ci-cd-pipeline-builder
```
