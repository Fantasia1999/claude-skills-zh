---
title: "/okr"
description: "/okr — Claude Code 斜杠命令。"
---

# /okr

**类型：** 斜杠命令 | **来源：** [`commands/okr.md`](https://github.com/alirezarezvani/claude-skills/tree/main/commands/okr.md)

---


# /okr

生成从公司级战略到团队级关键结果的级联 OKR 框架。

## 用法

```
/okr generate <strategy>                                     生成 OKR 级联
```

支持的战略：`growth`, `retention`, `revenue`, `innovation`, `operational`

## 输入格式

直接传递战略关键字。生成器将生成与所选战略保持一致的公司、部门和团队级 OKR。

## 示例

```
/okr generate growth
/okr generate retention
/okr generate revenue
/okr generate innovation
/okr generate operational
/okr generate growth --json
```

## 脚本
- `product-team/product-strategist/scripts/okr_cascade_generator.py` — OKR 级联生成器 (`<strategy> [--teams "A,B,C"] [--contribution 0.3] [--json]`)

## 技能参考
> `product-team/product-strategist/SKILL.md`
