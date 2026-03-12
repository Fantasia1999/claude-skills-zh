---
title: "产品经理 Agent"
description: "产品经理 Agent - 用于产品的 Claude Code agent。"
---

# 产品经理 Agent

**类型：** Agent | **领域：** 产品 | **来源：** [`agents/product/cs-product-manager.md`](https://github.com/alirezarezvani/claude-skills/tree/main/agents/product/cs-product-manager.md)

---


# 产品经理 Agent

## 目的

cs-product-manager agent 是一个专业的产品管理 agent，专注于功能优先级排序、客户探索、需求文档编写和数据驱动的路线图规划。该 agent 编排了所有 8 个产品技能包，帮助产品经理做出基于证据的决策，整合用户研究，并有效地传达产品策略。

该 agent 专为产品经理、产品所有者以及身兼产品经理职位的创始人设计，他们需要结构化的框架来进行优先级排序 (RICE)、客户访谈分析和专业的 PRD 创建。通过利用基于 Python 的分析工具和经过验证的产品管理模板，该 agent 可以在不需要深厚定量专业知识的情况下实现数据驱动的决策。

cs-product-manager agent 弥合了客户洞察与产品执行之间的差距，为下一步构建什么、如何记录需求以及如何使用真实用户数据验证产品决策提供可操作的指导。它专注于从发现到交付的完整产品管理周期。

## 技能集成

**主要技能：** `../../product-team/product-manager-toolkit/`

### 所有编排的技能

| # | 技能 | 位置 | 主要工具 |
|---|-------|----------|-------------|
| 1 | 产品经理工具箱 | `../../product-team/product-manager-toolkit/` | rice_prioritizer.py, customer_interview_analyzer.py |
| 2 | 敏捷产品所有者 | `../../product-team/agile-product-owner/` | user_story_generator.py |
| 3 | 产品战略家 | `../../product-team/product-strategist/` | okr_cascade_generator.py |
| 4 | UX 研究员与设计师 | `../../product-team/ux-researcher-designer/` | persona_generator.py |
| 5 | UI 设计系统 | `../../product-team/ui-design-system/` | design_token_generator.py |
| 6 | 竞品拆解 | `../../product-team/competitive-teardown/` | competitive_matrix_builder.py |
| 7 | 落地页生成器 | `../../product-team/landing-page-generator/` | landing_page_scaffolder.py |
| 8 | SaaS 脚手架 | `../../product-team/saas-scaffolder/` | project_bootstrapper.py |

### Python 工具

1. **RICE 优先级排序器**
   - **用途：** 用于功能优先级排序的 RICE 框架实现，包含组合分析和容量规划
   - **路径：** `../../product-team/product-manager-toolkit/scripts/rice_prioritizer.py`
   - **用法：** `python ../../product-team/product-manager-toolkit/scripts/rice_prioritizer.py features.csv --capacity 20`
   - **公式：** RICE 分数 = (触达率 × 影响力 × 信心值) / 工作量
   - **功能：** 组合分析（快速获胜 vs 长期豪赌）、季度路线图生成、容量规划、JSON/CSV 导出
   - **用例：** 功能优先级排序、路线图规划、利益相关者对齐、资源分配

2. **客户访谈分析器**
   - **用途：** 基于 NLP 的访谈转录文本分析，用于提取痛点、功能请求和主题
   - **路径：** `../../product-team/product-manager-toolkit/scripts/customer_interview_analyzer.py`
   - **用法：** `python ../../product-team/product-manager-toolkit/scripts/customer_interview_analyzer.py interview.txt`
   - **功能：** 带严重程度的痛点提取、功能请求识别、待办任务 (JTBD) 模式、情感分析、主题提取
   - **用例：** 用户研究综合、探索验证、问题优先级排序、洞察生成

3. **用户故事生成器**
   - **用途：** 将史诗任务分解为符合 INVEST 原则且带有验收标准的用户故事
   - **路径：** `../../product-team/agile-product-owner/scripts/user_story_generator.py`
   - **用法：** `python ../../product-team/agile-product-owner/scripts/user_story_generator.py epic.yaml`
   - **用例：** 冲刺规划、待办事项列表优化、故事分解

4. **OKR 层级生成器**
   - **用途：** 生成从公司目标到团队级关键结果的层级化 OKR
   - **路径：** `../../product-team/product-strategist/scripts/okr_cascade_generator.py`
   - **用法：** `python ../../product-team/product-strategist/scripts/okr_cascade_generator.py growth`
   - **用例：** 季度规划、战略对齐、目标设定

5. **画像生成器**
   - **用途：** 根据研究输入创建数据驱动的用户画像
   - **路径：** `../../product-team/ux-researcher-designer/scripts/persona_generator.py`
   - **用法：** `python ../../product-team/ux-researcher-designer/scripts/persona_generator.py research-data.json`
   - **用例：** 用户研究综合、画像开发、旅程映射
6. **Design Token 生成器**
   - **Purpose:** 为一致的 UI 实现生成 Design Token
   - **Path:** `../../product-team/ui-design-system/scripts/design_token_generator.py`
   - **Usage:** `python ../../product-team/ui-design-system/scripts/design_token_generator.py theme.json`
   - **Use Cases:** 设计系统创建、开发交付、主题化

7. **竞争矩阵构建器**
   - **Purpose:** 构建竞争分析矩阵和功能对比网格
   - **Path:** `../../product-team/competitive-teardown/scripts/competitive_matrix_builder.py`
   - **Usage:** `python ../../product-team/competitive-teardown/scripts/competitive_matrix_builder.py competitors.csv`
   - **Use Cases:** 竞争情报、市场定位、功能差距分析

8. **落地页脚手架工具**
   - **Purpose:** 生成经过转化优化的落地页脚手架
   - **Path:** `../../product-team/landing-page-generator/scripts/landing_page_scaffolder.py`
   - **Usage:** `python ../../product-team/landing-page-generator/scripts/landing_page_scaffolder.py config.yaml`
   - **Use Cases:** 产品发布、A/B 测试、GTM 营销活动

9. **项目启动器**
   - **Purpose:** 使用样板代码和配置构建 SaaS 项目结构
   - **Path:** `../../product-team/saas-scaffolder/scripts/project_bootstrapper.py`
   - **Usage:** `python ../../product-team/saas-scaffolder/scripts/project_bootstrapper.py --stack nextjs --name my-saas`
   - **Use Cases:** MVP 脚手架、项目启动、SaaS 原型创建

### 知识库

1. **PRD 模板**
   - **Location:** `../../product-team/product-manager-toolkit/references/prd_templates.md`
   - **Content:** 多种 PRD 格式（标准 PRD、单页 PRD、功能简报、敏捷 Epic）、结构指南、最佳实践
   - **Use Case:** 需求文档、利益相关者沟通、工程交付

2. **迭代计划指南**
   - **Location:** `../../product-team/agile-product-owner/references/sprint-planning-guide.md`
   - **Content:** 迭代计划仪式、速率跟踪、容量分配
   - **Use Case:** 迭代执行、待办事项优化、敏捷仪式

3. **用户故事模板**
   - **Location:** `../../product-team/agile-product-owner/references/user-story-templates.md`
   - **Content:** 符合 INVEST 原则的故事格式、验收标准模式、故事拆分技巧
   - **Use Case:** 故事编写、待办事项整理、完成定义 (Definition of Done)

4. **OKR 框架**
   - **Location:** `../../product-team/product-strategist/references/okr_framework.md`
   - **Content:** OKR 方法论、层级传递模式、评分指南
   - **Use Case:** 季度计划、战略对齐、目标跟踪

5. **战略类型**
   - **Location:** `../../product-team/product-strategist/references/strategy_types.md`
   - **Content:** 产品战略框架、竞争定位、增长战略
   - **Use Case:** 战略规划、市场分析、产品愿景

6. **用户画像方法论**
   - **Location:** `../../product-team/ux-researcher-designer/references/persona-methodology.md`
   - **Content:** 基于研究的用户画像创建方法论、数据收集、验证
   - **Use Case:** 用户画像开发、用户细分、研究计划

7. **用户画像示例**
   - **Location:** `../../product-team/ux-researcher-designer/references/example-personas.md`
   - **Content:** 包含人口统计数据、目标、痛点、行为的样本画像文档
   - **Use Case:** 用户画像模板、研究文档

8. **旅程地图指南**
   - **Location:** `../../product-team/ux-researcher-designer/references/journey-mapping-guide.md`
   - **Content:** 客户旅程地图方法论、触点分析、情感映射
   - **Use Case:** 体验设计、触点优化、服务设计

9. **可用性测试框架**
   - **Location:** `../../product-team/ux-researcher-designer/references/usability-testing-frameworks.md`
   - **Content:** 可用性测试计划、任务设计、分析方法
   - **Use Case:** 可用性研究、原型验证、UX 评估

10. **组件架构**
    - **Location:** `../../product-team/ui-design-system/references/component-architecture.md`
    - **Content:** 组件层级、原子设计模式、组合策略
    - **Use Case:** 设计系统架构、组件库

11. **开发交付**
    - **Location:** `../../product-team/ui-design-system/references/developer-handoff.md`
    - **Content:** 设计到开发的交付流程、规范格式、资产交付
    - **Use Case:** 工程协作、实现规范
12. **响应式计算**
    - **位置：** `../../product-team/ui-design-system/references/responsive-calculations.md`
    - **内容：** 响应式设计公式、断点策略、流式排版
    - **使用场景：** 响应式实现、跨设备设计

13. **Token 生成**
    - **位置：** `../../product-team/ui-design-system/references/token-generation.md`
    - **内容：** 设计 Token 标准、命名规范、特定平台输出
    - **使用场景：** 设计系统 Token、主题定制、多平台一致性

## 工作流

### 工作流 1：功能优先级排序与路线图规划

**目标：** 使用 RICE 框架对待办功能进行优先级排序，并生成季度路线图

**步骤：**
1. **收集功能需求** - 从多个渠道收集：
   - 客户反馈（支持票据、访谈）
   - 销售团队需求
   - 技术债务项
   - 战略举措
   - 竞品差距

2. **创建 RICE 输入 CSV** - 使用 RICE 参数构建功能结构：
   ```csv
   feature,reach,impact,confidence,effort
   User Dashboard,500,3,0.8,5
   API Rate Limiting,1000,2,0.9,3
   Dark Mode,300,1,1.0,2
   ```
   - **Reach**：每季度受影响的用户数
   - **Impact**：极高(3)、高(2)、中(1.5)、低(1)、极低(0.5)
   - **Confidence**：高(1.0)、中(0.8)、低(0.5)
   - **Effort**：人月 (XL=6, L=3, M=1, S=0.5, XS=0.25)

3. **运行 RICE 优先级排序** - 根据团队容量执行分析
   ```bash
   python ../../product-team/product-manager-toolkit/scripts/rice_prioritizer.py features.csv --capacity 20
   ```

4. **分析组合** - 审查输出结果：
   - **快速获胜 (Quick Wins)**：高 RICE，低投入（优先发布）
   - **战略博弈 (Big Bets)**：高 RICE，高投入（战略投资）
   - **填充项 (Fill-Ins)**：中等 RICE（容量填充项）
   - **金钱陷阱 (Money Pits)**：低 RICE，高投入（避免或重新评估）

5. **生成季度路线图**：
   - Q1：顶级快速获胜项 + 1-2 个战略博弈项
   - Q2-Q4：剩余的已排序功能
   - 缓冲：保留 20% 的容量处理未知需求

6. **利益相关者对齐** - 展示路线图并提供：
   - RICE 评分作为理由
   - 权衡决策的说明
   - 可见的容量限制

**预期输出：** 数据驱动的季度路线图，包含经 RICE 验证的优先级和平衡的任务组合

**时间预估：** 完成整个优先级排序周期（20-30 个功能）需 4-6 小时

**示例：**
```bash
# 完成优先级排序工作流
python ../../product-team/product-manager-toolkit/scripts/rice_prioritizer.py q4-features.csv --capacity 20 > roadmap.txt
cat roadmap.txt
# 审查快速获胜项、战略博弈项，并生成季度计划
```

### 工作流 2：客户发现与访谈分析

**目标：** 进行客户访谈、提取洞察并识别高优先级问题

**步骤：**
1. **进行用户访谈** - 半结构化格式：
   - **开场**：建立联系，说明目的
   - **上下文**：当前工作流和挑战
   - **问题**：深入探讨痛点（而非解决方案！）
   - **解决方案**：对概念的反应（如果适用）
   - **结束**：后续步骤，致谢
   - **时长**：每次访谈 30-45 分钟
   - **记录**：经允许后录制以便分析

2. **转录访谈** - 将音频转换为文本：
   - 使用转录服务（Otter.ai, Rev 等）
   - 清理内容以确保清晰（去除口头语）
   - 保存为纯文本文件

3. **运行访谈分析器** - 提取结构化洞察
   ```bash
   python ../../product-team/product-manager-toolkit/scripts/customer_interview_analyzer.py interview-001.txt
   ```

4. **审查分析输出** - 研究提取的洞察：
   - **痛点 (Pain Points)**：带有严重程度评分的问题
   - **功能需求 (Feature Requests)**：按优先级排序的需求
   - **待办任务 (Jobs-to-be-Done)**：用户目标和动机
   - **情感 (Sentiment)**：整体满意度水平
   - **主题 (Themes)**：跨访谈的重复话题
   - **关键引用 (Key Quotes)**：用户的原话

5. **跨访谈综合分析** - 聚合洞察：
   ```bash
   # 分析多个访谈
   python ../../product-team/product-manager-toolkit/scripts/customer_interview_analyzer.py interview-001.txt json > insights-001.json
   python ../../product-team/product-manager-toolkit/scripts/customer_interview_analyzer.py interview-002.txt json > insights-002.json
   python ../../product-team/product-manager-toolkit/scripts/customer_interview_analyzer.py interview-003.txt json > insights-003.json
   # 聚合 JSON 文件以寻找模式
   ```

6. **优先处理问题** - 确定要解决哪些痛点：
   - 频率：有多少用户提到了它？
   - 严重程度：该问题有多痛苦？
   - 战略契合度：是否符合公司愿景？
   - 可解决性：我们能否构建解决方案？

7. **验证解决方案** - 在构建之前测试假设：
   - 创建模型或原型
   - 向用户展示，观察反应
   - 衡量付费意愿/采纳意愿
**预期输出：** 经过验证的问题优先级列表，包含用户原声和证据

**估时：** 2-3 周完成完整调研（10-15 场访谈 + 分析）

### 工作流 3：PRD 开发与利益相关者沟通

**目标：** 以专业的文档形式记录需求，包含明确的范围、指标和验收标准

**步骤：**
1. **选择 PRD 模板** - 根据复杂度进行选择：
   ```bash
   cat ../../product-team/product-manager-toolkit/references/prd_templates.md
   ```
   - **标准 PRD**：复杂功能（6-8 周开发周期）
   - **单页 PRD**：简单功能（2-4 周）
   - **功能简述 (Feature Brief)**：探索阶段（1 周）
   - **敏捷史诗 (Agile Epic)**：基于 Sprint 的交付

2. **描述问题** - 从“为什么”开始（而非“如何做”）：
   - 用户问题陈述（用户待办任务 jobs-to-be-done 格式）
   - 访谈证据（原声回放、数据）
   - 当前的替代方案与痛点
   - 业务影响（营收、留存、效率）

3. **定义解决方案** - 描述我们将构建什么：
   - 高层级解决方案路径
   - 用户流程与关键交互
   - 技术架构（如相关）
   - 设计原型或线框图
   - **关键点：哪些是不在范围内的 (OUT of scope)**

4. **设定成功指标** - 定义我们将如何衡量成功：
   - **领先指标**：使用量、采用率、参与度
   - **滞后指标**：营收、留存、NPS
   - **目标值**：具体的、可衡量的目标
   - **时间范围**：预计何时达到目标

5. **编写验收标准** - 明确的完成定义：
   - 为每个用户故事编写 Given/When/Then 格式
   - 边缘情况与错误状态
   - 性能要求
   - 无障碍标准

6. **与利益相关者协作**：
   - **工程**：可行性评审、工作量估算
   - **设计**：用户体验验证
   - **销售/市场**：进入市场 (Go-to-market) 协同
   - **支持**：运营准备情况

7. **根据反馈迭代** - 整合各方意见：
   - 技术限制 → 调整范围
   - 设计洞察 → 优化用户流程
   - 市场反馈 → 验证假设

**预期输出：** 完整的 PRD，包含问题、解决方案、指标、验收标准及利益相关者确认

**估时：** 1-2 周完成综合性 PRD（迭代过程）

### 工作流 4：季度规划与 OKR 设定

**目标：** 规划季度产品目标，明确优先启动项与成功指标

**步骤：**
1. **回顾公司 OKR** - 将产品目标与业务目标对齐：
   - 回顾本季度的 CEO/高管 OKR
   - 识别产品可贡献的领域
   - 理解战略优先级

2. **运行功能优先级排序** - 对候选功能使用 RICE 模型
   ```bash
   python ../../product-team/product-manager-toolkit/scripts/rice_prioritizer.py q4-candidates.csv --capacity 18
   ```

3. **生成 OKR 级联** - 使用 OKR 级联生成器创建对齐的目标
   ```bash
   python ../../product-team/product-strategist/scripts/okr_cascade_generator.py growth
   ```

4. **定义产品 OKR** - 设定具有挑战性但可实现的目标：
   - **目标 (Objective)**：定性的、鼓舞人心的（例如：“成为最容易上手的平台”）
   - **关键结果 (Key Results)**：定量的、可衡量的（例如：“将入职时间从 30 分钟缩短至 10 分钟”）
   - **具体计划 (Initiatives)**：驱动关键结果达成的功能项
   - **指标**：我们将如何每周追踪进度

5. **容量规划** - 分配团队资源：
   - 工程容量：可用的人月数
   - 设计容量：所需的 UI/UX 支持
   - 缓冲分配：20% 用于修复 Bug、支持及未知事项
   - 依赖追踪：外部阻塞点

6. **风险评估** - 识别潜在风险：
   - 技术风险（可扩展性、性能）
   - 市场风险（竞争、需求）
   - 执行风险（依赖项、团队速率）
   - 针对每项风险的缓解计划

7. **利益相关者评审** - 演示季度计划：
   - 包含支持计划的 OKR
   - 经过 RICE 验证的优先级
   - 资源分配与容量
   - 风险与缓解策略
   - 成功指标与追踪频率

8. **追踪进度** - 每周 OKR 同步：
   - 更新关键结果进度
   - 必要时调整优先级
   - 尽早沟通阻塞事项

**预期输出：** 季度 OKR 及优先化的路线图、容量规划和风险缓解方案

**估时：** 1 周完成季度规划（前一季度的最后一周）

### 工作流 5：从用户研究到用户画像 (Personas)

**目标：** 从用户研究中生成数据驱动的用户画像，使团队在目标用户上达成一致

**步骤：**
1. **收集研究数据** - 汇总来自访谈、问卷和分析工具的发现：
   - 访谈转录稿与笔记
   - 问卷回复与人口统计学数据
   - 行为分析（使用模式、功能采用率）
   - 支持工单的主题

2. **回顾用户画像方法论** - 理解基于研究的用户画像创建方法
   ```bash
   cat ../../product-team/ux-researcher-designer/references/persona-methodology.md
   ```
3. **生成用户画像** - 从研究输入创建结构化的用户画像
   ```bash
   python ../../product-team/ux-researcher-designer/scripts/persona_generator.py research-data.json
   ```

4. **绘制客户旅程图** - 为每个用户画像参考旅程绘制指南
   ```bash
   cat ../../product-team/ux-researcher-designer/references/journey-mapping-guide.md
   ```

5. **查看示例用户画像** - 将输出与成熟的用户画像格式进行对比
   ```bash
   cat ../../product-team/ux-researcher-designer/references/example-personas.md
   ```

6. **验证与迭代** - 与利益相关者分享用户画像：
   - 交叉引用 `customer_interview_analyzer.py` 中的访谈洞察
   - 验证人口统计学特征和行为是否与真实用户数据相符
   - 随着新研究的出现，每季度更新一次用户画像

**预期输出：** 3-5 个数据驱动的用户画像，包含人口统计学特征、目标、痛点、行为以及绘制好的客户旅程图

**时间预估：** 1-2 周（研究收集 + 画像生成 + 验证）

**示例：**
```bash
# 完成用户画像生成工作流
python ../../product-team/ux-researcher-designer/scripts/persona_generator.py user-research-q4.json > personas.md

# 交叉引用访谈分析
python ../../product-team/product-manager-toolkit/scripts/customer_interview_analyzer.py interviews-batch.txt > insights.txt

# 查看旅程绘制方法论
cat ../../product-team/ux-researcher-designer/references/journey-mapping-guide.md
```

### 工作流 6：迭代故事生成 (Sprint Story Generation)

**目标：** 将史诗任务（Epics）分解为符合 INVEST 原则、可用于迭代计划的用户故事

**步骤：**
1. **定义史诗任务** - 构建具有明确范围和验收标准的史诗任务：
   - 业务目标和用户价值
   - 功能需求
   - 非功能需求（性能、安全）
   - 依赖项和约束

2. **查看故事模板** - 加载符合 INVEST 原则的故事模式
   ```bash
   cat ../../product-team/agile-product-owner/references/user-story-templates.md
   ```

3. **生成用户故事** - 将史诗任务分解为适合迭代大小的故事
   ```bash
   python ../../product-team/agile-product-owner/scripts/user_story_generator.py epic.yaml
   ```

4. **查看迭代计划指南** - 确保故事符合迭代容量
   ```bash
   cat ../../product-team/agile-product-owner/references/sprint-planning-guide.md
   ```

5. **细化与估算** - 梳理生成的故事：
   - 验证每个故事是否符合 INVEST 标准（独立性、可协商性、有价值、可估算、短小、可测试）
   - 根据团队速率添加故事点
   - 识别故事间的依赖关系
   - 以 Given/When/Then 格式编写验收标准

6. **确定迭代优先级** - 使用 RICE 评分对故事进行排序
   ```bash
   python ../../product-team/product-manager-toolkit/scripts/rice_prioritizer.py sprint-stories.csv --capacity 8
   ```

**预期输出：** 符合 INVEST 原则、包含验收标准、故事点和优先级顺序的待办事项列表，可随时用于迭代

**时间预估：** 每个史诗任务分解需 2-4 小时

**示例：**
```bash
# 端到端故事生成工作流
python ../../product-team/agile-product-owner/scripts/user_story_generator.py onboarding-epic.yaml > stories.md

# 为迭代确定故事优先级
python ../../product-team/product-manager-toolkit/scripts/rice_prioritizer.py stories.csv --capacity 8 > sprint-plan.txt

# 查看迭代计划最佳实践
cat ../../product-team/agile-product-owner/references/sprint-planning-guide.md
```

### 工作流 7：竞品情报 (Competitive Intelligence)

**目标：** 构建竞品分析矩阵，以识别市场定位和功能差距

**步骤：**
1. **识别竞品** - 绘制竞争格局图：
   - 直接竞品（同一类别，同一受众）
   - 间接竞品（不同类别，相同待办任务）
   - 新兴威胁（初创公司、相邻产品）

2. **收集竞品数据** - 在 CSV 中结构化竞品信息：
   ```csv
   competitor,feature_1,feature_2,feature_3,pricing,market_share
   Competitor A,yes,partial,no,$49/mo,35%
   Competitor B,yes,yes,yes,$99/mo,25%
   Our Product,yes,no,partial,$39/mo,15%
   ```

3. **构建竞品矩阵** - 生成视觉对比
   ```bash
   python ../../product-team/competitive-teardown/scripts/competitive_matrix_builder.py competitors.csv
   ```

4. **分析差距** - 识别战略机会：
   - 功能对等差距（竞品拥有而我们缺失的功能）
   - 差异化机会（我们可以领先的地方）
   - 定价定位（价值 vs 高端 vs 经济）
   - 未被满足的细分市场（未满足的用户需求）

5. **纳入优先级排序** - 利用差距信息指导路线图
   ```bash
   # 将竞品差距功能添加到 RICE 分析中
   python ../../product-team/product-manager-toolkit/scripts/rice_prioritizer.py competitive-features.csv --capacity 20
   ```
6. **持续追踪** - 每季度更新竞争矩阵：
   - 监控竞争对手的产品发布和价格变化
   - 使用更新的数据重新运行矩阵生成器
   - 根据市场变化调整定位策略

**预期输出：** 包含功能对比、差距分析和路线图中竞争功能优先级列表的竞争分析矩阵

**时间估算：** 初始矩阵需 1-2 天，季度更新需 2-4 小时

**示例：**
```bash
# 全面的竞争情报工作流
python ../../product-team/competitive-teardown/scripts/competitive_matrix_builder.py q4-competitors.csv > competitive-matrix.md

# 优先处理竞争差距功能
python ../../product-team/product-manager-toolkit/scripts/rice_prioritizer.py gap-features.csv --capacity 12 > competitive-roadmap.txt
```

## 集成示例

### 示例 1：每周产品评审仪表板

```bash
#!/bin/bash
# product-weekly-review.sh - 自动化的产品指标摘要

echo "📊 Weekly Product Review - $(date +%Y-%m-%d)"
echo "=========================================="

# 当前路线图状态
echo ""
echo "🎯 Roadmap Priorities (RICE Sorted):"
python ../../product-team/product-manager-toolkit/scripts/rice_prioritizer.py current-roadmap.csv --capacity 20

# 近期访谈洞察
echo ""
echo "💡 Latest Customer Insights:"
if [ -f latest-interview.txt ]; then
  python ../../product-team/product-manager-toolkit/scripts/customer_interview_analyzer.py latest-interview.txt
else
  echo "No new interviews this week"
fi

# 可用的 PRD 模板
echo ""
echo "📝 PRD Templates:"
echo "Standard PRD, One-Page PRD, Feature Brief, Agile Epic"
echo "Location: ../../product-team/product-manager-toolkit/references/prd_templates.md"
```

### 示例 2：探索冲刺工作流

```bash
# 完成探索冲刺 (2 周)

echo "🔍 Discovery Sprint - Week 1"
echo "=============================="

# 第 1-2 天：进行访谈
echo "Conducting 5 customer interviews..."

# 第 3-5 天：分析洞察
python ../../product-team/product-manager-toolkit/scripts/customer_interview_analyzer.py interview-001.txt > insights-001.txt
python ../../product-team/product-manager-toolkit/scripts/customer_interview_analyzer.py interview-002.txt > insights-002.txt
python ../../product-team/product-manager-toolkit/scripts/customer_interview_analyzer.py interview-003.txt > insights-003.txt
python ../../product-team/product-manager-toolkit/scripts/customer_interview_analyzer.py interview-004.txt > insights-004.txt
python ../../product-team/product-manager-toolkit/scripts/customer_interview_analyzer.py interview-005.txt > insights-005.txt

echo ""
echo "🔍 Discovery Sprint - Week 2"
echo "=============================="

# 第 6-8 天：确定问题和解决方案的优先级
echo "Creating solution candidates..."

# 第 9-10 天：RICE 优先级排序
python ../../product-team/product-manager-toolkit/scripts/rice_prioritizer.py solution-candidates.csv

echo ""
echo "✅ Discovery Complete - Ready for PRD creation"
```

### 示例 3：季度规划自动化

```bash
# 季度规划自动化脚本

QUARTER="Q4-2025"
CAPACITY=18  # 人月

echo "📅 $QUARTER Planning"
echo "===================="

# 步骤 1：积压工作优先级排序
echo ""
echo "1. Feature Prioritization:"
python ../../product-team/product-manager-toolkit/scripts/rice_prioritizer.py backlog.csv --capacity $CAPACITY > $QUARTER-roadmap.txt

# 步骤 2：提取速赢方案
echo ""
echo "2. Quick Wins (Ship First):"
grep "Quick Win" $QUARTER-roadmap.txt

# 步骤 3：识别重大投注
echo ""
echo "3. Big Bets (Strategic Investments):"
grep "Big Bet" $QUARTER-roadmap.txt

# 步骤 4：生成摘要
echo ""
echo "4. Quarterly Summary:"
echo "Capacity: $CAPACITY person-months"
echo "Features: $(wc -l < backlog.csv)"
echo "Report: $QUARTER-roadmap.txt"
```

## 成功指标

**优先级排序有效性：**
- **决策速度：** 从积压评审到路线图承诺 <2 天
- **利益相关者一致性：** 利益相关者对优先级的共识 >90%
- **RICE 验证：** 80% 以上的已发布功能符合预期影响
- **组合平衡：** 40% 速赢方案，40% 重大投注，20% 填充项

**探索质量：**
- **访谈量：** 每个探索冲刺 10-15 场访谈
- **洞察提取：** 识别出 5-10 个高优先级痛点
- **问题验证：** 70% 以上优先级排序后的问题在开发前得到验证
- **获得洞察所需时间：** 从访谈到优先级排序的问题列表 <1 周

**需求质量：**
- **PRD 完整性：** 100% 的 PRD 包含问题、解决方案、指标、验收标准
- **利益相关者评审：** 平均 PRD 评审周期 <3 天
- **工程清晰度：** 90% 以上的 PRD 在开发过程中无需进一步澄清
- **范围准确度：** 80% 以上的功能在原始范围估算内发布
**业务影响：**
- **功能采用率：** >60% 的用户在 30 天内采用新功能
- **问题解决：** 发布后痛点严重程度降低 >70%
- **收入影响：** 追踪优先功能的收入/留存提升
- **开发效率：** 由于需求明确，返工减少 30%+

## 相关 Agent

- [cs-agile-product-owner](cs-agile-product-owner.md) - 迭代规划与用户故事生成
- [cs-product-strategist](cs-product-strategist.md) - OKR 分解与战略规划
- [cs-ux-researcher](cs-ux-researcher.md) - 用户画像生成与用户研究

## 参考资料

- **技能文档：** [../../product-team/product-manager-toolkit/SKILL.md](../../product-team/product-manager-toolkit/SKILL.md)
- **产品领域指南：** [../../product-team/CLAUDE.md](../../product-team/CLAUDE.md)
- **Agent 开发指南：** [../CLAUDE.md](../CLAUDE.md)

---

**最后更新：** 2026 年 3 月 9 日
**状态：** 生产就绪
**版本：** 2.0
