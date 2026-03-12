---
title: "智能体工作流设计器"
description: "智能体工作流设计器 - 来自工程 - POWERFUL领域的 Claude Code 技能。"
---

# 智能体工作流设计器

**领域：** 工程 - POWERFUL | **技能：** `agent-workflow-designer` | **来源：** [`engineering/agent-workflow-designer/SKILL.md`](https://github.com/alirezarezvani/claude-skills/tree/main/engineering/agent-workflow-designer/SKILL.md)

---


# 智能体工作流设计器

**等级：** POWERFUL  
**类别：** Engineering  
**领域：** 多智能体系统 / AI 编排

---

## 概述

设计生产级的多智能体编排系统。涵盖五种核心模式（顺序流水线、并行扇出/扇入、层级委派、事件驱动、共识）、平台特定实现、移交协议、状态管理、错误恢复、上下文窗口预算以及成本优化。

---

## 核心能力

- 适用于任何编排需求的模式选择指南
- 移交协议模板（结构化上下文传递）
- 多智能体工作流的状态管理模式
- 错误恢复与重试策略
- 上下文窗口预算管理
- 针对不同平台的成本优化策略
- 平台特定配置：Claude Code Agent Teams, OpenClaw, CrewAI, AutoGen

---

## 适用场景

- 构建超出单个智能体上下文容量的多步骤 AI 流水线
- 为了提高速度，将研究、生成或分析任务并行化
- 创建具有明确角色和移交合约的专家智能体
- 为生产环境设计容错的 AI 工作流

---

## 模式选择指南

```
任务是否具有顺序性（每一步都需要前一步的输出）？
  是 → 顺序流水线 (Sequential Pipeline)
  否 → 任务是否可以并行运行？
          是 → 并行扇出/扇入 (Parallel Fan-out/Fan-in)
          否 → 是否存在决策层级？
                  是 → 层级委派 (Hierarchical Delegation)
                  否 → 是否由事件触发？
                          是 → 事件驱动 (Event-Driven)
                          否 → 是否需要共识/验证？
                                  是 → 共识模式 (Consensus Pattern)
```

---

## 模式 1：顺序流水线 (Sequential Pipeline)

**适用场景：** 每一步都依赖于前一步的输出。例如：研究 → 初稿 → 审核 → 润色。

```python
# sequential_pipeline.py
from dataclasses import dataclass
from typing import Callable, Any
import anthropic

@dataclass
class PipelineStage:
    name: "str"
    system_prompt: str
    input_key: str      # 从状态中提取什么
    output_key: str     # 向状态中写入什么
    model: str = "claude-3-5-sonnet-20241022"
    max_tokens: int = 2048

class SequentialPipeline:
    def __init__(self, stages: list[PipelineStage]):
        self.stages = stages
        self.client = anthropic.Anthropic()
    
    def run(self, initial_input: str) -> dict:
        state = {"input": initial_input}
        
        for stage in self.stages:
            print(f"[{stage.name}] 正在处理...")
            
            stage_input = state.get(stage.input_key, "")
            
            response = self.client.messages.create(
                model=stage.model,
                max_tokens=stage.max_tokens,
                system=stage.system_prompt,
                messages=[{"role": "user", "content": stage_input}],
            )
            
            state[stage.output_key] = response.content[0].text
            state[f"{stage.name}_tokens"] = response.usage.input_tokens + response.usage.output_tokens
            
            print(f"[{stage.name}] 完成。消耗 Token: {state[f'{stage.name}_tokens']}")
        
        return state

# 示例：博客文章流水线
pipeline = SequentialPipeline([
    PipelineStage(
        name="researcher",
        system_prompt="你是一名研究专家。给定一个主题，请生成一份结构化的研究简报，包含：核心事实、统计数据、专家观点和争议点。",
        input_key="input",
        output_key="research",
    ),
    PipelineStage(
        name="writer",
        system_prompt="你是一名资深内容作者。利用提供的研究资料，写一篇引人入胜的 800 字博客文章，包含清晰的引子、三个主体部分和强有力的行动号召 (CTA)。",
        input_key="research",
        output_key="draft",
    ),
    PipelineStage(
        name="editor",
        system_prompt="你是一名文字编辑。审核草稿的：清晰度、流畅度、语法和 SEO。仅返回改进后的版本，无需评论。",
        input_key="draft",
        output_key="final",
    ),
])
```

---

## 模式 2：并行扇出 / 扇入 (Parallel Fan-out / Fan-in)

**适用场景：** 可以并发运行的独立任务。例如：同时研究 5 个竞争对手。

```python
# parallel_fanout.py
import asyncio
import anthropic
from typing import Any

async def run_agent(client, task_name: str, system: str, user: str, model: str = "claude-3-5-sonnet-20241022") -> dict:
    """单个异步智能体调用"""
    loop = asyncio.get_event_loop()
    
    def _call():
        return client.messages.create(
            model=model,
            max_tokens=2048,
            system=system,
            messages=[{"role": "user", "content": user}],
        )
    
    response = await loop.run_in_executor(None, _call)
    return {
        "task": task_name,
        "output": response.content[0].text,
        "tokens": response.usage.input_tokens + response.usage.output_tokens,
    }

async def parallel_research(competitors: list[str], research_type: str) -> dict:
    """扇出：并行研究所有竞争对手。扇入：汇总结果。"""
    client = anthropic.Anthropic()
    
    # 扇出 (FAN-OUT)：发起并行智能体调用
    tasks = [
        run_agent(
            client,
            task_name=competitor,
            system=f"你是一名竞争情报分析师。研究 {competitor} 并提供：定价、核心功能、目标市场和已知弱点。",
            user=f"分析 {competitor} 以便与我们在 {research_type} 市场的产品进行对比。",
        )
        for competitor in competitors
    ]
    
    results = await asyncio.gather(*tasks, return_exceptions=True)
    
    # 优雅处理失败
    successful = [r for r in results if not isinstance(r, Exception)]
    failed = [r for r in results if isinstance(r, Exception)]
    
    if failed:
        print(f"警告：{len(failed)} 个研究任务失败：{failed}")
    
    # 扇入 (FAN-IN)：汇总
    combined_research = "\n\n".join([
        f"## {r['task']}\n{r['output']}" for r in successful
    ])
    
    synthesis = await run_agent(
        client,
        task_name="synthesizer",
        system="你是一名战略分析师。将竞争对手的研究汇总成简洁的对比矩阵和战略建议。",
        user=f"汇总这些竞争对手分析：\n\n{combined_research}",
        model="claude-3-5-sonnet-20241022",
    )
    
    return {
        "individual_analyses": successful,
        "synthesis": synthesis["output"],
        "total_tokens": sum(r["tokens"] for r in successful) + synthesis["tokens"],
    }
```

---

## 模式 3：层级委派 (Hierarchical Delegation)

**适用场景：** 具有子任务发现能力的复杂任务。编排者拆解工作，委派给专家。

```python
# hierarchical_delegation.py
import json
import anthropic

ORCHESTRATOR_SYSTEM = """你是一个编排智能体。你的工作是：
1. 分析用户请求
2. 将其拆解为子任务
3. 将每个子任务分配给合适的专家智能体
4. 收集结果并汇总

可选专家：
- researcher: 寻找事实、数据和信息
- writer: 创建内容和文档
- coder: 编写和审核代码
- analyst: 分析数据并提供洞察

请以 JSON 计划形式回复：
{
  "subtasks": [
    {"id": "1", "agent": "researcher", "task": "...", "depends_on": []},
    {"id": "2", "agent": "writer", "task": "...", "depends_on": ["1"]}
  ]
}"""

SPECIALIST_SYSTEMS = {
    "researcher": "你是一名研究专家。寻找准确、相关的信息，并在可能时引用来源。",
    "writer": "你是一名专业作家。以要求的格式创建清晰、引人入胜的内容。",
    "coder": "你是一名资深软件工程师。编写干净、注释良好且包含错误处理的代码。",
    "analyst": "你是一名数据分析师。提供结构化的分析，并附带证据支持的结论。",
}

class HierarchicalOrchestrator:
    def __init__(self):
        self.client = anthropic.Anthropic()
    
    def run(self, user_request: str) -> str:
        # 1. 编排者创建计划
        plan_response = self.client.messages.create(
            model="claude-3-5-sonnet-20241022",
            max_tokens=1024,
            system=ORCHESTRATOR_SYSTEM,
            messages=[{"role": "user", "content": user_request}],
        )
        
        plan = json.loads(plan_response.content[0].text)
        results = {}
        
        # 2. 遵循依赖关系执行子任务
        for subtask in self._topological_sort(plan["subtasks"]):
            context = self._build_context(subtask, results)
            specialist = SPECIALIST_SYSTEMS[subtask["agent"]]
            
            result = self.client.messages.create(
                model="claude-3-5-sonnet-20241022",
                max_tokens=2048,
                system=specialist,
                messages=[{"role": "user", "content": f"{context}\n\n任务: {subtask['task']}"}],
            )
            results[subtask["id"]] = result.content[0].text
        
        # 3. 最终汇总
        all_results = "\n\n".join([f"### {k}\n{v}" for k, v in results.items()])
        synthesis = self.client.messages.create(
            model="claude-3-5-sonnet-20241022",
            max_tokens=2048,
            system="将专家的输出汇总成连贯的最终答复。",
            messages=[{"role": "user", "content": f"原始请求: {user_request}\n\n专家输出：\n{all_results}"}],
        )
        return synthesis.content[0].text
    
    def _build_context(self, subtask: dict, results: dict) -> str:
        if not subtask.get("depends_on"):
            return ""
        deps = [f"任务 {dep} 的输出：\n{results[dep]}" for dep in subtask["depends_on"] if dep in results]
        return "前置结果：\n" + "\n\n".join(deps) if deps else ""
    
    def _topological_sort(self, subtasks: list) -> list:
        # 遵循 depends_on 的简单顺序执行
        ordered, remaining = [], list(subtasks)
        completed = set()
        while remaining:
            for task in remaining:
                if all(dep in completed for dep in task.get("depends_on", [])):
                    ordered.append(task)
                    completed.add(task["id"])
                    remaining.remove(task)
                    break
        return ordered
```

---

## 移交协议模板

```python
# 标准移交上下文格式 —— 在所有智能体之间使用
@dataclass
class AgentHandoff:
    """在工作流智能体之间传递的结构化上下文。"""
    task_id: str
    workflow_id: str
    step_number: int
    total_steps: int
    
    # 已完成的工作
    previous_agent: str
    previous_output: str
    artifacts: dict  # {"文件名": "内容"} 用于产生的任何文件
    
    # 下一步要做什么
    current_agent: str
    current_task: str
    constraints: list[str]  # 本步骤的硬性规则
    
    # 元数据
    context_budget_remaining: int  # 此智能体剩余的 Token 预算
    cost_so_far_usd: float
    
    def to_prompt(self) -> str:
        return f"""
# 智能体移交 — 步骤 {self.step_number}/{self.total_steps}

## 你的任务
{self.current_task}

## 约束条件
{chr(10).join(f'- {c}' for c in self.constraints)}

## 来自上一步 ({self.previous_agent}) 的上下文
{self.previous_output[:2000]}{"... [已截断]" if len(self.previous_output) > 2000 else ""}

## 上下文预算
你大约还有 {self.context_budget_remaining} Token 剩余。请保持简洁。
"""
```

---

## 错误恢复模式

```python
import time
from functools import wraps

def with_retry(max_attempts=3, backoff_seconds=2, fallback_model=None):
    """具有指数退避和模型降级功能的智能体调用装饰器。"""
    def decorator(fn):
        @wraps(fn)
        def wrapper(*args, **kwargs):
            last_error = None
            for attempt in range(max_attempts):
                try:
                    return fn(*args, **kwargs)
                except Exception as e:
                    last_error = e
                    if attempt < max_attempts - 1:
                        wait = backoff_seconds * (2 ** attempt)
                        print(f"尝试 {attempt+1} 失败：{e}。将在 {wait} 秒后重试...")
                        time.sleep(wait)
                        
                        # 遇到速率限制时降级到更便宜/更快的模型
                        if fallback_model and "rate_limit" in str(e).lower():
                            kwargs["model"] = fallback_model
            raise last_error
        return wrapper
    return decorator

@with_retry(max_attempts=3, fallback_model="claude-3-haiku-20240307")
def call_agent(model, system, user):
    ...
```

---

## 上下文窗口预算管理

```python
# 在多步骤流水线中分配上下文预算
# 规则：任何步骤消耗的 Token 不得超过剩余预算的 60%

CONTEXT_LIMITS = {
    "claude-3-5-sonnet-20241022": 200_000,
    "gpt-4o": 128_000,
}

class ContextBudget:
    def __init__(self, model: str, reserve_pct: float = 0.2):
        total = CONTEXT_LIMITS.get(model, 128_000)
        self.total = total
        self.reserve = int(total * reserve_pct)  # 保留 20% 作为缓冲
        self.used = 0
    
    @property
    def remaining(self):
        return self.total - self.reserve - self.used
    
    def allocate(self, step_name: str, requested: int) -> int:
        allocated = min(requested, int(self.remaining * 0.6))  # 最多占剩余预算的 60%
        print(f"[预算] {step_name}: 分配了 {allocated:,} Token (剩余: {self.remaining:,})")
        return allocated
    
    def consume(self, tokens_used: int):
        self.used += tokens_used

def truncate_to_budget(text: str, token_budget: int, chars_per_token: float = 4.0) -> str:
    """粗略截断 —— 为了精确请使用 tiktoken。"""
    char_budget = int(token_budget * chars_per_token)
    if len(text) <= char_budget:
        return text
    return text[:char_budget] + "\n\n[... 为了符合上下文预算已截断 ...]"
```

---

## 成本优化策略

| 策略 | 节省程度 | 权衡 |
|---|---|---|
| 使用 Haiku 进行路由/分类 | 85-90% | 判断细微度稍低 |
| 缓存重复的系统提示词 (Prompt Caching) | 50-90% | 需要配置提示词缓存 |
| 截断中间输出 | 20-40% | 移交过程中可能丢失细节 |
| 批量处理相似任务 | 50% | 延迟增加 |
| 大部分步骤用 Sonnet，仅最后一步用 Opus | 60-70% | 最终质量可能提升 |
| 基于置信度阈值提前终止 | 30-50% | 需要置信度评分逻辑 |

---

## 常见陷阱

- **循环依赖** —— 智能体在循环中互相调用；设计时应强制执行有向无环图 (DAG) 结构。
- **上下文泄漏** —— 将整个前置输出传递给每一步；应仅总结或提取所需内容。
- **缺失超时机制** —— 一个卡住的智能体阻塞整个流水线；始终设置 `max_tokens` 和墙钟时间超时。
- **静默失败** —— 智能体返回看似合理但错误的输出；为关键路径添加验证步骤。
- **忽略成本** —— 并行 10 个 Opus 调用每次工作流花费 $0.50；模型选择也是成本决策。
- **过度编排** —— 如果单个提示词能完成，就直接完成；仅在确实需要时才增加智能体。
