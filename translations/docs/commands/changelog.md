---
title: "/changelog"
description: "/changelog — Claude Code 斜杠命令。"
---

# /changelog

**类型:** 斜杠命令 | **来源:** [`commands/changelog.md`](https://github.com/alirezarezvani/claude-skills/tree/main/commands/changelog.md)

---


# /changelog

根据 git 历史生成 Keep a Changelog 条目并验证提交消息格式。

## 用法

```
/changelog generate [--from-tag <tag>] [--to-tag <tag>]    生成变更日志条目
/changelog lint [--from-ref <ref>] [--to-ref <ref>]       校验提交消息
```

## 示例

```
/changelog generate --from-tag v2.0.0
/changelog lint --from-ref main --to-ref dev
/changelog generate --from-tag v2.0.0 --to-tag v2.1.0 --format markdown
```

## 脚本
- `engineering/changelog-generator/scripts/generate_changelog.py` — 解析提交，渲染变更日志 (`--from-tag`, `--to-tag`, `--from-ref`, `--to-ref`, `--format markdown|json`)
- `engineering/changelog-generator/scripts/commit_linter.py` — 验证常规提交格式 (`--from-ref`, `--to-ref`, `--strict`, `--format text|json`)

## 技能参考
→ `engineering/changelog-generator/SKILL.md`
