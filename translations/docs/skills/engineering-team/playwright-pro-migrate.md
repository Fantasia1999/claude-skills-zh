---
title: "迁移到 Playwright"
description: "迁移到 Playwright - 来自工程（核心）领域的 Claude Code 技能。"
---

# 迁移到 Playwright

**领域：** 工程（核心） | **技能：** `migrate` | **来源：** [`engineering-team/playwright-pro/skills/migrate/SKILL.md`](https://github.com/alirezarezvani/claude-skills/tree/main/engineering-team/playwright-pro/skills/migrate/SKILL.md)

---


# 迁移到 Playwright

从 Cypress 或 Selenium 到 Playwright 的交互式迁移，支持逐文件转换。

## 输入

`$ARGUMENTS` 可以是：
- `"from cypress"` — 迁移 Cypress 测试套件
- `"from selenium"` — 迁移 Selenium/WebDriver 测试
- 文件路径：转换特定的测试文件
- 为空：自动检测源框架

## 步骤

### 1. 检测源框架

使用 `Explore` 子代理扫描：
- `cypress/` 目录或 `cypress.config.ts` → Cypress
- `package.json` 依赖中的 `selenium`, `webdriver` → Selenium
- 带有 `selenium` 导入的 `.py` 测试文件 → Selenium (Python)

### 2. 评估迁移范围

统计文件并分类：

```
迁移评估：
- 总测试文件数：X
- Cypress 自定义命令：Y
- Cypress fixtures：Z
- 预计工作量：[small|medium|large]
```

| 规模 | 文件数 | 方法 |
|---|---|---|
| 小型 (1-10) | 按顺序转换 | 直接转换 |
| 中型 (11-30) | 每 5 个一组进行批量处理 | 使用子代理 |
| 大型 (31+) | 使用 `/batch` | 使用 `/batch` 进行并行转换 |

### 3. 安装 Playwright（如果尚未安装）

如果尚未配置 Playwright，请先运行 `/pw:init`。

### 4. 转换文件

对于每个文件，应用相应的映射：

#### Cypress → Playwright

加载 `cypress-mapping.md` 获取完整参考。

关键转换：
```
cy.visit(url)           → page.goto(url)
cy.get(selector)        → page.locator(selector) or page.getByRole(...)
cy.contains(text)       → page.getByText(text)
cy.find(selector)       → locator.locator(selector)
cy.click()              → locator.click()
cy.type(text)           → locator.fill(text)
cy.should('be.visible') → expect(locator).toBeVisible()
cy.should('have.text')  → expect(locator).toHaveText(text)
cy.intercept()          → page.route()
cy.wait('@alias')       → page.waitForResponse()
cy.fixture()            → JSON 导入或测试数据文件
```

**Cypress 自定义命令** → Playwright fixtures 或辅助函数
**Cypress 插件** → Playwright 配置或 fixtures
**`before`/`beforeEach`** → `test.beforeAll()` / `test.beforeEach()`

#### Selenium → Playwright

加载 `selenium-mapping.md` 获取完整参考。

关键转换：
```
driver.get(url)                    → page.goto(url)
driver.findElement(By.id('x'))     → page.locator('#x') or page.getByTestId('x')
driver.findElement(By.css('.x'))   → page.locator('.x') or page.getByRole(...)
element.click()                    → locator.click()
element.sendKeys(text)             → locator.fill(text)
element.getText()                  → locator.textContent()
WebDriverWait + ExpectedConditions → expect(locator).toBeVisible()
driver.switchTo().frame()          → page.frameLocator()
Actions                            → locator.hover(), locator.dragTo()
```

### 5. 升级定位器

在转换过程中，按照 Playwright 最佳实践升级选择器：
- `#id` → `getByTestId()` 或 `getByRole()`
- `.class` → `getByRole()` 或 `getByText()`
- `[data-testid]` → `getByTestId()`
- XPath → 基于角色的定位器 (role-based locators)

### 6. 转换自定义命令 / 工具函数

- Cypress 自定义命令 → 通过 `test.extend()` 转换为 Playwright 自定义 fixtures
- Selenium 页面对象 (Page Objects) → Playwright 页面对象（保持结构，更新 API）
- 共享辅助函数 → TypeScript 工具函数

### 7. 验证每个转换后的文件

转换每个文件后：

```bash
npx playwright test <converted-file> --reporter=list
```

在继续下一个文件之前，修复任何编译或运行时错误。

### 8. 清理

所有文件转换完成后：
- 从 `package.json` 中移除 Cypress/Selenium 依赖
- 移除旧的配置文件（`cypress.config.ts` 等）
- 更新 CI 工作流以使用 Playwright
- 使用新的测试命令更新 README

在删除任何内容之前请询问用户。

## 输出

- 转换摘要：已转换的文件，已迁移的测试总数
- 任何无法自动转换的测试（需要人工干预）
- 更新后的 CI 配置
- 测试运行结果的前后对比
