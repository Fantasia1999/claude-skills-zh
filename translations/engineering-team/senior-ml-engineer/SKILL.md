---
name: "senior-ml-engineer"
description: 用于模型生产化、构建 MLOps 流水线以及集成 LLM 的机器学习工程技能。涵盖模型部署、特征存储、漂移监控、RAG 系统以及成本优化。当用户询问如何将机器学习模型部署到生产环境、设置 MLOps 基础设施（MLflow、Kubeflow、Kubernetes、Docker）、监控模型性能或漂移、构建 RAG 流水线或集成具有重试逻辑和成本控制的 LLM API 时使用。侧重于生产和运维问题，而非模型研究或初始训练。
triggers:
  - MLOps pipeline
  - model deployment
  - feature store
  - model monitoring
  - drift detection
  - RAG system
  - LLM integration
  - model serving
  - A/B testing ML
  - automated retraining
---

# 高级机器学习工程师 (Senior ML Engineer)

用于模型部署、MLOps 基础设施和 LLM 集成的生产级机器学习工程模式。

---

## 目录

- [模型部署工作流](#model-deployment-workflow)
- [MLOps 流水线设置](#mlops-pipeline-setup)
- [LLM 集成工作流](#llm-integration-workflow)
- [RAG 系统实现](#rag-system-implementation)
- [模型监控](#model-monitoring)
- [参考文档](#reference-documentation)
- [工具](#tools)

---

## 模型部署工作流

将训练好的模型部署到生产环境并进行监控：

1. 将模型导出为标准化格式（ONNX, TorchScript, SavedModel）
2. 将模型及其依赖项打包在 Docker 容器中
3. 部署到预发布（staging）环境
4. 针对预发布环境运行集成测试
5. 向生产环境部署金丝雀版本（5% 流量）
6. 监控延迟和错误率 1 小时
7. 如果指标通过，则推送到全量生产环境
8. **验证：** p95 延迟 < 100ms，错误率 < 0.1%

### 容器模板

```dockerfile
FROM python:3.11-slim

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY model/ /app/model/
COPY src/ /app/src/

HEALTHCHECK CMD curl -f http://localhost:8080/health || exit 1

EXPOSE 8080
CMD ["uvicorn", "src.server:app", "--host", "0.0.0.0", "--port", "8080"]
```

### 推理服务选项

| 选项 | 延迟 | 吞吐量 | 使用场景 |
|--------|---------|------------|----------|
| FastAPI + Uvicorn | 低 | 中 | REST API，小型模型 |
| Triton Inference Server | 极低 | 极高 | GPU 推理，批处理 |
| TensorFlow Serving | 低 | 高 | TensorFlow 模型 |
| TorchServe | 低 | 高 | PyTorch 模型 |
| Ray Serve | 中 | 高 | 复杂流水线，多模型 |

---

## MLOps 流水线设置

建立自动化训练和部署：

1. 为训练数据配置特征存储（Feast, Tecton）
2. 设置实验追踪（MLflow, Weights & Biases）
3. 创建带有超参数日志记录的训练流水线
4. 在模型注册表中注册模型并附带版本元数据
5. 配置由注册表事件触发的预发布部署
6. 设置用于模型对比的 A/B 测试基础设施
7. 启用带告警的漂移监控
8. **验证：** 新模型自动针对基准线进行评估

### 特征存储模式

```python
from feast import Entity, Feature, FeatureView, FileSource

user = Entity(name="user_id", value_type=ValueType.INT64)

user_features = FeatureView(
    name="user_features",
    entities=["user_id"],
    ttl=timedelta(days=1),
    features=[
        Feature(name="purchase_count_30d", dtype=ValueType.INT64),
        Feature(name="avg_order_value", dtype=ValueType.FLOAT),
    ],
    online=True,
    source=FileSource(path="data/user_features.parquet"),
)
```

### 重新训练触发器

| 触发器 | 检测方式 | 操作 |
|---------|-----------|--------|
| 定时任务 | Cron (每周/每月) | 全量重新训练 |
| 性能下降 | 准确率 < 阈值 | 立即重新训练 |
| 数据漂移 | PSI > 0.2 | 先评估，再重新训练 |
| 新数据量 | X 个新样本 | 增量更新 |

---

## LLM 集成工作流

将 LLM API 集成到生产应用程序中：

1. 创建供应商抽象层以实现供应商灵活性
2. 实现带有指数退避的重试逻辑
3. 配置备用供应商的降级方案
4. 设置 Token 计数和上下文截断
5. 为重复查询添加响应缓存
6. 实现单次请求的成本追踪
7. 使用 Pydantic 添加结构化输出验证
8. **验证：** 响应解析正确，成本在预算范围内

### 供应商抽象

```python
from abc import ABC, abstractmethod
from tenacity import retry, stop_after_attempt, wait_exponential

class LLMProvider(ABC):
    @abstractmethod
    def complete(self, prompt: str, **kwargs) -> str:
        pass

@retry(stop=stop_after_attempt(3), wait=wait_exponential(min=1, max=10))
def call_llm_with_retry(provider: LLMProvider, prompt: str) -> str:
    return provider.complete(prompt)
```

### 成本管理

| 供应商 | 输入成本 | 输出成本 |
|----------|------------|-------------|
| GPT-4 | $0.03/1K | $0.06/1K |
| GPT-3.5 | $0.0005/1K | $0.0015/1K |
| Claude 3 Opus | $0.015/1K | $0.075/1K |
| Claude 3 Haiku | $0.00025/1K | $0.00125/1K |

---

## RAG 系统实现

构建检索增强生成流水线：

1. 选择向量数据库（Pinecone, Qdrant, Weaviate）
2. 根据质量/成本权衡选择嵌入模型
3. 实现文档分块策略
4. 创建带有元数据提取的摄入流水线
5. 构建带有查询嵌入的检索功能
6. 添加重排序（reranking）以提高相关性
7. 格式化上下文并发送至 LLM
8. **验证：** 响应引用了检索到的上下文，无幻觉现象

### 向量数据库选择

| 数据库 | 托管方式 | 规模 | 延迟 | 最适合 |
|----------|---------|-------|---------|----------|
| Pinecone | 托管型 | 高 | 低 | 生产环境，托管型 |
| Qdrant | 两者皆有 | 高 | 极低 | 性能至上场景 |
| Weaviate | 两者皆有 | 高 | 低 | 混合搜索 |
| Chroma | 自托管 | 中 | 低 | 原型设计 |
| pgvector | 自托管 | 中 | 中 | 现有的 Postgres |

### 分块策略

| 策略 | 分块大小 | 重叠度 | 最适合 |
|----------|------------|---------|----------|
| 固定大小 | 500-1000 tokens | 50-100 | 通用文本 |
| 句子级 | 3-5 句 | 1 句 | 结构化文本 |
| 语义级 | 可变 | 基于含义 | 研究论文 |
| 递归级 | 层级化 | 父子级 | 长文档 |

---

## 模型监控

监控生产环境模型的漂移和性能退化：

1. 设置延迟追踪（p50, p95, p99）
2. 配置错误率告警
3. 实现输入数据漂移检测
4. 追踪预测分布偏移
5. 在可用时记录地面真值（ground truth）
6. 通过 A/B 指标对比模型版本
7. 设置自动重新训练触发器
8. **验证：** 在用户感知到性能退化前触发告警

### 漂移检测

```python
from scipy.stats import ks_2samp

def detect_drift(reference, current, threshold=0.05):
    statistic, p_value = ks_2samp(reference, current)
    return {
        "drift_detected": p_value < threshold,
        "ks_statistic": statistic,
        "p_value": p_value
    }
```

### 告警阈值

| 指标 | 警告 | 严重 |
|--------|---------|----------|
| p95 延迟 | > 100ms | > 200ms |
| 错误率 | > 0.1% | > 1% |
| PSI (漂移) | > 0.1 | > 0.2 |
| 准确率下降 | > 2% | > 5% |

---

## 参考文档

### MLOps 生产模式

`references/mlops_production_patterns.md` 包含：

- 带有 Kubernetes 清单的模型部署流水线
- 带有 Feast 示例的特征存储架构
- 带有漂移检测代码的模型监控
- 带有流量切分的 A/B 测试基础设施
- 带有 MLflow 的自动重新训练流水线

### LLM 集成指南

`references/llm_integration_guide.md` 包含：

- 供应商抽象层模式
- 使用 tenacity 的重试和降级策略
- 提示词工程模板（few-shot, CoT）
- 使用 tiktoken 的 Token 优化
- 成本计算与追踪

### RAG 系统架构

`references/rag_system_architecture.md` 包含：

- RAG 流水线实现代码
- 向量数据库对比与集成
- 分块策略（固定、语义、递归）
- 嵌入模型选择指南
- 混合搜索与重排序模式

---

## 工具

### 模型部署流水线

```bash
python scripts/model_deployment_pipeline.py --model model.pkl --target staging
```

生成部署产物：Dockerfile、Kubernetes 清单、健康检查。

### RAG 系统构建器

```bash
python scripts/rag_system_builder.py --config rag_config.yaml --analyze
```

构建包含向量库集成和检索逻辑的 RAG 流水线脚手架。

### 机器学习监控套件

```bash
python scripts/ml_monitoring_suite.py --config monitoring.yaml --deploy
```

设置漂移检测、告警和性能仪表盘。

---

## 技术栈

| 类别 | 工具 |
|----------|-------|
| 机器学习框架 | PyTorch, TensorFlow, Scikit-learn, XGBoost |
| LLM 框架 | LangChain, LlamaIndex, DSPy |
| MLOps | MLflow, Weights & Biases, Kubeflow |
| 数据 | Spark, Airflow, dbt, Kafka |
| 部署 | Docker, Kubernetes, Triton |
| 数据库 | PostgreSQL, BigQuery, Pinecone, Redis |
