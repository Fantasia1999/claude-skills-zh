---
title: "高级 QA 工程师 (Senior QA Engineer)"
description: "高级 QA 工程师 (Senior QA Engineer) - 来自工程（核心）领域的 Claude Code 技能。"
---

# 高级 QA 工程师 (Senior QA Engineer)

**领域：** 工程（核心） | **技能：** `senior-qa` | **来源：** [`engineering-team/senior-qa/SKILL.md`](https://github.com/alirezarezvani/claude-skills/tree/main/engineering-team/senior-qa/SKILL.md)

---


# 高级 QA 工程师 (Senior QA Engineer)

针对 React 和 Next.js 应用程序的测试自动化、覆盖率分析和质量保证模式。

---

## 快速开始

```bash
# 为 React 组件生成 Jest 测试存根
python scripts/test_suite_generator.py src/components/ --output __tests__/

# 从 Jest/Istanbul 报告中分析测试覆盖率
python scripts/coverage_analyzer.py coverage/coverage-final.json --threshold 80

# 为 Next.js 路由生成 Playwright E2E 测试脚手架
python scripts/e2e_test_scaffolder.py src/app/ --output e2e/
```

---

## 工具概览

### 1. 测试套件生成器 (Test Suite Generator)

扫描 React/TypeScript 组件并生成具有正确结构的 Jest + React Testing Library 测试存根。

**输入：** 包含 React 组件的源目录
**输出：** 包含 describe 块、渲染测试、交互测试的测试文件

**用法：**
```bash
# 基本用法 - 扫描组件并生成测试
python scripts/test_suite_generator.py src/components/ --output __tests__/

# 包含可访问性测试
python scripts/test_suite_generator.py src/ --output __tests__/ --include-a11y

# 使用自定义模板生成
python scripts/test_suite_generator.py src/ --template custom-template.tsx
```

**支持的模式：**
- 带有 Hook 的函数组件
- 带有 Context provider 的组件
- 带有数据获取功能的组件
- 带有校验功能的表单组件

---

### 2. 覆盖率分析器 (Coverage Analyzer)

解析 Jest/Istanbul 覆盖率报告，识别缺口和未覆盖的分支，并提供可操作的建议。

**输入：** 覆盖率报告（JSON 或 LCOV 格式）
**输出：** 包含建议的覆盖率分析

**用法：**
```bash
# 分析覆盖率报告
python scripts/coverage_analyzer.py coverage/coverage-final.json

# 强制阈值（如果低于该值则以状态码 1 退出）
python scripts/coverage_analyzer.py coverage/ --threshold 80 --strict

# 生成 HTML 报告
python scripts/coverage_analyzer.py coverage/ --format html --output report.html
```

---

### 3. E2E 测试脚手架工具 (E2E Test Scaffolder)

扫描 Next.js 的 pages/app 目录并生成包含常见交互的 Playwright 测试文件。

**输入：** Next.js pages 或 app 目录
**输出：** 按路由组织的 Playwright 测试文件

**用法：**
```bash
# 为 Next.js App Router 生成 E2E 测试脚手架
python scripts/e2e_test_scaffolder.py src/app/ --output e2e/

# 包含页面对象模型 (POM) 类
python scripts/e2e_test_scaffolder.py src/app/ --output e2e/ --include-pom

# 为特定路由生成
python scripts/e2e_test_scaffolder.py src/app/ --routes "/login,/dashboard,/checkout"
```

---

## QA 工作流

### 单元测试生成工作流

用于为新的或现有的 React 组件设置测试。

**第 1 步：扫描项目中未测试的组件**
```bash
python scripts/test_suite_generator.py src/components/ --scan-only
```

**第 2 步：生成测试存根**
```bash
python scripts/test_suite_generator.py src/components/ --output __tests__/
```

**第 3 步：查看并自定义生成的测试**
```typescript
// __tests__/Button.test.tsx (已生成)
import { render, screen, fireEvent } from '@testing-library/react';
import { Button } from '../src/components/Button';

describe('Button', () => {
  it('renders with label', () => {
    render(<Button>Click me</Button>);
    expect(screen.getByRole('button', { name: "click-mei-tobeinthedocument"
  });

  it('calls onClick when clicked', () => {
    const handleClick = jest.fn();
    render(<Button onClick={handleClick}>Click</Button>);
    fireEvent.click(screen.getByRole('button'));
    expect(handleClick).toHaveBeenCalledTimes(1);
  });

  // TODO: 添加你特定的测试用例
});
```

**第 4 步：运行测试并检查覆盖率**
```bash
npm test -- --coverage
python scripts/coverage_analyzer.py coverage/coverage-final.json
```

---

### 覆盖率分析工作流

用于提高测试覆盖率或准备发布时。

**第 1 步：生成覆盖率报告**
```bash
npm test -- --coverage --coverageReporters=json
```

**第 2 步：分析覆盖率缺口**
```bash
python scripts/coverage_analyzer.py coverage/coverage-final.json --threshold 80
```

**第 3 步：识别关键路径**
```bash
python scripts/coverage_analyzer.py coverage/ --critical-paths
```

**第 4 步：生成缺失的测试存根**
```bash
python scripts/test_suite_generator.py src/ --uncovered-only --output __tests__/
```

**第 5 步：验证改进效果**
```bash
npm test -- --coverage
python scripts/coverage_analyzer.py coverage/ --compare previous-coverage.json
```

---

### E2E 测试设置工作流

用于为 Next.js 项目设置 Playwright 时。

**第 1 步：初始化 Playwright（如果尚未安装）**
```bash
npm init playwright@latest
```

**第 2 步：根据路由生成 E2E 测试脚手架**
```bash
python scripts/e2e_test_scaffolder.py src/app/ --output e2e/
```

**第 3 步：配置身份验证固件 (fixtures)**
```typescript
// e2e/fixtures/auth.ts (已生成)
import { test as base } from '@playwright/test';

export const test = base.extend({
  authenticatedPage: async ({ page }, use) => {
    await page.goto('/login');
    await page.fill('[name="email"]', 'test@example.com');
    await page.fill('[name="password"]', 'password');
    await page.click('button[type="submit"]');
    await page.waitForURL('/dashboard');
    await use(page);
  },
});
```

**第 4 步：运行 E2E 测试**
```bash
npx playwright test
npx playwright show-report
```

**第 5 步：添加到 CI 流水线**
```yaml
# .github/workflows/e2e.yml
- name: "run-e2e-tests"
  run: npx playwright test
- name: "upload-report"
  uses: actions/upload-artifact@v3
  with:
    name: "playwright-report"
    path: playwright-report/
```

---

## 参考文档

| 文件 | 包含内容 | 适用场景 |
|------|----------|----------|
| `references/testing_strategies.md` | 测试金字塔、测试类型、覆盖率目标、CI/CD 集成 | 设计测试策略 |
| `references/test_automation_patterns.md` | 页面对象模型、模拟 (MSW)、固件 (fixtures)、异步模式 | 编写测试代码 |
| `references/qa_best_practices.md` | 可测试代码、不稳定测试、调试、质量指标 | 提高测试质量 |

---

## 常用模式快速参考

### React Testing Library 查询

```typescript
// 首选（具有可访问性）
screen.getByRole('button', { name: "submiti"
screen.getByLabelText(/email/i)
screen.getByPlaceholderText(/search/i)

// 备选
screen.getByTestId('custom-element')
```

### 异步测试

```typescript
// 等待元素
await screen.findByText(/loaded/i);

// 等待移除
await waitForElementToBeRemoved(() => screen.queryByText(/loading/i));

// 等待条件
await waitFor(() => {
  expect(mockFn).toHaveBeenCalled();
});
```

### 使用 MSW 进行模拟

```typescript
import { rest } from 'msw';
import { setupServer } from 'msw/node';

const server = setupServer(
  rest.get('/api/users', (req, res, ctx) => {
    return res(ctx.json([{ id: 1, name: "john" }]));
  })
);

beforeAll(() => server.listen());
afterEach(() => server.resetHandlers());
afterAll(() => server.close());
```

### Playwright 定位器

```typescript
// 首选
page.getByRole('button', { name: "submit" })
page.getByLabel('Email')
page.getByText('Welcome')

// 链式调用
page.getByRole('listitem').filter({ hasText: 'Product' })
```

### 覆盖率阈值 (jest.config.js)

```javascript
module.exports = {
  coverageThreshold: {
    global: {
      branches: 80,
      functions: 80,
      lines: 80,
      statements: 80,
    },
  },
};
```

---

## 常用命令

```bash
# Jest
npm test                           # 运行所有测试
npm test -- --watch                # 观察模式
npm test -- --coverage             # 包含覆盖率
npm test -- Button.test.tsx        # 单个文件

# Playwright
npx playwright test                # 运行所有 E2E 测试
npx playwright test --ui           # UI 模式
npx playwright test --debug        # 调试模式
npx playwright codegen             # 生成测试

# Coverage
npm test -- --coverage --coverageReporters=lcov,json
python scripts/coverage_analyzer.py coverage/coverage-final.json
```
