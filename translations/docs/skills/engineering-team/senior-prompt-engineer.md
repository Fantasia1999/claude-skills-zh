---
title: "高级提示词工程师 (Senior Prompt Engineer)"
description: "高级提示词工程师 (Senior Prompt Engineer) - 来自工程（核心）领域的 Claude Code 技能。"
---

# 高级提示词工程师 (Senior Prompt Engineer)

**领域：** 工程（核心） | **技能：** `senior-prompt-engineer` | **来源：** [`engineering-team/senior-prompt-engineer/SKILL.md`](https://github.com/alirezarezvani/claude-skills/tree/main/engineering-team/senior-prompt-engineer/SKILL.md)

---


# 高级提示词工程师 (Senior Prompt Engineer)

提示词工程模式、LLM 评估框架以及智能体系统设计。

## 目录

- [快速开始](#quick-start)
- [工具概览](#tools-overview)
  - [提示词优化器](#1-prompt-optimizer)
  - [RAG 评估器](#2-rag-evaluator)
  - [智能体编排器](#3-agent-orchestrator)
- [提示词工程工作流](#prompt-engineering-workflows)
  - [提示词优化工作流](#prompt-optimization-workflow)
  - [少样本示例设计](#few-shot-example-design-workflow)
  - [结构化输出设计](#structured-output-design-workflow)
- [参考文档](#reference-documentation)
- [常用模式快速参考](#common-patterns-quick-reference)

---

## 快速开始

```bash
# 分析并优化提示词文件
python scripts/prompt_optimizer.py prompts/my_prompt.txt --analyze

# 评估 RAG 检索质量
python scripts/rag_evaluator.py --contexts contexts.json --questions questions.json

# 从定义中可视化智能体工作流
python scripts/agent_orchestrator.py agent_config.yaml --visualize
```

---

## 工具概览

### 1. 提示词优化器 (Prompt Optimizer)

分析提示词的 Token 效率、清晰度和结构。生成优化后的版本。

**输入：** 提示词文本文件或字符串
**输出：** 带有优化建议的分析报告

**用法：**
```bash
# 分析提示词文件
python scripts/prompt_optimizer.py prompt.txt --analyze

# 输出：
# Token 计数：847
# 预估成本：$0.0025 (GPT-4)
# 清晰度评分：72/100
# 发现的问题：
#   - 第 3 行指令不明确
#   - 缺失输出格式规范
#   - 冗余上下文（第 12-15 行重复了第 5-8 行）
# 建议：
#   1. 添加显式输出格式：“以 JSON 响应，包含键：...”
#   2. 移除冗余上下文以节省 89 个 Token
#   3. 明确“分析” -> “列出前 3 个问题及其严重程度评级”

# 生成优化版本
python scripts/prompt_optimizer.py prompt.txt --optimize --output optimized.txt

# 计算 Token 以进行成本估算
python scripts/prompt_optimizer.py prompt.txt --tokens --model gpt-4

# 提取并管理少样本示例
python scripts/prompt_optimizer.py prompt.txt --extract-examples --output examples.json
```

---

### 2. RAG 评估器 (RAG Evaluator)

通过衡量上下文相关性和回答忠实度来评估检索增强生成 (RAG) 的质量。

**输入：** 检索到的上下文 (JSON) 以及问题/答案
**输出：** 评估指标和质量报告

**用法：**
```bash
# 评估检索质量
python scripts/rag_evaluator.py --contexts retrieved.json --questions eval_set.json

# 输出：
# === RAG 评估报告 ===
# 已评估问题数：50
#
# 检索指标：
#   上下文相关性：0.78 (目标：>0.80)
#   检索精度@5：0.72
#   覆盖率：0.85
#
# 生成指标：
#   回答忠实度：0.91
#   接地性 (Groundedness)：0.88
#
# 发现的问题：
#   - 前 5 条结果中有 8 个问题没有相关上下文
#   - 有 3 个回答包含上下文之外的信息
#
# 建议：
#   1. 改进技术文档的分块策略
#   2. 为日期敏感型查询添加元数据过滤

# 使用自定义指标进行评估
python scripts/rag_evaluator.py --contexts retrieved.json --questions eval_set.json \
    --metrics relevance,faithfulness,coverage

# 导出详细结果
python scripts/rag_evaluator.py --contexts retrieved.json --questions eval_set.json \
    --output report.json --verbose
```

---

### 3. 智能体编排器 (Agent Orchestrator)

解析智能体定义并可视化执行流。验证工具配置。

**输入：** 智能体配置 (YAML/JSON)
**输出：** 工作流可视化、验证报告

**用法：**
```bash
# 验证智能体配置
python scripts/agent_orchestrator.py agent.yaml --validate

# 输出：
# === 智能体验证报告 ===
# 智能体：research_assistant
# 模式：ReAct
#
# 工具（已注册 4 个）：
#   [OK] web_search - 已配置 API 密钥
#   [OK] calculator - 无需配置
#   [WARN] file_reader - 缺失 allowed_paths
#   [OK] summarizer - 提示词模板有效
#
# 流分析：
#   最大深度：5 次迭代
#   预估单次运行 Token：2,400-4,800
#   潜在死循环：否
#
# 建议：
#   1. 出于安全考虑，为 file_reader 添加 allowed_paths
#   2. 考虑为简单查询添加提前退出条件

# 可视化智能体工作流 (ASCII)
python scripts/agent_orchestrator.py agent.yaml --visualize

# 输出：
# ┌─────────────────────────────────────────┐
# │            research_assistant           │
# │              (ReAct 模式)               │
# └─────────────────┬───────────────────────┘
#                   │
#          ┌────────▼────────┐
#          │     用户查询     │
#          └────────┬────────┘
#                   │
#          ┌────────▼────────┐
#          │       思考       │◄──────┐
#          └────────┬────────┘       │
#                   │                │
#          ┌────────▼────────┐       │
#          │     选择工具     │       │
#          └────────┬────────┘       │
#                   │                │
#     ┌─────────────┼─────────────┐  │
#     ▼             ▼             ▼  │
# [web_search] [calculator] [file_reader]
#     │             │             │  │
#     └─────────────┼─────────────┘  │
#                   │                │
#          ┌────────▼────────┐       │
#          │       观察       │───────┘
#          └────────┬────────┘
#                   │
#          ┌────────▼────────┐
#          │     最终回答     │
#          └─────────────────┘

# 将工作流导出为 Mermaid 图表
python scripts/agent_orchestrator.py agent.yaml --visualize --format mermaid
```

---

## 提示词工程工作流

### 提示词优化工作流

用于提升现有提示词性能或降低 Token 成本。

**第 1 步：为当前提示词建立基准**
```bash
python scripts/prompt_optimizer.py current_prompt.txt --analyze --output baseline.json
```

**第 2 步：识别问题**
查看分析报告中的：
- Token 浪费（冗余指令、啰嗦示例）
- 指令不明确（输出格式不清晰、动词含糊）
- 缺失约束（无长度限制、无格式规范）

**第 3 步：应用优化模式**
| 问题 | 应用模式 |
|-------|------------------|
| 输出不明确 | 添加显式格式规范 |
| 过于冗长 | 提取为少样本示例 |
| 结果不一致 | 添加角色/人设设定 |
| 缺失边缘情况 | 添加约束边界 |

**第 4 步：生成优化后的版本**
```bash
python scripts/prompt_optimizer.py current_prompt.txt --optimize --output optimized.txt
```

**第 5 步：比较结果**
```bash
python scripts/prompt_optimizer.py optimized.txt --analyze --compare baseline.json
# 显示：Token 减少、清晰度提升、问题已解决
```

**第 6 步：使用测试用例进行验证**
针对评估集运行两个提示词并比较输出。

---

### 少样本示例设计工作流

用于为上下文学习 (In-context learning) 创建示例。

**第 1 步：清晰定义任务**
```
任务：从用户评论中提取产品实体
输入：评论文本
输出：包含 {product_name, sentiment, features_mentioned} 的 JSON
```

**第 2 步：选择多样化的示例（推荐 3-5 个）**
| 示例类型 | 目的 |
|--------------|---------|
| 简单案例 | 展示基础模式 |
| 边缘案例 | 处理歧义 |
| 复杂案例 | 多个实体 |
| 反面案例 | 不应提取的内容 |

**第 3 步：保持格式一致**
```
示例 1：
输入："Love my new iPhone 15, the camera is amazing!"
输出：{"product_name": "iPhone 15", "sentiment": "positive", "features_mentioned": ["camera"]}

示例 2：
输入："The laptop was okay but battery life is terrible."
输出：{"product_name": "laptop", "sentiment": "mixed", "features_mentioned": ["battery life"]}
```

**第 4 步：验证示例质量**
```bash
python scripts/prompt_optimizer.py prompt_with_examples.txt --validate-examples
# 检查：一致性、覆盖范围、格式对齐
```

**第 5 步：使用留存用例进行测试**
确保模型能泛化到示例之外。

---

### 结构化输出设计工作流

用于需要可靠的 JSON/XML/结构化响应的场景。

**第 1 步：定义 Schema**
```json
{
  "type": "object",
  "properties": {
    "summary": {"type": "string", "maxLength": 200},
    "sentiment": {"enum": ["positive", "negative", "neutral"]},
    "confidence": {"type": "number", "minimum": 0, "maximum": 1}
  },
  "required": ["summary", "sentiment"]
}
```

**第 2 步：在提示词中包含 Schema**
```
请根据此 Schema 响应 JSON：
- summary (string, max 200 chars): 内容简要总结
- sentiment (enum): "positive", "negative", "neutral" 之一
- confidence (number 0-1): 你对该情感判断的置信度
```

**第 3 步：添加格式强制约束**
```
重要：仅响应有效的 JSON。不要 Markdown，不要解释。
以 { 开始你的响应，并以 } 结束。
```

**第 4 步：验证输出**
```bash
python scripts/prompt_optimizer.py structured_prompt.txt --validate-schema schema.json
```

---

## 参考文档

| 文件 | 包含内容 | 用户询问以下内容时加载 |
|------|----------|---------------------------|
| `references/prompt_engineering_patterns.md` | 10 种提示词模式及输入/输出示例 | “哪种模式？”、“少样本”、“思维链”、“角色提示词” |
| `references/llm_evaluation_frameworks.md` | 评估指标、评分方法、A/B 测试 | “如何评估？”、“衡量质量”、“比较提示词” |
| `references/agentic_system_design.md` | 智能体架构 (ReAct, Plan-Execute, Tool Use) | “构建智能体”、“工具调用”、“多智能体” |

---

## 常用模式快速参考

| 模式 | 何时使用 | 示例 |
|---------|-------------|---------|
| **零样本 (Zero-shot)** | 简单、定义明确的任务 | "将此邮件分类为垃圾邮件或非垃圾邮件" |
| **少样本 (Few-shot)** | 复杂任务，需要一致的格式 | 在任务前提供 3-5 个示例 |
| **思维链 (Chain-of-Thought)** | 推理、数学、多步逻辑 | "逐步思考..." |
| **角色提示词 (Role Prompting)** | 需要专业知识、特定视角 | "你是一位资深的税务会计师..." |
| **结构化输出 (Structured Output)** | 需要可解析的 JSON/XML | 包含 Schema + 格式强制约束 |

---

## 常用命令

```bash
# 提示词分析
python scripts/prompt_optimizer.py prompt.txt --analyze          # 全面分析
python scripts/prompt_optimizer.py prompt.txt --tokens           # 仅统计 Token
python scripts/prompt_optimizer.py prompt.txt --optimize         # 生成优化版本

# RAG 评估
python scripts/rag_evaluator.py --contexts ctx.json --questions q.json  # 评估
python scripts/rag_evaluator.py --contexts ctx.json --compare baseline  # 与基准比较

# 智能体开发
python scripts/agent_orchestrator.py agent.yaml --validate       # 验证配置
python scripts/agent_orchestrator.py agent.yaml --visualize      # 显示工作流
python scripts/agent_orchestrator.py agent.yaml --estimate-cost  # Token 估算
```
