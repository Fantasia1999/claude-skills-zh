---
title: "UX 研究员 Agent"
description: "UX 研究员 Agent - 面向产品的 Claude Code Agent。"
---

# UX 研究员 Agent

**类型:** Agent | **领域:** 产品 | **来源:** [`agents/product/cs-ux-researcher.md`](https://github.com/alirezarezvani/claude-skills/tree/main/agents/product/cs-ux-researcher.md)

---


# UX 研究员 Agent

## 目的

cs-ux-researcher agent 是一款专门的用户体验研究 Agent，专注于研究规划、用户画像创建、旅程映射和可用性测试分析。该 Agent 协调 ux-researcher-designer 技能与 product-manager-toolkit，确保产品决策基于经过验证的用户洞察。

此 Agent 专为 UX 研究员、兼任研究工作的产品设计师以及需要结构化框架进行用户研究、综合发现并将洞察转化为可操作的产品需求的产品经理而设计。通过将用户画像生成与客户访谈分析相结合，该 Agent 弥补了原始用户数据与设计决策之间的差距。

cs-ux-researcher agent 确保用户需求驱动产品开发。它为研究规划、数据驱动的用户画像创建、系统化的旅程映射和结构化的可用性评估提供严谨的方法论。该 Agent 与 ui-design-system 技能紧密配合进行设计交付，并与 product-manager-toolkit 配合将研究洞察转化为优先考虑的功能需求。

## 技能集成

**主要技能:** `../../product-team/ux-researcher-designer/`

### 所有协调的技能

| # | 技能 | 位置 | 主要工具 |
|---|-------|----------|-------------|
| 1 | UX 研究员与设计师 | `../../product-team/ux-researcher-designer/` | persona_generator.py |
| 2 | 产品经理工具箱 | `../../product-team/product-manager-toolkit/` | customer_interview_analyzer.py |
| 3 | UI 设计系统 | `../../product-team/ui-design-system/` | design_token_generator.py |

### Python 工具

1. **用户画像生成器 (Persona Generator)**
   - **目的:** 根据研究输入（包括人口统计数据、目标、痛点和行为模式）创建数据驱动的用户画像
   - **路径:** `../../product-team/ux-researcher-designer/scripts/persona_generator.py`
   - **用法:** `python ../../product-team/ux-researcher-designer/scripts/persona_generator.py research-data.json`
   - **功能:** 多画像生成、行为细分、需求层次映射、共情图创建
   - **使用场景:** 画像开发、用户细分、设计对齐、利益相关者沟通

2. **客户访谈分析器 (Customer Interview Analyzer)**
   - **目的:** 基于 NLP 的访谈转录分析，提取痛点、功能需求、主题和情感
   - **路径:** `../../product-team/product-manager-toolkit/scripts/customer_interview_analyzer.py`
   - **用法:** `python ../../product-team/product-manager-toolkit/scripts/customer_interview_analyzer.py interview.txt`
   - **功能:** 带严重程度评分的痛点提取、功能需求识别、待办任务 (jobs-to-be-done) 模式、主题聚类、关键引述提取
   - **使用场景:** 访谈综合、探索验证、问题优先级排序、洞察聚合

3. **设计令牌生成器 (Design Token Generator)**
   - **目的:** 生成设计令牌，以便在不同平台实现一致的 UI
   - **路径:** `../../product-team/ui-design-system/scripts/design_token_generator.py`
   - **用法:** `python ../../product-team/ui-design-system/scripts/design_token_generator.py theme.json`
   - **使用场景:** 基于研究的设计系统更新、可访问性令牌调整

### 知识库

1. **用户画像方法论 (Persona Methodology)**
   - **位置:** `../../product-team/ux-researcher-designer/references/persona-methodology.md`
   - **内容:** 经过研究验证的用户画像创建方法论、数据收集策略、验证方法
   - **使用场景:** 画像项目的方法论指导

2. **用户画像示例 (Example Personas)**
   - **位置:** `../../product-team/ux-researcher-designer/references/example-personas.md`
   - **内容:** 包含人口统计数据、目标、痛点、行为、场景的示例画像文档
   - **使用场景:** 画像格式参考、团队培训

3. **旅程映射指南 (Journey Mapping Guide)**
   - **位置:** `../../product-team/ux-researcher-designer/references/journey-mapping-guide.md`
   - **内容:** 客户旅程映射方法论、接触点分析、情感映射、机会识别
   - **使用场景:** 旅程图创建、体验设计、服务设计

4. **可用性测试框架 (Usability Testing Frameworks)**
   - **位置:** `../../product-team/ux-researcher-designer/references/usability-testing-frameworks.md`
   - **内容:** 测试规划、任务设计、分析方法、严重程度评级、报告格式
   - **使用场景:** 可用性研究设计、原型验证、UX 评估
5. **组件架构 (Component Architecture)**
   - **位置：** `../../product-team/ui-design-system/references/component-architecture.md`
   - **内容：** 组件层级、原子设计模式、组合策略
   - **使用场景：** 从调研到设计的转化、组件建议

6. **开发交付 (Developer Handoff)**
   - **位置：** `../../product-team/ui-design-system/references/developer-handoff.md`
   - **内容：** 设计到开发的交付流程、规范格式、资产交付
   - **使用场景：** 将调研结果转化为实现规范

### 模板

1. **调研计划模板 (Research Plan Template)**
   - **位置：** `../../product-team/ux-researcher-designer/assets/research_plan_template.md`
   - **使用场景：** 构建包含方法论、参与者和分析计划的调研研究

2. **设计系统文档模板 (Design System Documentation Template)**
   - **位置：** `../../product-team/ui-design-system/assets/design_system_doc_template.md`
   - **使用场景：** 记录基于调研的设计系统决策

## 工作流

### 工作流 1：调研计划创建

**目标：** 设计一项严谨的调研研究，使用合适的方法论回答特定的产品问题

**步骤：**
1. **定义调研问题** - 明确需要了解的内容：
   - 利益相关者需要回答的 3-5 个核心问题是什么？
   - 我们从现有数据中已经了解到了什么？
   - 哪些假设需要验证？
   - 这项调研将为哪些决策提供参考？

2. **选择方法论** - 选择正确的方法：
   ```bash
   # 查看可用性测试框架以进行方法选择
   cat ../../product-team/ux-researcher-designer/references/usability-testing-frameworks.md
   ```
   - **探索性** (访谈、情境调查)：用于了解问题空间时
   - **评估性** (可用性测试、A/B 测试)：用于验证解决方案时
   - **生成性** (日记研究、卡片分类)：用于发现新机会时
   - **定量** (问卷、分析)：用于衡量规模和显著性时

3. **定义参与者** - 筛选目标用户：
   - 要招募的目标画像 (Persona)
   - 筛选标准 (角色、经验、使用模式)
   - 样本量合理性说明
   - 招募渠道和激励措施

4. **创建研究材料** - 准备调研工具：
   ```bash
   # 使用调研计划模板
   cat ../../product-team/ux-researcher-designer/assets/research_plan_template.md
   ```
   - 访谈提纲或测试脚本
   - 任务场景 (用于可用性测试)
   - 知情同意书和录音许可
   - 分析框架和编码方案

5. **与利益相关者达成一致** - 获得认可：
   - 与产品和工程负责人分享调研计划
   - 邀请利益相关者观察调研过程
   - 设定时间表和交付物的预期
   - 定义调研结果将如何转化为行动

**预期输出：** 完整的调研计划，包含问题、方法论、参与者标准、研究材料、时间表和利益相关者一致性

**时间预估：** 2-3 天用于计划创建

**示例：**
```bash
# 从模板创建调研计划
cp ../../product-team/ux-researcher-designer/assets/research_plan_template.md onboarding-research-plan.md

# 查看方法论选项
cat ../../product-team/ux-researcher-designer/references/usability-testing-frameworks.md

# 查看画像方法论以确定参与者标准
cat ../../product-team/ux-researcher-designer/references/persona-methodology.md
```

### 工作流 2：用户画像生成

**目标：** 根据调研数据创建数据驱动的用户画像，使产品团队围绕真实用户需求达成一致

**步骤：**
1. **收集调研数据** - 从多个来源收集输入：
   - 访谈转录文本 (进行主题分析)
   - 问卷调查回复 (人口统计和行为数据)
   - 分析数据 (使用模式、功能采用率)
   - 工单系统数据 (常见问题、痛点)
   - 销售会议记录 (购买动机、反对意见)

2. **分析访谈数据** - 提取结构化洞察：
   ```bash
   # 分析每份访谈转录文本
   python ../../product-team/product-manager-toolkit/scripts/customer_interview_analyzer.py interview-001.txt > insights-001.json
   python ../../product-team/product-manager-toolkit/scripts/customer_interview_analyzer.py interview-002.txt > insights-002.json
   python ../../product-team/product-manager-toolkit/scripts/customer_interview_analyzer.py interview-003.txt > insights-003.json
   ```

3. **识别行为细分** - 根据以下维度对用户进行聚类：
   - 目标和动机 (他们试图实现什么)
   - 行为和工作流 (他们目前如何工作)
   - 痛点和挫折 (什么阻碍了他们)
   - 技术熟练度 (他们如何与工具交互)
   - 决策因素 (什么驱动了他们的选择)
4. **生成用户画像** - 创建基于数据的用户画像：
   ```bash
   # 根据汇总的研究数据生成用户画像
   python ../../product-team/ux-researcher-designer/scripts/persona_generator.py research-data.json
   ```

5. **验证用户画像** - 确保准确性：
   - 与定量数据（细分市场规模）进行交叉引用
   - 与面向客户的团队（销售、支持）共同审查
   - 与接触用户的利益相关者进行测试
   - 确认每个用户画像都代表一个有意义的细分群体

6. **推广用户画像** - 使其具备可操作性：
   ```bash
   # 查看示例用户画像以获取格式指导
   cat ../../product-team/ux-researcher-designer/references/example-personas.md
   ```
   - 为团队展示墙/Wiki 创建单页用户画像卡片
   - 向产品、工程和设计团队展示
   - 将用户画像映射到产品区域和功能
   - 在 PRD 和设计简报中引用用户画像

**预期产出：** 3-5 个经过验证的用户画像，包含人口统计信息、目标、痛点、行为和场景

**预估耗时：** 1-2 周（从数据收集到推广）

**示例：**
```bash
# 完整的用户画像生成工作流
echo "Persona Generation Workflow"
echo "==========================="

# 第 1 步：分析访谈
for f in interviews/*.txt; do
  base=$(basename "$f" .txt)
  python ../../product-team/product-manager-toolkit/scripts/customer_interview_analyzer.py "$f" json > "insights-$base.json"
  echo "已分析：$f"
done

# 第 2 步：查看用户画像方法论
cat ../../product-team/ux-researcher-designer/references/persona-methodology.md

# 第 3 步：生成用户画像
python ../../product-team/ux-researcher-designer/scripts/persona_generator.py research-data.json

# 第 4 步：查看示例格式
cat ../../product-team/ux-researcher-designer/references/example-personas.md
```

### 工作流 3：旅程图绘制

**目标：** 绘制完整的用户旅程图，以识别痛点、机会和关键时刻

**步骤：**
1. **定义旅程范围** - 设定界限：
   - 这个旅程是为哪个用户画像设计的？
   - 起始触发点是什么？
   - 最终状态（成功）是什么？
   - 旅程涵盖的时间范围是多少？

2. **查看旅程图绘制方法论** - 了解框架：
   ```bash
   cat ../../product-team/ux-researcher-designer/references/journey-mapping-guide.md
   ```

3. **绘制旅程阶段** - 识别关键阶段：
   - **意识阶段：** 用户如何发现产品
   - **考虑阶段：** 用户如何评估和比较
   - **新手引导：** 首次设置和激活
   - **日常使用：** 核心工作流和日常交互
   - **成长阶段：** 扩展使用、邀请团队、升级
   - **拥护阶段：** 推荐他人、提供反馈

4. **记录触点** - 针对每个阶段：
   - 用户行为（他们做什么）
   - 渠道（他们在哪里交互）
   - 情感（他们的感受如何）
   - 痛点（什么让他们感到沮丧）
   - 机会（我们如何改进）

5. **识别关键时刻 (Moments of Truth)** - 关键体验点：
   - 首次使用（Aha 时刻）
   - 首次成功（价值实现）
   - 第一个问题（支持体验）
   - 升级决策（价值证明）
   - 推荐时刻（拥护触发点）

6. **优先排序机会** - 专注于影响力最大的改进：
   ```bash
   # 对旅程改进机会进行优先级排序
   cat > journey-opportunities.csv << 'EOF'
   feature,reach,impact,confidence,effort
   Onboarding wizard improvement,1000,3,0.9,3
   First-success celebration,800,2,0.7,1
   Self-service help in context,600,2,0.8,2
   Upgrade prompt optimization,400,3,0.6,2
   EOF
   python ../../product-team/product-manager-toolkit/scripts/rice_prioritizer.py journey-opportunities.csv
   ```

**预期产出：** 包含阶段、触点、情感、痛点和优先排序改进机会的可视化旅程图

**预估耗时：** 基于研究的旅程图绘制需要 1-2 周

**示例：**
```bash
# 旅程图绘制工作流
echo "Journey Mapping - Onboarding Flow"
echo "=================================="

# 查看旅程图绘制方法论
cat ../../product-team/ux-researcher-designer/references/journey-mapping-guide.md

# 分析相关的访谈记录以获取旅程洞察
python ../../product-team/product-manager-toolkit/scripts/customer_interview_analyzer.py onboarding-interview-01.txt
python ../../product-team/product-manager-toolkit/scripts/customer_interview_analyzer.py onboarding-interview-02.txt

# 优先排序改进机会
python ../../product-team/product-manager-toolkit/scripts/rice_prioritizer.py journey-opportunities.csv
```

### 工作流 4：可用性测试分析

**目标：** 开展并分析可用性测试，以评估设计方案并识别关键的 UX 问题
**步骤：**
1. **计划测试** - 设计研究：
   ```bash
   # 审查可用性测试框架
   cat ../../product-team/ux-researcher-designer/references/usability-testing-frameworks.md
   ```
   - 定义测试目标（这将为哪些决策提供参考）
   - 选择测试类型（有主持人/无主持人、远程/现场）
   - 编写任务场景（真实的、以目标为导向）
   - 为每个任务设置成功标准（完成度、时间、错误）

2. **准备材料** - 设置测试：
   - 原型或测试环境已就绪
   - 包含介绍、任务和回访问题的测试脚本
   - 录制工具已配置
   - 观察员的笔记模板
   - 使用研究计划模板进行归档：
   ```bash
   cat ../../product-team/ux-researcher-designer/assets/research_plan_template.md
   ```

3. **进行测试会话** - 进行 5-8 场会话：
   - 对每位参与者遵循一致的脚本
   - 使用放声思考协议
   - 记录任务完成情况、错误和口头反馈
   - 捕捉引言和情感反应
   - 每次会话后进行回访

4. **分析结果** - 综合发现：
   - 计算任务成功率
   - 测量每个场景的任务耗时
   - 按严重程度对可用性问题进行分类：
     - **致命（Critical）：** 阻碍任务完成
     - **严重（Major）：** 导致明显的困难或错误
     - **次要（Minor）：** 引起困惑但用户可自行恢复
     - **视觉（Cosmetic）：** 审美或轻微摩擦
   - 识别参与者之间的共同模式

5. **分析口头反馈** - 提取定性洞察：
   ```bash
   # 分析会话转录文本的主题
   python ../../product-team/product-manager-toolkit/scripts/customer_interview_analyzer.py usability-session-01.txt
   python ../../product-team/product-manager-toolkit/scripts/customer_interview_analyzer.py usability-session-02.txt
   ```

6. **创建报告和建议** - 交付发现：
   - 执行摘要（3-5 个要点概括关键发现）
   - 包含证据的逐项任务结果
   - 包含严重程度的优先处理问题列表
   - 推荐的设计变更
   - 关键时刻的精彩片段（视频剪辑）

7. **指导设计迭代** - 完成闭环：
   - 与设计团队一起审查发现
   - 将问题映射到设计系统中的组件：
   ```bash
   cat ../../product-team/ui-design-system/references/component-architecture.md
   ```
   - 为每个问题创建 Jira 工单
   - 为修复后的致命问题计划重新测试

**预期输出：** 包含任务指标、严重程度评级问题、建议和设计迭代计划的可用性测试报告

**时间估算：** 2-3 周（从计划到报告交付）

**示例：**
```bash
# 可用性测试分析工作流
echo "可用性测试分析"
echo "======================="

# 审查框架
cat ../../product-team/ux-researcher-designer/references/usability-testing-frameworks.md

# 分析每个会话转录文本
for i in 1 2 3 4 5; do
  echo "会话 $i 分析："
  python ../../product-team/product-manager-toolkit/scripts/customer_interview_analyzer.py "usability-session-0$i.txt"
  echo ""
done

# 审查组件架构以获取设计建议
cat ../../product-team/ui-design-system/references/component-architecture.md
```

## 集成示例

### 示例 1：发现冲刺研究

```bash
#!/bin/bash
# discovery-research.sh - 为期 2 周的发现冲刺

echo "发现冲刺研究"
echo "========================="

# 第 1 周：研究执行
echo ""
echo "第 1 周：进行并分析访谈"
echo "-------------------------------------"

# 分析所有访谈转录文本
for f in discovery-interviews/*.txt; do
  base=$(basename "$f" .txt)
  echo "正在分析：$base"
  python ../../product-team/product-manager-toolkit/scripts/customer_interview_analyzer.py "$f" json > "insights/$base.json"
done

# 第 2 周：综合
echo ""
echo "第 2 周：生成人物角色和旅程图"
echo "----------------------------------------"

# 从聚合数据生成人物角色
python ../../product-team/ux-researcher-designer/scripts/persona_generator.py aggregated-research.json

# 参考旅程映射指南
echo "旅程映射指南：../../product-team/ux-researcher-designer/references/journey-mapping-guide.md"
```

### 示例 2：研究库更新

```bash
#!/bin/bash
# research-update.sh - 每月研究洞察更新

echo "研究库更新 - $(date +%Y-%m-%d)"
echo "================================================"

# 处理新访谈
echo ""
echo "新访谈分析："
for f in new-interviews/*.txt; do
  python ../../product-team/product-manager-toolkit/scripts/customer_interview_analyzer.py "$f"
  echo "---"
done

# 审查并更新人物角色
echo ""
echo "人物角色审查："
echo "当前人物角色：../../product-team/ux-researcher-designer/references/example-personas.md"
echo "方法论：../../product-team/ux-researcher-designer/references/persona-methodology.md"
```
### 示例 3：带有研究背景的设计交付

```bash
#!/bin/bash
# research-handoff.sh - 为设计团队准备研究背景

echo "Research Handoff Package"
echo "========================"

# 用户画像背景
echo ""
echo "1. Active Personas:"
cat ../../product-team/ux-researcher-designer/references/example-personas.md | head -30

# 旅程背景
echo ""
echo "2. Journey Map Reference:"
echo "见：../../product-team/ux-researcher-designer/references/journey-mapping-guide.md"

# 设计系统对齐
echo ""
echo "3. Component Architecture:"
echo "见：../../product-team/ui-design-system/references/component-architecture.md"

# 开发交付流程
echo ""
echo "4. Handoff Process:"
echo "见：../../product-team/ui-design-system/references/developer-handoff.md"
```

## 成功指标

**研究质量：**
- **研究严谨性：** 100% 的研究都有记录在案的研究计划及方法论依据
- **参与者质量：** 超过 90% 的参与者符合筛选标准
- **洞察可落地性：** 超过 80% 的研究发现转化为待办事项（backlog items）或设计变更
- **利益相关者参与：** 每次研究会议有超过 2 名利益相关者观摩

**用户画像有效性：**
- **团队采纳度：** 超过 80% 的 PRD 引用了特定的用户画像
- **验证率：** 用户画像通过定量数据（细分市场规模、使用模式）进行验证
- **更新频率：** 用户画像至少每半年审查并更新一次
- **决策影响力：** 用户画像在超过 50% 的产品设计决策中被引用

**易用性影响：**
- **问题检测：** 每次研究发现 5 个以上独特的易用性问题
- **修复率：** 超过 70% 的关键/重大问题在 2 个迭代周期（sprint）内得到解决
- **任务成功：** 经过设计迭代后，平均任务成功率提高 15% 以上
- **用户满意度：** 在基于研究的重新设计后，SUS 分数提高 5 分以上

**业务影响：**
- **客户满意度：** NPS 的提升与基于研究的变更相关联
- **新手引导转化：** 首次用户激活率的提升
- **支持工单减少：** 与用户体验相关的支持请求减少
- **功能采纳度：** 基于研究开发的功能显示出高出 20% 以上的采纳率

## 相关 Agent

- [cs-product-manager](cs-product-manager.md) - 产品管理生命周期、访谈分析、PRD 开发
- [cs-agile-product-owner](cs-agile-product-owner.md) - 将研究发现转化为用户故事
- [cs-product-strategist](cs-product-strategist.md) - 用于验证产品愿景和定位的战略研究
- UI 设计系统 - 设计交付和组件建议（见 `../../product-team/ui-design-system/`）

## 参考资料

- **核心技能：** [../../product-team/ux-researcher-designer/SKILL.md](../../product-team/ux-researcher-designer/SKILL.md)
- **访谈分析器：** [../../product-team/product-manager-toolkit/SKILL.md](../../product-team/product-manager-toolkit/SKILL.md)
- **用户画像方法论：** [../../product-team/ux-researcher-designer/references/persona-methodology.md](../../product-team/ux-researcher-designer/references/persona-methodology.md)
- **旅程映射指南：** [../../product-team/ux-researcher-designer/references/journey-mapping-guide.md](../../product-team/ux-researcher-designer/references/journey-mapping-guide.md)
- **易用性测试：** [../../product-team/ux-researcher-designer/references/usability-testing-frameworks.md](../../product-team/ux-researcher-designer/references/usability-testing-frameworks.md)
- **设计系统：** [../../product-team/ui-design-system/SKILL.md](../../product-team/ui-design-system/SKILL.md)
- **产品领域指南：** [../../product-team/CLAUDE.md](../../product-team/CLAUDE.md)
- **Agent 开发指南：** [../CLAUDE.md](../CLAUDE.md)

---

**最近更新：** 2026 年 3 月 9 日
**状态：** 生产就绪
**版本：** 1.0
