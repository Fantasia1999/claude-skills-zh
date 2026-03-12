# Agent Designer - 多智能体系统架构工具包

**等级：** POWERFUL  
**类别：** Engineering  
**标签：** AI agents, architecture, system design, orchestration, multi-agent systems

一个用于设计、构建和评估多智能体系统的全面工具包。为智能体架构模式、工具设计原则、通信策略和性能评估框架提供结构化的方法。

## 概述

Agent Designer 技能包含三个核心组件：

1. **Agent Planner** (`agent_planner.py`) - 设计多智能体系统架构
2. **Tool Schema Generator** (`tool_schema_generator.py`) - 创建结构化的工具 Schema
3. **Agent Evaluator** (`agent_evaluator.py`) - 评估系统性能并识别优化点

## 快速入门

### 1. 设计多智能体架构

```bash
# 使用示例需求或创建您自己的需求
python agent_planner.py assets/sample_system_requirements.json -o my_architecture

# 这将生成：
# - my_architecture.json (完整架构)
# - my_architecture_diagram.mmd (Mermaid 图表)
# - my_architecture_roadmap.json (实施路线图)
```

### 2. 生成工具 Schema

```bash
# 使用示例工具描述或创建您自己的描述
python tool_schema_generator.py assets/sample_tool_descriptions.json -o my_tools

# 这将生成：
# - my_tools.json (完整的 Schema)
# - my_tools_openai.json (OpenAI 格式)
# - my_tools_anthropic.json (Anthropic 格式)
# - my_tools_validation.json (验证规则)
# - my_tools_examples.json (用法示例)
```

### 3. 评估系统性能

```bash
# 使用示例执行日志或您自己的日志
python agent_evaluator.py assets/sample_execution_logs.json -o evaluation

# 这将生成：
# - evaluation.json (完整报告)
# - evaluation_summary.json (执行摘要)
# - evaluation_recommendations.json (优化建议)
# - evaluation_errors.json (错误分析)
```

## 详细用法

### Agent Planner

Agent Planner 根据系统需求设计多智能体架构。

#### 输入格式

创建一个包含系统需求的 JSON 文件：

```json
{
  "goal": "您的系统的主要目标",
  "description": "详细的系统描述",
  "tasks": ["任务", "列表", "所需", "任务"],
  "constraints": {
    "max_response_time": 30000,
    "budget_per_task": 1.0,
    "quality_threshold": 0.9
  },
  "team_size": 6,
  "performance_requirements": {
    "high_throughput": true,
    "fault_tolerance": true,
    "low_latency": false
  },
  "safety_requirements": [
    "输入验证和清洗",
    "输出内容过滤"
  ]
}
```

#### 命令行选项

```bash
python agent_planner.py <input_file> [OPTIONS]

选项:
  -o, --output PREFIX    输出文件前缀 (默认: agent_architecture)
  --format FORMAT        输出格式: json, both (默认: both)
```

#### 输出文件

- **架构 JSON**：包含智能体、通信拓扑和扩展策略的完整系统设计
- **Mermaid 图表**：智能体架构的可视化表示
- **实施路线图**：包含时间线和风险的分阶段实施计划

#### 架构模式

规划器会根据需求自动从以下模式中选择：

- **Single Agent (单智能体)**：简单、专注的任务 (1 个智能体)
- **Supervisor (管理者)**：层级化委派 (2-8 个智能体)
- **Swarm (群体)**：点对点协作 (3-20 个智能体)
- **Hierarchical (层级制)**：多级管理 (5-50 个智能体)
- **Pipeline (流水线)**：顺序处理 (3-15 个智能体)

### Tool Schema Generator

生成与 OpenAI 和 Anthropic 格式兼容的结构化工具 Schema。

#### 输入格式

创建一个包含工具描述的 JSON 文件：

```json
{
  "tools": [
    {
      "name": "tool_name",
      "purpose": "工具的用途",
      "category": "工具类别 (search, data, api 等)",
      "inputs": [
        {
          "name": "parameter_name",
          "type": "string",
          "description": "参数描述",
          "required": true,
          "examples": ["example1", "example2"]
        }
      ],
      "outputs": [
        {
          "name": "result_field",
          "type": "object",
          "description": "输出描述"
        }
      ],
      "error_conditions": ["可能出现的错误列表"],
      "side_effects": ["副作用列表"],
      "idempotent": true,
      "rate_limits": {
        "requests_per_minute": 60
      }
    }
  ]
}
```

#### 命令行选项

```bash
python tool_schema_generator.py <input_file> [OPTIONS]

选项:
  -o, --output PREFIX    输出文件前缀 (默认: tool_schemas)
  --format FORMAT        输出格式: json, both (默认: both)
  --validate             验证生成的 Schema
```

#### 输出文件

- **完整的 Schema**：包含验证和示例的所有 Schema
- **OpenAI 格式**：与 OpenAI 函数调用兼容的 Schema
- **Anthropic 格式**：与 Anthropic 工具使用兼容的 Schema
- **验证规则**：输入验证规范
- **用法示例**：示例调用和响应

#### Schema 特性

- **输入验证**：全面的参数验证规则
- **错误处理**：结构化的错误响应格式
- **速率限制**：可配置的速率限制规范
- **文档化**：自动生成的用法示例
- **安全性**：内置安全性考虑

### Agent Evaluator

分析智能体执行日志，以识别性能问题和优化机会。

#### 输入格式

创建一个包含执行日志的 JSON 文件：

```json
{
  "execution_logs": [
    {
      "task_id": "unique_task_identifier",
      "agent_id": "agent_identifier", 
      "task_type": "task_category",
      "start_time": "2024-01-15T09:00:00Z",
      "end_time": "2024-01-15T09:02:34Z",
      "duration_ms": 154000,
      "status": "success",
      "actions": [
        {
          "type": "tool_call",
          "tool_name": "web_search",
          "duration_ms": 2300,
          "success": true
        }
      ],
      "results": {
        "summary": "任务结果",
        "quality_score": 0.92
      },
      "tokens_used": {
        "input_tokens": 1250,
        "output_tokens": 2800,
        "total_tokens": 4050
      },
      "cost_usd": 0.081,
      "error_details": null,
      "tools_used": ["web_search"],
      "retry_count": 0
    }
  ]
}
```

#### 命令行选项

```bash
python agent_evaluator.py <input_file> [OPTIONS]

选项:
  -o, --output PREFIX    输出文件前缀 (默认: evaluation_report)
  --format FORMAT        输出格式: json, both (默认: both)
  --detailed             在输出中包含详细分析
```

#### 输出文件

- **完整报告**：全面的性能分析
- **执行摘要**：高层指标和健康度评估
- **优化建议**：按优先级排序的改进建议
- **错误分析**：详细的错误模式和解决方案

#### 评估指标

**性能指标**：
- 任务成功率和完成时间
- Token 使用情况和成本效率
- 错误率和重试模式
- 吞吐量和延迟分布

**系统健康度**：
- 总体健康评分 (差/一般/良好/优秀)
- SLA 合规性追踪
- 资源利用率分析
- 趋势识别

**瓶颈分析**：
- 智能体性能瓶颈
- 工具使用效率低下
- 通信开销
- 资源约束

## 架构模式指南

### 何时使用每种模式

#### Single Agent (单智能体)
- **最适用于**：具有明确界限的简单、专注的任务
- **团队规模**：1 个智能体
- **复杂度**：低
- **示例**：个人助理、文档摘要生成器、简单自动化

#### Supervisor (管理者)
- **最适用于**：带有质量控制的层级化任务分解
- **团队规模**：2-8 个智能体
- **复杂度**：中
- **示例**：带有专家的研究协调员、内容审核工作流

#### Swarm (群体)
- **最适用于**：具有高容错能力的分布式问题解决
- **团队规模**：3-20 个智能体
- **复杂度**：高
- **示例**：并行数据处理、分布式研究、竞争分析

#### Hierarchical (层级制)
- **最适用于**：具有组织结构的规模化运作
- **团队规模**：5-50 个智能体
- **复杂度**：极高
- **示例**：企业级工作流、复杂的业务流程

#### Pipeline (流水线)
- **最适用于**：具有专门阶段的顺序处理
- **团队规模**：3-15 个智能体
- **复杂度**：中
- **示例**：数据 ETL 流水线、内容处理工作流

## 最佳实践

### 系统设计

1. **由简入繁**：从简单的模式开始，逐步演进
2. **职责明确**：为每个智能体定义独特的角色
3. **稳健通信**：设计可靠的消息传递机制
4. **错误处理**：规划故障应对和恢复策略
5. **全面监控**：实施全面的可观测性

### 工具设计

1. **单一职责**：每个工具应该有一个明确的用途
2. **输入验证**：彻底验证所有输入
3. **幂等性**：将操作设计为可以安全重复执行
4. **错误恢复**：提供清晰的错误消息和恢复路径
5. **文档化**：包含全面的用法示例

### 性能优化

1. **先测量后优化**：使用评估器识别真实的瓶颈
2. **针对瓶颈优化**：专注于影响最大的改进
3. **策略性缓存**：缓存开销较大的操作和结果
4. **并行处理**：识别并行化的机会
5. **资源管理**：监控并优化资源使用

## 示例文件

`assets/` 目录包含帮助您入门的示例文件：

- **`sample_system_requirements.json`**：研究平台的系统需求示例
- **`sample_tool_descriptions.json`**：常见操作的工具描述示例
- **`sample_execution_logs.json`**：运行系统中的执行日志示例

`expected_outputs/` 目录展示了处理这些示例后的预期结果。

## 参考资料

请参阅 `references/` 目录下的详细文档：

- **`agent_architecture_patterns.md`**：架构模式的完整目录
- **`tool_design_best_practices.md`**：工具设计和实施的最佳实践
- **`evaluation_methodology.md`**：系统评估的详细方法论

## 集成示例

### 与 OpenAI 集成

```python
import json
import openai

# 加载生成的 OpenAI Schema
with open('my_tools_openai.json') as f:
    schemas = json.load(f)

# 使用 OpenAI 函数调用
response = openai.ChatCompletion.create(
    model="gpt-4",
    messages=[{"role": "user", "content": "Search for AI news"}],
    functions=schemas['functions']
)
```

### 与 Anthropic Claude 集成

```python
import json
import anthropic

# 加载生成的 Anthropic Schema
with open('my_tools_anthropic.json') as f:
    schemas = json.load(f)

# 使用 Anthropic 工具使用
client = anthropic.Anthropic()
response = client.messages.create(
    model="claude-3-opus-20240229",
    messages=[{"role": "user", "content": "Search for AI news"}],
    tools=schemas['tools']
)
```

## 故障排除

### 常见问题

**"No valid architecture pattern found" (未找到有效的架构模式)**
- 检查 team_size 是否合理 (1-50)
- 确保 tasks 列表不为空
- 验证 performance_requirements 是否有效

**"Tool schema validation failed" (工具 Schema 验证失败)**
- 检查是否缺少必填字段
- 确保参数类型有效
- 验证枚举值是否以数组形式提供

**"Insufficient execution logs" (执行日志不足)**
- 确保日志包含必填字段 (task_id, agent_id, status)
- 检查时间戳是否符合 ISO 8601 格式
- 验证 token 使用字段是否为数值型

### 性能提示

1. **大型系统**：对于智能体数量 >20 的系统，考虑将其拆分为子系统
2. **复杂工具**：参数数量 >10 的工具可能需要简化
3. **日志量**：对于 >1000 条的日志条目，考虑采用抽样方式以加快分析速度

## 贡献

此技能是 claude-skills 仓库的一部分。如需贡献：

1. Fork 本仓库
2. 创建特性分支 (feature branch)
3. 提交您的更改
4. 添加测试和文档
5. 提交 Pull Request

## 许可证

本项目采用 MIT 许可证 - 详见主仓库。

## 支持

如有问题或疑问：
- 查看上方的故障排除部分
- 查阅 `references/` 中的参考文档
- 在 claude-skills 仓库中创建 Issue
