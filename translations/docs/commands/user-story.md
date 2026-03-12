---
title: "/user-story"
description: "/user-story — Claude Code 斜杠命令。"
---

# /user-story

**类型：** 斜杠命令 | **来源：** [`commands/user-story.md`](https://github.com/alirezarezvani/claude-skills/tree/main/commands/user-story.md)

---


# /user-story

生成包含验收标准、故事点和迭代容量规划的结构化用户故事。

## 用法

```
/user-story generate                                         生成用户故事（交互式）
/user-story sprint <capacity>                                使用故事点容量规划迭代
```

## 输入格式

交互模式会提示输入功能上下文。对于迭代规划，请提供以故事点为单位的容量：

```
/user-story generate
> Feature: 用户身份验证
> Persona: 工程经理
> Epic: 平台安全

/user-story sprint 21
> 故事按优先级排序，并适配在 21 点的容量内
```

## 示例

```
/user-story generate
/user-story sprint 34
/user-story sprint 21
```

## 脚本
- `product-team/agile-product-owner/scripts/user_story_generator.py` — 用户故事生成器（位置参数：`sprint <capacity>`）

## 技能参考
> `product-team/agile-product-owner/SKILL.md`
