---
title: "MCP 服务构建器"
description: "MCP 服务构建器 - 来自工程 - POWERFUL领域的 Claude Code 技能。"
---

# MCP 服务构建器

**领域：** 工程 - POWERFUL | **技能：** `mcp-server-builder` | **来源：** [`engineering/mcp-server-builder/SKILL.md`](https://github.com/alirezarezvani/claude-skills/tree/main/engineering/mcp-server-builder/SKILL.md)

---


# MCP 服务构建器

**层级：** 强力  
**类别：** 工程  
**领域：** AI / API 集成

## 概述

使用此技能根据 API 合约设计并交付生产就绪的 MCP 服务，而不是编写一次性的手工工具封装器。它专注于快速脚手架搭建、Schema 质量、验证和安全演进。

该工作流支持 Python 和 TypeScript 的 MCP 实现，并将 OpenAPI 视为单一事实来源。

## 核心能力

- 将 OpenAPI 路径/操作转换为 MCP 工具定义
- 生成初始服务脚手架（Python 或 TypeScript）
- 强制执行命名、描述和 Schema 的一致性
- 验证 MCP 工具清单，防止常见的生产故障
- 应用版本控制和向后兼容性检查
- 将传输/运行时决策与工具合约设计分离

## 适用场景

- 你需要向 LLM 智能体暴露内部/外部 REST API
- 你正在用类型化的工具替换脆弱的浏览器自动化
- 你希望在一个团队和助手之间共享一个 MCP 服务
- 在发布 MCP 工具之前，你需要可重复的质量检查
- 你想从现有的 OpenAPI 规范中引导出一个 MCP 服务

## 关键工作流

### 1. 从 OpenAPI 到 MCP 脚手架

1. 从有效的 OpenAPI 规范开始。
2. 生成工具清单 + 初始服务代码。
3. 审查命名和身份验证策略。
4. 添加特定端点的运行时逻辑。

```bash
python3 scripts/openapi_to_mcp.py \
  --input openapi.json \
  --server-name billing-mcp \
  --language python \
  --output-dir ./out \
  --format text
```

也支持标准输入 (stdin)：

```bash
cat openapi.json | python3 scripts/openapi_to_mcp.py --server-name billing-mcp --language typescript
```

### 2. 验证 MCP 工具定义

在集成测试之前运行验证器：

```bash
python3 scripts/mcp_validator.py --input out/tool_manifest.json --strict --format text
```

检查项包括重复名称、无效的 Schema 形状、缺失描述、空的必填字段以及命名规范。

### 3. 运行时选择

- 选择 **Python** 以实现快速迭代和数据密集型后端。
- 选择 **TypeScript** 以实现统一的 JS 栈和更紧密的前后端合约复用。
- 即使传输/运行时发生变化，也要保持工具合约稳定。

### 4. 身份验证与安全设计

- 将机密信息保留在环境变量中，而不是工具 Schema 中。
- 优先为出站主机使用显式白名单。
- 返回结构化错误（`code`、`message`、`details`）以便智能体恢复。
- 避免在没有显式确认输入的情况下执行破坏性操作。

### 5. 版本控制策略

- 仅针对非破坏性更新添加字段。
- 永远不要就地重命名工具名称。
- 为破坏性行为更改引入新的工具 ID。
- 为每个版本维护工具合约的变更日志。

## 脚本接口

- `python3 scripts/openapi_to_mcp.py --help`
  - 从标准输入或 `--input` 读取 OpenAPI
  - 生成清单 + 服务脚手架
  - 输出 JSON 摘要或文本报告
- `python3 scripts/mcp_validator.py --help`
  - 验证清单和可选的运行时配置
  - 在严格模式下，如果存在错误，则返回非零退出代码

## 常见误区

1. 直接从原始路径派生的工具名称（`get__v1__users___id`）
2. 缺失操作描述（导致智能体选择工具的效果不佳）
3. 参数 Schema 模糊且没有必填字段
4. 将传输错误和领域错误混合在一条不透明的消息中
5. 构建暴露机密值的工具合约
6. 在没有版本控制的情况下更改 Schema 键，从而导致客户端崩溃

## 最佳实践

1. 如果可用，使用 `operationId` 作为规范工具名称。
2. 每个工具保持一个任务意图；避免“超级工具”。
3. 添加使用动词开头的简洁描述。
4. 在 CI 中使用严格模式验证合约。
5. 提交生成的脚手架，然后逐步进行自定义。
6. 将合约更改与变更日志条目配对。

## 参考资料

- [references/openapi-extraction-guide.md](references/openapi-extraction-guide.md)
- [references/python-server-template.md](references/python-server-template.md)
- [references/typescript-server-template.md](references/typescript-server-template.md)
- [references/validation-checklist.md](references/validation-checklist.md)
- [README.md](README.md)

## 架构决策

根据约束选择服务方案：

- Python 运行时：更快的迭代、数据流水线、以后端为主的团队
- TypeScript 运行时：与 JS 栈共享类型、以前端为主的团队
- 单个 MCP 服务：最简单的运维、更广的影响范围
- 拆分领域服务：更清晰的所有权和更安全的变更边界

## 合约质量门禁

在发布清单之前：

1. 每个工具都有明确的动词开头的名称。
2. 每个工具描述都解释了意图和预期结果。
3. 每个必填字段都有明确的类型。
4. 破坏性动作包含确认参数。
5. 所有工具的错误负载格式保持一致。
6. 验证器在严格模式下返回零错误。

## 测试策略

- 单元测试：验证从 OpenAPI 操作到 MCP 工具 Schema 的转换。
- 合约测试：对 `tool_manifest.json` 进行快照，并在 PR 中审查差异。
- 集成测试：针对预发布 (Staging) API 调用生成的工具处理器。
- 韧性测试：模拟 4xx/5xx 上游错误并验证结构化响应。

## 部署实践

- 为每个环境固定 MCP 运行时依赖项。
- 在版本化的端点/进程后推出服务更新。
- 至少保持一个发布窗口的向后兼容性。
- 为新增/移除/更改的工具合约添加变更日志说明。

## 安全控制

- 保持出站主机白名单显式化。
- 不要代理来自用户输入的任意 URL。
- 从日志中擦除机密信息和身份验证标头。
- 对高成本工具进行速率限制并添加请求超时。
