---
title: "产品经理工具箱"
description: "产品经理工具箱 - 来自产品领域的 Claude Code 技能。"
---

# 产品经理工具箱

**领域：** 产品 | **技能：** `product-manager-toolkit` | **来源：** [`product-team/product-manager-toolkit/SKILL.md`](https://github.com/alirezarezvani/claude-skills/tree/main/product-team/product-manager-toolkit/SKILL.md)

---


# 产品经理工具箱

现代产品管理的必备工具和框架，涵盖从需求发现到交付的全过程。

---

## 目录

- [快速开始](#quick-start)
- [核心工作流](#core-workflows)
  - [功能优先级排序](#feature-prioritization-process)
  - [客户发现](#customer-discovery-process)
  - [PRD 开发](#prd-development-process)
- [工具参考](#tools-reference)
  - [RICE 优先排序器](#rice-prioritizer)
  - [客户访谈分析器](#customer-interview-analyzer)
- [输入/输出示例](#inputoutput-examples)
- [集成点](#integration-points)
- [常见误区](#common-pitfalls-to-avoid)

---

## 快速开始

### 功能优先级排序
```bash
# 创建示例数据文件
python scripts/rice_prioritizer.py sample

# 根据团队容量运行优先级排序
python scripts/rice_prioritizer.py sample_features.csv --capacity 15
```

### 访谈分析
```bash
python scripts/customer_interview_analyzer.py interview_transcript.txt
```

### PRD 创建
1. 从 `references/prd_templates.md` 中选择模板
2. 根据发现工作填写各章节内容
3. 与工程团队评审可行性
4. 在项目管理工具中进行版本控制

---

## 核心工作流

### 功能优先级排序流程

```
收集 → 评分 → 分析 → 计划 → 验证 → 执行
```

#### 步骤 1：收集功能需求
- 客户反馈（支持工单、访谈）
- 销售请求（CRM 管道阻塞点）
- 技术债（工程团队输入）
- 战略倡议（领导层目标）

#### 步骤 2：使用 RICE 进行评分
```bash
# 输入：包含功能的 CSV 文件
python scripts/rice_prioritizer.py features.csv --capacity 20
```

关于 RICE 公式和评分指南，请参阅 `references/frameworks.md`。

#### 步骤 3：分析组合
查看工具输出以了解：
- 快速获胜 (Quick wins) 与重大赌注 (Big bets) 的分布
- 投入集中度（避免全是 XL 级别的项目）
- 战略对齐差距

#### 步骤 4：生成路线图
- 季度容量分配
- 识别依赖关系
- 利益相关者沟通计划

#### 步骤 5：验证结果
**在敲定路线图之前：**
- [ ] 将最高优先级项与战略目标进行对比
- [ ] 进行敏感性分析（如果估算偏差 2 倍会怎样？）
- [ ] 与关键利益相关者评审以发现盲点
- [ ] 检查功能之间缺失的依赖关系
- [ ] 与工程团队验证投入估算

#### 步骤 6：执行与迭代
- 向团队共享路线图
- 跟踪实际投入与估算投入
- 每季度重新评估优先级
- 根据学习到的经验更新 RICE 输入

---

### 客户发现流程

```
计划 → 招募 → 访谈 → 分析 → 综合 → 验证
```

#### 步骤 1：规划研究
- 定义研究问题
- 识别目标细分市场
- 创建访谈提纲（参见 `references/frameworks.md`）

#### 步骤 2：招募参与者
- 每个细分市场访谈 5-8 人
- 混合重度用户和流失用户
- 进行适当的激励

#### 步骤 3：进行访谈
- 使用半结构化格式
- 关注问题而非解决方案
- 在征得同意后录音
- 访谈期间尽量减少笔记

#### 步骤 4：分析洞察
```bash
python scripts/customer_interview_analyzer.py transcript.txt
```

提取内容：
- 痛点及其严重程度
- 功能需求及其优先级
- 待办任务 (JTBD) 模式
- 情绪与关键主题
- 值得注意的引言

#### 步骤 5：综合发现
- 将跨访谈的相似痛点进行分组
- 识别模式（提及 3 次以上 = 模式）
- 使用机会解决方案树 (Opportunity Solution Tree) 映射到机会领域
- 按频率和严重程度排列机会的优先级

#### 步骤 6：验证方案
**在开发之前：**
- [ ] 创建解决方案假设（参见 `references/frameworks.md`）
- [ ] 使用低保真原型进行测试
- [ ] 衡量实际行为与陈述偏好的差异
- [ ] 根据反馈进行迭代
- [ ] 为未来的研究记录所学到的经验

---

### PRD 开发流程

```
范围界定 → 起草 → 评审 → 完善 → 批准 → 跟踪
```

#### 步骤 1：选择模板
从 `references/prd_templates.md` 中选择：

| 模板 | 用例 | 时间线 |
|----------|----------|----------|
| 标准 PRD | 复杂功能，跨团队 | 6-8 周 |
| 单页 PRD | 简单功能，单一团队 | 2-4 周 |
| 功能简报 | 探索阶段 | 1 周 |
| 敏捷 Epic | 基于 Sprint 的交付 | 持续进行 |

#### 步骤 2：起草内容
- 以问题陈述开头
- 预先定义成功指标
- 明确说明范围外 (out-of-scope) 的项
- 包含线框图或模型图

#### 步骤 3：评审周期
- 工程：可行性与投入
- 设计：用户体验差距
- 销售：市场验证
- 支持：运营影响

#### 步骤 4：根据反馈进行完善
- 解决技术约束
- 调整范围以适应时间线
- 记录权衡决策

#### 步骤 5：批准与启动
- 利益相关者签字确认
- 集成到 Sprint 计划
- 向更广泛的团队沟通
#### 步骤 6：跟踪执行
**发布后：**
- [ ] 比较实际指标与目标
- [ ] 进行用户反馈会议
- [ ] 记录行之有效的做法和不足之处
- [ ] 更新估算准确度数据
- [ ] 与团队分享经验教训

---

## 工具参考

### RICE 优先级排序器 (RICE Prioritizer)

包含投资组合分析的高级 RICE 框架实现。

**功能：**
- 支持可配置权重的 RICE 分数计算
- 投资组合平衡分析（快速获胜 vs 长期豪赌）
- 基于容量生成季度路线图
- 多种输出格式（文本、JSON、CSV）

**CSV 输入格式：**
```csv
name,reach,impact,confidence,effort,description
User Dashboard Redesign,5000,high,high,l,Complete redesign
Mobile Push Notifications,10000,massive,medium,m,Add push support
Dark Mode,8000,medium,high,s,Dark theme option
```

**命令：**
```bash
# 创建示例数据
python scripts/rice_prioritizer.py sample

# 使用默认容量运行（10 人月）
python scripts/rice_prioritizer.py features.csv

# 自定义容量
python scripts/rice_prioritizer.py features.csv --capacity 20

# 用于集成的 JSON 输出
python scripts/rice_prioritizer.py features.csv --output json

# 用于电子表格的 CSV 输出
python scripts/rice_prioritizer.py features.csv --output csv
```

---

### 客户访谈分析器 (Customer Interview Analyzer)

基于 NLP 的访谈分析，用于提取可操作的洞察。

**能力：**
- 痛点提取及严重程度评估
- 功能需求识别与分类
- Jobs-to-be-done 模式识别
- 各章节情感分析
- 主题与引文提取
- 竞品提及检测

**命令：**
```bash
# 分析访谈记录
python scripts/customer_interview_analyzer.py interview.txt

# 用于聚合的 JSON 输出
python scripts/customer_interview_analyzer.py interview.txt json
```

---

## 输入/输出示例
→ 参见 references/input-output-examples.md 了解详情

## 集成点

兼容的工具和平台：

| 类别 | 平台 |
|----------|-----------|
| **分析** | Amplitude, Mixpanel, Google Analytics |
| **路线图规划** | ProductBoard, Aha!, Roadmunk, Productplan |
| **设计** | Figma, Sketch, Miro |
| **开发** | Jira, Linear, GitHub, Asana |
| **研究** | Dovetail, UserVoice, Pendo, Maze |
| **沟通** | Slack, Notion, Confluence |

**JSON 导出支持与大多数工具集成：**
```bash
# 导出用于 Jira 导入
python scripts/rice_prioritizer.py features.csv --output json > priorities.json

# 导出用于仪表板
python scripts/customer_interview_analyzer.py interview.txt json > insights.json
```

---

## 应避免的常见陷阱

| 陷阱 | 描述 | 预防措施 |
|---------|-------------|------------|
| **方案先行** | 在理解问题之前就急于开发功能 | 在每份 PRD 开头都写明问题陈述 |
| **分析瘫痪** | 过度研究而不发布 | 为研究阶段设置时间盒 (Time-box) |
| **功能工厂** | 发布功能却不衡量影响力 | 在构建之前定义成功指标 |
| **忽视技术债** | 未为平台健康分配时间 | 预留 20% 的容量用于维护 |
| **利益相关者意外** | 未能尽早且频繁地沟通 | 每周异步更新，每月演示 |
| **指标戏法** | 优化虚荣指标而非真实价值 | 将指标与交付的用户价值挂钩 |

---

## 最佳实践

**编写优秀的 PRD：**
- 从问题开始，而非方案
- 预先包含清晰的成功指标
- 明确说明哪些不在范围内
- 使用视觉效果（线框图、流程图、图表）
- 将技术细节留在附录中
- 对所有更改进行版本控制

**有效的优先级排序：**
- 将快速获胜与战略豪赌相结合
- 考虑延迟的机会成本
- 考虑功能之间的依赖关系
- 为意外工作预留 20% 的缓冲
- 每季度重新审视优先级
- 结合背景沟通决策

**客户发现：**
- 询问五个“为什么”以找到根本原因
- 关注过去的行为，而非未来的意图
- 避免引导性问题（如“难道你不喜欢……”）
- 在用户的自然环境中进行访谈
- 观察情感反应（痛苦 = 机会）
- 用定量数据验证定性结论

---

## 快速参考

```bash
# 优先级排序
python scripts/rice_prioritizer.py features.csv --capacity 15

# 访谈分析
python scripts/customer_interview_analyzer.py interview.txt

# 生成示例数据
python scripts/rice_prioritizer.py sample

# JSON 输出
python scripts/rice_prioritizer.py features.csv --output json
python scripts/customer_interview_analyzer.py interview.txt json
```

---

## 参考文档

- `references/prd_templates.md` - 不同背景下的 PRD 模板
- `references/frameworks.md` - 详细的框架文档（RICE, MoSCoW, Kano, JTBD 等）
