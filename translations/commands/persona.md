---
name: persona
description: 生成用于 UX 研究和产品设计的数据驱动型用户画像。用法：/persona generate [options]
---

# /persona

生成包含人口统计特征、目标、痛点和行为模式的结构化用户画像。

## 用法

```
/persona generate                                            生成用户画像（交互式）
/persona generate json                                       以 JSON 格式生成用户画像
```

## 输入格式

交互模式会提示输入产品上下文。或者，也可以在行内提供上下文：

```
/persona generate
> Product: B2B 项目管理工具
> Target: 中型公司的工程经理
> Key problem: 跨团队可见性
```

## 示例

```
/persona generate
/persona generate json
/persona generate json > persona-eng-manager.json
```

## 脚本
- `product-team/ux-researcher-designer/scripts/persona_generator.py` — 用户画像生成器（位置参数 `json` 用于 JSON 输出）

## 技能参考
> `product-team/ux-researcher-designer/SKILL.md`
