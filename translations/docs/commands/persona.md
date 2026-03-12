---
title: "/persona"
description: "/persona — Claude Code 斜杠命令。"
---

# /persona

**类型：** 斜杠命令 | **来源：** [`commands/persona.md`](https://github.com/alirezarezvani/claude-skills/tree/main/commands/persona.md)

---


# /persona

生成包含人口统计信息、目标、痛点和行为模式的结构化用户画像。

## 用法

```
/persona generate                                            生成画像（交互式）
/persona generate json                                       以 JSON 格式生成画像
```

## 输入格式

交互模式会提示输入产品背景。或者，也可以内联提供背景：

```
/persona generate
> Product: B2B project management tool
> Target: Engineering managers at mid-size companies
> Key problem: Cross-team visibility
```

## 示例

```
/persona generate
/persona generate json
/persona generate json > persona-eng-manager.json
```

## 脚本
- `product-team/ux-researcher-designer/scripts/persona_generator.py` — 画像生成器（位置参数 `json` 用于 JSON 输出）

## 技能参考
> `product-team/ux-researcher-designer/SKILL.md`
