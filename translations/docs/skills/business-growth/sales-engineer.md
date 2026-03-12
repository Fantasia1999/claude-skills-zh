---
title: "销售工程师技能"
description: "销售工程师技能 - 来自业务与增长领域的 Claude Code 技能。"
---

# 销售工程师技能

**领域：** 业务与增长 | **技能：** `sales-engineer` | **来源：** [`business-growth/sales-engineer/SKILL.md`](https://github.com/alirezarezvani/claude-skills/tree/main/business-growth/sales-engineer/SKILL.md)

---


# 销售工程师技能

## 五阶段工作流

### 第一阶段：发现与研究

**目标：** 了解客户需求、技术环境和业务驱动因素。

**检查清单：**
- [ ] 与利益相关者进行技术发现电话会议
- [ ] 梳理客户当前的架构和痛点
- [ ] 确定集成需求和约束条件
- [ ] 记录安全和合规要求
- [ ] 评估此机会的竞争格局

**工具：** 运行 `rfp_response_analyzer.py` 对初始需求匹配度进行评分。

```bash
python scripts/rfp_response_analyzer.py assets/sample_rfp_data.json --format json > phase1_rfp_results.json
```

**产出：** 技术发现文档、需求映射图、初步覆盖率评估。

**验证检查点：** 在进入第二阶段之前，覆盖率得分必须 >50% 且必选功能差异（must-have gaps）≤3。通过以下方式检查：
```bash
python scripts/rfp_response_analyzer.py assets/sample_rfp_data.json --format json | python -c "import sys,json; r=json.load(sys.stdin); print('PROCEED' if r['coverage_score']>50 and r['must_have_gaps']<=3 else 'REVIEW')"
```

---

### 第二阶段：方案设计

**目标：** 设计能够解决客户需求的目标方案架构。

**检查清单：**
- [ ] 将产品能力映射到客户需求
- [ ] 设计集成架构
- [ ] 确定定制需求和开发工作量
- [ ] 构建竞争差异化策略
- [ ] 创建方案架构图

**工具：** 使用第一阶段的数据运行 `competitive_matrix_builder.py` 以识别差异化优势和薄弱环节。

```bash
python scripts/competitive_matrix_builder.py competitive_data.json --format json > phase2_competitive.json

python -c "import json; d=json.load(open('phase2_competitive.json')); print('Differentiators:', d['differentiators']); print('Vulnerabilities:', d['vulnerabilities'])"
```

**产出：** 方案架构、竞争定位、技术差异化策略。

**验证检查点：** 在进入第三阶段之前，确认每个客户优先级都至少存在一个强有力的差异化优势。如果未发现差异化优势，请上报至产品团队（参见集成点）。

---

### 第三阶段：演示准备与交付

**目标：** 针对利益相关者的优先级提供具有说服力的技术演示。

**检查清单：**
- [ ] 构建符合客户使用场景的演示环境
- [ ] 编写包含各利益相关者角色话术的演示脚本
- [ ] 准备异议处理对策
- [ ] 演练故障场景和恢复路径
- [ ] 收集反馈并调整方法

**模板：** 使用 `assets/demo_script_template.md` 进行结构化的演示准备。

**产出：** 定制化演示、针对特定利益相关者的话术、反馈记录。

**验证检查点：** 在交付前，演示脚本必须涵盖 `phase1_rfp_results.json` 中标记的每个必选需求。交叉引用检查：
```bash
python -c "import json; rfp=json.load(open('phase1_rfp_results.json')); [print('UNCOVERED:', r) for r in rfp['must_have_requirements'] if r['coverage']=='Gap']"
```

---

### 第四阶段：POC 与评估

**目标：** 执行结构化的概念验证（POC）以验证方案。

**检查清单：**
- [ ] 定义 POC 范围、成功标准和时间线
- [ ] 分配资源并搭建环境
- [ ] 执行分阶段测试（核心、高级、边缘用例）
- [ ] 对照成功标准跟踪进度
- [ ] 生成评估计分卡

**工具：** 运行 `poc_planner.py` 生成完整的 POC 计划。

```bash
python scripts/poc_planner.py poc_data.json --format json > phase4_poc_plan.json

python -c "import json; p=json.load(open('phase4_poc_plan.json')); print('Go/No-Go:', p['recommendation'])"
```

**模板：** 使用 `assets/poc_scorecard_template.md` 进行评估跟踪。

**产出：** POC 计划、评估计分卡、是否推进（go/no-go）建议。

**验证检查点：** POC 转化要求所有评估维度（功能、性能、集成、可用性、支持）的计分卡得分均 >60%。如果得分 <60%，请记录差距并返回第二阶段进行方案重新设计。

---

### 第五阶段：提案与结案

**目标：** 提交技术提案以支持商务结案。

**检查清单：**
- [ ] 汇总 POC 结果和成功指标
- [ ] 创建包含实施计划的技术提案
- [ ] 用证据回应尚未解决的异议
- [ ] 支持定价和打包方案讨论
- [ ] 在决策后进行盈亏分析

**模板：** 使用 `assets/technical_proposal_template.md` 编写提案文档。

**产出：** 技术提案、实施时间线、风险缓解计划。

---
## Python 自动化工具

### 1. RFP 响应分析器

**脚本：** `scripts/rfp_response_analyzer.py`

**目的：** 解析 RFP/RFI 需求、评分覆盖范围、识别差距并生成投标/不投标建议。

**覆盖范围类别：** 完全 (100%)、部分 (50%)、计划中 (25%)、差距 (0%)。  
**优先级权重：** 必须具备 (Must-Have) 3×、应该具备 (Should-Have) 2×、可选具备 (Nice-to-Have) 1×。

**投标/不投标逻辑：**
- **投标：** 覆盖率 >70% 且必须具备的差距项 ≤3
- **有条件投标：** 覆盖率 50–70% 或必须具备的差距项为 2–3
- **不投标：** 覆盖率 <50% 或必须具备的差距项 >3

**使用方法：**
```bash
python scripts/rfp_response_analyzer.py assets/sample_rfp_data.json            # 人类可读格式
python scripts/rfp_response_analyzer.py assets/sample_rfp_data.json --format json  # JSON 输出
python scripts/rfp_response_analyzer.py --help
```

**输入格式：** 完整 Schema 请参阅 `assets/sample_rfp_data.json`。

---

### 2. 竞争矩阵构建器

**脚本：** `scripts/competitive_matrix_builder.py`

**目的：** 生成功能对比矩阵、计算竞争评分、识别差异化优势和劣势。

**功能评分：** 完全 (3)、部分 (2)、有限 (1)、无 (0)。

**使用方法：**
```bash
python scripts/competitive_matrix_builder.py competitive_data.json              # 人类可读格式
python scripts/competitive_matrix_builder.py competitive_data.json --format json  # JSON 输出
```

**输出内容包括：** 功能对比矩阵、加权竞争评分、差异化优势、劣势和获胜主题。

---

### 3. POC 计划器

**脚本：** `scripts/poc_planner.py`

**目的：** 生成包含时间线、资源分配、成功标准和评估计分卡的结构化 POC 计划。

**默认阶段划分：**
- **第 1 周：** 环境准备 —— 环境配置、数据迁移、配置
- **第 2–3 周：** 核心测试 —— 主要用例、集成测试
- **第 4 周：** 高级测试 —— 边缘情况、性能、安全
- **第 5 周：** 评估 —— 计分卡填写、利益相关者审查、进行/停止 (go/no-go)

**使用方法：**
```bash
python scripts/poc_planner.py poc_data.json              # 人类可读格式
python scripts/poc_planner.py poc_data.json --format json  # JSON 输出
```

**输出内容包括：** 分阶段 POC 计划、资源分配、成功标准、评估计分卡、风险登记册以及进行/停止建议框架。

---

## 参考知识库

| 参考资料 | 描述 |
|-----------|-------------|
| `references/rfp-response-guide.md` | RFP/RFI 响应最佳实践、合规矩阵、投标/不投标框架 |
| `references/competitive-positioning-framework.md` | 竞争分析方法论、战术卡 (battlecard) 创建、异议处理 |
| `references/poc-best-practices.md` | POC 计划方法论、成功标准、评估框架 |

## 资产模板

| 模板 | 目的 |
|----------|---------|
| `assets/technical_proposal_template.md` | 包含执行摘要、解决方案架构、实施计划的技术建议书 |
| `assets/demo_script_template.md` | 包含议程、谈话要点、异议处理的演示脚本 |
| `assets/poc_scorecard_template.md` | 带有加权评分的 POC 评估计分卡 |
| `assets/sample_rfp_data.json` | 用于测试分析器的 RFP 示例数据 |
| `assets/expected_output.json` | `rfp_response_analyzer.py` 的预期输出 |

## 集成点

- **营销技能 (Marketing Skills)** - 利用来自 `../../marketing-skill/` 的竞争情报和信息框架
- **产品团队 (Product Team)** - 协调 RFP 分析中标记为“计划中”的路线图项目，详见 `../../product-team/`
- **C-Level 咨询** - 上报需要高管参与的战略交易，详见 `../../c-level-advisor/`
- **客户成功 (Customer Success)** - 将 POC 结果和成功标准移交给来自 `../customer-success-manager/` 的 CSM

---

**最后更新：** 2026 年 2 月
**状态：** 生产就绪
**工具：** 3 个 Python 自动化脚本
**参考：** 3 份知识库文档
**模板：** 5 个资产文件
