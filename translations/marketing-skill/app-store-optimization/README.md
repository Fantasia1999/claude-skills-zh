# 应用商店优化 (ASO) 技能

**版本**: 1.0.0
**最后更新**: 2025年11月7日
**作者**: Claude Skills Factory

## 概述

这是一个综合性的应用商店优化 (ASO) 技能，提供了在 Apple App Store 和 Google Play Store 上研究、优化及跟踪移动应用性能的完整能力。此技能使应用开发者和营销人员能够在竞争激烈的应用市场中最大限度地提高应用的可见性、下载量和成功率。

## 此技能的作用

该技能在七个关键领域提供端到端的 ASO 能力：

1. **研究与分析**：关键词研究、竞品分析、市场趋势、评论情感分析
2. **元数据优化**：标题、描述、带有平台特定字符限制的关键词
3. **转化优化**：A/B 测试框架、视觉资产优化
4. **评分与评论管理**：情感分析、回复策略、问题识别
5. **发布与更新策略**：发布前检查清单、时机优化、更新规划
6. **分析与跟踪**：ASO 评分、关键词排名、性能基准测试
7. **本地化**：多语言策略、翻译管理、ROI 分析

## 核心功能

### 详尽的关键词研究
- 搜索量与竞争分析
- 长尾关键词挖掘
- 竞品关键词提取
- 关键词难度评分
- 战略优先级排序

### 特定平台的元数据优化
- **Apple App Store**:
  - 标题 (30 字符)
  - 副标题 (30 字符)
  - 宣传文本 (170 字符)
  - 描述 (4000 字符)
  - 关键词字段 (100 字符)
- **Google Play Store**:
  - 标题 (50 字符)
  - 短描述 (80 字符)
  - 完整描述 (4000 字符)
- 字符限制验证
- 关键词密度分析
- 多种优化策略

### 竞品情报
- 自动竞品发现
- 元数据策略分析
- 视觉资产评估
- 差距识别
- 竞争定位

### ASO 健康评分
- 0-100 综合得分
- 四个类别的细分（元数据、评分、关键词、转化）
- 优势与劣势识别
- 优先行动建议
- 预期影响评估

### 科学的 A/B 测试
- 测试设计与假设制定
- 样本量计算
- 统计显著性分析
- 时长估算
- 实施建议

### 全球本地化
- 市场优先级划分（Tier 1/2/3）
- 翻译成本估算
- 按语言划分的字符限制调整
- 文化关键词考量
- ROI 分析

### 评论智能
- 情感分析
- 共同主题提取
- Bug 与问题识别
- 功能请求聚类
- 专业回复模板

### 发布规划
- 特定平台的检查清单
- 时间线生成
- 合规性验证
- 最佳发布时机建议
- 季节性活动规划

## Python 模块

此技能包含 8 个强大的 Python 模块：

### 1. keyword_analyzer.py
**用途**: 分析关键词的搜索量、竞争程度和相关性

**核心函数**:
- `analyze_keyword()`: 单个关键词分析
- `compare_keywords()`: 多个关键词对比与排名
- `find_long_tail_opportunities()`: 生成长尾词变体
- `calculate_keyword_density()`: 分析文本中的关键词使用情况
- `extract_keywords_from_text()`: 从评论/描述中提取关键词

### 2. metadata_optimizer.py
**用途**: 优化标题、描述、关键词并进行字符限制验证

**核心函数**:
- `optimize_title()`: 生成最佳标题选项
- `optimize_description()`: 创建以转化为核心的描述
- `optimize_keyword_field()`: 最大化利用 Apple 的 100 字符关键词字段
- `validate_character_limits()`: 确保符合平台规范
- `calculate_keyword_density()`: 分析关键词集成度

### 3. competitor_analyzer.py
**用途**: 分析竞品的 ASO 策略

**核心函数**:
- `analyze_competitor()`: 单个竞品深度分析
- `compare_competitors()`: 多个竞品对比分析
- `identify_gaps()`: 寻找竞争机会
- `_calculate_competitive_strength()`: 为竞品 ASO 质量评分

### 4. aso_scorer.py
**用途**: 计算综合 ASO 健康评分

**核心函数**:
- `calculate_overall_score()`: 0-100 ASO 健康评分
- `score_metadata_quality()`: 评估元数据优化质量
- `score_ratings_reviews()`: 评估评分质量与数量
- `score_keyword_performance()`: 分析排名位置
- `score_conversion_metrics()`: 评估转化率
- `generate_recommendations()`: 优先改进建议

### 5. ab_test_planner.py
**用途**: 为 ASO 元素规划和跟踪 A/B 测试

**核心函数**:
- `design_test()`: 创建测试假设与结构
- `calculate_sample_size()`: 确定所需的访客数量
- `calculate_significance()`: 评估统计有效性
- `track_test_results()`: 监测正在进行的测试
- `generate_test_report()`: 创建综合测试报告

### 6. localization_helper.py
**用途**: 管理多语言 ASO 优化

**核心函数**:
- `identify_target_markets()`: 确定本地化市场的优先级
- `translate_metadata()`: 适配不同语言的元数据
- `adapt_keywords()`: 文化相关的关键词适配
- `validate_translations()`: 翻译字符限制验证
- `calculate_localization_roi()`: 估算投资回报

### 7. review_analyzer.py
**用途**: 分析用户评论以获得可行动的见解

**核心函数**:
- `analyze_sentiment()`: 计算情感分布
- `extract_common_themes()`: 识别频繁出现的主题
- `identify_issues()`: 发现 Bug 和问题
- `find_feature_requests()`: 提取想要的功能
- `track_sentiment_trends()`: 监测情感随时间的变化
- `generate_response_templates()`: 创建评论回复

### 8. launch_checklist.py
**用途**: 生成完整的发布和更新检查清单

**核心函数**:
- `generate_prelaunch_checklist()`: 完整的提交验证
- `validate_app_store_compliance()`: 检查应用商店指南合规性
- `create_update_plan()`: 规划更新频率
- `optimize_launch_timing()`: 推荐发布日期
- `plan_seasonal_campaigns()`: 识别季节性机会

## 安装

### 对于 Claude Code (桌面版/CLI)

#### 项目级安装
```bash
# 将技能文件夹复制到项目
cp -r app-store-optimization /path/to/your/project/.claude/skills/

# 在该项目中工作时，Claude 会自动加载此技能
```

#### 用户级安装 (在所有项目中可用)
```bash
# 将技能文件夹复制到用户级技能目录
cp -r app-store-optimization ~/.claude/skills/

# Claude 将在你的所有项目中加载此技能
```

### 对于 Claude Apps (浏览器版)

1. 使用 `skill-creator` 技能来导入此技能
2. 或通过 Claude Apps 界面手动导入

### 验证

验证安装：
```bash
# 检查技能文件夹是否存在
ls ~/.claude/skills/app-store-optimization/

# 你应该看到：
# SKILL.md
# keyword_analyzer.py
# metadata_optimizer.py
# competitor_analyzer.py
# aso_scorer.py
# ab_test_planner.py
# localization_helper.py
# review_analyzer.py
# launch_checklist.py
# sample_input.json
# expected_output.json
# HOW_TO_USE.md
# README.md
```

## 使用示例

### 示例 1：完整的关键词研究

```
嘿 Claude，我刚添加了 "app-store-optimization" 技能。你能为我的健身应用研究关键词吗？我的目标人群是寻找居家锻炼、瑜伽和饮食计划的人。请分析 Nike Training Club 和 Peloton 等顶级竞品。
```

**Claude 会做什么**:
- 使用 `keyword_analyzer.py` 研究关键词
- 使用 `competitor_analyzer.py` 分析 Nike Training Club 和 Peloton
- 提供按搜索量和竞争程度排序的关键词列表
- 识别差距和长尾词机会
- 推荐用于标题的主要关键词和用于描述的次要关键词

### 示例 2：优化应用商店元数据

```
嘿 Claude，我刚添加了 "app-store-optimization" 技能。请为我的应用优化 Apple App Store 和 Google Play Store 的元数据：
- 应用名称：FitFlow
- 类别：健康与健身
- 功能：AI 锻炼计划、营养跟踪、进步照片
- 关键词：健身应用、锻炼规划、居家健身
```

**Claude 会做什么**:
- 使用 `metadata_optimizer.py` 创建优化的标题（多个选项）
- 生成针对特定平台的描述（短描述和完整描述）
- 优化 Apple 的 100 字符关键词字段
- 验证所有字符限制
- 计算关键词密度
- 提供优化前后的对比

### 示例 3：计算 ASO 健康评分

```
嘿 Claude，我刚添加了 "app-store-optimization" 技能。请计算我应用的 ASO 评分：
- 平均评分：4.3 星 (8,200 个评分)
- 前 10 名关键词数：4
- 前 50 名关键词数：15
- 转化率：3.8%
- 标题："FitFlow - Home Workouts"
- 描述：1,500 字符，包含 3 次关键词提及
```

**Claude 会做什么**:
- 使用 `aso_scorer.py` 计算综合得分 (0-100)
- 按类别拆分（元数据：X/25，评分：X/25，关键词：X/25，转化：X/25）
- 识别优势与劣势
- 生成优先改进建议
- 评估改进后的预期影响

### 示例 4：A/B 测试规划

```
嘿 Claude，我刚添加了 "app-store-optimization" 技能。我想对我的应用图标进行 A/B 测试。我目前的转化率是 4.2%。我需要多少访客，以及测试应该运行多久？
```

**Claude 会做什么**:
- 使用 `ab_test_planner.py` 设计测试
- 计算所需的样本量（基于最小可检测效应）
- 估算低/中/高流量场景下的测试时长
- 提供测试结构和成功指标
- 解释如何分析结果

### 示例 5：评论情感分析

```
嘿 Claude，我刚添加了 "app-store-optimization" 技能。请分析我最近的 500 条评论并告诉我：
- 整体情感倾向
- 最常见的投诉
- 顶级功能请求
- 需要立即修复的 Bug
```

**Claude 会做什么**:
- 使用 `review_analyzer.py` 处理评论
- 计算情感分布
- 提取共同主题
- 识别并排定问题的优先级
- 聚类功能请求
- 生成回复模板

### 示例 6：发布前检查清单

```
嘿 Claude，我刚添加了 "app-store-optimization" 技能。请为两个应用商店生成一份完整的发布前检查清单。我的发布日期是 2026年3月15日。
```

**Claude 会做什么**:
- 使用 `launch_checklist.py` 生成检查清单
- 创建 Apple App Store 检查清单（元数据、资产、技术、法律）
- 创建 Google Play Store 检查清单（元数据、资产、技术、法律）
- 添加通用检查清单（营销、QA、支持）
- 生成带有里程碑的时间线
- 计算完成百分比

## 最佳实践

### 关键词研究
1. 从 20-30 个种子关键词开始
2. 分析你所在类别的前 5 名竞品
3. 平衡高搜索量词和长尾关键词
4. 相关性优先于搜索量
5. 每季度更新一次关键词研究

### 元数据优化
1. 将关键词放在标题的前部（前 15 个字符最重要）
2. 利用每一个可用字符（不要浪费空间）
3. 首先为人类编写，其次为搜索引擎编写
4. 在正式提交前对重大更改进行 A/B 测试
5. 每次重大版本发布时更新描述

### A/B 测试
1. 每次只测试一个元素（图标 vs 屏幕截图 vs 标题）
2. 运行测试直到达到统计显著性（90%+ 置信度）
3. 首先测试高影响元素（图标的影响最大）
4. 保证足够的时长（至少 1 周，最好 2-3 周）
5. 记录学习心得以便于未来的测试

### 本地化
1. 从前 5 个收入市场开始（美国、中国、日本、德国、英国）
2. 使用专业翻译，不要使用机器翻译
3. 由母语人士测试翻译
4. 根据文化背景调整关键词
5. 按市场监控 ROI

### 评论管理
1. 在 24-48 小时内回复评论
2. 始终保持专业，即使面对差评
3. 针对提出的具体问题进行回应
4. 感谢用户的正面反馈
5. 利用见解来排定产品改进的优先级

## 技术要求

- **Python**: 3.7+ (用于运行 Python 模块)
- **平台支持**: Apple App Store, Google Play Store
- **数据格式**: JSON 输入/输出
- **依赖项**: 仅标准库（不需要外部包）

## 局限性

### 数据依赖
- 关键词搜索量为估算值（无 Apple/Google 官方数据）
- 竞品数据仅限于公开可获得的信息
- 评论分析需要访问公开评论
- 新应用可能无法获得历史数据

### 平台约束
- Apple: 元数据更改需要提交应用审核（宣传文本除外）
- Google: 元数据更改需要 1-2 小时才能被索引
- A/B 测试需要大量流量才能达到统计显著性
- 商店算法是私有的，且会在不通知的情况下更改

### 范围
- 不包括付费用户获取 (ASA, Google Ads)
- 不涵盖应用内分析的实施
- 不处理技术性的应用开发
- 专注于有机发现和转化优化

## 故障排除

### 问题：找不到 Python 模块
**解决**: 确保所有 .py 文件与 SKILL.md 位于同一目录中

### 问题：字符限制验证失败
**解决**: 检查你是否使用了正确的平台参数（'apple' 或 'google'）

### 问题：关键词研究返回结果有限
**解决**: 提供更多关于你的应用、功能和目标受众的背景信息

### 问题：ASO 评分似乎不准确
**解决**: 确保你提供了准确的指标（评分、关键词排名、转化率）

## 版本历史

### 版本 1.0.0 (2025年11月7日)
- 初始版本发布
- 包含 8 个具有全面 ASO 能力的 Python 模块
- 支持 Apple App Store 和 Google Play Store
- 关键词研究、元数据优化、竞品分析
- ASO 评分、A/B 测试、本地化、评论分析
- 发布规划和季节性活动工具

## 支持与反馈

此技能旨在帮助应用开发者和营销人员在竞争激烈的应用市场中取得成功。为了获得最佳效果：

1. 提供关于你应用的详细背景
2. 如果有，请包含具体的指标数据
3. 提出后续问题以获得澄清
4. 根据结果进行迭代

## 致谢

由 Claude Skills Factory 开发
基于行业标准的 ASO 最佳实践
平台要求更新至 2025 年 11 月

## 许可证

此技能按“原样”提供，用于 Claude Code 和 Claude Apps。根据你的具体用例，按需自定义和扩展。

---

**准备好优化你的应用了吗？** 从关键词研究开始，然后进行元数据优化，最后通过 A/B 测试实现持续改进。该技能可以处理从发布前规划到持续优化的所有事务。

有关详细的使用示例，请参阅 [HOW_TO_USE.md](HOW_TO_USE.md)。
