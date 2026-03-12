---
title: "分析测试覆盖率缺口"
description: "分析测试覆盖率缺口 - 来自工程（核心）领域的 Claude Code 技能。"
---

# 分析测试覆盖率缺口

**领域：** 工程（核心） | **技能：** `coverage` | **来源：** [`engineering-team/playwright-pro/skills/coverage/SKILL.md`](https://github.com/alirezarezvani/claude-skills/tree/main/engineering-team/playwright-pro/skills/coverage/SKILL.md)

---


# 分析测试覆盖率缺口

映射应用程序中所有可测试的表面，并识别哪些已测试、哪些缺失。

## 步骤

### 1. 映射应用程序表面

使用 `Explore` 子代理进行编目：

**路由/页面：**
- 扫描路由定义（Next.js `app/`、React Router 配置、Vue Router 等）
- 列出所有面向用户的页面及其路径

**组件：**
- 识别交互式组件（表单、模态框、下拉菜单、表格）
- 记录具有复杂状态逻辑的组件

**API 端点：**
- 扫描 API 路由文件或后端控制器
- 列出所有端点及其方法

**用户流程：**
- 识别关键路径：auth、checkout、onboarding、核心功能
- 映射多步骤工作流

### 2. 映射现有测试

扫描所有 `*.spec.ts` / `*.spec.js` 文件：

- 提取覆盖了哪些页面/路由（通过 `page.goto()` 调用）
- 提取测试了哪些组件（通过 locator 使用情况）
- 提取模拟或请求了哪些 API 端点
- 统计每个区域的测试数量

### 3. 生成覆盖率矩阵

```
## 覆盖率矩阵

| 区域 | 路由 | 测试数量 | 状态 |
|---|---|---|---|
| Auth | /login | 5 | ✅ 已覆盖 |
| Auth | /register | 0 | ❌ 缺失 |
| Auth | /forgot-password | 0 | ❌ 缺失 |
| Dashboard | /dashboard | 3 | ⚠️ 部分覆盖（无错误状态） |
| Settings | /settings | 0 | ❌ 缺失 |
| Checkout | /checkout | 8 | ✅ 已覆盖 |
```

### 4. 优先级排序缺口

根据业务影响对未覆盖区域进行排名：

1. **致命 (Critical)** — auth、payment、核心功能 → 优先测试
2. **高 (High)** — 面向用户的 CRUD、搜索、导航
3. **中 (Medium)** — 设置、偏好、边缘情况
4. **低 (Low)** — 静态页面、关于、条款

### 5. 建议测试计划

针对每个缺口，建议：
- 所需测试数量
- 使用 `templates/` 中的哪个模板
- 预估工作量（快速/中等/复杂）

```
## 推荐测试计划

### 优先级 1：致命
1. /register (4 个测试) — 使用 auth/registration 模板 — 快速
2. /forgot-password (3 个测试) — 使用 auth/password-reset 模板 — 快速

### 优先级 2：高
3. /settings (4 个测试) — 使用 settings/ 模板 — 中等
4. Dashboard 错误状态 (2 个测试) — 使用 dashboard/data-loading 模板 — 快速
```

### 6. 自动生成（可选）

询问用户：“是否为前 N 个缺口生成测试？[是/否/选择特定项]”

如果选择“是”，则针对每个缺口使用推荐模板调用 `/pw:generate`。

## 输出

- 覆盖率矩阵（表格格式）
- 覆盖率百分比估算
- 带有工作量估算的优先级缺口列表
- 自动生成缺失测试的选项
