---
name: "scrum-master"
description: "高级 Scrum Master 技能，用于数据驱动的敏捷团队分析和教练。当用户询问关于冲刺规划（sprint planning）、速率跟踪（velocity tracking）、回顾会议（retrospectives）、站会引导（standup facilitation）、积压工作梳理（backlog grooming）、故事点（story points）、燃尽图（burndown charts）、阻碍解决（blocker resolution）或敏捷团队健康状况时使用。运行 Python 脚本分析从 Jira 或类似工具导出的冲刺 JSON 数据：velocity_analyzer.py 用于蒙特卡洛冲刺预测，sprint_health_scorer.py 用于多维度健康评分，retrospective_analyzer.py 用于行动项和主题跟踪。为高效的 Scrum 团队提供置信区间预测、健康等级报告和改进速率趋势。"
license: MIT
metadata:
  version: 2.0.0
  author: Alireza Rezvani
  category: project-management
  domain: agile-development
  updated: 2026-02-15
  python-tools: velocity_analyzer.py, sprint_health_scorer.py, retrospective_analyzer.py
  tech-stack: scrum, agile-coaching, team-dynamics, data-analysis
---

# Scrum Master 专家

结合了冲刺分析、概率预测和团队发展教练的数据驱动型 Scrum Master 技能。其核心价值在于三个 Python 分析脚本及其工作流 —— 请参阅 `references/` 和 `assets/` 了解更深入的框架细节。

---

## 目录

- [分析工具与用法](#分析工具与用法)
- [输入要求](#输入要求)
- [冲刺执行工作流](#冲刺执行工作流)
- [团队发展工作流](#团队发展工作流)
- [关键指标与目标](#关键指标与目标)
- [局限性](#局限性)

---

## 分析工具与用法

### 1. 速率分析器 (`scripts/velocity_analyzer.py`)

针对冲刺历史运行滚动平均、线性回归趋势检测和蒙特卡洛模拟。

```bash
# 文本报告
python velocity_analyzer.py sprint_data.json --format text

# 用于下游处理的 JSON 输出
python velocity_analyzer.py sprint_data.json --format json > analysis.json
```

**输出**：速率趋势（改善/稳定/下降）、变异系数、在 50 / 70 / 85 / 95% 置信区间下的 6 个冲刺蒙特卡洛预测、带有根因建议的异常标记。

**验证**：如果输入中少于 3 个冲刺，则停止并提示用户：*"速率分析需要至少 3 个冲刺的数据。请提供更多的冲刺数据。"* 建议提供 6 个以上冲刺以获得具有统计学意义的蒙特卡洛结果。

---

### 2. 冲刺健康评分器 (`scripts/sprint_health_scorer.py`)

在 6 个加权维度上对团队健康状况进行评分，生成 0–100 的总分等级。

| 维度 | 权重 | 目标 |
|---|---|---|
| 承诺可靠性 | 25% | >85% 冲刺目标达成 |
| 范围稳定性 | 20% | <15% 冲刺中期变更 |
| 阻碍解决 | 15% | 平均 <3 天 |
| 仪式参与度 | 15% | >90% 参与率 |
| 故事完成分布 | 15% | 完全完成的故事占比高 |
| 速率可预测性 | 10% | 变异系数 (CV) <20% |

```bash
python sprint_health_scorer.py sprint_data.json --format text
```

**输出**：总体健康得分和等级、各维度得分及建议、冲刺趋势、干预优先级矩阵。

**验证**：需要 2 个以上包含仪式和故事完成数据的冲刺。如果数据缺失，报告哪些维度无法评分并要求用户补充。

---

### 3. 回顾分析器 (`scripts/retrospective_analyzer.py`)

跟踪行动项完成情况、循环出现的主题、情绪趋势以及团队成熟度进展。

```bash
python retrospective_analyzer.py sprint_data.json --format text
```

**输出**：按优先级/负责人统计的行动项完成率、循环主题持久性得分、团队成熟度水平（形成期/震荡期/规范期/执行期）、改进速率趋势。

**验证**：需要 3 个以上带有行动项跟踪的回顾会议。如果数量较少，注明局限性并仅提供部分主题分析。

---

## 输入要求

所有脚本都接受遵循 `assets/sample_sprint_data.json` 中模式的 JSON 数据：

```json
{
  "team_info": { "name": "string", "size": "number", "scrum_master": "string" },
  "sprints": [
    {
      "sprint_number": "number",
      "planned_points": "number",
      "completed_points": "number",
      "stories": [...],
      "blockers": [...],
      "ceremonies": {...}
    }
  ],
  "retrospectives": [
    {
      "sprint_number": "number",
      "went_well": ["string"],
      "to_improve": ["string"],
      "action_items": [...]
    }
  ]
}
```

Jira 和类似工具可以导出冲刺数据；在运行脚本之前，将导出的字段映射到此模式。有关完整的 6 冲刺示例请参见 `assets/sample_sprint_data.json`，对应的预期结果请参见 `assets/expected_output.json`（平均速率 20.2 分，CV 12.7%，健康得分 78.3/100，行动项完成率 46.7%）。

---

## 冲刺执行工作流

### 冲刺规划

1. 运行速率分析：`python velocity_analyzer.py sprint_data.json --format text`
2. 使用 70% 置信区间作为冲刺积压工作的推荐承诺上限。
3. 审查健康评分器的“承诺可靠性”和“范围稳定性”得分，以校准与产品负责人（Product Owner）的协商。
4. 如果蒙特卡洛输出显示高波动性（CV >20%），应向利益相关者展示范围估算，而非单一数值预测。
5. 记录容量假设（请假、依赖关系），以便在回顾会议中对比。

### 每日站会

1. 跟踪参与度和寻求帮助的模式 —— 在冲刺结束时将仪式数据输入 `sprint_health_scorer.py`。
2. 记录每个阻碍及其开启日期；解决时间将反馈到“阻碍解决”维度。
3. 如果阻碍在 2 天后仍未解决，应主动升级并在冲刺数据中注明。

### 冲刺评审
1. 在演示的同时展示速率趋势和健康分，为利益相关者提供交付背景。
2. 记录评审期间提出的范围变更请求；将其作为范围变更事件记录在 sprint 数据中，用于下一个评分周期。

### Sprint Retrospective (Sprint 回顾)

1. 在会议开始前运行全部三个脚本：
   ```bash
   python sprint_health_scorer.py sprint_data.json --format text > health.txt
   python retrospective_analyzer.py sprint_data.json --format text > retro.txt
   ```
2. 以健康分和被重点标记的维度开场，以集中讨论。
3. 利用回顾分析器的行动项完成率来确定团队实际上可以吸收多少个新行动项（目标：如果完成率 <60%，则 ≤3 个）。
4. 在会议结束前，为每个行动项分配负责人和可衡量的成功标准值。
5. 将新的行动项记录在 `sprint_data.json` 中，以便在下一个周期进行跟踪。

---

## Team Development Workflow (团队发展工作流)

### Assessment (评估)

```bash
python sprint_health_scorer.py team_data.json > health_assessment.txt
python retrospective_analyzer.py team_data.json > retro_insights.txt
```

- 将回顾分析器的成熟度输出映射到相应的开发阶段。
- 辅以匿名心理安全感脉搏调查（Edmondson 7 分量表）和个人 1:1 观察。
- 如果成熟度输出为 `forming`（形成期）或 `storming`（震荡期），在进行流程优化之前，优先考虑安全性维护和冲突调解干预。

### Intervention (干预)

应用特定阶段的引导（详见 `references/team-dynamics-framework.md`）：

| 阶段 | 重点 |
|---|---|
| Forming (形成期) | 结构、流程教育、信任建立 |
| Storming (震荡期) | 冲突调解、心理安全感维护 |
| Norming (规范期) | 自主性培养、流程所有权转移 |
| Performing (成长期) | 引入挑战、创新支持 |

### Progress Measurement (进度衡量)

- **Sprint 节奏**：重新运行健康评分器；目标是每季度总分提高 ≥5 分。
- **每月**：心理安全感脉搏调查；目标 >4.0/5.0。
- **每季度**：通过回顾分析器进行全面的成熟度重新评估。
- 如果分数连续 2 个 sprint 停滞不前或退步，则升级干预策略（参见 `references/team-dynamics-framework.md`）。

---

## Key Metrics & Targets (关键指标与目标)

| 指标 | 目标 |
|---|---|
| 整体健康分 | >80/100 |
| 心理安全感指数 | >4.0/5.0 |
| 速率变异系数 (预测性) | <20% |
| 承诺可靠性 | >85% |
| 范围稳定性 | <15% sprint 中期变更 |
| 阻碍解决时间 | <3 天 |
| 仪式参与度 | >90% |
| 回顾行动项完成率 | >70% |

---

## Limitations (局限性)

- **样本量**：少于 6 个 sprint 会降低蒙特卡罗置信度；务必说明置信区间，而非点估计。
- **数据完整性**：缺失仪式或故事完成字段会抑制受影响的评分维度——请明确报告数据缺口。
- **上下文敏感性**：脚本建议必须结合 JSON 数据中未涵盖的组织和团队背景进行解读。
- **量化偏差**：指标不能取代定性观察；将评分与团队直接互动相结合。
- **团队规模**：技术针对 5–9 人的团队进行了优化；规模较大的群体可能需要调整。
- **外部因素**：跨团队依赖关系和组织约束未被单团队指标完全建模。

---

## Related Skills (相关技能)

- **Agile Product Owner** (`product-team/agile-product-owner/`) — 用户故事和待办事项为 sprint 计划提供输入
- **Senior PM** (`project-management/senior-pm/`) — 项目组合健康背景为 sprint 优先级提供参考

---

*有关深度框架参考，请参见 `references/velocity-forecasting-guide.md` 和 `references/team-dynamics-framework.md`。有关模板资产，请参见 `assets/sprint_report_template.md` 和 `assets/team_health_check_template.md`。*
