---
title: "Technology Stack Evaluator"
description: "Technology Stack Evaluator - 来自工程（核心）领域的 Claude Code 技能。"
---

# Technology Stack Evaluator

**领域：** 工程（核心） | **技能：** `tech-stack-evaluator` | **来源：** [`engineering-team/tech-stack-evaluator/SKILL.md`](https://github.com/alirezarezvani/claude-skills/tree/main/engineering-team/tech-stack-evaluator/SKILL.md)

---


# Technology Stack Evaluator

使用数据驱动的分析和可操作的建议，评估并比较技术、框架和云服务商。

## 目录

- [功能特性](#capabilities)
- [快速开始](#quick-start)
- [输入格式](#input-formats)
- [分析类型](#analysis-types)
- [脚本](#scripts)
- [参考资料](#references)

---

## 功能特性

| 功能 | 描述 |
|------------|-------------|
| 技术比较 | 使用加权评分比较框架和库 |
| TCO 分析 | 计算包含隐藏成本在内的 5 年总成本 |
| 生态系统健康度 | 评估 GitHub 指标、npm 采用率、社区实力 |
| 安全评估 | 评估漏洞和合规准备情况 |
| 迁移分析 | 估算迁移的工作量、风险和时间线 |
| 云服务比较 | 针对特定工作负载比较 AWS, Azure, GCP |

---

## 快速开始

### 比较两种技术

```
Compare React vs Vue for a SaaS dashboard.
Priorities: developer productivity (40%), ecosystem (30%), performance (30%).
```

### 计算 TCO

```
Calculate 5-year TCO for Next.js on Vercel.
Team: 8 developers. Hosting: $2500/month. Growth: 40%/year.
```

### 评估迁移

```
Evaluate migrating from Angular.js to React.
Codebase: 50,000 lines, 200 components. Team: 6 developers.
```

---

## 输入格式

该评估器接受三种输入格式：

**Text** - 自然语言查询
```
Compare PostgreSQL vs MongoDB for our e-commerce platform.
```

**YAML** - 用于自动化的结构化输入
```yaml
comparison:
  technologies: ["React", "Vue"]
  use_case: "SaaS dashboard"
  weights:
    ecosystem: 30
    performance: 25
    developer_experience: 45
```

**JSON** - 程序化集成
```json
{
  "technologies": ["React", "Vue"],
  "use_case": "SaaS dashboard"
}
```

---

## 分析类型

### 快速比较 (200-300 tokens)
- 加权评分与建议
- 前 3 项决策因素
- 置信度级别

### 标准分析 (500-800 tokens)
- 比较矩阵
- TCO 概览
- 安全摘要

### 完整报告 (1200-1500 tokens)
- 所有指标与计算过程
- 迁移分析
- 详细建议

---

## 脚本

### stack_comparator.py

使用可自定义的加权标准比较技术。

```bash
python scripts/stack_comparator.py --help
```

### tco_calculator.py

计算多年预测范围内的总拥有成本。

```bash
python scripts/tco_calculator.py --input assets/sample_input_tco.json
```

### ecosystem_analyzer.py

分析来自 GitHub、npm 和社区指标的生态系统健康状况。

```bash
python scripts/ecosystem_analyzer.py --technology react
```

### security_assessor.py

评估安全态势和合规准备情况。

```bash
python scripts/security_assessor.py --technology express --compliance soc2,gdpr
```

### migration_analyzer.py

估算迁移复杂度、工作量和风险。

```bash
python scripts/migration_analyzer.py --from angular-1.x --to react
```

---

## 参考资料

| 文档 | 内容 |
|----------|---------|
| `references/metrics.md` | 详细的评分算法和计算公式 |
| `references/examples.md` | 所有分析类型的输入/输出示例 |
| `references/workflows.md` | 分步评估工作流 |

---

## 置信度级别

| 级别 | 分数 | 解释 |
|-------|-------|----------------|
| 高 | 80-100% | 明显的优势者，数据支撑强 |
| 中 | 50-79% | 存在权衡，中度不确定性 |
| 低 | < 50% | 难分伯仲，数据有限 |

---

## 适用场景

- 为新项目比较前端/后端框架
- 为特定工作负载评估云服务商
- 进行带有风险评估的技术迁移规划
- 通过 TCO 计算“构建还是购买”的决策
- 评估开源库的生命力

## 不适用场景

- 相似工具之间的琐碎决策（建议使用团队偏好）
- 强制性的技术选择（决策已定）
- 紧急生产问题（建议使用监控工具）
