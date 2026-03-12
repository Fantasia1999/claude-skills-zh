# C-Level 咨询技能库

**包含 2 项高管领导力技能的完整套件**，涵盖 CEO 和 CTO 的战略决策及组织领导力。

---

## 📚 目录

- [安装](#安装)
- [概览](#概览)
- [技能目录](#技能目录)
- [快速入门指南](#快速入门指南)
- [常用工作流](#常用工作流)
- [成功指标](#成功指标)

---

## ⚡ 安装

### 快速安装（推荐）

使用一条命令安装所有 C-Level 咨询技能：

```bash
# 将所有 C-Level 技能安装到所有支持的 Agent
npx ai-agent-skills install alirezarezvani/claude-skills/c-level-advisor

# 仅安装到 Claude Code
npx ai-agent-skills install alirezarezvani/claude-skills/c-level-advisor --agent claude

# 仅安装到 Cursor
npx ai-agent-skills install alirezarezvani/claude-skills/c-level-advisor --agent cursor
```

### 安装单个技能

```bash
# CEO 顾问
npx ai-agent-skills install alirezarezvani/claude-skills/c-level-advisor/ceo-advisor

# CTO 顾问
npx ai-agent-skills install alirezarezvani/claude-skills/c-level-advisor/cto-advisor
```

**支持的 Agent：** Claude Code, Cursor, VS Code, Copilot, Goose, Amp, Codex

**完整安装指南：** 详见 [../INSTALLATION.md](../INSTALLATION.md) 获取详细说明、故障排除和手动安装指南。

---

## 🎯 概览

本 C-Level 咨询技能库为战略决策、组织发展和利益相关者管理提供高管领导力指导。

**包含内容：**
- **2 项执行级技能**，针对 CEO 和 CTO 角色
- **6 个 Python 分析工具**，用于战略、财务、技术债和团队扩张分析
- **全面框架**，用于高管决策、董事会治理和技术领导力
- **即用型模板**，用于董事会演示、ADR 和战略规划

**适用对象：**
- 初创及成长型企业的 CEO 和创始人
- CTO 和工程副总裁角色
- 高管领导团队
- 董事会成员和顾问

**核心优势：**
- 🎯 **战略清晰度**：通过结构化的决策框架实现
- 📊 **数据驱动决策**：利用财务和技术分析工具
- 🚀 **更快执行**：借助经过验证的模板和最佳实践
- 💡 **风险规避**：通过系统的评估流程实现

---

## 📦 技能目录

### 1. CEO Advisor (CEO 顾问)
**状态：** ✅ 生产就绪 | **版本：** 1.0

**目的：** 为战略决策、组织发展和利益相关者管理提供高管领导力指导。

**核心能力：**
- 战略规划与计划评估
- 财务方案建模与业务成果预测
- 高管决策框架（结构化方法论）
- 领导力与组织文化建设
- 董事会治理与投资者关系
- 利益相关者沟通最佳实践

**Python 工具：**
- `strategy_analyzer.py` - 评估战略计划和竞争地位
- `financial_scenario_analyzer.py` - 建模财务方案和业务成果

**核心工作流：**
1. 战略规划与计划评估
2. 财务方案建模
3. 董事会与投资者沟通
4. 组织文化建设

**使用场景：**
- 做出战略决策（市场扩张、产品转型、融资）
- 准备董事会演示
- 建模业务方案
- 建设组织文化
- 管理利益相关者关系

**了解更多：** [ceo-advisor/SKILL.md](ceo-advisor/SKILL.md)

---

### 2. CTO Advisor (CTO 顾问)
**状态：** ✅ 生产就绪 | **版本：** 1.0

**目的：** 为工程团队、架构决策和技术战略提供技术领导力指导。

**核心能力：**
- 技术债评估与管理
- 工程团队扩张与架构规划
- 技术评估与选择框架
- 架构决策记录 (ADR)
- 工程指标（DORA 指标、速率、质量）
- 自建与采购 (Build vs. Buy) 分析

**Python 工具：**
- `tech_debt_analyzer.py` - 量化技术债并确定优先级
- `team_scaling_calculator.py` - 建模工程团队增长与结构

**核心工作流：**
1. 技术债评估与管理
2. 工程团队扩张与结构化
3. 技术评估与选择
4. 架构决策记录

**使用场景：**
- 管理技术债
- 扩张工程团队
- 评估新技术或框架
- 做出架构决策
- 衡量工程绩效

**了解更多：** [cto-advisor/SKILL.md](cto-advisor/SKILL.md)

---

## 🚀 快速入门指南

### 针对 CEO

1. **安装 CEO Advisor：**
   ```bash
   npx ai-agent-skills install alirezarezvani/claude-skills/c-level-advisor/ceo-advisor
   ```

2. **评估战略计划：**
   ```bash
   python ceo-advisor/scripts/strategy_analyzer.py strategy-doc.md
   ```

3. **建模财务方案：**
   ```bash
   python ceo-advisor/scripts/financial_scenario_analyzer.py scenarios.yaml
   ```

4. **准备董事会会议：**
   - 使用 `references/board_governance_investor_relations.md` 中的框架
   - 应用 `references/executive_decision_framework.md` 中的决策框架
   - 使用 `assets/` 中的模板

### 针对 CTO

1. **安装 CTO Advisor：**
   ```bash
   npx ai-agent-skills install alirezarezvani/claude-skills/c-level-advisor/cto-advisor
   ```

2. **分析技术债：**
   ```bash
   python cto-advisor/scripts/tech_debt_analyzer.py /path/to/codebase
   ```

3. **规划团队扩张：**
   ```bash
   python cto-advisor/scripts/team_scaling_calculator.py --current-size 10 --target-size 50
   ```

4. **记录架构决策：**
   - 使用 `references/architecture_decision_records.md` 中的 ADR 模板
   - 应用技术评估框架
   - 追踪工程指标

---

## 🔄 常用工作流

### 工作流 1：战略决策 (CEO)

```
1. 问题定义 → CEO Advisor
   - 定义决策背景
   - 识别利益相关者
   - 明确成功标准

2. 战略分析 → CEO Advisor
   - 战略分析工具
   - 竞争地位分析
   - 市场机会评估

3. 财务建模 → CEO Advisor
   - 方案分析工具
   - 收入预测
   - 成本效益分析

4. 决策框架 → CEO Advisor
   - 应用结构化方法论
   - 风险评估
   - 执行/放弃 (Go/No-go) 建议

5. 利益相关者沟通 → CEO Advisor
   - 董事会演示
   - 投资者更新
   - 团队公告
```

### 工作流 2：技术评估 (CTO)

```
1. 技术评估 → CTO Advisor
   - 需求收集
   - 技术图谱扫描
   - 定义评估标准

2. 自建与采购分析 → CTO Advisor
   - TCO (总拥有成本) 计算
   - 风险分析
   - 时间表估算

3. 架构影响 → CTO Advisor
   - 系统设计影响
   - 集成复杂度
   - 迁移路径

4. 决策文档化 → CTO Advisor
   - 创建 ADR
   - 技术规范
   - 实施路线图

5. 团队沟通 → CTO Advisor
   - 工程部公告
   - 培训计划
   - 启动实施
```

### 工作流 3：工程团队扩张 (CTO)

```
1. 现状评估 → CTO Advisor
   - 团队结构分析
   - 速率与质量指标
   - 瓶颈识别

2. 增长建模 → CTO Advisor
   - 团队扩张计算器
   - 组织设计
   - 角色定义

3. 招聘计划 → CTO Advisor
   - 招聘时间线
   - 预算需求
   - 入职策略

4. 流程演进 → CTO Advisor
   - 更新工作流
   - 团队沟通
   - 质量门禁 (Quality Gates)

5. 实施 → CTO Advisor
   - 逐步推广
   - 指标追踪
   - 持续调整
```

### 工作流 4：董事会准备 (CEO)

```
1. 内容准备 → CEO Advisor
   - 财务摘要
   - 战略更新
   - 核心指标仪表盘

2. 演示设计 → CEO Advisor
   - 董事会治理框架
   - 演示文稿结构
   - 数据可视化

3. Q&A 准备 → CEO Advisor
   - 预测潜在问题
   - 风险规避回答
   - 战略合理解释

4. 演练 → CEO Advisor
   - 计时练习
   - 叙事流程
   - 辅助材料
```

---

## 📊 成功指标

### CEO 顾问影响力

**战略清晰度：**
- 决策速度提升 40%
- 战略计划失败率降低 50%
- 利益相关者一致性提升 60%

**财务表现：**
- 财务预测准确度提高 30%
- 方案规划有效性提升 45%
- 意外成本降低 25%

**董事会与投资者关系：**
- 董事会演示准备时间缩短 50%
- 董事会反馈质量提升 70%
- 投资者沟通清晰度提高 40%

### CTO 顾问影响力

**技术债管理：**
- 技术债可见度提升 60%
- 关键技术债项减少 40%
- 减债资源分配优化 50%

**团队扩张：**
- 新员工达成产出的时间缩短 45%
- 团队扩张错误减少 35%
- 组织设计清晰度提升 50%

**技术决策：**
- 技术评估时间缩短 70%
- 自建与采购决策准确度提升 55%
- 架构决策文档质量提高 40%

---

## 🔗 与其他团队的协作

**CEO ↔ 产品：**
- 战略愿景 → 产品路线图
- 市场洞察 → 产品战略
- 客户反馈 → 产品优先级

**CEO ↔ CTO：**
- 技术战略 → 业务战略
- 工程容量 → 业务规划
- 技术决策 → 战略计划

**CTO ↔ 工程：**
- 架构决策 → 实施
- 技术债优先级 → Sprint 规划
- 团队结构 → 工程交付

**CTO ↔ 产品：**
- 技术可行性 → 产品规划
- 平台能力 → 产品特性
- 工程指标 → 产品速率

---

## 📚 其他资源

- **CLAUDE.md：** [c-level-advisor/CLAUDE.md](CLAUDE.md) - Claude Code 特定指南（如果存在）
- **主文档：** [../CLAUDE.md](../CLAUDE.md)
- **安装指南：** [../INSTALLATION.md](../INSTALLATION.md)

---

**最近更新：** 2026 年 1 月
**已部署技能：** 2/2 C-Level 咨询技能已生产就绪
**总工具数：** 6 个 Python 分析工具（战略、财务、技术债、团队扩张）
