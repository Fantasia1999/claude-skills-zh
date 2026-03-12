---
name: "sales-engineer"
description: "分析 RFP/RFI 响应中的覆盖范围差距，构建竞争性功能对比矩阵，并为售前工程策划概念验证 (POC) 互动。适用于响应 RFP、投标或提案请求；与竞争对手进行产品功能对比；策划或为客户 POC 或销售演示评分；准备技术提案；或执行胜负因素竞争分析。处理描述为 'RFP response'、'bid response'、'proposal response'、'competitor comparison'、'feature matrix'、'POC planning'、'sales demo prep' 或 'pre-sales engineering' 的任务。"
---

# 销售工程师技能

## 5 阶段工作流

### 第 1 阶段：发现与研究

**目标：** 了解客户需求、技术环境和业务驱动因素。

**清单：**
- [ ] 与利益相关者进行技术发现电话会议
- [ ] 梳理客户当前的架构和痛点
- [ ] 确定集成需求和约束条件
- [ ] 记录安全和合规性要求
- [ ] 评估此机会的竞争格局

**工具：** 运行 `rfp_response_analyzer.py` 以对初始需求匹配度进行评分。

```bash
python scripts/rfp_response_analyzer.py assets/sample_rfp_data.json --format json > phase1_rfp_results.json
```

**输出：** 技术发现文档、需求映射图、初始覆盖范围评估。

**验证检查点：** 在进入第 2 阶段之前，覆盖率分数必须 >50% 且必须满足的差距 (must-have gaps) ≤3。检查命令：
```bash
python scripts/rfp_response_analyzer.py assets/sample_rfp_data.json --format json | python -c "import sys,json; r=json.load(sys.stdin); print('PROCEED' if r['coverage_score']>50 and r['must_have_gaps']<=3 else 'REVIEW')"
```

---

### 第 2 阶段：方案设计

**目标：** 设计一个满足客户需求的解决方案架构。

**清单：**
- [ ] 将产品功能映射到客户需求
- [ ] 设计集成架构
- [ ] 确定定制化需求和开发工作量
- [ ] 构建竞争差异化策略
- [ ] 创建解决方案架构图

**工具：** 使用第 1 阶段的数据运行 `competitive_matrix_builder.py`，以识别差异化优势和薄弱环节。

```bash
python scripts/competitive_matrix_builder.py competitive_data.json --format json > phase2_competitive.json

python -c "import json; d=json.load(open('phase2_competitive.json')); print('Differentiators:', d['differentiators']); print('Vulnerabilities:', d['vulnerabilities'])"
```

**输出：** 解决方案架构、竞争定位、技术差异化策略。

**验证检查点：** 在进入第 3 阶段之前，确认针对每个客户优先级至少存在一个强大的差异化优势。如果未发现差异化优势，请上报至 Product Team（参见集成点）。

---

### 第 3 阶段：演示准备与交付

**目标：** 根据利益相关者的优先级交付极具说服力的技术演示。

**清单：**
- [ ] 构建匹配客户用例的演示环境
- [ ] 根据利益相关者的角色创建带有谈话要点的演示脚本
- [ ] 准备异议处理响应
- [ ] 演练失败场景和恢复路径
- [ ] 收集反馈并调整方法

**模板：** 使用 `assets/demo_script_template.md` 进行结构化的演示准备。

**输出：** 定制化演示、针对特定利益相关者的谈话要点、反馈记录。

**验证检查点：** 在交付之前，演示脚本必须覆盖 `phase1_rfp_results.json` 中标记的每一个必须满足的需求。交叉引用命令：
```bash
python -c "import json; rfp=json.load(open('phase1_rfp_results.json')); [print('UNCOVERED:', r) for r in rfp['must_have_requirements'] if r['coverage']=='Gap']"
```

---

### 第 4 阶段：POC 与评估

**目标：** 执行结构化的概念验证以验证解决方案。

**清单：**
- [ ] 定义 POC 范围、成功标准和时间表
- [ ] 分配资源并搭建环境
- [ ] 执行分阶段测试（核心、高级、边缘案例）
- [ ] 跟踪对照成功标准的进度
- [ ] 生成评估计分卡

**工具：** 运行 `poc_planner.py` 生成完整的 POC 计划。

```bash
python scripts/poc_planner.py poc_data.json --format json > phase4_poc_plan.json

python -c "import json; p=json.load(open('phase4_poc_plan.json')); print('Go/No-Go:', p['recommendation'])"
```

**模板：** 使用 `assets/poc_scorecard_template.md` 进行评估跟踪。

**输出：** POC 计划、评估计分卡、执行/不执行 (go/no-go) 建议。

**验证检查点：** POC 转化要求所有评估维度（功能、性能、集成、可用性、支持）的计分卡分数 >60%。如果分数 <60%，请记录差距并返回第 2 阶段进行方案重新设计。

---

### 第 5 阶段：提案与成交

**目标：** 交付支持商务成交的技术提案。

**清单：**
- [ ] 汇总 POC 结果和成功指标
- [ ] 创建包含实施计划的技术提案
- [ ] 用证据回应悬而未决的异议
- [ ] 支持定价和打包讨论
- [ ] 在决策后进行胜负分析

**模板：** 使用 `assets/technical_proposal_template.md` 编写提案文档。

**输出：** 技术提案、实施时间表、风险缓解计划。

---

## Python 自动化工具

### 1. RFP 响应分析器 (RFP Response Analyzer)

**脚本：** `scripts/rfp_response_analyzer.py`

**用途：** 解析 RFP/RFI 需求，对覆盖范围评分，识别差距，并生成投标/不投标 (bid/no-bid) 建议。

**覆盖范围分类：** Full (100%)、Partial (50%)、Planned (25%)、Gap (0%)。  
**优先级权重：** Must-Have 3×、Should-Have 2×、Nice-to-Have 1×。

**投标/不投标逻辑：**
- **Bid (投标)：** 覆盖率 >70% 且必须满足的差距 ≤3
- **Conditional Bid (有条件投标)：** 覆盖率 50–70% 或必须满足的差距 2–3
- **No-Bid (不投标)：** 覆盖率 <50% 或必须满足的差距 >3

**用法：**
```bash
python scripts/rfp_response_analyzer.py assets/sample_rfp_data.json            # 人类可读格式
python scripts/rfp_response_analyzer.py assets/sample_rfp_data.json --format json  # JSON 输出
python scripts/rfp_response_analyzer.py --help
```

**输入格式：** 完整架构请参见 `assets/sample_rfp_data.json`。

---

### 2. 竞争矩阵构建器 (Competitive Matrix Builder)

**脚本：** `scripts/competitive_matrix_builder.py`

**用途：** 生成功能对比矩阵，计算竞争得分，识别差异化优势和薄弱环节。

**功能评分：** Full (3)、Partial (2)、Limited (1)、None (0)。

**用法：**
```bash
python scripts/competitive_matrix_builder.py competitive_data.json              # 人类可读格式
python scripts/competitive_matrix_builder.py competitive_data.json --format json  # JSON 输出
```

**输出包括：** 功能对比矩阵、加权竞争得分、差异化优势、薄弱环节以及获胜主题。

---

### 3. POC 规划器 (POC Planner)

**脚本：** `scripts/poc_planner.py`

**用途：** 生成包含时间表、资源分配、成功标准和评估计分卡的结构化 POC 计划。

**默认阶段分解：**
- **第 1 周：设置** —— 环境配置、数据迁移、配置
- **第 2-3 周：核心测试** —— 主要用例、集成测试
- **第 4 周：高级测试** —— 边缘案例、性能、安全
- **第 5 周：评估** —— 完成计分卡、利益相关者审查、执行/不执行决策

**用法：**
```bash
python scripts/poc_planner.py poc_data.json              # 人类可读格式
python scripts/poc_planner.py poc_data.json --format json  # JSON 输出
```

**输出包括：** 分阶段 POC 计划、资源分配、成功标准、评估计分卡、风险登记册以及执行/不执行 (go/no-go) 建议框架。

---

## 参考知识库

| 参考资料 | 描述 |
|-----------|-------------|
| `references/rfp-response-guide.md` | RFP/RFI 响应最佳实践、合规性矩阵、投标/不投标 (bid/no-bid) 框架 |
| `references/competitive-positioning-framework.md` | 竞争分析方法论、竞争对手分析卡 (battlecard) 创建、异议处理 |
| `references/poc-best-practices.md` | POC 规划方法论、成功标准、评估框架 |

## 资产模板

| 模板 | 用途 |
|----------|---------|
| `assets/technical_proposal_template.md` | 包含执行摘要、解决方案架构、实施计划的技术提案 |
| `assets/demo_script_template.md` | 包含议程、谈话要点、异议处理的演示脚本 |
| `assets/poc_scorecard_template.md` | 带有加权评分的 POC 评估计分卡 |
| `assets/sample_rfp_data.json` | 用于测试分析器的示例 RFP 数据 |
| `assets/expected_output.json` | rfp_response_analyzer.py 的预期输出 |

## 集成点

- **营销技能** - 利用来自 `../../marketing-skill/` 的竞争情报和话术框架
- **产品团队** - 针对 RFP 分析中标记为 "Planned" 的路线图项目，与 `../../product-team/` 进行协调
- **C-Level 咨询** - 对于需要高管参与的战略性交易，上报至 `../../c-level-advisor/`
- **客户成功** - 将 POC 结果和成功标准移交给来自 `../customer-success-manager/` 的 CSM

---

**最后更新：** 2026 年 2 月
**状态：** 生产就绪
**工具：** 3 个 Python 自动化脚本
**参考资料：** 3 份知识库文档
**模板：** 5 个资产文件
