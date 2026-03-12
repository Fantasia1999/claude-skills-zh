---
title: "生成 Playwright 测试"
description: "生成 Playwright 测试 - 来自工程（核心）领域的 Claude Code 技能。"
---

# 生成 Playwright 测试

**领域：** 工程（核心） | **技能：** `generate` | **来源：** [`engineering-team/playwright-pro/skills/generate/SKILL.md`](https://github.com/alirezarezvani/claude-skills/tree/main/engineering-team/playwright-pro/skills/generate/SKILL.md)

---


# 生成 Playwright 测试

根据用户故事、URL、组件名称或功能描述生成生产就绪的 Playwright 测试。

## 输入

`$ARGUMENTS` 包含要测试的内容。例如：
- `"用户可以使用电子邮件和密码登录"`
- `"结账流程"`
- `"src/components/UserProfile.tsx"`
- `"带有过滤器的搜索页面"`

## 步骤

### 1. 了解目标

解析 `$ARGUMENTS` 以确定：
- **用户故事**：提取要验证的行为
- **组件路径**：读取组件源代码
- **页面/URL**：识别路由及其元素
- **功能名称**：映射到相关的应用区域

### 2. 探索代码库

使用 `Explore` 子代理收集上下文：

- 读取 `playwright.config.ts` 以获取 `testDir`、`baseURL`、`projects`
- 检查 `testDir` 中的现有测试，了解模式、fixture 和规范
- 如果提供了组件路径，读取组件以了解其 props、状态和交互
- 检查 `pages/` 中是否存在页面对象（Page Objects）
- 检查 `fixtures/` 中是否存在现有 fixture
- 检查身份验证设置（`auth.setup.ts` 或 `storageState` 配置）

### 3. 选择模板

检查此插件中的 `templates/` 以寻找匹配的模式：

| 如果测试内容为... | 加载模板路径 |
|---|---|
| 登录/身份验证流程 | `templates/auth/login.md` |
| CRUD 操作 | `templates/crud/` |
| 结账/支付 | `templates/checkout/` |
| 搜索/过滤 UI | `templates/search/` |
| 表单提交 | `templates/forms/` |
| 仪表板/数据 | `templates/dashboard/` |
| 设置页面 | `templates/settings/` |
| 新手指引流程 | `templates/onboarding/` |
| API 端点 | `templates/api/` |
| 可访问性 | `templates/accessibility/` |

使模板适应特定应用 —— 将 `{{placeholders}}` 替换为实际的选择器、URL 和数据。

### 4. 生成测试

遵循以下规则：

**结构：**
```typescript
import { test, expect } from '@playwright/test';
// 如果项目使用了自定义 fixture，请导入它们

test.describe('功能名称', () => {
  // 对相关行为进行分组

  test('应当 <预期行为>', async ({ page }) => {
    // 编排 (Arrange)：导航，设置状态
    // 执行 (Act)：执行用户操作
    // 断言 (Assert)：验证结果
  });
});
```

**定位器优先级**（优先使用第一个有效的）：
1. `getByRole()` — 按钮、链接、标题、表单元素
2. `getByLabel()` — 带有标签的表单字段
3. `getByText()` — 非交互式文本内容
4. `getByPlaceholder()` — 带有占位符文本的输入框
5. `getByTestId()` — 当语义化选项不可用时使用

**断言** — 始终坚持 Web 优先：
```typescript
// 推荐 — 自动重试
await expect(page.getByRole('heading')).toBeVisible();
await expect(page.getByRole('alert')).toHaveText('Success');

// 不推荐 — 无重试
const text = await page.textContent('.msg');
expect(text).toBe('Success');
```

**切勿使用：**
- `page.waitForTimeout()`
- `page.$(selector)` 或 `page.$$(selector)`
- 除非绝对必要，否则不要使用纯 CSS 选择器
- 使用 `page.evaluate()` 处理定位器可以完成的任务

**务必包含：**
- 解释行为的描述性测试名称
- 正常流程之外的错误/边缘情况测试
- 在每个 Playwright 调用上使用正确的 `await`
- 使用相对于 `baseURL` 的导航（使用 `page.goto('/')` 而非 `page.goto('http://...')`）

### 5. 匹配项目规范

- 如果项目使用 TypeScript → 生成 `.spec.ts`
- 如果项目使用 JavaScript → 使用 `require()` 导入并生成 `.spec.js`
- 如果项目有页面对象 → 使用页面对象而非内联定位器
- 如果项目有自定义 fixture → 导入并使用它们
- 如果项目有测试数据目录 → 在该目录下创建测试数据文件

### 6. 生成支撑文件（如有必要）

- **页面对象**：如果测试在一个页面上涉及 5 个以上唯一的定位器，请创建一个页面对象
- **Fixture**：如果测试需要共享设置（身份验证、数据），请创建或扩展一个 fixture
- **测试数据**：如果测试使用结构化数据，请在 `test-data/` 中创建一个 JSON 文件

### 7. 验证

运行生成的测试：

```bash
npx playwright test <generated-file> --reporter=list
```

如果失败：
1. 读取错误信息
2. 修复测试代码（而非应用程序代码）
3. 再次运行
4. 如果是应用程序问题，请向用户报告

## 输出

- 生成的测试文件及其路径
- 创建的所有支撑文件（页面对象、fixture、数据）
- 测试运行结果
- 覆盖范围说明：现在测试了哪些行为
