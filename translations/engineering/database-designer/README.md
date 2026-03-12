# 数据库设计器 - POWERFUL 级技能

一个全面的数据库设计与分析工具包，为现代数据库系统提供专家级的模式分析、索引优化和迁移生成功能。

## 功能特性

### 🔍 模式分析器 (Schema Analyzer)
- **范式分析**：自动检测从 1NF 到 BCNF 的范式违规情况
- **数据类型优化**：识别反模式和不恰当的数据类型
- **约束分析**：查找缺失的外键、唯一约束和检查约束 (checks)
- **ERD 生成**：从 DDL 或 JSON schema 创建 Mermaid 图表
- **命名规范验证**：确保命名模式的一致性

### ⚡ 索引优化器 (Index Optimizer)
- **缺失索引检测**：识别查询模式所需的索引
- **复合索引设计**：优化列顺序以实现最高效率
- **冗余分析**：查找重复和重叠的索引
- **性能建模**：估算选择性和查询性能影响
- **覆盖索引建议**：消除表查找 (table lookups)

### 🚀 迁移生成器 (Migration Generator)
- **零停机迁移**：实现扩展-收缩 (expand-contract) 模式
- **模式演进**：处理列变更、表重命名、约束更新
- **数据迁移脚本**：自动化的数据转换和验证
- **回滚计划**：为所有变更提供完整的撤销能力
- **执行编排**：具备依赖意识的迁移排序

## 快速开始

### 前置条件
- Python 3.7+（无需外部依赖）
- SQL DDL 格式或 JSON 格式的数据库模式
- 查询模式（用于索引优化）

### 安装
```bash
# 克隆或下载 database-designer 技能
cd engineering/database-designer/

# 使脚本可执行
chmod +x *.py
```

## 使用示例

### 模式分析

**分析 SQL DDL 文件：**
```bash
python schema_analyzer.py --input assets/sample_schema.sql --output-format text
```

**生成 ERD 图表：**
```bash
python schema_analyzer.py --input assets/sample_schema.sql --generate-erd --output analysis.txt
```

**JSON schema 分析：**
```bash
python schema_analyzer.py --input assets/sample_schema.json --output-format json --output results.json
```

### 索引优化

**基础索引分析：**
```bash
python index_optimizer.py --schema assets/sample_schema.json --queries assets/sample_query_patterns.json
```

**仅显示高优先级建议：**
```bash
python index_optimizer.py --schema assets/sample_schema.json --queries assets/sample_query_patterns.json --min-priority 2
```

**包含现有索引分析的 JSON 输出：**
```bash
python index_optimizer.py --schema assets/sample_schema.json --queries assets/sample_query_patterns.json --format json --analyze-existing
```

### 迁移生成

**生成模式间的迁移脚本：**
```bash
python migration_generator.py --current assets/current_schema.json --target assets/target_schema.json
```

**零停机迁移：**
```bash
python migration_generator.py --current current.json --target target.json --zero-downtime --format sql
```

**包含验证查询：**
```bash
python migration_generator.py --current current.json --target target.json --include-validations --output migration_plan.txt
```

## 工具文档

### 模式分析器 (Schema Analyzer)

**输入格式：**
- SQL DDL 文件 (.sql)
- JSON schema 定义 (.json)

**核心能力：**
- 检测 1NF 违规（非原子值、重复组）
- 识别 2NF 问题（复合键中的部分依赖）
- 查找 3NF 问题（传递依赖）
- 检查 BCNF 合规性（决定因素键要求）
- 验证数据类型（VARCHAR(255) 反模式、不恰当的类型）
- 缺失约束（NOT NULL, UNIQUE, CHECK, 外键）
- 命名规范符合度

**示例命令：**
```bash
python schema_analyzer.py \
  --input sample_schema.sql \
  --generate-erd \
  --output-format text \
  --output analysis.txt
```

**输出内容：**
- 全面的文本或 JSON 分析报告
- Mermaid ERD 图表
- 优先级排序的建议
- 用于改进的 SQL 语句

### 索引优化器 (Index Optimizer)

**输入要求：**
- 模式定义（JSON 格式）
- 带有频率和选择性数据的查询模式

**分析功能：**
- 基于列模式的选择性估算
- 复合索引列顺序优化
- 为 SELECT 查询提供覆盖索引建议
- 外键索引验证
- 冗余检测（重复、重叠、未使用的索引）
- 性能影响建模

**示例命令：**
```bash
python index_optimizer.py \
  --schema schema.json \
  --queries query_patterns.json \
  --format text \
  --min-priority 3 \
  --output recommendations.txt
```

**输出内容：**
- 优先级排序的索引建议
- CREATE INDEX 语句
- 冗余索引的 Drop 语句
- 性能影响分析
- 存储空间估算

### 迁移生成器 (Migration Generator)

**输入要求：**
- 当前模式（JSON 格式）
- 目标模式（JSON 格式）

**迁移策略：**
- 使用 ALTER 语句的标准迁移
- 零停机扩展-收缩 (expand-contract) 模式
- 数据迁移和转换脚本
- 约束管理（按正确顺序添加/删除）
- 带有时间估算的索引管理

**示例命令：**
```bash
python migration_generator.py \
  --current current_schema.json \
  --target target_schema.json \
  --zero-downtime \
  --include-validations \
  --format text
```

**输出内容：**
- 逐步迁移计划
- 正向和回滚 SQL 语句
- 每一步的风险评估
- 验证查询
- 执行时间估算

## 文件结构

```
database-designer/
├── README.md                          # 本文件
├── SKILL.md                          # 全面的数据库设计指南
├── schema_analyzer.py                # 模式分析工具
├── index_optimizer.py                # 索引优化工具  
├── migration_generator.py            # 迁移生成工具
├── references/                       # 参考文档
│   ├── normalization_guide.md        # 范式化原则与模式
│   ├── index_strategy_patterns.md    # 索引设计与优化指南
│   └── database_selection_decision_tree.md # 数据库技术选型决策树
├── assets/                           # 示例文件和测试数据
│   ├── sample_schema.sql            # 带有各种问题的示例 DDL
│   ├── sample_schema.json           # JSON 模式定义
│   └── sample_query_patterns.json   # 用于索引分析的查询模式
└── expected_outputs/                 # 示例工具输出
    ├── schema_analysis_sample.txt   # 模式分析报告示例
    ├── index_optimization_sample.txt # 索引建议示例
    └── migration_sample.txt         # 迁移计划示例
```

## JSON Schema 格式

该工具使用标准化的 JSON 格式定义模式：

```json
{
  "tables": {
    "table_name": {
      "columns": {
        "column_name": {
          "type": "VARCHAR(255)",
          "nullable": true,
          "unique": false,
          "foreign_key": "other_table.column",
          "default": "default_value",
          "cardinality_estimate": 1000
        }
      },
      "primary_key": ["id"],
      "unique_constraints": [["email"], ["username"]],
      "check_constraints": {
        "chk_positive_price": "price > 0"
      },
      "indexes": [
        {
          "name": "idx_table_column",
          "columns": ["column_name"],
          "unique": false,
          "partial_condition": "status = 'active'"
        }
      ]
    }
  }
}
```

## 查询模式格式

对于索引优化，请按此格式提供查询模式：

```json
{
  "queries": [
    {
      "id": "user_lookup",
      "type": "SELECT",
      "table": "users",
      "where_conditions": [
        {
          "column": "email",
          "operator": "=",
          "selectivity": 0.95
        }
      ],
      "join_conditions": [
        {
          "local_column": "user_id",
          "foreign_table": "orders",
          "foreign_column": "id",
          "join_type": "INNER"
        }
      ],
      "order_by": [
        {"column": "created_at", "direction": "DESC"}
      ],
      "frequency": 1000,
      "avg_execution_time_ms": 5.2
    }
  ]
}
```

## 最佳实践

### 模式分析
1. **从 DDL 开始**：尽可能使用真实的 CREATE TABLE 语句
2. **包含约束**：捕获所有现有的约束和索引
3. **考虑历史原因**：某些反范式化可能是为了性能而特意设计的
4. **验证结果**：根据业务需求评估建议

### 索引优化
1. **真实的查询模式**：使用实际的应用程序查询，而非理论查询
2. **包含频率**：查询频率对优先级排序至关重要
3. **监控性能**：通过实际的性能测试验证建议
4. **渐进式实施**：逐步添加索引并监控影响

### 迁移计划
1. **测试迁移**：始终先在非生产环境中进行测试
2. **备份优先**：在运行迁移前确保有完整的备份
3. **监控进度**：观察执行期间的锁和性能影响
4. **准备回滚**：确保回滚程序经过测试并随时待命

## 高级用法

### 自定义选择性估算
索引优化器使用基于模式的选择性估算。您可以通过在 schema JSON 中提供基数估算来提高准确性：

```json
{
  "columns": {
    "status": {
      "type": "VARCHAR(20)",
      "cardinality_estimate": 5  # 只有 5 个唯一值
    }
  }
}
```

### 零停机迁移策略
对于生产系统，使用 zero-downtime 标志来生成扩展-收缩 (expand-contract) 迁移：

1. **扩展阶段 (Expand Phase)**：在不带约束的情况下添加新列/表
2. **双向写入 (Dual Write)**：应用程序同时向旧结构和新结构写入数据
3. **回填 (Backfill)**：使用现有数据填充新结构
4. **收缩阶段 (Contract Phase)**：验证后移除旧结构

### 与 CI/CD 集成
将这些工具集成到您的部署管道中：

```bash
# 在 CI 中进行模式验证
python schema_analyzer.py --input schema.sql --output-format json | \
  jq '.constraint_analysis.total_issues' | \
  test $(cat) -eq 0 || exit 1

# 自动生成迁移脚本
python migration_generator.py \
  --current prod_schema.json \
  --target new_schema.json \
  --zero-downtime \
  --output migration.sql
```

## 故障排除

### 常见问题

**“输入文件中未发现表 (No tables found in input file)”**
- 确保 SQL DDL 使用标准的 CREATE TABLE 语法
- 检查 DDL 中的语法错误
- 验证文件编码（建议使用 UTF-8）

**“无效的 JSON schema (Invalid JSON schema)”**
- 使用 JSON 验证器验证 JSON 语法
- 确保所有必填字段都已填写
- 检查外键引用是否使用了 "table.column" 格式

**“分析未显示问题但实际存在问题”**
- 工具使用启发式分析 - 请仔细评估建议
- 某些设计决策可能是故意的（例如为了性能进行反范式化）
- 考虑通用规则可能未涵盖的特定领域需求

### 性能技巧

**大型模式：**
- 使用 `--output-format json` 进行机器处理
- 对于非常庞大的模式，考虑分析表的子集
- 提供基数估算以获得更好的索引建议

**复杂查询：**
- 在查询模式中包含实际的执行时间
- 提供现实的频率估算
- 考虑季节性或使用模式的变化

## 贡献

这是一个不依赖外部库的独立技能。如需扩展功能：

1. 遵循现有的代码模式
2. 保持仅使用 Python 标准库的要求
3. 为新功能添加全面的测试用例
4. 更新文档和示例

## 许可证

本数据库设计器技能是 claude-skills 集合的一部分，遵循相同的许可条款。
