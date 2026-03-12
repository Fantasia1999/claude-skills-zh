---
title: "智能测试报告"
description: "智能测试报告 - 来自工程（核心）领域的 Claude Code 技能。"
---

# 智能测试报告

**领域：** 工程（核心） | **技能：** `report` | **来源：** [`engineering-team/playwright-pro/skills/report/SKILL.md`](https://github.com/alirezarezvani/claude-skills/tree/main/engineering-team/playwright-pro/skills/report/SKILL.md)

---


# 智能测试报告

生成可插入用户现有工作流的测试报告。无需新工具。

## 步骤

### 1. 运行测试（如果尚未运行）

检查是否存在最近的测试结果：

```bash
ls -la test-results/ playwright-report/ 2>/dev/null
```

如果没有最近的结果，请运行测试：

```bash
npx playwright test --reporter=json,html,list 2>&1 | tee test-output.log
```

### 2. 解析结果

读取 JSON 报告：

```bash
npx playwright test --reporter=json 2> /dev/null
```

提取：
- 测试总数、通过、失败、跳过、不稳定（flaky）
- 每项测试的耗时和总耗时
- 包含错误消息的失败测试名称
- 不稳定测试（重试后通过）

### 3. 检测报告目的地

检查已配置的内容并自动路由：

| 检查项 | 如果发现 | 操作 |
|---|---|---|
| `TESTRAIL_URL` 环境变量 | 已配置 TestRail | 通过 `/pw:testrail push` 推送结果 |
| `SLACK_WEBHOOK_URL` 环境变量 | 已配置 Slack | 将摘要发布到 Slack |
| `.github/workflows/` | GitHub Actions | 结果通过 artifacts 进入 PR 评论 |
| `playwright-report/` | HTML 报告器 | 打开或伺服报告 |
| 以上皆无 | 默认 | 生成 Markdown 报告 |

### 4. 生成报告

#### Markdown 报告（始终生成）

```markdown
# 测试结果 — {{date}}

## 摘要
- ✅ 通过：{{passed}}
- ❌ 失败：{{failed}}
- ⏭️ 跳过：{{skipped}}
- 🔄 不稳定：{{flaky}}
- ⏱️ 耗时：{{duration}}

## 失败的测试
| 测试 | 错误 | 文件 |
|---|---|---|
| {{name}} | {{error}} | {{file}}:{{line}} |

## 不稳定的测试
| 测试 | 重试次数 | 文件 |
|---|---|---|
| {{name}} | {{retries}} | {{file}} |

## 按项目划分
| 浏览器 | 通过 | 失败 | 耗时 |
|---|---|---|---|
| Chromium | X | Y | Zs |
| Firefox | X | Y | Zs |
| WebKit | X | Y | Zs |
```

保存至 `test-reports/{{date}}-report.md`。

#### Slack 摘要（如果已配置 Webhook）

```bash
curl -X POST "$SLACK_WEBHOOK_URL" \
  -H 'Content-Type: application/json' \
  -d '{
    "text": "🧪 测试结果: ✅ {{passed}} | ❌ {{failed}} | ⏱️ {{duration}}\n{{failed_details}}"
  }'
```

#### 推送至 TestRail（如果已配置）

使用 JSON 结果调用 `/pw:testrail push`。

#### HTML 报告

```bash
npx playwright show-report
```

或者如果在 CI 中：
```bash
echo "HTML 报告位于：playwright-report/index.html"
```

### 5. 趋势分析（如果存在历史数据）

如果 `test-reports/` 中存在之前的报告：
- 比较一段时间内的通过率
- 识别最近变得不稳定的测试
- 突出显示新失败与经常性失败

## 输出

- 包含通过/失败/跳过/不稳定计数的摘要
- 包含错误消息的失败测试详情
- 报告目的地确认
- 趋势比较（如果历史数据可用）
- 下一步行动建议（修复失败或庆祝全绿）
