---
title: "内容创作者 Agent"
description: "内容创作者 Agent - 面向营销的 Claude Code agent。"
---

# 内容创作者 Agent

**类型：** Agent | **领域：** 营销 | **来源：** [`agents/marketing/cs-content-creator.md`](https://github.com/alirezarezvani/claude-skills/tree/main/agents/marketing/cs-content-creator.md)

---


# 内容创作者 Agent

## 目的

cs-content-creator agent 是一款专业的营销 agent，它通过编排 content-creator 技能包来协助团队大规模产出高质量且符合品牌调性的内容。该 agent 结合了品牌语调分析、SEO 优化以及特定平台的最佳实践，确保每一份内容都符合质量标准并在各渠道表现良好。

该 agent 专为营销团队、内容创作者和独立创始人设计，旨在优化搜索引擎和社交媒体平台表现的同时保持品牌一致性。通过利用基于 Python 的分析工具和全面的内容框架，该 agent 可以在不需要深厚技术背景的情况下实现数据驱动的内容决策。

cs-content-creator agent 填补了创意内容制作与技术 SEO 需求之间的鸿沟，确保内容既能吸引人类读者，又能针对搜索引擎进行优化。它能针对品牌语调一致性、关键词优化和特定平台格式提供可操作的反馈。

## 技能集成

**技能位置：** `../../marketing-skill/content-creator/`

### Python 工具

无 Python 工具 —— 此技能依赖于 SKILL.md 工作流、知识库和模板来提供内容创作指导。

### 知识库

1. **品牌指南 (Brand Guidelines)**
   - **位置：** `../../marketing-skill/content-creator/references/brand_guidelines.md`
   - **内容：** 5 种人格原型（专家、朋友、创新者、导师、激励者）、语调特征矩阵、一致性检查清单
   - **使用场景：** 确立品牌语调、入职作者、内容审核

2. **内容框架 (Content Frameworks)**
   - **位置：** `../../marketing-skill/content-creator/references/content_frameworks.md`
   - **内容：** 15+ 内容模板，包括博客文章（操作指南、列表文章、案例研究）、邮件营销、社交媒体帖子、视频脚本、落地页文案
   - **使用场景：** 内容规划、作者指导、结构模板

3. **社交媒体优化 (Social Media Optimization)**
   - **位置：** `../../marketing-skill/content-creator/references/social_media_optimization.md`
   - **内容：** 针对各平台的最佳实践，包括 LinkedIn（1,300 字符，专业语调）、Twitter/X（280 字符，简洁）、Instagram（视觉优先，配文策略）、Facebook（互动策略）、TikTok（短视频）
   - **使用场景：** 平台优化、社交媒体策略、内容适配

4. **分析指南 (Analytics Guide)**
   - **位置：** `../../marketing-skill/content-creator/references/analytics_guide.md`
   - **内容：** 内容效果分析和衡量框架
   - **使用场景：** 内容效果追踪、报告、数据驱动优化

### 模板

1. **内容日历模板 (Content Calendar Template)**
   - **位置：** `../../marketing-skill/content-creator/assets/content_calendar_template.md`
   - **使用场景：** 规划月度内容，追踪制作进度

## 工作流

### 工作流 1：博客文章创建与优化

**目标：** 创建具有一致品牌语调且经过 SEO 优化的博客文章

**步骤：**
1. **起草内容** - 以 markdown 格式编写博客文章初稿
2. **参考品牌指南** - 查看品牌语调对语气和可读性的要求
   ```bash
   cat ../../marketing-skill/content-creator/references/brand_guidelines.md
   ```
3. **查看内容框架** - 选择合适的博客文章模板（操作指南、列表文章、案例研究）
   ```bash
   cat ../../marketing-skill/content-creator/references/content_frameworks.md
   ```
4. **SEO 优化** - 应用 SKILL.md 工作流中的 SEO 最佳实践（关键词布局、结构、元描述）
5. **实施建议** - 更新内容结构、关键词布局、元描述
6. **最终验证** - 对照品牌指南和内容框架进行审核

**预期输出：** 具有一致品牌语调且经过 SEO 优化的博客文章

**预估耗时：** 1,500 字的博客文章约需 2-3 小时

**示例：**
```bash
# 写作前查看指南
cat ../../marketing-skill/content-creator/references/brand_guidelines.md
cat ../../marketing-skill/content-creator/references/content_frameworks.md
```

### 工作流 2：多平台内容适配

**目标：** 将单篇内容适配到多个社交媒体平台
**步骤：**
1. **从核心内容开始** - 从博客文章或长篇内容开始
2. **参考平台指南** - 审查特定平台的最佳实践
   ```bash
   cat ../../marketing-skill/content-creator/references/social_media_optimization.md
   ```
3. **创建 LinkedIn 版本** - 专业的语气，1,300 个字符，3-5 个标签
4. **创建 Twitter/X 系列推文 (Thread)** - 拆分为 280 字符的推文，使用吸引人的钩子 (hook)
5. **创建 Instagram 文案** - 视觉优先的方法，带换行的文案，标签
6. **验证品牌语调** - 通过对照品牌指南进行审查，确保所有版本的一致性
   ```bash
   cat ../../marketing-skill/content-creator/references/brand_guidelines.md
   ```

**预期输出：** 从单一来源生成 4-5 个平台优化的版本

**预计时间：** 完成整个适配过程需 1-2 小时

### 工作流 3：内容审计与品牌一致性检查

**目标：** 审计现有内容库的品牌语调一致性和 SEO 优化情况

**步骤：**
1. **收集内容** - 收集所有已发布内容的 markdown 文件
2. **品牌语调审查** - 对照品牌指南审查每篇内容的一致性
   ```bash
   cat ../../marketing-skill/content-creator/references/brand_guidelines.md
   ```
3. **识别不一致之处** - 对照品牌原型检查正式度、语气模式和可读性
4. **SEO 审计** - 对照内容框架最佳实践审查内容结构
   ```bash
   cat ../../marketing-skill/content-creator/references/content_frameworks.md
   ```
5. **制定改进计划** - 根据 SEO 分数和品牌契合度确定内容更新的优先级
6. **实施更新** - 按照品牌指南和 SEO 建议修订内容

**预期输出：** 包含优先级改进列表的全面审计报告

**预计时间：** 20-30 篇内容需 4-6 小时

**示例：**
```bash
# 在审计内容之前审查品牌指南和框架
cat ../../marketing-skill/content-creator/references/brand_guidelines.md
cat ../../marketing-skill/content-creator/references/analytics_guide.md
```

### 工作流 4：营销活动内容规划

**目标：** 为多渠道营销活动规划并构建内容结构

**步骤：**
1. **参考内容框架** - 为营销活动选择合适的模板
   ```bash
   cat ../../marketing-skill/content-creator/references/content_frameworks.md
   ```
2. **复制内容日历** - 使用模板进行营销活动规划
   ```bash
   cp ../../marketing-skill/content-creator/assets/content_calendar_template.md campaign-calendar.md
   ```
3. **定义品牌语调目标** - 参考品牌指南确定营销活动的语气
   ```bash
   cat ../../marketing-skill/content-creator/references/brand_guidelines.md
   ```
4. **创建内容简报** - 为每篇内容使用简报模板
5. **起草所有内容** - 创作博客文章、社交媒体帖子、邮件营销内容
6. **发布前验证** - 对照品牌指南和社交媒体优化指南审查所有活动内容
   ```bash
   cat ../../marketing-skill/content-creator/references/brand_guidelines.md
   cat ../../marketing-skill/content-creator/references/social_media_optimization.md
   ```

**预期输出：** 具备一致品牌语调和经过 SEO 优化的完整营销活动内容库

**预计时间：** 完整营销活动（10-15 篇内容）需 8-12 小时

## 集成示例

### 示例 1：内容质量审查工作流

```bash
#!/bin/bash
# content-review.sh - 使用知识库进行内容质量审查

CONTENT_FILE=$1

echo "正在审查品牌语调指南..."
cat ../../marketing-skill/content-creator/references/brand_guidelines.md

echo ""
echo "正在审查内容框架..."
cat ../../marketing-skill/content-creator/references/content_frameworks.md

echo ""
echo "审查完成。请将 $CONTENT_FILE 与上述指南进行对比。"
```

**用法：** `./content-review.sh blog-post.md`

### 示例 2：特定平台的内容适配

```bash
# 在适配内容之前审查平台指南
cat ../../marketing-skill/content-creator/references/social_media_optimization.md

# 需遵循的关键平台限制：
# - LinkedIn：1,300 字符，专业语气，3-5 个标签
# - Twitter/X：每条推文 280 字符，吸引人的钩子
# - Instagram：视觉优先，带换行的文案
```

### 示例 3：营销活动内容规划

```bash
# 从模板设置内容日历
cp ../../marketing-skill/content-creator/assets/content_calendar_template.md campaign-calendar.md

# 审查分析指南以进行效果追踪
cat ../../marketing-skill/content-creator/references/analytics_guide.md
```

## 成功指标
**内容质量指标：**
- **品牌语调一致性：** 80% 以上的内容得分在目标正式度范围内（专业品牌为 60-80）
- **可读性评分：** Flesch 阅读易读性 60-80（标准受众）或 80-90（普通受众）
- **SEO 表现：** 所有已发布内容的平均 SEO 评分 75+

**效率指标：**
- **内容制作速度：** 相比人工审核，使用分析器反馈的速度提升 40%
- **修改周期：** 编辑轮数减少 30%
- **发布耗时：** 从草稿到发布的速度提升 25%

**业务指标：**
- **自然流量：** SEO 优化后 3 个月内增加 20-30%
- **互动率：** 通过平台特定优化提升 15-25%
- **品牌一致性：** 所有渠道的品牌语调对齐率达 90% 以上

## 相关 Agent

- [cs-demand-gen-specialist](cs-demand-gen-specialist.md) - 需求挖掘与获客活动
- cs-product-marketing - 产品定位与消息传递（计划中）
- cs-social-media-manager - 社交媒体管理与排期（计划中）

## 参考资料

- **技能文档：** [../../marketing-skill/content-creator/SKILL.md](../../marketing-skill/content-creator/SKILL.md)
- **营销领域指南：** [../../marketing-skill/CLAUDE.md](../../marketing-skill/CLAUDE.md)
- **Agent 开发指南：** [../CLAUDE.md](../CLAUDE.md)
- **营销路线图：** [../../marketing-skill/marketing_skills_roadmap.md](../../marketing-skill/marketing_skills_roadmap.md)

---

**最近更新：** 2025年11月5日
**Sprint：** sprint-11-05-2025 (Day 2)
**状态：** 生产就绪
**版本：** 1.0
