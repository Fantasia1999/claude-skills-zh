---
name: competitive-matrix
description: 构建带有评分和差异分析的竞品分析矩阵。用法：/competitive-matrix <analyze> [options]
---

# /competitive-matrix

构建带有加权评分、差异分析和市场定位见解的竞品矩阵。

## 使用方法

```
/competitive-matrix analyze <competitors.json>                    全面分析
/competitive-matrix analyze <competitors.json> --weights pricing=2,ux=1.5    自定义权重
```

## 输入格式

```json
{
  "your_product": { "name": "MyApp", "scores": {"ux": 8, "pricing": 7, "features": 9} },
  "competitors": [
    { "name": "Competitor A", "scores": {"ux": 7, "pricing": 9, "features": 6} }
  ],
  "dimensions": ["ux", "pricing", "features"]
}
```

## 示例

```
/competitive-matrix analyze competitors.json
/competitive-matrix analyze competitors.json --format json --output matrix.json
```

## 脚本
- `product-team/competitive-teardown/scripts/competitive_matrix_builder.py` — 矩阵生成器

## 技能参考
→ `product-team/competitive-teardown/SKILL.md`
