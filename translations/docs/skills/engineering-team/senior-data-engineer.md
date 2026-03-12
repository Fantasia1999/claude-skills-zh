---
title: "高级数据工程师 (Senior Data Engineer)"
description: "高级数据工程师 (Senior Data Engineer) - 来自工程（核心）领域的 Claude Code 技能。"
---

# 高级数据工程师 (Senior Data Engineer)

**领域：** 工程（核心） | **技能：** `senior-data-engineer` | **来源：** [`engineering-team/senior-data-engineer/SKILL.md`](https://github.com/alirezarezvani/claude-skills/tree/main/engineering-team/senior-data-engineer/SKILL.md)

---


# 高级数据工程师 (Senior Data Engineer)

用于构建可扩展、可靠数据系统的生产级数据工程技能。

## 目录

1. [触发词](#trigger-phrases)
2. [快速入门](#quick-start)
3. [工作流](#workflows)
   - [构建批处理 ETL 管道](#workflow-1-building-a-batch-etl-pipeline)
   - [实施实时流处理](#workflow-2-implementing-real-time-streaming)
   - [数据质量框架设置](#workflow-3-data-quality-framework-setup)
4. [架构决策框架](#architecture-decision-framework)
5. [技术栈](#tech-stack)
6. [参考文档](#reference-documentation)
7. [故障排除](#troubleshooting)

---

## 触发词

当看到以下内容时激活此技能：

**管道设计：**
- "为……设计数据管道"
- "构建 ETL/ELT 过程……"
- "我该如何从……摄取数据"
- "从……设置数据提取"

**架构：**
- "我应该使用批处理还是流处理？"
- "Lambda 架构 vs Kappa 架构"
- "如何处理延迟到达的数据"
- "设计数据湖仓 (data lakehouse)"

**数据建模：**
- "创建一个维度模型……"
- "星型模型 vs 雪花模型"
- "实施缓慢变化维 (SCD)"
- "设计 Data Vault"

**数据质量：**
- "为……添加数据验证"
- "设置数据质量检查"
- "监控数据新鲜度"
- "实施数据合约 (data contracts)"

**性能：**
- "优化这个 Spark 作业"
- "查询运行缓慢"
- "减少管道执行时间"
- "调优 Airflow DAG"

---

## 快速入门

### 核心工具

```bash
# 生成管道编排配置
python scripts/pipeline_orchestrator.py generate \
  --type airflow \
  --source postgres \
  --destination snowflake \
  --schedule "0 5 * * *"

# 验证数据质量
python scripts/data_quality_validator.py validate \
  --input data/sales.parquet \
  --schema schemas/sales.json \
  --checks freshness,completeness,uniqueness

# 优化 ETL 性能
python scripts/etl_performance_optimizer.py analyze \
  --query queries/daily_aggregation.sql \
  --engine spark \
  --recommend
```

---

## 工作流
→ 详见 references/workflows.md

## 架构决策框架

使用此框架为你的数据管道选择正确的方法。

### 批处理 vs 流处理

| 标准 | 批处理 (Batch) | 流处理 (Streaming) |
|----------|-------|-----------|
| **延迟要求** | 小时级至天级 | 秒级至分钟级 |
| **数据量** | 大型历史数据集 | 持续的事件流 |
| **处理复杂度** | 复杂的转换、机器学习 | 简单的聚合、过滤 |
| **成本敏感度** | 更具成本效益 | 更高的基础设施成本 |
| **错误处理** | 重新处理更容易 | 需要精细的设计 |

**决策树：**
```
是否需要实时洞察？
├── 是 → 使用流处理
│   └── 是否需要 exactly-once 语义？
│       ├── 是 → Kafka + Flink/Spark Structured Streaming
│       └── 否 → Kafka + 消费者组 (consumer groups)
└── 否 → 使用批处理
    └── 每日数据量是否 > 1TB？
        ├── 是 → Spark/Databricks
        └── 否 → dbt + 仓库算力 (warehouse compute)
```

### Lambda vs Kappa 架构

| 维度 | Lambda | Kappa |
|--------|--------|-------|
| **复杂度** | 两套代码库（批处理 + 流处理） | 单套代码库 |
| **维护成本** | 较高（需同步批/流逻辑） | 较低 |
| **重新处理** | 原生批处理层 | 从源端重放 |
| **用例** | ML 训练 + 实时服务 | 纯事件驱动 |

**何时选择 Lambda：**
- 需要在历史数据上训练 ML 模型
- 流处理中无法实现的复杂批处理转换
- 现有的批处理基础设施

**何时选择 Kappa：**
- 事件溯源 (Event-sourced) 架构
- 所有处理都可以表示为流操作
- 无遗留系统，从零开始

### 数据仓库 vs 数据湖仓

| 特性 | 数据仓库 (Snowflake/BigQuery) | 湖仓 (Delta/Iceberg) |
|---------|-------------------------------|---------------------------|
| **最佳用途** | BI、SQL 分析 | ML、非结构化数据 |
| **存储成本** | 较高（私有格式） | 较低（开放格式） |
| **灵活性** | 写时模式 (Schema-on-write) | 读时模式 (Schema-on-read) |
| **性能** | SQL 性能极佳 | 良好且在不断改进 |
| **生态系统** | 成熟的 BI 工具 | 增长中的 ML 工具链 |

---

## 技术栈

| 类别 | 技术 |
|----------|--------------|
| **语言** | Python, SQL, Scala |
| **编排** | Airflow, Prefect, Dagster |
| **转换** | dbt, Spark, Flink |
| **流处理** | Kafka, Kinesis, Pub/Sub |
| **存储** | S3, GCS, Delta Lake, Iceberg |
| **仓库** | Snowflake, BigQuery, Redshift, Databricks |
| **质量** | Great Expectations, dbt tests, Monte Carlo |
| **监控** | Prometheus, Grafana, Datadog |

---

## 参考文档

### 1. 数据管道架构
详见 `references/data_pipeline_architecture.md`：
- Lambda vs Kappa 架构模式
- 使用 Spark 和 Airflow 进行批处理
- 使用 Kafka 和 Flink 进行流处理
- Exactly-once 语义的实施
- 错误处理与死信队列 (dead letter queues)

### 2. 数据建模模式
详见 `references/data_modeling_patterns.md`：
- 维度建模（星型/雪花型）
- 缓慢变化维 (SCD Types 1-6)
- Data Vault 建模
- dbt 最佳实践
- 分区 (Partitioning) 与分桶 (Clustering)

### 3. DataOps 最佳实践
详见 `references/dataops_best_practices.md`：
- 数据测试框架
- 数据合约与架构验证
- 数据管道的 CI/CD
- 可观测性与数据血缘 (lineage)
- 事件响应

---

## 故障排除
→ 详见 references/troubleshooting.md
