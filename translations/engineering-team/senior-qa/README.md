# 资深 QA 测试工程师技能

为 React/Next.js 应用提供生产就绪的质量保证和测试自动化技能。

## 技术栈重点

| 类别 | 技术 |
|----------|--------------|
| 单元/集成测试 | Jest, React Testing Library |
| E2E 测试 | Playwright |
| 覆盖率分析 | Istanbul, NYC, LCOV |
| API 模拟 | MSW (Mock Service Worker) |
| 无障碍 (Accessibility) | jest-axe, @axe-core/playwright |

## 快速开始

```bash
# 生成组件测试
python scripts/test_suite_generator.py src/components --include-a11y

# 分析覆盖率缺口
python scripts/coverage_analyzer.py coverage/coverage-final.json --threshold 80 --strict

# 为 Next.js 构建 E2E 测试脚手架
python scripts/e2e_test_scaffolder.py src/app --page-objects
```

## 脚本

### test_suite_generator.py

扫描 React/TypeScript 组件并生成 Jest + React Testing Library 测试存根。

**功能：**
- 检测函数组件、类组件、memo 以及 forwardRef 组件
- 生成渲染、交互和无障碍测试
- 识别需要模拟（mock）数据的 props
- 可选 `--include-a11y` 以添加 jest-axe 断言

**用法：**
```bash
python scripts/test_suite_generator.py <component-dir> [options]

选项：
  --scan-only       仅列出组件而不生成测试
  --include-a11y    添加无障碍测试断言
  --output DIR      测试文件的输出目录
```

### coverage_analyzer.py

解析 Istanbul JSON 或 LCOV 覆盖率报告并识别测试缺口。

**功能：**
- 计算行、分支、函数和语句覆盖率
- 识别关键的未测试路径（身份验证、支付、API 路由）
- 生成文本和 HTML 报告
- 使用 `--strict` 标志强制执行阈值

**用法：**
```bash
python scripts/coverage_analyzer.py <coverage-file> [options]

选项：
  --threshold N     最小覆盖率百分比（默认：80）
  --strict          如果低于阈值则以错误代码退出
  --format FORMAT   输出格式：text, json, html
  --output FILE     输出文件路径
```

### e2e_test_scaffolder.py

扫描 Next.js App Router 或 Pages Router 目录并生成 Playwright 测试。

**功能：**
- 检测路由、动态参数和布局
- 为每个路由生成包含导航和内容检查的测试文件
- 可选生成页面对象模型（Page Object Model）类
- 生成 `playwright.config.ts` 和身份验证 fixtures

**用法：**
```bash
python scripts/e2e_test_scaffolder.py <app-dir> [options]

选项：
  --page-objects    生成页面对象模型类
  --output DIR      E2E 测试的输出目录
  --base-url URL    测试的基础 URL（默认：http://localhost:3000）
```

## 参考资料

### testing_strategies.md (650 行)

全面的测试策略指南，涵盖：
- 测试金字塔及分布（70% 单元测试，20% 集成测试，10% E2E 测试）
- 按项目类型划分的覆盖率目标
- 测试类型（单元、集成、E2E、视觉、无障碍）
- CI/CD 集成模式
- 测试决策框架

### test_automation_patterns.md (1010 行)

React/Next.js 测试自动化模式：
- Playwright 的页面对象模型（Page Object Model）实现
- 测试数据工厂和构建器（builder）模式
- Fixture 管理（Playwright 和 Jest）
- 模拟（Mocking）策略（MSW，Jest 模块模拟）
- 自定义测试工具（`renderWithProviders`）
- 异步测试模式
- 快照测试指南

### qa_best_practices.md (965 行)

质量保证最佳实践：
- 编写可测试的 React 代码
- 测试命名规范（Describe-It 模式）
- Arrange-Act-Assert（准备-执行-断言）结构
- 测试隔离原则
- 处理不稳定的测试（flaky tests）
- 调试失败的测试
- 质量指标和 KPI

## 工作流

### 工作流 1：新组件测试

1. 在 `src/components/` 中创建组件
2. 运行 `test_suite_generator.py` 生成测试存根
3. 根据组件行为填充测试断言
4. 运行 `npm test` 验证测试通过
5. 使用 `coverage_analyzer.py` 检查覆盖率

### 工作流 2：E2E 测试设置

1. 在 Next.js 应用目录上运行 `e2e_test_scaffolder.py`
2. 检查 `e2e/` 目录中生成的测试
3. 为复杂的交互定制页面对象（Page Objects）
4. 运行 `npx playwright test` 执行测试
5. 使用生成的 `playwright.config.ts` 配置 CI/CD

### 工作流 3：覆盖率缺口分析

1. 运行带覆盖率的测试：`npm test -- --coverage`
2. 使用 `coverage_analyzer.py --strict --threshold 80` 进行分析
3. 检查报告中关键的未测试路径
4. 优先为身份验证、支付和 API 路由编写测试
5. 重新运行分析以验证改进情况

## 测试金字塔目标

| 测试类型 | 比例 | 重点 |
|-----------|-------|-------|
| 单元测试 | 70% | 独立函数、实用工具、hooks |
| 集成测试 | 20% | 组件交互、API 调用、状态 |
| E2E 测试 | 10% | 关键用户路径、主流程 |

## 覆盖率目标

| 项目类型 | 行覆盖率 | 分支覆盖率 | 函数覆盖率 |
|--------------|------|--------|----------|
| 初创项目/MVP | 60% | 50% | 70% |
| 生产环境 | 80% | 70% | 85% |
| 企业级 | 90% | 85% | 95% |

## CI/CD 集成

```yaml
# .github/workflows/test.yml
jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - name: Install dependencies
        run: npm ci
      - name: Run unit tests
        run: npm test -- --coverage
      - name: Run E2E tests
        run: npx playwright test
      - name: Upload coverage
        uses: codecov/codecov-action@v4
```

## 相关技能

- **senior-frontend** - React/Next.js 组件开发
- **senior-fullstack** - 完整应用架构
- **senior-devops** - CI/CD 流水线设置
- **code-reviewer** - 侧重测试的代码审查

---

**版本：** 2.0.0
**最后更新：** 2026年1月
**技术重点：** React 18+, Next.js 14+, Jest 29+, Playwright 1.40+
