---
title: "评审 Playwright 测试"
description: "评审 Playwright 测试 - 来自工程（核心）领域的 Claude Code 技能。"
---

# 评审 Playwright 测试

**领域：** 工程（核心） | **技能：** `review` | **来源：** [`engineering-team/playwright-pro/skills/review/SKILL.md`](https://github.com/alirezarezvani/claude-skills/tree/main/engineering-team/playwright-pro/skills/review/SKILL.md)

---


# 评审 Playwright 测试

系统地评审 Playwright 测试文件中的反模式、遗漏的最佳实践以及覆盖率缺口。

## 输入

`$ARGUMENTS` 可以是：
- 文件路径：评审该特定测试文件
- 目录：评审该目录中的所有测试文件
- 为空：评审项目 `testDir` 中的所有测试

## 步骤

### 1. 获取上下文

- 读取 `playwright.config.ts` 获取项目设置
- 列出范围内所有的 `*.spec.ts` / `*.spec.js` 文件
- 如果评审单个文件，还要检查相关的页面对象（page objects）和固件（fixtures）

### 2. 根据反模式检查每个文件

从该技能目录加载 `anti-patterns.md`。检查所有 20 种反模式。

**严重（必须修复）：**
1. 使用了 `waitForTimeout()`
2. 非 Web 优先断言 (`expect(await ...)`)
3. 硬编码 URL 而非使用 `baseURL`
4. 在存在基于角色的选择器时使用了 CSS/XPath 选择器
5. Playwright 调用缺失 `await`
6. 测试间共享可变状态
7. 测试执行顺序依赖

**警告（应该修复）：**
8. 测试超过 50 行（考虑拆分）
9. 未使用具名常量的魔术字符串
10. 缺失错误/边缘情况测试
11. 对定位器（locators）能做的事使用了 `page.evaluate()`
12. `test.describe()` 嵌套超过 2 层
13. 通用的测试名称（如 "should work"、"test 1"）

**信息（考虑）：**
14. 拥有 5 个以上定位器的页面未使用页面对象
15. 使用内联测试数据而非工厂/固件
16. 缺失无障碍性（accessibility）断言
17. UI 密集型页面缺失视觉回归测试
18. 未检查控制台错误断言
19. 使用网络空闲等待而非特定断言
20. 缺失 `test.describe()` 分组

### 3. 为每个文件评分

基于以下标准评定 1-10 分：
- **9-10**：生产就绪，遵循所有金科玉律
- **7-8**：良好，可能有细微改进
- **5-6**：功能正常但存在反模式
- **3-4**：存在重大问题，可能不稳定（flaky）
- **1-2**：需要重写

### 4. 生成评审报告

对于每个文件：
```
## <filename> — 评分：X/10

### 严重
- 第 15 行：`waitForTimeout(2000)` → 使用 `expect(locator).toBeVisible()`
- 第 28 行：CSS 选择器 `.btn-submit` → `getByRole('button', { name: "submit" })`

### 警告
- 第 42 行：测试名称 "test login" → "should redirect to dashboard after login"

### 建议
- 考虑添加错误情况：使用无效凭据时会发生什么？
```

### 5. 针对全项目评审

如果评审整个测试套件：
- 每个文件生成子 Agent 进行并行评审（最多 5 个并发）
- 或者对于超大型套件使用 `/batch`
- 将结果汇总到摘要表中

### 6. 提供修复方案

针对每个严重问题，提供修正后的代码。询问用户：“应用这些修复吗？[Yes/No]”

如果是，使用 `Edit` 工具应用所有修复。

## 输出

- 带有评分的逐文件评审
- 摘要：总文件数、平均分、严重问题数
- 可操作的修复列表
- 识别出的覆盖率缺口（没有测试的页面/功能）
