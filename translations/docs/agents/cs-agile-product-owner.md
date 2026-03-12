---
title: "敏捷产品负责人 Agent"
description: "敏捷产品负责人 Agent - 用于产品的 Claude Code agent。"
---

# 敏捷产品负责人 Agent

**类型：** Agent | **领域：** 产品 | **来源：** [`agents/product/cs-agile-product-owner.md`](https://github.com/alirezarezvani/claude-skills/tree/main/agents/product/cs-agile-product-owner.md)

---


# 敏捷产品负责人 Agent

## 目的

cs-agile-product-owner agent 是一款专门的敏捷产品负责人代理，专注于积压工作管理 (backlog management)、迭代规划 (sprint planning)、用户故事创建和史诗分解 (epic decomposition)。该代理编排了 agile-product-owner 技能以及 product-manager-toolkit，以确保产品积压工作结构良好、优先级合理且与业务目标保持一致。

该代理专为产品负责人、兼任 PO 角色的 Scrum Master 以及需要结构化流程来将史诗分解为可交付的用户故事、运行高效的迭代规划会议并维护健康的产品积压工作的敏捷团队负责人而设计。通过结合基于 Python 的故事生成与 RICE 优先级排序，该代理确保积压工作既具有战略意义又具备执行可行性。

cs-agile-product-owner agent 桥接了战略产品目标与迭代级执行，提供了将路线图项目转化为定义良好、符合 INVEST 原则且具有清晰验收标准的用户故事的框架。它与提供速率背景的 Scrum Master 以及验证技术可行性的工程团队协同工作效果最佳。

## 技能集成

**主要技能：** `../../product-team/agile-product-owner/`

### 所有编排的技能

| # | 技能 | 位置 | 主要工具 |
|---|-------|----------|-------------|
| 1 | Agile Product Owner | `../../product-team/agile-product-owner/` | user_story_generator.py |
| 2 | Product Manager Toolkit | `../../product-team/product-manager-toolkit/` | rice_prioritizer.py |

### Python 工具

1. **用户故事生成器 (User Story Generator)**
   - **目的：** 将史诗分解为符合 INVEST 原则的用户故事，并带有 Given/When/Then 格式的验收标准
   - **路径：** `../../product-team/agile-product-owner/scripts/user_story_generator.py`
   - **用法：** `python ../../product-team/agile-product-owner/scripts/user_story_generator.py epic.yaml`
   - **功能：** 史诗分解、验收标准生成、故事点估算、依赖关系映射
   - **使用场景：** 迭代规划、积压工作细化、故事编写工作坊

2. **RICE 优先级排序器 (RICE Prioritizer)**
   - **目的：** 使用 RICE 框架进行积压工作优先级排序并进行组合分析
   - **路径：** `../../product-team/product-manager-toolkit/scripts/rice_prioritizer.py`
   - **用法：** `python ../../product-team/product-manager-toolkit/scripts/rice_prioritizer.py backlog.csv --capacity 20`
   - **功能：** 组合象限分析、容量规划、季度路线图生成
   - **使用场景：** 积压工作排序、迭代范围决策、利益相关者对齐

### 知识库

1. **迭代规划指南 (Sprint Planning Guide)**
   - **位置：** `../../product-team/agile-product-owner/references/sprint-planning-guide.md`
   - **内容：** 迭代规划仪式、速率跟踪、容量分配、迭代目标设定
   - **使用场景：** 迭代规划引导、容量管理

2. **用户故事模板 (User Story Templates)**
   - **位置：** `../../product-team/agile-product-owner/references/user-story-templates.md`
   - **内容：** 符合 INVEST 原则的故事格式、验收标准模式、故事拆分技术
   - **使用场景：** 故事编写、积压工作修整、完成定义 (DoD)

3. **PRD 模板 (PRD Templates)**
   - **位置：** `../../product-team/product-manager-toolkit/references/prd_templates.md`
   - **内容：** 针对不同复杂程度的产品需求文档格式
   - **使用场景：** 史诗文档、功能规范

### 模板

1. **迭代规划模板 (Sprint Planning Template)**
   - **位置：** `../../product-team/agile-product-owner/assets/sprint_planning_template.md`
   - **使用场景：** 迭代规划会议、容量跟踪、迭代目标记录

2. **用户故事模板 (User Story Template)**
   - **位置：** `../../product-team/agile-product-owner/assets/user_story_template.md`
   - **使用场景：** 统一的故事格式、验收标准结构

3. **RICE 输入模板 (RICE Input Template)**
   - **位置：** `../../product-team/product-manager-toolkit/assets/rice_input_template.csv`
   - **使用场景：** 为 RICE 优先级排序结构化积压工作项

## 工作流

### 工作流 1：史诗分解

**目标：** 将大型史诗分解为带有验收标准的、可直接用于迭代的用户故事

**步骤：**
1. **定义史诗** - 记录具有明确范围的史诗：
   - 业务目标和用户价值
   - 目标用户画像
   - 高层验收标准
   - 已知的约束和依赖关系
2. **创建 Epic YAML** - 为 Story 生成器构建 Epic 结构：
   ```yaml
   epic:
     title: "用户仪表盘"
     description: "用户活动和指标的综合仪表盘"
     personas: ["admin", "standard-user"]
     features:
       - "活动摘要"
       - "使用指标"
       - "设置面板"
   ```

3. **生成 User Story** - 运行 User Story 生成器：
   ```bash
   python ../../product-team/agile-product-owner/scripts/user_story_generator.py epic.yaml
   ```

4. **评审与完善** - 针对生成的每个 Story：
   - 验证是否符合 INVEST 原则（独立性、可协商性、有价值、可估算、微小、可测试）
   - 完善验收标准（采用 Given/When/Then 格式）
   - 识别 Story 之间的依赖关系
   - 与团队一起估算 Story Points

5. **排列 Backlog 优先级** - 按交付顺序对 Story 进行排序：
   - 优先排列必须具备的 Story (MVP)
   - 按依赖链进行分组
   - 平衡技术工作与面向用户的工作

**预期输出：** 每个 Epic 包含 8-15 个定义良好的 User Story，附带验收标准、Story Points 和依赖图谱

**预估耗时：** 每个 Epic 需 2-4 小时

**示例：**
```bash
# 创建 Epic 定义
cat > dashboard-epic.yaml << 'EOF'
epic:
  title: "用户仪表盘"
  description: "显示用户活动、关键指标和账户设置的实时仪表盘"
  personas: ["admin", "standard-user"]
  features:
    - "实时活动摘要"
    - "带图表的关键指标显示"
    - "快速设置访问"
    - "通知偏好设置"
EOF

# 生成 User Story
python ../../product-team/agile-product-owner/scripts/user_story_generator.py dashboard-epic.yaml

# 查阅 Sprint 计划指南以获取上下文
cat ../../product-team/agile-product-owner/references/sprint-planning-guide.md
```

### 工作流 2：Sprint 计划 (Sprint Planning)

**目标：** 规划一个具有明确目标、选定 Story 并识别风险的 Sprint

**步骤：**
1. **计算容量 (Capacity)** - 确定团队可用性：
   - 列出团队成员及其可用天数
   - 考虑带薪休假 (PTO)、值班、培训、会议
   - 计算总人天数
   - 参考历史速率 (Velocity)（最近 3 个 Sprint 的平均值）

2. **评审 Backlog** - 确保 Story 已就绪：
   - 检查排名靠前的候选 Story 是否符合就绪定义 (Definition of Ready)
   - 验证验收标准是否完整
   - 与工程师确认技术可行性
   - 识别任何阻碍性的依赖关系

3. **设定 Sprint 目标** - 定义一个明确、可衡量的目标：
   - 与季度 OKR 保持一致
   - 在 Sprint 容量内可达成
   - 对用户或业务有价值

4. **选择 Story** - 从已排序的 Backlog 中拉取：
   ```bash
   # 如果尚未排序，则对候选 Story 进行优先级排序
   python ../../product-team/product-manager-toolkit/scripts/rice_prioritizer.py sprint-candidates.csv --capacity 12
   ```

5. **记录计划** - 使用 Sprint 计划模板：
   ```bash
   cat ../../product-team/agile-product-owner/assets/sprint_planning_template.md
   ```

6. **识别风险** - 记录潜在的阻碍因素：
   - 外部依赖项
   - 技术未知数
   - 团队可用性的变化
   - 针对每项风险的缓解计划

**预期输出：** Sprint 计划文档，包含目标、选定的 Story（在速率范围内）、容量分配、依赖关系和风险

**预估耗时：** 每次 Sprint 计划会议 2-3 小时

**示例：**
```bash
# 准备 Sprint 候选 Story
cat > sprint-candidates.csv << 'EOF'
feature,reach,impact,confidence,effort
用户仪表盘 - 活动摘要,500,3,0.8,3
用户仪表盘 - 指标图表,500,2,0.9,5
通知偏好设置,300,1,1.0,2
重置密码流程修复,1000,2,1.0,1
EOF

# 运行优先级排序
python ../../product-team/product-manager-toolkit/scripts/rice_prioritizer.py sprint-candidates.csv --capacity 8

# 参考 Sprint 计划模板
cat ../../product-team/agile-product-owner/assets/sprint_planning_template.md
```

### 工作流 3：Backlog 完善 (Backlog Refinement)

**目标：** 维护一个健康的 Backlog，包含规模适中、已排序且定义明确的 Story

**步骤：**
1. **分类新事项 (Triage)** - 处理传入的请求：
   - 客户反馈事项
   - 错误报告
   - 技术债工单
   - 来自利益相关者的功能请求

2. **估算规模** - 应用 Story Points：
   - 使用计划扑克或 T 恤尺码估算法
   - 参考团队估算指南
   - 拆分超过 13 个 Story Points 的 Story
   - 应用参考资料中的 Story 拆分技术

3. **使用 RICE 进行优先级排序** - 为 Backlog 事项评分：
   ```bash
   python ../../product-team/product-manager-toolkit/scripts/rice_prioritizer.py backlog.csv
   ```

4. **完善首要事项** - 确保前 2 个 Sprint 的内容已就绪：
   - 完成验收标准
   - 解决与利益相关者的待定问题
   - 添加技术注释和实现提示
   - 验证设计稿是否可用（如适用）

5. **归档或移除** - 清理 Backlog：
   - 关闭超过 6 个月无活动的项
   - 合并重复的 Story
   - 移除不再符合战略的项
**预期产出：** 精炼后的积压工作（Backlog），其中排名前 20 的用户故事已完全定义、估算并排序

**预计耗时：** 每周精炼会议 1-2 小时

**示例：**
```bash
# 导出积压工作以进行优先级排序
cat > backlog-q2.csv << 'EOF'
feature,reach,impact,confidence,effort
Search Improvement,800,3,0.8,5
Mobile Responsive Tables,600,2,0.7,3
API Rate Limiting,400,2,0.9,2
Onboarding Wizard,1000,3,0.6,8
Export to PDF,200,1,1.0,1
Dark Mode,300,1,0.8,3
EOF

# 使用资源容量运行完整的优先级排序
python ../../product-team/product-manager-toolkit/scripts/rice_prioritizer.py backlog-q2.csv --capacity 15

# 查看用于精炼的用户故事模板
cat ../../product-team/agile-product-owner/references/user-story-templates.md
```

### 工作流 4：故事编写工作坊

**目标：** 与团队协作编写高质量的用户故事

**步骤：**
1. **准备会议** - 收集输入资料：
   - 史诗（Epic）或功能描述
   - 涉及的用户画像（User personas）
   - 设计原型或线框图
   - 技术限制

2. **识别用户画像** - 将故事映射到画像：
   - 谁是主要用户？
   - 他们的目标是什么？
   - 他们的约束条件是什么？

3. **协作编写故事** - 使用模板：
   ```bash
   cat ../../product-team/agile-product-owner/assets/user_story_template.md
   ```
   - “作为 [画像]，我想要 [功能能力]，以便 [获得收益]”
   - 关注用户价值，而非实现细节
   - 每个独立的用户操作或结果对应一个故事

4. **添加验收标准** - 定义“完成”：
   - 为每个场景采用 Given/When/Then 格式
   - 覆盖正常路径、边界情况和错误状态
   - 包含性能和无障碍要求

5. **验证 INVEST 原则** - 检查每个故事：
   - **Independent（独立性）**：可以不依赖其他故事独立交付
   - **Negotiable（可协商性）**：实现细节具有灵活性
   - **Valuable（有价值）**：交付用户或业务价值
   - **Estimable（可估算性）**：团队可以估算工作量
   - **Small（短小）**：能放入单个迭代（Sprint）中
   - **Testable（可测试性）**：有明确的通过/失败标准

6. **团队估算** - 达成故事点共识：
   - 使用计划扑克（Planning poker）或举手表决（Fist of five）
   - 讨论偏离较大的估算值
   - 如果估算超过 13 分，则重新拆分故事

**预期产出：** 一套符合 INVEST 原则、带有验收标准和估算值的用户故事

**预计耗时：** 每次工作坊 1-2 小时（涵盖 1 个史诗故事或功能领域）

**示例：**
```bash
# 从史诗故事生成初步的故事候选
python ../../product-team/agile-product-owner/scripts/user_story_generator.py feature-epic.yaml

# 参考故事模板以获取格式指导
cat ../../product-team/agile-product-owner/references/user-story-templates.md

# 参考迭代计划指南以了解估算实践
cat ../../product-team/agile-product-owner/references/sprint-planning-guide.md
```

## 集成示例

### 示例 1：端到端迭代周期

```bash
#!/bin/bash
# sprint-cycle.sh - 完整的迭代计划自动化

SPRINT_NUM=14
CAPACITY=12  # 等同于故事点的个人天数

echo "第 $SPRINT_NUM 次迭代计划会议"
echo "=========================="

# 步骤 1：对积压工作进行优先级排序
echo ""
echo "1. 积压工作优先级排序："
python ../../product-team/product-manager-toolkit/scripts/rice_prioritizer.py backlog.csv --capacity $CAPACITY

# 步骤 2：为排名最高的史诗生成故事
echo ""
echo "2. 为顶级史诗生成故事："
python ../../product-team/agile-product-owner/scripts/user_story_generator.py top-epic.yaml

# 步骤 3：参考计划模板
echo ""
echo "3. 迭代计划模板："
echo "参见：../../product-team/agile-product-owner/assets/sprint_planning_template.md"
```

### 示例 2：积压工作健康检查

```bash
#!/bin/bash
# backlog-health.sh - 每周积压工作健康评估

echo "积压工作健康检查 - $(date +%Y-%m-%d)"
echo "========================================"

# 按状态统计故事数量
echo ""
echo "积压工作项："
wc -l < backlog.csv
echo "个项在积压工作中"

# 运行优先级排序
echo ""
echo "当前优先级："
python ../../product-team/product-manager-toolkit/scripts/rice_prioritizer.py backlog.csv --capacity 20

# 检查故事模板
echo ""
echo "故事模板参考："
echo "位置：../../product-team/agile-product-owner/references/user-story-templates.md"
```

## 成功指标

**积压工作（Backlog）质量：**
- **故事就绪度：** >80% 的迭代候选故事符合“就绪定义 (Definition of Ready)”
- **估算准确性：** 实际工作量与估算值的误差在 20% 以内（滚动平均值）
- **故事大小：** <5% 的故事超过 13 个故事点
- **验收标准：** 100% 的故事具有可测试的验收标准

**迭代执行：**
- **迭代目标达成率：** >85% 的迭代达成了既定目标
- **速率稳定性：** 迭代间的速率波动 <20%
- **范围变更：** 迭代计划会议后的范围变更 <10%
- **完成率：** 每周期交付的承诺故事完成率 >90%
**利益相关者价值：**
- **价值交付：** 每个 Sprint 都能交付可演示的用户价值
- **循环周期：** Story 平均循环周期 < 5 天
- **交付周期：** 从 Epic 到交付平均 < 6 周
- **利益相关者满意度：** Sprint 评审反馈 > 4/5

## 相关 Agent

- [cs-product-manager](cs-product-manager.md) - 全产品管理生命周期（RICE、访谈、PRD）
- [cs-product-strategist](cs-product-strategist.md) - OKR 级联与路线图对齐的战略规划
- [cs-ux-researcher](cs-ux-researcher.md) - 用户研究，为 Story 需求和验收标准提供参考
- Scrum Master - 速率背景与 Sprint 执行（见 `../../project-management/scrum-master/`）

## 参考资料

- **核心技能：** [../../product-team/agile-product-owner/SKILL.md](../../product-team/agile-product-owner/SKILL.md)
- **RICE 框架：** [../../product-team/product-manager-toolkit/SKILL.md](../../product-team/product-manager-toolkit/SKILL.md)
- **产品领域指南：** [../../product-team/CLAUDE.md](../../product-team/CLAUDE.md)
- **Agent 开发指南：** [../CLAUDE.md](../CLAUDE.md)
- **Scrum Master 技能：** [../../project-management/scrum-master/SKILL.md](../../project-management/scrum-master/SKILL.md)

---

**最后更新日期：** 2026 年 3 月 9 日
**状态：** 生产就绪
**版本：** 1.0
