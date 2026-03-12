---
title: "修复失败或不稳定的测试"
description: "修复失败或不稳定的测试 - 来自工程（核心）领域的 Claude Code 技能。"
---

# 修复失败或不稳定的测试

**领域：** 工程（核心） | **技能：** `fix` | **来源：** [`engineering-team/playwright-pro/skills/fix/SKILL.md`](https://github.com/alirezarezvani/claude-skills/tree/main/engineering-team/playwright-pro/skills/fix/SKILL.md)

---


# 修复失败或不稳定的测试

使用系统分类法诊断并修复失败或间歇性通过的 Playwright 测试。

## 输入

`$ARGUMENTS` 包含：
- 测试文件路径：`e2e/login.spec.ts`
- 测试名称：`""should redirect after login"`
- 描述：`"the checkout test fails in CI but passes locally"`

## 步骤

### 1. 复现失败

运行测试以捕获错误：

```bash
npx playwright test <file> --reporter=list
```

如果测试通过，则可能是由于不稳定性导致的。运行老化测试（burn-in）：

```bash
npx playwright test <file> --repeat-each=10 --reporter=list
```

如果仍然通过，请尝试使用并行工作进程：

```bash
npx playwright test --fully-parallel --workers=4 --repeat-each=5
```

### 2. 捕获追踪（Trace）

运行完整追踪：

```bash
npx playwright test <file> --trace=on --retries=0
```

读取追踪输出。如果可用，使用 `/debug` 分析追踪文件。

### 3. 失败分类

从该技能目录加载 `flaky-taxonomy.md`。

每个失败的测试都属于以下四个类别之一：

| 类别 | 现象 | 诊断 |
|---|---|---|
| **时序/异步** | 在各处间歇性失败 | `--repeat-each=20` 可在本地复现 |
| **测试隔离** | 在测试套件中失败，单独运行时通过 | `--workers=1 --grep "test name"` 通过 |
| **环境** | 在 CI 中失败，在本地通过 | 对比 CI 与本地的截图/追踪 |
| **基础设施** | 随机，无规律 | 错误引用了浏览器内部机制 |

### 4. 实施针对性修复

**时序/异步：**
- 使用 Web 优先断言替换 `waitForTimeout()`
- 为缺失的 Playwright 调用添加 `await`
- 在断言之前等待特定的网络响应
- 在与元素交互之前使用 `toBeVisible()`

**测试隔离：**
- 移除测试之间共享的可变状态
- 通过 API 或 fixture 为每个测试创建测试数据
- 为测试数据使用唯一标识符（时间戳、随机字符串）
- 检查数据库状态泄漏

**环境：**
- 匹配本地和 CI 的视口大小
- 考虑截图中的字体渲染差异
- 在本地使用 `docker` 以匹配 CI 环境
- 检查依赖时区的断言

**基础设施：**
- 为运行缓慢的 CI 执行器增加超时时间
- 在 CI 配置中添加重试（`retries: 2`）
- 检查浏览器内存溢出（减少并行工作进程）
- 确保已安装浏览器依赖项

### 5. 验证修复

运行测试 10 次以确认稳定性：

```bash
npx playwright test <file> --repeat-each=10 --reporter=list
```

10 次必须全部通过。如果任一次失败，请返回步骤 3。

### 6. 防止复发

建议：
- 如果尚未设置，在 CI 中添加 `retries: 2`
- 在配置中启用 `trace: 'on-first-retry'`
- 将修复模式添加到项目的测试规范文档中

## 输出

- 根本原因类别及具体问题
- 已应用的修复（附带 diff）
- 验证结果（10/10 通过）
- 预防建议
