---
title: "/rice"
description: "/rice — Claude Code 斜杠命令。"
---

# /rice

**类型：** 斜杠命令 | **来源：** [`commands/rice.md`](https://github.com/alirezarezvani/claude-skills/tree/main/commands/rice.md)

---


# /rice

使用 RICE 评分（Reach 触达范围、Impact 影响、Confidence 信心、Effort 投入）对功能进行优先级排序，并支持可选的容量限制。

## 用法

```
/rice prioritize <features.csv>                              # 对功能进行评分和排名
/rice prioritize <features.csv> --capacity 20                # 在投入容量限制下进行排名
```

## 输入格式

```csv
feature,reach,impact,confidence,effort
深色模式,5000,2,0.8,3
API v2,12000,3,0.9,8
SSO 集成,3000,2,0.7,5
移动端应用,20000,3,0.5,13
```

## 示例

```
/rice prioritize features.csv
/rice prioritize features.csv --capacity 20
/rice prioritize features.csv --output json
```

## 脚本
- `product-team/product-manager-toolkit/scripts/rice_prioritizer.py` — RICE 优先级排序器 (`<input.csv> [--capacity N] [--output text|json|csv]`)

## 技能参考
> `product-team/product-manager-toolkit/SKILL.md`
