# 产品团队技能集 (Product Team Skills Collection)

**8 个生产就绪的产品技能**，涵盖产品管理、敏捷交付、战略、UX 研究、设计系统、竞品分析、落地页以及 SaaS 脚手架。

---

## 概览

- **8 个技能**，涵盖从需求发现到交付的完整产品生命周期
- **9 个 Python 自动化工具**（仅限标准库，零依赖）
- **4 个 Agent**，在产品工作流中编排技能
- **5 个 slash command**，用于快速访问常用操作

---

## 技能目录

### 1. Product Manager Toolkit
**Python 工具：** `rice_prioritizer.py`, `customer_interview_analyzer.py`

包含投资组合分析的 RICE 优先级排序、客户访谈 NLP 分析、PRD 模板和探索框架。

### 2. Agile Product Owner
**Python 工具：** `user_story_generator.py`

符合 INVEST 原则的用户故事生成、包含容量分配的迭代计划、Epic 拆解和验收标准。

### 3. Product Strategist
**Python 工具：** `okr_cascade_generator.py`

OKR 层级生成（从公司到产品再到团队）、一致性评分以及 5 个战略模板。

### 4. UX Researcher Designer
**Python 工具：** `persona_generator.py`

数据驱动的用户画像生成、旅程地图框架、可用性测试方案和同理心地图。

### 5. UI Design System
**Python 工具：** `design_token_generator.py`

基于品牌色的 Design Token 生成（CSS、JSON、SCSS）、排版比例、间距网格和响应式断点。

### 6. Competitive Teardown
**Python 工具：** `competitive_matrix_builder.py`

12 维度的竞争评分、功能矩阵、SWOT 分析、定位地图和利益相关者演示文稿。

### 7. Landing Page Generator
**Python 工具：** `landing_page_scaffolder.py`

使用 Tailwind CSS 的 Next.js/React TSX 组件、4 种设计风格、文案框架（PAS、AIDA、BAB）、SEO 优化。还支持 HTML 输出。

### 8. SaaS Scaffolder
**Python 工具：** `project_bootstrapper.py`

包含 Next.js、TypeScript、身份验证（NextAuth/Clerk/Supabase）、支付（Stripe/Lemon Squeezy）和 Docker 的生产级 SaaS 模板。

---

## Slash Command

| 命令 | 脚本 | 用途 |
|---------|--------|---------|
| `/rice` | `rice_prioritizer.py` | 功能优先级排序 |
| `/okr` | `okr_cascade_generator.py` | OKR 层级生成 |
| `/persona` | `persona_generator.py` | 用户画像生成 |
| `/user-story` | `user_story_generator.py` | 用户故事生成 |
| `/competitive-matrix` | `competitive_matrix_builder.py` | 竞争分析 |

---

## 快速开始

```bash
# 优先级排序待办事项
python product-manager-toolkit/scripts/rice_prioritizer.py features.csv --capacity 20

# 为迭代生成用户故事
python agile-product-owner/scripts/user_story_generator.py sprint 30

# 创建 OKR 层级
python product-strategist/scripts/okr_cascade_generator.py growth

# 生成用户画像
python ux-researcher-designer/scripts/persona_generator.py

# 生成 Design Token
python ui-design-system/scripts/design_token_generator.py "#0066CC" modern css

# 竞争分析
python competitive-teardown/scripts/competitive_matrix_builder.py competitors.json

# 构建落地页脚手架 (TSX + Tailwind)
python landing-page-generator/scripts/landing_page_scaffolder.py config.json --format tsx

# 初始化一个 SaaS 项目
python saas-scaffolder/scripts/project_bootstrapper.py config.json
```

---

## Agent

| Agent | 编排的技能 |
|-------|-------------------|
| `cs-product-manager` | 全部 8 个产品技能 |
| `cs-agile-product-owner` | Agile product owner + product manager toolkit |
| `cs-product-strategist` | Product strategist + competitive teardown |
| `cs-ux-researcher` | UX researcher + product manager toolkit + UI design system |

---

**最后更新：** 2026年3月10日
**版本：** v2.1.2
**已部署技能：** 8/8 生产就绪
**工具总数：** 9 个 Python 自动化工具
