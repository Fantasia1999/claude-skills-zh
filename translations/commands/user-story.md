---
name: user-story
description: 生成带有验收标准和迭代规划的用户故事。用法：/user-story <generate|sprint> [options]
---

# /user-story

生成包含验收标准、故事点和迭代容量规划的结构化用户故事。

## 用法

```
/user-story generate                                         生成用户故事（交互式）
/user-story sprint <capacity>                                根据故事点容量规划迭代
```

## 输入格式

交互模式会提示输入功能背景。对于迭代规划，请提供以故事点为单位的容量：

```
/user-story generate
> 功能：用户认证
> 人格：工程经理
> 史诗：平台安全

/user-story sprint 21
> 故事按优先级排序，并适应 21 点的容量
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
