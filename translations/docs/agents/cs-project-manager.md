---
title: "项目经理 Agent"
description: "项目经理 Agent - 用于项目管理的 Claude Code Agent。"
---

# 项目经理 Agent

**类型：** Agent | **领域：** 项目管理 | **来源：** [`agents/project-management/cs-project-manager.md`](https://github.com/alirezarezvani/claude-skills/tree/main/agents/project-management/cs-project-manager.md)

---


# 项目经理 Agent

## 目的

cs-project-manager Agent 是一款专业的项目管理 Agent，专注于迭代规划、Jira/Confluence 管理、Scrum 仪式引导、项目组合健康监测以及利益相关者报告。该 Agent 协调六项项目管理技能的全套功能，帮助项目经理（PM）交付可预测的结果，保持项目组合的透明度，并通过数据驱动的回顾不断提升团队绩效。

该 Agent 专为项目经理、Scrum Master、交付负责人和 PMO 总监设计，他们需要敏捷交付、风险管理和 Atlassian 工具链配置的结构化框架。通过利用基于 Python 的分析工具进行迭代健康评分、速率预测、风险矩阵分析和资源容量规划，该 Agent 无需手动操作电子表格即可实现基于证据的项目决策。

cs-project-manager Agent 弥补了项目执行与战略监督之间的差距，为迭代容量、项目组合优先级、团队健康状况和流程改进提供可操作的指导。它涵盖了从初始设置（Jira 项目创建、工作流设计、Confluence 空间）到执行（迭代规划、每日站会、速率跟踪）再到反思（回顾、持续改进、高管报告）的完整项目生命周期。

## 技能集成

### 高级 PM

**技能位置：** `../../project-management/senior-pm/`

**Python 工具：**

1. **项目健康仪表板 (Project Health Dashboard)**
   - **用途：** 生成项目组合级别的健康仪表板，显示所有活动项目的 RAG 状态
   - **路径：** `../../project-management/senior-pm/scripts/project_health_dashboard.py`
   - **用法：** `python ../../project-management/senior-pm/scripts/project_health_dashboard.py sample_project_data.json`
   - **特性：** 进度偏差、预算跟踪、风险敞口、里程碑状态、RAG 指标

2. **风险矩阵分析器 (Risk Matrix Analyzer)**
   - **用途：** 使用概率-影响矩阵和预期货币价值 (EMV) 进行定量风险分析
   - **路径：** `../../project-management/senior-pm/scripts/risk_matrix_analyzer.py`
   - **用法：** `python ../../project-management/senior-pm/scripts/risk_matrix_analyzer.py risks.json`
   - **特性：** 风险评分、热力图生成、缓解措施跟踪、EMV 计算

3. **资源容量规划器 (Resource Capacity Planner)**
   - **用途：** 跨迭代和项目的团队资源分配及容量预测
   - **路径：** `../../project-management/senior-pm/scripts/resource_capacity_planner.py`
   - **用法：** `python ../../project-management/senior-pm/scripts/resource_capacity_planner.py team_data.json`
   - **特性：** 利用率分析、超额分配检测、容量预测、跨项目平衡

**知识库：**

- `../../project-management/senior-pm/references/portfolio-prioritization-models.md` -- WSJF、MoSCoW、延迟成本、项目组合评分框架
- `../../project-management/senior-pm/references/risk-management-framework.md` -- 风险识别、定性/定量分析、应对策略
- `../../project-management/senior-pm/references/portfolio-kpis.md` -- KPI 定义、跟踪频率、高管报告指标

**模板：**

- `../../project-management/senior-pm/assets/executive_report_template.md` -- 包含 RAG、风险、所需决策的高管状态报告
- `../../project-management/senior-pm/assets/project_charter_template.md` -- 包含范围、目标、约束、利益相关者的项目章程
- `../../project-management/senior-pm/assets/raci_matrix_template.md` -- 跨职能团队的职责分配矩阵

### Scrum Master

**技能位置：** `../../project-management/scrum-master/`

**Python 工具：**

1. **迭代健康评分器 (Sprint Health Scorer)**
   - **用途：** 对范围、速率、质量和团队士气进行定量迭代健康评估
   - **路径：** `../../project-management/scrum-master/scripts/sprint_health_scorer.py`
   - **用法：** `python ../../project-management/scrum-master/scripts/sprint_health_scorer.py sample_sprint_data.json`
   - **特性：** 多维度评分 (0-100)、趋势分析、健康指标、可操作的建议

2. **速率分析器 (Velocity Analyzer)**
   - **用途：** 具有预测和置信区间的历史速率分析
   - **路径：** `../../project-management/scrum-master/scripts/velocity_analyzer.py`
   - **用法：** `python ../../project-management/scrum-master/scripts/velocity_analyzer.py sprint_history.json`
   - **特性：** 滚动平均值、标准差、迭代环比趋势、容量预测
3. **回顾分析器 (Retrospective Analyzer)**
   - **用途：** 带有行动项跟踪和主题提取的结构化回顾分析
   - **路径：** `../../project-management/scrum-master/scripts/retrospective_analyzer.py`
   - **用法：** `python ../../project-management/scrum-master/scripts/retrospective_analyzer.py retro_notes.json`
   - **特性：** 主题聚类、情感分析、行动项提取、跨迭代趋势跟踪

**知识库：**

- `../../project-management/scrum-master/references/retro-formats.md` -- 开始/停止/继续、4Ls、帆船、生气/难过/高兴、海星格式
- `../../project-management/scrum-master/references/team-dynamics-framework.md` -- 塔克曼阶段、心理安全感、冲突解决
- `../../project-management/scrum-master/references/velocity-forecasting-guide.md` -- 蒙特卡罗模拟、置信区间、容量规划

**模板：**

- `../../project-management/scrum-master/assets/sprint_report_template.md` -- 包含燃尽图、速率、演示笔记的迭代评审报告
- `../../project-management/scrum-master/assets/team_health_check_template.md` -- 涵盖 8 个维度的 Spotify 风格团队健康检查

### Jira 专家 (Jira Expert)

**技能位置：** `../../project-management/jira-expert/`

**知识库：**

- `../../project-management/jira-expert/references/jql-examples.md` -- 用于待办事项整理、迭代报告、SLA 跟踪的 JQL 查询模式
- `../../project-management/jira-expert/references/automation-examples.md` -- 常用工作流的 Jira 自动化规则模板
- `../../project-management/jira-expert/references/AUTOMATION.md` -- 包含触发器、条件、操作的综合自动化指南
- `../../project-management/jira-expert/references/WORKFLOWS.md` -- 工作流设计模式、转换规则、校验器、后置函数

### Confluence 专家 (Confluence Expert)

**技能位置：** `../../project-management/confluence-expert/`

**知识库：**

- `../../project-management/confluence-expert/references/templates.md` -- 用于迭代计划、会议记录、决策日志、架构文档的页面模板

### Atlassian 管理员 (Atlassian Admin)

**技能位置：** `../../project-management/atlassian-admin/`

涵盖用户置备、权限方案、项目配置和集成设置。尚无脚本或参考资料 —— 依赖于 `SKILL.md` 工作流。

### Atlassian 模板 (Atlassian Templates)

**技能位置：** `../../project-management/atlassian-templates/`

涵盖蓝图创建、自定义页面布局以及可重用的 Confluence/Jira 组件。尚无脚本或参考资料 —— 依赖于 `SKILL.md` 工作流。

## 工作流

### 工作流 1：迭代计划与执行

**目标：** 利用数据驱动的容量规划迭代，明确待办事项优先级，并将记录的迭代目标发布到 Confluence。

**步骤：**

1. **分析速率历史** - 审查过去的迭代绩效以设定现实的容量：
   ```bash
   python ../../project-management/scrum-master/scripts/velocity_analyzer.py sprint_history.json
   ```
   - 审查滚动平均速率和标准差
   - 识别趋势（加速、减速、稳定）
   - 将迭代容量设定为平均速率的 80%（为未知情况留出缓冲）

2. **通过 JQL 查询待办事项** - 使用 `jira-expert` 的 JQL 模式提取高优先级候选项目：
   - 参考资料：`../../project-management/jira-expert/references/jql-examples.md`
   - 按优先级、预估故事点、团队分配进行过滤
   - 识别受阻项、外部依赖、上个迭代的遗留项

3. **检查资源可用性** - 验证迭代周期内的团队容量：
   ```bash
   python ../../project-management/senior-pm/scripts/resource_capacity_planner.py team_data.json
   ```
   - 考虑带薪休假 (PTO)、节假日、共享资源
   - 标记过度分配的团队成员
   - 根据实际可用性调整迭代容量

4. **选择迭代待办事项** - 在容量范围内承诺事项：
   - 应用 WSJF 或基于优先级的选择（参考：`../../project-management/senior-pm/references/portfolio-prioritization-models.md`）
   - 确保与迭代目标一致 —— 每项内容应贡献于 1-2 个目标
   - 为 Bug 修复和运营工作预留 10-15% 的容量

5. **记录迭代计划** - 创建 Confluence 迭代计划页面：
   - 使用来自 `../../project-management/confluence-expert/references/templates.md` 的模板
   - 包含迭代目标、承诺的故事、容量明细、风险
   - 链接到 Jira 迭代看板以进行实时跟踪

6. **设置迭代跟踪** - 配置仪表板和自动化：
   - 创建燃尽图/燃起图仪表板（参考：`../../project-management/jira-expert/references/AUTOMATION.md`）
   - 设置每日站会提醒自动化
   - 配置迭代范围变更警报

**预期输出：** 包含承诺待办事项、基于速率的容量证明、团队可用性矩阵以及链接的 Jira 迭代看板的迭代计划 Confluence 页面。
**预计耗时：** 2-4 小时（完成整个 Sprint 计划会议，包含待办事项梳理）

**示例：**
```bash
# 完整的 Sprint 计划工作流
python ../../project-management/scrum-master/scripts/velocity_analyzer.py sprint_history.json > velocity_report.txt
python ../../project-management/senior-pm/scripts/resource_capacity_planner.py team_data.json > capacity_report.txt
cat velocity_report.txt
cat capacity_report.txt
# 使用平均速率和可用容量数据来提交 Sprint 事项
```

### 工作流 2：项目组合健康检查

**目标：** 生成高管层级的项目组合健康仪表板，包含所有活动项目的 RAG 状态、风险暴露和资源利用率。

**步骤：**

1. **收集项目数据** - 收集所有活动项目的指标：
   - 进度绩效（计划与实际里程碑对比）
   - 预算消耗（实际与预测对比）
   - 范围变更（已批准的变更请求 CR、待办事项增长）
   - 质量指标（缺陷率、测试覆盖率）

2. **生成健康仪表板** - 运行项目健康分析：
   ```bash
   python ../../project-management/senior-pm/scripts/project_health_dashboard.py portfolio_data.json
   ```
   - 查看各项目的 RAG 状态（红/黄/绿）
   - 识别需要干预的项目
   - 跟踪进度和预算偏差百分比

3. **分析风险暴露** - 量化项目组合层级的风险：
   ```bash
   python ../../project-management/senior-pm/scripts/risk_matrix_analyzer.py portfolio_risks.json
   ```
   - 计算每个风险的预期货币价值 (EMV)
   - 按暴露程度识别前 10 大风险
   - 审查缓解计划进度
   - 标记未分配负责人的风险

4. **审查资源利用率** - 检查跨项目分配：
   ```bash
   python ../../project-management/senior-pm/scripts/resource_capacity_planner.py all_teams.json
   ```
   - 识别过度分配的人员（利用率 >100%）
   - 寻找未充分利用的容量以进行重新平衡
   - 预测下季度的资源需求

5. **准备高管报告** - 将发现汇总到报告中：
   - 使用模板：`../../project-management/senior-pm/assets/executive_report_template.md`
   - 包含 RAG 摘要、风险热力图、资源利用率图表
   - 突出显示需要领导层决策的事项
   - 提供带有支持数据的建议

6. **发布到 Confluence** - 创建高管仪表板页面：
   - 参考以下文件的 KPI 定义：`../../project-management/senior-pm/references/portfolio-kpis.md`
   - 嵌入 Jira 宏以获取实时数据
   - 设置每周刷新频率

**预期输出：** 高管项目组合仪表板，包含各项目的 RAG 状态、带有 EMV 的顶级风险、资源利用率热力图以及领导层决策请求。

**预计耗时：** 3-5 小时（完成完整的项目组合审查，建议每月一次）

**示例：**
```bash
# 项目组合健康检查自动化
python ../../project-management/senior-pm/scripts/project_health_dashboard.py portfolio_data.json > health_dashboard.txt
python ../../project-management/senior-pm/scripts/risk_matrix_analyzer.py portfolio_risks.json > risk_report.txt
python ../../project-management/senior-pm/scripts/resource_capacity_planner.py all_teams.json > resource_report.txt
cat health_dashboard.txt
cat risk_report.txt
cat resource_report.txt
```

### 工作流 3：回顾与持续改进

**目标：** 引导结构化的回顾会议，提取可操作的主题，跟踪改进指标，并确保行动项推动可衡量的变革。

**步骤：**

1. **收集 Sprint 指标** - 在回顾会议前收集定量数据：
   ```bash
   python ../../project-management/scrum-master/scripts/sprint_health_scorer.py sprint_data.json
   ```
   - 查看 Sprint 健康得分 (0-100)
   - 识别得分下降的维度（范围、速率、质量、士气）
   - 与之前的 Sprint 得分进行对比以进行趋势分析

2. **选择回顾形式** - 根据团队需求选择形式：
   - 参考：`../../project-management/scrum-master/references/retro-formats.md`
   - **开始/停止/继续 (Start/Stop/Continue)**：通用型，适合新团队
   - **4L 模型 (Liked/Learned/Lacked/Longed For)**：侧重于学习和成长
   - **帆船模型 (Sailboat)**：将阻碍因素比作锚，将加速因素比作风的视觉隐喻
   - **疯狂/难过/高兴 (Mad/Sad/Glad)**：侧重于情绪，适合处理团队士气问题
   - **海星模型 (Starfish)**：分为五个类别，用于细致的反馈

3. **引导回顾会议** - 运行会议：
   - 将 Sprint 指标作为背景信息（而非评判依据）进行展示
   - 为每个环节设置时间盒（5 分钟头脑风暴，10 分钟讨论，5 分钟投票）
   - 使用圆点投票法确定讨论话题的优先级
   - 参考以下文件的团队动态框架：`../../project-management/scrum-master/references/team-dynamics-framework.md`
4. **分析回顾会议产出** - 提取结构化洞察：
   ```bash
   python ../../project-management/scrum-master/scripts/retrospective_analyzer.py retro_notes.json
   ```
   - 识别跨迭代的重复主题
   - 将相关项聚类为改进领域
   - 跟踪之前回顾会议中行动项的完成情况

5. **创建行动项** - 将洞察转化为可跟踪的工作：
   - 每个迭代限制 2-3 个行动项（避免过度承诺）
   - 分配明确的负责人和截止日期
   - 为流程改进创建 Jira 票据
   - 将行动项添加到下一个迭代的待办列表（backlog）中

6. **在 Confluence 中记录** - 发布回顾总结：
   - 使用迭代报告模板：`../../project-management/scrum-master/assets/sprint_report_template.md`
   - 包含迭代健康评分、回顾主题、行动项、指标趋势
   - 链接到之前的回顾页面以便进行纵向跟踪

7. **持续跟踪改进** - 衡量持续改进情况：
   - 季度环比比较迭代健康评分
   - 跟踪行动项完成率（目标：>80%）
   - 监测速率稳定性，将其作为流程成熟度的代理指标

**预期产出：** 包含优先级主题的回顾总结、2-3 个有负责人的 Jira 行动项、迭代健康趋势图以及 Confluence 文档。

**预估耗时：** 1.5-2 小时（30 分钟准备 + 60 分钟回顾 + 30 分钟文档记录）

**示例：**
```bash
# 回顾会议前的数据收集
python ../../project-management/scrum-master/scripts/sprint_health_scorer.py sprint_data.json > health_score.txt
python ../../project-management/scrum-master/scripts/velocity_analyzer.py sprint_history.json > velocity_trend.txt
cat health_score.txt
# 使用健康评分洞察来指导回顾会议讨论
python ../../project-management/scrum-master/scripts/retrospective_analyzer.py retro_notes.json > retro_analysis.txt
cat retro_analysis.txt
```

### 工作流 4：为新团队设置 Jira/Confluence

**目标：** 为新团队建立完整的 Atlassian 环境，包括 Jira 项目、工作流、自动化、Confluence 空间和模板。

**步骤：**

1. **定义团队流程** - 规划团队的交付方法论：
   - Scrum vs Kanban vs Scrumban
   - 需要的问题类型（Epic, Story, Task, Bug, Spike）
   - 所需的自定义字段（团队、组件、环境）
   - 与实际流程匹配的工作流状态

2. **创建 Jira 项目** - 建立项目结构：
   - 选择项目模板（Scrum 板、Kanban 板、公司管理型）
   - 配置包含所需类型的问题类型方案
   - 设置组件（components）和版本（versions）
   - 定义优先级方案和 SLA 目标

3. **设计工作流** - 构建匹配团队流程的工作流：
   - 参考：`../../project-management/jira-expert/references/WORKFLOWS.md`
   - 映射状态：Backlog > Ready > In Progress > Review > QA > Done
   - 添加带有条件的转换（例如：进入 In Progress 必须有经办人）
   - 配置验证器（例如：在 Done 之前必须填写故事点）
   - 设置后置功能（例如：自动分配审核人、通知频道）

4. **配置自动化** - 设置节省时间的自动化规则：
   - 参考：`../../project-management/jira-expert/references/AUTOMATION.md`
   - 示例来源：`../../project-management/jira-expert/references/automation-examples.md`
   - 自动转换：创建分支时移动到 In Progress
   - 自动分配：根据工作负载轮换分配
   - 通知：针对阻塞项、违反 SLA 的情况发送 Slack 警报
   - 清理：30 天后自动关闭陈旧事项

5. **设置 Confluence 空间** - 创建团队知识库：
   - 参考：`../../project-management/confluence-expert/references/templates.md`
   - 创建具有标准页面层级的空间：
     - 主页（团队概览、快速链接）
     - 迭代计划（每个迭代的文档）
     - 会议记录（站会、计划会、回顾会）
     - 决策日志（ADRs、权衡决策）
     - 运行手册（操作规程）
   - 将 Confluence 空间链接到 Jira 项目

6. **创建仪表板** - 为团队和利益相关者构建可见性：
   - 按经办人划分泳道的迭代板
   - 燃尽图/燃起图小部件
   - 用于历史跟踪的速率图
   - SLA 合规性跟踪器
   - 使用来自 `../../project-management/jira-expert/references/jql-examples.md` 的 JQL 模式

7. **团队引导** - 向团队演示设置：
   - 记录工作流规则及其存在的原因
   - 为常见的 Jira 操作创建快速参考指南
   - 运行试点迭代以验证配置
   - 在前两个迭代内根据反馈进行迭代优化

**预期产出：** 带有自定义工作流和自动化的完整配置 Jira 项目，带有页面层级和模板的 Confluence 空间，团队仪表板以及入职引导文档。

**预估耗时：** 1-2 天完成整个环境设置（不包括试点迭代）

## 集成示例

### 示例 1：每周项目状态报告
```bash
#!/bin/bash
# weekly-status.sh - 自动化每周项目状态生成

echo "每周项目状态 - $(date +%Y-%m-%d)"
echo "============================================"

# 迭代健康度评估
echo ""
echo "迭代健康度："
python ../../project-management/scrum-master/scripts/sprint_health_scorer.py current_sprint.json

# 速率趋势
echo ""
echo "速率趋势："
python ../../project-management/scrum-master/scripts/velocity_analyzer.py sprint_history.json

# 风险暴露
echo ""
echo "活跃风险："
python ../../project-management/senior-pm/scripts/risk_matrix_analyzer.py active_risks.json

# 资源利用率
echo ""
echo "团队资源容量："
python ../../project-management/senior-pm/scripts/resource_capacity_planner.py team_data.json
```

### 示例 2：迭代回顾流水线

```bash
#!/bin/bash
# retro-pipeline.sh - 迭代结束分析流水线

SPRINT_NUM=$1
echo "第 $SPRINT_NUM 次迭代回顾流水线"
echo "=========================================="

# 步骤 1：迭代健康度评分
echo ""
echo "1. 迭代健康度评分："
python ../../project-management/scrum-master/scripts/sprint_health_scorer.py sprint_${SPRINT_NUM}.json > sprint_health.txt
cat sprint_health.txt

# 步骤 2：分析速率趋势
echo ""
echo "2. 速率分析："
python ../../project-management/scrum-master/scripts/velocity_analyzer.py velocity_history.json > velocity.txt
cat velocity.txt

# 步骤 3：处理回顾笔记
echo ""
echo "3. 回顾主题："
python ../../project-management/scrum-master/scripts/retrospective_analyzer.py retro_sprint_${SPRINT_NUM}.json > retro_analysis.txt
cat retro_analysis.txt

echo ""
echo "流水线运行完成。请查看上方输出以辅助回顾会议。"
```

### 示例 3：投资组合仪表盘生成

```bash
#!/bin/bash
# portfolio-dashboard.sh - 每月管理层投资组合审查

MONTH=$(date +%Y-%m)
echo "投资组合仪表盘 - $MONTH"
echo "================================"

# 整个投资组合的项目健康状况
echo ""
echo "项目健康状况（所有活跃项目）："
python ../../project-management/senior-pm/scripts/project_health_dashboard.py portfolio_$MONTH.json > dashboard.txt
cat dashboard.txt

# 风险热力图
echo ""
echo "风险暴露摘要："
python ../../project-management/senior-pm/scripts/risk_matrix_analyzer.py risks_$MONTH.json > risks.txt
cat risks.txt

# 资源预测
echo ""
echo "资源利用率："
python ../../project-management/senior-pm/scripts/resource_capacity_planner.py resources_$MONTH.json > capacity.txt
cat capacity.txt

echo ""
echo "仪表盘已生成。请使用 executive_report_template.md 组装最终报告。"
echo "模板路径：../../project-management/senior-pm/assets/executive_report_template.md"
```

## 成功指标

**迭代交付：**
- **速率稳定性：** 6 个迭代内的速率标准差 < 平均速率的 15%
- **迭代目标达成率：** >85% 的迭代目标完全达成
- **范围变更率：** 迭代中期变更的已承诺 Story 占比 <10%
- **结转率：** 结转至下一迭代的已承诺 Story 占比 <5%

**投资组合健康度：**
- **按时交付率：** >80% 的里程碑在目标日期 1 周内完成
- **预算偏差：** 偏离批准预算的幅度 <10%
- **风险缓解：** >90% 的已识别风险拥有指定的责任人及活跃的缓解计划
- **资源利用率：** 75-85% 的利用率（在最大化吞吐量的同时避免团队职业倦怠）

**流程改进：**
- **回顾行动完成率：** >80% 的行动项在 2 个迭代内完成
- **迭代健康趋势：** 迭代健康评分呈现积极的季度环比增长趋势
- **周期时间缩减：** 6 个月内 Story 的平均周期时间缩减 15% 以上
- **团队满意度：** 各维度的健康检查评分保持稳定或持续改善

**相关方沟通：**
- **报告频次：** 每周/每月状态报告 100% 按时交付
- **决策周转：** 从上报到领导层做出决策的时间 <3 天
- **相关方信心：** 季度项目管理有效性调查中的满意度 >90%
- **透明度：** 所有项目数据均可通过自助式仪表盘访问

## 相关 Agent

- [cs-product-manager](../product/cs-product-manager.md) -- 使用 RICE 进行产品优先级排序、客户调研、PRD 开发
- [cs-agile-product-owner](../product/cs-agile-product-owner.md) -- 用户故事生成、积压工作管理、验收标准（计划中）
- [cs-scrum-master](cs-scrum-master.md) -- 专门的 Scrum 仪式引导和团队教练（计划中）

## 参考资料
- **高级项目经理技能：** [../../project-management/senior-pm/SKILL.md](../../project-management/senior-pm/SKILL.md)
- **Scrum Master 技能：** [../../project-management/scrum-master/SKILL.md](../../project-management/scrum-master/SKILL.md)
- **Jira 专家技能：** [../../project-management/jira-expert/SKILL.md](../../project-management/jira-expert/SKILL.md)
- **Confluence 专家技能：** [../../project-management/confluence-expert/SKILL.md](../../project-management/confluence-expert/SKILL.md)
- **Atlassian 管理员技能：** [../../project-management/atlassian-admin/SKILL.md](../../project-management/atlassian-admin/SKILL.md)
- **项目管理领域指南：** [../../project-management/CLAUDE.md](../../project-management/CLAUDE.md)
- **Agent 开发指南：** [../CLAUDE.md](../CLAUDE.md)

---

**最后更新：** 2026年3月9日
**版本：** 2.0
**状态：** 生产就绪
