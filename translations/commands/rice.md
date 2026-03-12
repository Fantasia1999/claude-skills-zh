---
name: rice
description: 使用评分和容量规划进行 RICE 功能优先级排序。用法：/rice prioritize <features.csv> [options]
---

# /rice

使用 RICE 评分（覆盖范围 Reach、影响力 Impact、信心度 Confidence、工作量 Effort）对功能进行优先级排序，支持可选的容量限制。

## 用法

```
/rice prioritize <features.csv>                              对功能进行评分和排名
/rice prioritize <features.csv> --capacity 20                根据工作量容量限制进行排名
```

## 输入格式

```csv
feature,reach,impact,confidence,effort
深色模式,5000,2,0.8,3
API v2,12000,3,0.9,8
SSO 集成,3000,2,0.7,5
移动应用,20000,3,0.5,13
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
