---
title: "高级架构师 (Senior Architect)"
description: "高级架构师 (Senior Architect) - 来自工程（核心）领域的 Claude Code 技能。"
---

# 高级架构师 (Senior Architect)

**领域：** 工程（核心） | **技能：** `senior-architect` | **来源：** [`engineering-team/senior-architect/SKILL.md`](https://github.com/alirezarezvani/claude-skills/tree/main/engineering-team/senior-architect/SKILL.md)

---


# 高级架构师 (Senior Architect)

用于做出明智技术决策的架构设计与分析工具。

## 目录

- [快速入门](#快速入门)
- [工具概览](#工具概览)
  - [架构图生成器](#1-架构图生成器)
  - [依赖项分析器](#2-依赖项分析器)
  - [项目架构师](#3-项目架构师)
- [决策工作流](#决策工作流)
  - [数据库选择](#数据库选择工作流)
  - [架构模式选择](#架构模式选择工作流)
  - [单体 vs 微服务](#单体-vs-微服务决策)
- [参考文档](#参考文档)
- [技术栈覆盖范围](#技术栈覆盖范围)
- [常用命令](#常用命令)

---

## 快速入门

```bash
# 从项目生成架构图
python scripts/architecture_diagram_generator.py ./my-project --format mermaid

# 分析依赖项是否存在问题
python scripts/dependency_analyzer.py ./my-project --output json

# 获取架构评估
python scripts/project_architect.py ./my-project --verbose
```

---

## 工具概览

### 1. 架构图生成器

以多种格式从项目结构生成架构图。

**解决问题：** “我需要为文档或团队讨论可视化我的系统架构”

**输入：** 项目目录路径
**输出：** 架构图代码 (Mermaid, PlantUML, 或 ASCII)

**支持的图表类型：**
- `component` - 显示模块及其关系
- `layer` - 显示架构层（表现层、业务层、数据层）
- `deployment` - 显示部署拓扑

**用法：**
```bash
# Mermaid 格式 (默认)
python scripts/architecture_diagram_generator.py ./project --format mermaid --type component

# PlantUML 格式
python scripts/architecture_diagram_generator.py ./project --format plantuml --type layer

# ASCII 格式 (终端友好)
python scripts/architecture_diagram_generator.py ./project --format ascii

# 保存到文件
python scripts/architecture_diagram_generator.py ./project -o architecture.md
```

**输出示例 (Mermaid)：**
```mermaid
graph TD
    A[API Gateway] --> B[Auth Service]
    A --> C[User Service]
    B --> D[(PostgreSQL)]
    C --> D
```

---

### 2. 依赖项分析器

分析项目依赖项的耦合情况、循环依赖和过时的包。

**解决问题：** “我需要了解我的依赖树并识别潜在问题”

**输入：** 项目目录路径
**输出：** 分析报告 (JSON 或人类可读格式)

**分析内容：**
- 依赖树（直接和间接依赖）
- 模块间的循环依赖
- 耦合评分 (0-100)
- 过时的包

**支持的包管理器：**
- npm/yarn (`package.json`)
- Python (`requirements.txt`, `pyproject.toml`)
- Go (`go.mod`)
- Rust (`Cargo.toml`)

**用法：**
```bash
# 人类可读报告
python scripts/dependency_analyzer.py ./project

# 用于 CI/CD 集成的 JSON 输出
python scripts/dependency_analyzer.py ./project --output json

# 仅检查循环依赖
python scripts/dependency_analyzer.py ./project --check circular

# 带有建议的详细模式
python scripts/dependency_analyzer.py ./project --verbose
```

**输出示例：**
```
Dependency Analysis Report
==========================
Total dependencies: 47 (32 direct, 15 transitive)
Coupling score: 72/100 (moderate)

Issues found:
- CIRCULAR: auth → user → permissions → auth
- OUTDATED: lodash 4.17.15 → 4.17.21 (security)

Recommendations:
1. Extract shared interface to break circular dependency
2. Update lodash to fix CVE-2020-8203
```

---

### 3. 项目架构师

分析项目结构并检测架构模式、代码异味和改进机会。

**解决问题：** “我想了解当前的架构并识别待改进的领域”

**输入：** 项目目录路径
**输出：** 架构评估报告

**检测内容：**
- 架构模式（MVC, 分层架构, 六边形架构, 微服务迹象）
- 代码组织问题（上帝类, 职责混杂）
- 层级违规
- 缺失的架构组件

**用法：**
```bash
# 全面评估
python scripts/project_architect.py ./project

# 带有详细建议的详细模式
python scripts/project_architect.py ./project --verbose

# JSON 输出
python scripts/project_architect.py ./project --output json

# 检查特定方面
python scripts/project_architect.py ./project --check layers
```

**输出示例：**
```
Architecture Assessment
=======================
Detected pattern: Layered Architecture (confidence: 85%)

Structure analysis:
  ✓ controllers/  - Presentation layer detected
  ✓ services/     - Business logic layer detected
  ✓ repositories/ - Data access layer detected
  ⚠ models/       - Mixed domain and DTOs

Issues:
- LARGE FILE: UserService.ts (1,847 lines) - consider splitting
- MIXED CONCERNS: PaymentController contains business logic

Recommendations:
1. Split UserService into focused services
2. Move business logic from controllers to services
3. Separate domain models from DTOs
```

---

## 决策工作流

### 数据库选择工作流

在为新项目选择数据库或迁移现有数据时使用。

**步骤 1：识别数据特征**
| 特征 | 指向 SQL | 指向 NoSQL |
|----------------|---------------|-----------------|
| 结构化且具有关联关系 | ✓ | |
| 需要 ACID 事务 | ✓ | |
| 灵活/演进中的模式 | | ✓ |
| 面向文档的数据 | | ✓ |
| 时序数据 | | ✓ (专用型) |

**步骤 2：评估规模需求**
- <100 万条记录，单区域 → PostgreSQL 或 MySQL
- 100 万 - 1 亿条记录，读密集型 → 带有只读副本的 PostgreSQL
- >1 亿条记录，全球分布 → CockroachDB, Spanner, 或 DynamoDB
- 高写入吞吐量 (>10K/秒) → Cassandra 或 ScyllaDB

**步骤 3：检查一致性需求**
- 需要强一致性 → SQL 或 CockroachDB
- 可接受最终一致性 → DynamoDB, Cassandra, MongoDB

**步骤 4：记录决策**
创建一个 ADR (架构决策记录)，包含：
- 背景和需求
- 考虑过的选项
- 决策和理由
- 接受的权衡

**快速参考：**
```
PostgreSQL → 大多数应用程序的默认选择
MongoDB    → 文档存储，灵活模式
Redis      → 缓存、会话、实时功能
DynamoDB   → 无服务器、自动扩缩容、AWS 原生
TimescaleDB → 具有 SQL 接口的时序数据
```

---

### 架构模式选择工作流

在设计新系统或重构现有架构时使用。

**步骤 1：评估团队和项目规模**
| 团队规模 | 推荐起点 |
|-----------|---------------------------|
| 1-3 名开发人员 | 模块化单体 (Modular monolith) |
| 4-10 名开发人员 | 模块化单体或面向服务 (Service-oriented) |
| 10 名以上开发人员 | 考虑微服务 |

**步骤 2：评估部署需求**
- 可接受单一部署单元 → 单体 (Monolith)
- 需要独立扩缩容 → 微服务 (Microservices)
- 混合（某些服务扩缩容方式不同） → 混合架构 (Hybrid)

**步骤 3：考虑数据边界**
- 可接受共享数据库 → 单体或模块化单体
- 需要严格的数据隔离 → 具有独立数据库的微服务
- 适合事件驱动通信 → 事件溯源 (Event-sourcing)/CQRS

**步骤 4：将模式与需求匹配**

| 需求 | 推荐模式 |
|-------------|-------------------|
| 快速 MVP 开发 | 模块化单体 |
| 独立的团队部署 | 微服务 |
| 复杂的领域逻辑 | 领域驱动设计 (DDD) |
| 读写比差异巨大 | CQRS |
| 需要审计日志 | 事件溯源 |
| 第三方集成 | 六边形架构/端口与适配器 |

有关详细模式说明，请参阅 `references/architecture_patterns.md`。

---

### 单体 vs 微服务决策

**在以下情况选择单体：**
- [ ] 团队规模较小（<10 名开发人员）
- [ ] 领域边界不清晰
- [ ] 快速迭代是优先级
- [ ] 必须尽量降低运维复杂度
- [ ] 可接受共享数据库

**在以下情况选择微服务：**
- [ ] 团队可以端到端地拥有服务
- [ ] 独立部署至关重要
- [ ] 每个组件有不同的扩缩容需求
- [ ] 需要技术多样性
- [ ] 领域边界已被充分理解

**混合方案：**
从模块化单体开始。仅在以下情况提取服务：
1. 某个模块具有显著不同的扩缩容需求
2. 某个团队需要独立部署
3. 技术限制要求进行分离

---

## 参考文档

加载这些文件以获取详细信息：

| 文件 | 包含内容 | 当用户询问以下内容时加载 |
|------|----------|--------------------------|
| `references/architecture_patterns.md` | 9 种架构模式及其权衡、代码示例和使用场景 | “哪种模式？”、“微服务 vs 单体”、“事件驱动”、“CQRS” |
| `references/system_design_workflows.md` | 针对系统设计任务的 6 个分步工作流 | “如何设计？”、“容量规划”、“API 设计”、“迁移” |
| `references/tech_decision_guide.md` | 技术选择的决策矩阵 | “哪个数据库？”、“哪个框架？”、“哪个云平台？”、“哪个缓存？” |

---

## 技术栈覆盖范围

**语言：** TypeScript, JavaScript, Python, Go, Swift, Kotlin, Rust
**前端：** React, Next.js, Vue, Angular, React Native, Flutter
**后端：** Node.js, Express, FastAPI, Go, GraphQL, REST
**数据库：** PostgreSQL, MySQL, MongoDB, Redis, DynamoDB, Cassandra
**基础设施：** Docker, Kubernetes, Terraform, AWS, GCP, Azure
**CI/CD：** GitHub Actions, GitLab CI, CircleCI, Jenkins

---

## 常用命令

```bash
# 架构可视化
python scripts/architecture_diagram_generator.py . --format mermaid
python scripts/architecture_diagram_generator.py . --format plantuml
python scripts/architecture_diagram_generator.py . --format ascii

# 依赖项分析
python scripts/dependency_analyzer.py . --verbose
python scripts/dependency_analyzer.py . --check circular
python scripts/dependency_analyzer.py . --output json

# 架构评估
python scripts/project_architect.py . --verbose
python scripts/project_architect.py . --check layers
python scripts/project_architect.py . --output json
```

---

## 获取帮助

1. 运行任何脚本并附加 `--help` 以获取用法信息
2. 检查参考文档以了解详细的模式和工作流
3. 使用 `--verbose` 标志以获取详细的解释和建议
