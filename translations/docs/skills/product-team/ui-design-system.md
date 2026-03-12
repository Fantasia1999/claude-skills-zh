---
title: "UI 设计系统"
description: "UI 设计系统 - 来自产品领域的 Claude Code 技能。"
---

# UI 设计系统

**领域：** 产品 | **技能：** `ui-design-system` | **来源：** [`product-team/ui-design-system/SKILL.md`](https://github.com/alirezarezvani/claude-skills/tree/main/product-team/ui-design-system/SKILL.md)

---


# UI 设计系统

生成设计令牌、创建调色板、计算排版比例、构建组件系统并准备开发者交付文档。

---

## 目录

- [触发词](#trigger-terms)
- [工作流](#workflows)
  - [工作流 1：生成设计令牌](#workflow-1-generate-design-tokens)
  - [工作流 2：创建组件系统](#workflow-2-create-component-system)
  - [工作流 3：响应式设计](#workflow-3-responsive-design)
  - [工作流 4：开发者交付](#workflow-4-developer-handoff)
- [工具参考](#tool-reference)
- [快速参考表](#quick-reference-tables)
- [知识库](#knowledge-base)

---

## 触发词

当您需要执行以下操作时，请使用此技能：

- "生成设计令牌" (generate design tokens)
- "创建调色板" (create color palette)
- "构建排版比例" (build typography scale)
- "计算间距系统" (calculate spacing system)
- "创建设计系统" (create design system)
- "生成 CSS 变量" (generate CSS variables)
- "导出 SCSS 令牌" (export SCSS tokens)
- "设置组件架构" (set up component architecture)
- "编写组件库文档" (document component library)
- "计算响应式断点" (calculate responsive breakpoints)
- "准备开发者交付" (prepare developer handoff)
- "将品牌颜色转换为调色板" (convert brand color to palette)
- "检查 WCAG 对比度" (check WCAG contrast)
- "构建 8pt 网格系统" (build 8pt grid system)

---

## 工作流

### 工作流 1：生成设计令牌

**场景：** 您拥有品牌颜色，需要一套完整的设计令牌系统。

**步骤：**

1. **确定品牌颜色和风格**
   - 品牌主色（十六进制格式）
   - 风格偏好：`modern` | `classic` | `playful`

2. **使用脚本生成令牌**
   ```bash
   python scripts/design_token_generator.py "#0066CC" modern json
   ```

3. **检查生成的类别**
   - 颜色 (Colors)：主色 (primary)、辅色 (secondary)、中性色 (neutral)、语义色 (semantic)、表面色 (surface)
   - 排版 (Typography)：fontFamily, fontSize, fontWeight, lineHeight
   - 间距 (Spacing)：基于 8pt 网格的比例 (0-64)
   - 边框 (Borders)：半径 (radius)、宽度 (width)
   - 阴影 (Shadows)：从 none 到 2xl
   - 动画 (Animation)：时长 (duration)、缓动 (easing)
   - 断点 (Breakpoints)：从 xs 到 2xl

4. **以目标格式导出**
   ```bash
   # CSS 自定义属性
   python scripts/design_token_generator.py "#0066CC" modern css > design-tokens.css

   # SCSS 变量
   python scripts/design_token_generator.py "#0066CC" modern scss > _design-tokens.scss

   # 用于 Figma/工具的 JSON
   python scripts/design_token_generator.py "#0066CC" modern json > design-tokens.json
   ```

5. **验证无障碍性**
   - 检查颜色对比度是否符合 WCAG AA 标准（普通文本 4.5:1，大文本 3:1）
   - 确认语义色已定义对应的对比色

---

### 工作流 2：创建组件系统

**场景：** 您需要使用设计令牌来构建组件库结构。

**步骤：**

1. **定义组件层级**
   - 原子 (Atoms)：Button, Input, Icon, Label, Badge
   - 分子 (Molecules)：FormField, SearchBar, Card, ListItem
   - 有机体 (Organisms)：Header, Footer, DataTable, Modal
   - 模板 (Templates)：DashboardLayout, AuthLayout

2. **将令牌映射到组件**

   | 组件 | 使用的令牌 |
   |-----------|-------------|
   | Button | colors, sizing, borders, shadows, typography |
   | Input | colors, sizing, borders, spacing |
   | Card | colors, borders, shadows, spacing |
   | Modal | colors, shadows, spacing, z-index, animation |

3. **定义变体模式**

   尺寸变体：
   ```
   sm: height 32px, paddingX 12px, fontSize 14px
   md: height 40px, paddingX 16px, fontSize 16px
   lg: height 48px, paddingX 20px, fontSize 18px
   ```

   颜色变体：
   ```
   primary: background primary-500, text white
   secondary: background neutral-100, text neutral-900
   ghost: background transparent, text neutral-700
   ```

4. **编写组件 API 文档**
   - 带有类型的 Props 接口
   - 变体选项
   - 状态处理（悬停、激活、聚焦、禁用）
   - 无障碍要求

5. **参考：** 参见 `references/component-architecture.md`

---

### 工作流 3：响应式设计

**场景：** 您需要断点、流式排版或响应式间距。

**步骤：**

1. **定义断点**

   | 名称 | 宽度 | 目标设备 |
   |------|-------|--------|
   | xs | 0 | 小型手机 |
   | sm | 480px | 大型手机 |
   | md | 640px | 平板电脑 |
   | lg | 768px | 小型笔记本电脑 |
   | xl | 1024px | 桌面电脑 |
   | 2xl | 1280px | 大屏幕 |

2. **计算流式排版**

   公式：`clamp(min, preferred, max)`

   ```css
   /* 视口在 320px 到 1200px 之间时，字号在 16px 到 24px 之间变化 */
   font-size: clamp(1rem, 0.5rem + 2vw, 1.5rem);
   ```

   预计算比例：
   ```css
   --fluid-h1: clamp(2rem, 1rem + 3.6vw, 4rem);
   --fluid-h2: clamp(1.75rem, 1rem + 2.3vw, 3rem);
   --fluid-h3: clamp(1.5rem, 1rem + 1.4vw, 2.25rem);
   --fluid-body: clamp(1rem, 0.95rem + 0.2vw, 1.125rem);
   ```

3. **设置响应式间距**

   | 令牌 | 手机端 | 平板端 | 桌面端 |
   |-------|--------|--------|---------|
   | --space-md | 12px | 16px | 16px |
   | --space-lg | 16px | 24px | 32px |
   | --space-xl | 24px | 32px | 48px |
   | --space-section | 48px | 80px | 120px |

4. **参考：** 参见 `references/responsive-calculations.md`

---

### 工作流 4：开发者交付
**场景：** 您需要将设计令牌（Design Tokens）交付给开发团队。

**步骤：**

1. **以所需格式导出令牌**
   ```bash
   # 针对 CSS 项目
   python scripts/design_token_generator.py "#0066CC" modern css

   # 针对 SCSS 项目
   python scripts/design_token_generator.py "#0066CC" modern scss

   # 针对 JavaScript/TypeScript
   python scripts/design_token_generator.py "#0066CC" modern json
   ```

2. **准备框架集成**

   **React + CSS 变量：**
   ```tsx
   import './design-tokens.css';

   <button className="btn btn-primary">点击</button>
   ```

   **Tailwind 配置：**
   ```javascript
   const tokens = require('./design-tokens.json');

   module.exports = {
     theme: {
       colors: tokens.colors,
       fontFamily: tokens.typography.fontFamily
     }
   };
   ```

   **styled-components：**
   ```typescript
   import tokens from './design-tokens.json';

   const Button = styled.button`
     background: ${tokens.colors.primary['500']};
     padding: ${tokens.spacing['2']} ${tokens.spacing['4']};
   `;
   ```

3. **与 Figma 同步**
   - 安装 Tokens Studio 插件
   - 导入 design-tokens.json
   - 令牌将自动与 Figma 样式同步

4. **交付检查清单**
   - [ ] 令牌文件已添加到项目
   - [ ] 构建流水线已配置
   - [ ] 主题/CSS 变量已导入
   - [ ] 组件库已对齐
   - [ ] 文档已生成

5. **参考：** 参见 `references/developer-handoff.md`

---

## 工具参考

### design_token_generator.py

根据品牌颜色生成完整的设计令牌系统。

| 参数 | 取值 | 默认值 | 描述 |
|----------|--------|---------|-------------|
| brand_color | 十六进制颜色 | #0066CC | 主要品牌颜色 |
| style | modern, classic, playful | modern | 设计风格预设 |
| format | json, css, scss, summary | json | 输出格式 |

**示例：**

```bash
# 生成 JSON 令牌（默认）
python scripts/design_token_generator.py "#0066CC"

# 带有 CSS 输出的经典（Classic）风格
python scripts/design_token_generator.py "#8B4513" classic css

# 有趣（Playful）风格的摘要视图
python scripts/design_token_generator.py "#FF6B6B" playful summary
```

**输出类别：**

| 类别 | 描述 | 关键值 |
|----------|-------------|------------|
| colors | 调色板 | primary, secondary, neutral, semantic, surface |
| typography | 字体系统 | fontFamily, fontSize, fontWeight, lineHeight |
| spacing | 8pt 网格 | 0-64 缩放, 语义化 (xs-3xl) |
| sizing | 组件尺寸 | container, button, input, icon |
| borders | 边框数值 | radius (按风格), width |
| shadows | 阴影样式 | none 到 2xl, inner |
| animation | 动效令牌 | duration, easing, keyframes |
| breakpoints | 响应式断点 | xs, sm, md, lg, xl, 2xl |
| z-index | 层级系统 | base 到 notification |

---

## 快速参考表

### 颜色阶梯生成

| 阶梯 | 亮度 | 饱和度 | 使用场景 |
|------|------------|------------|----------|
| 50 | 固定 95% | 30% | 微妙背景 |
| 100 | 固定 95% | 38% | 浅色背景 |
| 200 | 固定 95% | 46% | 悬停状态 |
| 300 | 固定 95% | 54% | 边框 |
| 400 | 固定 95% | 62% | 禁用状态 |
| 500 | 原始值 | 70% | 基础/默认颜色 |
| 600 | 原始值 × 0.8 | 78% | 悬停（深色） |
| 700 | 原始值 × 0.6 | 86% | 激活状态 |
| 800 | 原始值 × 0.4 | 94% | 文本 |
| 900 | 原始值 × 0.2 | 100% | 标题 |

### 字体排版缩放（1.25x 倍率）

| 尺寸 | 数值 | 计算方式 |
|------|-------|-------------|
| xs | 10px | 16 ÷ 1.25² |
| sm | 13px | 16 ÷ 1.25¹ |
| base | 16px | 基准 (Base) |
| lg | 20px | 16 × 1.25¹ |
| xl | 25px | 16 × 1.25² |
| 2xl | 31px | 16 × 1.25³ |
| 3xl | 39px | 16 × 1.25⁴ |
| 4xl | 49px | 16 × 1.25⁵ |
| 5xl | 61px | 16 × 1.25⁶ |

### WCAG 对比度要求

| 级别 | 普通文本 | 大文本 |
|-------|-------------|------------|
| AA | 4.5:1 | 3:1 |
| AAA | 7:1 | 4.5:1 |

大文本：≥18pt 常规体 或 ≥14pt 粗体

### 风格预设

| 维度 | 现代 (Modern) | 经典 (Classic) | 有趣 (Playful) |
|--------|--------|---------|---------|
| 无衬线字体 | Inter | Helvetica | Poppins |
| 等宽字体 | Fira Code | Courier | Source Code Pro |
| 默认圆角 | 8px | 4px | 16px |
| 阴影 | 分层、细腻 | 单层 | 柔和、明显 |

---

## 知识库

`references/` 中的详细参考指南：

| 文件 | 内容 |
|------|---------|
| `token-generation.md` | 颜色算法、HSV 空间、WCAG 对比度、字阶缩放 |
| `component-architecture.md` | 原子设计、命名规范、Props 模式 |
| `responsive-calculations.md` | 断点、流体排版、网格系统 |
| `developer-handoff.md` | 导出格式、框架配置、Figma 同步 |

---

## 验证检查清单

### 令牌生成
- [ ] 以十六进制格式提供品牌颜色
- [ ] 风格符合项目需求
- [ ] 所有令牌类别均已生成
- [ ] 语义化颜色包含对比度数值
### 组件系统
- [ ] 所有尺寸已实现 (sm, md, lg)
- [ ] 所有变体已实现 (primary, secondary, ghost)
- [ ] 所有状态正常工作 (hover, active, focus, disabled)
- [ ] 仅使用设计令牌 (无硬编码值)

### 无障碍
- [ ] 颜色对比度符合 WCAG AA
- [ ] 焦点指示器可见
- [ ] 触摸目标 ≥ 44×44px
- [ ] 使用了语义化 HTML 元素

### 开发交付
- [ ] 令牌以所需格式导出
- [ ] 框架集成已记录文档
- [ ] 设计工具已同步
- [ ] 组件文档已完成
