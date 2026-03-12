# Playwright Pro

> 专为 AI 编程智能体打造的生产级 Playwright 测试工具包。

生成测试、修复不稳定失败、从 Cypress/Selenium 迁移、与 TestRail 同步、在 BrowserStack 上运行 —— 全部通过你的 AI 智能体完成。

## 安装

```bash
# Claude Code 插件
claude plugin install pw@claude-skills

# 或直接加载
claude --plugin-dir ./engineering-team/playwright-pro
```

## 命令

| 命令 | 功能 |
|---|---|
| `/pw:init` | 在你的项目中设置 Playwright —— 检测框架、生成配置、CI 以及第一个测试 |
| `/pw:generate <spec>` | 根据用户故事、URL 或组件名称生成测试 |
| `/pw:review` | 检查现有测试中的反模式和覆盖率缺口 |
| `/pw:fix <test>` | 诊断并修复失败或不稳定的测试 |
| `/pw:migrate` | 从 Cypress 或 Selenium 迁移到 Playwright |
| `/pw:coverage` | 分析已测试内容与缺失内容 |
| `/pw:testrail` | 与 TestRail 同步 —— 读取用例、推送结果、创建运行 |
| `/pw:browserstack` | 在 BrowserStack 上运行测试，提取跨浏览器报告 |
| `/pw:report` | 以你偏好的格式生成测试报告 |

## 快速开始

```bash
# 在 Claude Code 中：
/pw:init                              # 设置 Playwright
/pw:generate "user can log in"        # 生成你的第一个测试
# 测试由钩子（hooks）自动验证 —— 无需额外步骤
```

## 包含内容

### 9 个技能

将自然语言转化为生产级 Playwright 测试的斜杠命令。每个技能都利用了 Claude Code 的内置能力（用于并行工作的 `/batch`、用于代码库分析的 `Explore`、用于追踪检查的 `/debug`）。

### 3 个专业智能体

- **test-architect** —— 为复杂应用规划测试策略
- **test-debugger** —— 使用系统化的分类法诊断不稳定测试
- **migration-planner** —— 创建从 Cypress/Selenium 逐文件迁移的计划

### 55 个测试模板

开箱即用、可参数化的模板，涵盖：

| 类别 | 数量 | 示例 |
|---|---|---|
| 身份验证 (Authentication) | 8 | 登录、注销、SSO、MFA、密码重置、RBAC |
| 增删改查 (CRUD) | 6 | 创建、读取、更新、删除、批量操作 |
| 结账 (Checkout) | 6 | 购物车、支付、优惠券、订单历史 |
| 搜索 (Search) | 5 | 基础搜索、筛选、排序、分页 |
| 表单 (Forms) | 6 | 多步骤、验证、文件上传 |
| 仪表盘 (Dashboard) | 5 | 数据加载、图表、导出 |
| 设置 (Settings) | 4 | 个人资料、密码、通知 |
| 新手引导 (Onboarding) | 4 | 注册、邮件验证、欢迎引导 |
| 通知 (Notifications) | 3 | 应用内通知、Toast、通知中心 |
| API | 5 | REST CRUD、GraphQL、错误处理 |
| 无障碍 (Accessibility) | 3 | 键盘导航、屏幕阅读器、对比度 |

### 2 个 MCP 集成

- **TestRail** —— 读取测试用例、创建运行、推送通过/失败结果
- **BrowserStack** —— 触发跨浏览器运行，提取带有视频/截图的会话报告

### 智能钩子 (Smart Hooks)

- 编写 `*.spec.ts` 文件时自动验证测试质量
- 会话启动时自动检测 Playwright 项目
- 无需任何配置

## 集成设置

### TestRail（可选）

设置环境变量：

```bash
export TESTRAIL_URL="https://your-instance.testrail.io"
export TESTRAIL_USER="your@email.com"
export TESTRAIL_API_KEY="your-api-key"
```

然后使用 `/pw:testrail` 同步测试用例并推送结果。

### BrowserStack（可选）

```bash
export BROWSERSTACK_USERNAME="your-username"
export BROWSERSTACK_ACCESS_KEY="your-access-key"
```

然后使用 `/pw:browserstack` 跨浏览器运行测试。

## 兼容性

| 智能体 | 方式 |
|---|---|
| **Claude Code** | 完整插件 —— 斜杠命令、MCP 工具、钩子、智能体 |
| **Codex CLI** | 将 `CLAUDE.md` 作为 `AGENTS.md` 复制到项目根目录 |
| **OpenClaw** | 以 `SKILL.md` 为入口作为技能使用 |

## 内置命令集成

Playwright Pro 并不重复造轮子。它编排了内置能力：

- `/pw:generate` 在生成测试前使用 Claude 的 `Explore` 子智能体理解你的代码库
- `/pw:migrate` 对大型测试套件使用 `/batch` 进行并行的逐文件转换
- `/pw:fix` 使用 `/debug` 进行追踪分析以及 Playwright 特有的诊断
- `/pw:review` 扩展了 `/review`，增加了 Playwright 反模式检测

## 参考

基于经过实战检验的生产测试套件模式。包括针对以下方面的精选指导：

- 定位器策略和优先级层次
- 断言模式和自动重试行为
- Fixture 架构和组合
- 常见陷阱（前 20 名，按频率排序）
- 不稳定测试诊断分类学

## 许可证

MIT
