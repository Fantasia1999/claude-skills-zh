---
title: "产品战略专家 (Product Strategist)"
description: "产品战略专家 (Product Strategist) - 来自产品领域的 Claude Code 技能。"
---

# 产品战略专家 (Product Strategist)

**领域：** 产品 | **技能：** `product-strategist` | **来源：** [`product-team/product-strategist/SKILL.md`](https://github.com/alirezarezvani/claude-skills/tree/main/product-team/product-strategist/SKILL.md)

---


# 产品战略专家 (Product Strategist)

面向产品负责人的战略工具包，旨在推动愿景、对齐和组织卓越。

---

## 核心能力

| 能力 | 描述 | 工具 |
|------------|-------------|------|
| **OKR 级联** | 生成从公司到团队级别的对齐 OKR | `okr_cascade_generator.py` |
| **对齐评分** | 衡量垂直和水平对齐度 | 内置于生成器中 |
| **战略模板** | 5 种预置战略类型 | 增长、留存、营收、创新、运营 |
| **团队配置** | 根据组织结构进行自定义 | `--teams` 标志 |

---

## 快速开始

```bash
# 使用默认团队的增长战略
python scripts/okr_cascade_generator.py growth

# 使用自定义团队的留存战略
python scripts/okr_cascade_generator.py retention --teams "Engineering,Design,Data"

# 产品贡献度为 40% 的营收战略
python scripts/okr_cascade_generator.py revenue --contribution 0.4

# 导出为 JSON 以进行集成
python scripts/okr_cascade_generator.py growth --json > okrs.json
```

---

## 工作流：季度战略规划

### 步骤 1：定义战略重心

| 战略 | 适用场景 |
|----------|-------------|
| **增长 (Growth)** | 扩大用户群、市场扩张 |
| **留存 (Retention)** | 降低流失、提高 LTV |
| **营收 (Revenue)** | 提高 ARPU、新的变现方式 |
| **创新 (Innovation)** | 市场差异化、新功能 |
| **运营 (Operational)** | 提高效率、扩大运营规模 |

参见 `references/strategy_types.md` 获取详细指南。

### 步骤 2：收集输入指标

```json
{
  "current": 100000,      // 当前 MAU
  "target": 150000,       // 目标 MAU
  "current_nps": 40,      // 当前 NPS
  "target_nps": 60        // 目标 NPS
}
```

### 步骤 3：配置团队并运行生成器

```bash
# 默认团队
python scripts/okr_cascade_generator.py growth

# 带有贡献百分比的自定义组织结构
python scripts/okr_cascade_generator.py growth \
  --teams "Core,Platform,Mobile,AI" \
  --contribution 0.3
```

### 步骤 4：查看对齐评分

| 评分 | 目标 | 低于目标时的行动 |
|-------|--------|-----------------|
| 垂直对齐 | >90% | 确保所有目标都与上级目标关联 |
| 水平对齐 | >75% | 检查团队协作中的缺口 |
| 覆盖率 | >80% | 验证所有公司级 OKR 均已得到处理 |
| 平衡性 | >80% | 如果某个团队负荷过重，请重新分配 |
| **总计** | **>80%** | <60% 需要重组 |

### 步骤 5：完善、验证并导出

在最终确定之前：

- [ ] 与利益相关者审查生成的目标
- [ ] 根据产能调整团队分配
- [ ] 验证贡献百分比是否切实可行
- [ ] 确保各团队之间没有冲突的目标
- [ ] 建立跟进节奏（每两周检查一次）

```bash
# 导出为 JSON 供 Lattice、Ally、Workboard 等工具使用
python scripts/okr_cascade_generator.py growth --json > q1_okrs.json
```

---

## OKR 级联生成器

### 使用方法

```bash
python scripts/okr_cascade_generator.py [strategy] [options]
```

**战略 (Strategies):** `growth` | `retention` | `revenue` | `innovation` | `operational`

### 配置选项

| 选项 | 描述 | 默认值 |
|--------|-------------|---------|
| `--teams`, `-t` | 以逗号分隔的团队名称 | Growth,Platform,Mobile,Data |
| `--contribution`, `-c` | 产品对公司 OKR 的贡献度 (0-1) | 0.3 (30%) |
| `--json`, `-j` | 以 JSON 格式输出而非仪表盘 | False |
| `--metrics`, `-m` | 作为 JSON 字符串的指标 | 示例指标 |

### 输出示例

#### 仪表盘输出 (`growth` 战略)

```
============================================================
OKR 级联仪表盘
季度: Q1 2025  |  战略: GROWTH
团队: Growth, Platform, Mobile, Data  |  产品贡献度: 30%
============================================================

🏢 公司 OKR
📌 CO-1: 加速用户获取和市场扩张
   └─ CO-1-KR1: 将 MAU 从 100,000 提升至 150,000
   └─ CO-1-KR2: 实现 50% 的环比增长率
   └─ CO-1-KR3: 扩张至 3 个新市场

📌 CO-2: 在新细分市场中实现产品市场匹配
📌 CO-3: 建立可持续增长引擎

🚀 产品 OKR
📌 PO-1: 构建病毒式产品功能并进行市场扩张
   ↳ 支持: CO-1
   └─ PO-1-KR1: 将产品 MAU 提升至 45,000
   └─ PO-1-KR2: 实现 45% 的功能采用率

👥 团队 OKR
Growth Team:
  📌 GRO-1: 通过获取和激活构建病毒式产品功能
     └─ GRO-1-KR1: 将产品 MAU 提升至 11,250
     └─ GRO-1-KR2: 实现 11.25% 的功能采用率

🎯 对齐评分
✓ 垂直对齐: 100.0%
! 水平对齐: 75.0%
✓ 覆盖率: 100.0%  |  ✓ 平衡性: 97.5%  |  ✓ 总计: 94.0%
✅ 整体对齐情况良好 (GOOD) (≥80%)
```

#### JSON 输出 (`retention --json`，已截断)
```json
{
  "quarter": "Q1 2025",
  "strategy": "retention",
  "company": {
    "objectives": [
      {
        "id": "CO-1",
        "title": "创造持久的客户价值和忠诚度",
        "key_results": [
          { "id": "CO-1-KR1", "title": "将留存率从 70% 提高到 85%", "current": 70, "target": 85 }
        ]
      }
    ]
  },
  "product": { "contribution": 0.3, "objectives": ["..."] },
  "teams": ["..."],
  "alignment_scores": {
    "vertical_alignment": 100.0, "horizontal_alignment": 75.0,
    "coverage": 100.0, "balance": 97.5, "overall": 94.0
  }
}
```

请参阅 `references/examples/sample_growth_okrs.json` 查看完整示例。

---

## 参考文档

| 文档 | 描述 |
|----------|-------------|
| `references/okr_framework.md` | OKR 方法论、编写指南、对齐评分 |
| `references/strategy_types.md` | 所有 5 种策略类型的详细分解及示例 |
| `references/examples/sample_growth_okrs.json` | 增长策略的完整示例输出 |

---

## 最佳实践

### OKR 层级分解

- 每个级别限制 3-5 个目标，每个目标包含 3-5 个关键结果
- 关键结果必须通过当前值和目标值进行量化
- 在定稿前验证父子关系

### 对齐评分

- 目标总对齐度 >80%；调查任何低于 60% 的评分
- 平衡评分确保没有团队超负荷工作
- 水平对齐防止团队间的目标冲突

### 团队配置

- 根据您的实际组织结构配置团队
- 根据团队规模调整贡献百分比
- 平台/基础设施团队通常支持所有目标
- 专业团队（机器学习、数据）可能仅支持相关的目标

## 相关技能

- **资深 PM** (`project-management/senior-pm/`) — 投资组合管理和风险分析为战略规划提供参考
- **竞争产品拆解** (`product-team/competitive-teardown/`) — 竞争情报为产品战略提供支持
