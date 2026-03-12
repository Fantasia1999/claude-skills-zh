# Migration Architect

**级别：** 强大 (POWERFUL)  
**类别：** 工程 - 迁移策略  
**目的：** 零停机迁移规划、兼容性验证和回滚策略生成

## 概览 (Overview)

Migration Architect 技能为规划、执行和验证复杂的系统迁移提供了全面的工具和方法论，旨在将业务影响降至最低。该技能将经过验证的迁移模式与自动化规划工具相结合，确保系统、数据库和基础设施之间的成功转换。

## 组件 (Components)

### 核心脚本

1. **migration_planner.py** - 自动化迁移计划生成
2. **compatibility_checker.py** - Schema 和 API 兼容性分析  
3. **rollback_generator.py** - 全面的回滚流程生成

### 参考文档

- **migration_patterns_catalog.md** - 经过验证的迁移模式详细目录
- **zero_downtime_techniques.md** - 全面的零停机迁移技术
- **data_reconciliation_strategies.md** - 高级数据一致性和对账策略

### 示例资产

- **sample_database_migration.json** - 示例数据库迁移规范
- **sample_service_migration.json** - 示例服务迁移规范
- **database_schema_before.json** - 迁移前的数据库 Schema 示例
- **database_schema_after.json** - 迁移后的数据库 Schema 示例

## 快速开始

### 1. 生成迁移计划

```bash
python3 scripts/migration_planner.py \
  --input assets/sample_database_migration.json \
  --output migration_plan.json \
  --format both
```

**输入：** 包含源、目标、约束和要求的迁移规范
**输出：** 详细的分阶段迁移计划，包含风险评估、时间表和验证门禁

### 2. 检查兼容性

```bash
python3 scripts/compatibility_checker.py \
  --before assets/database_schema_before.json \
  --after assets/database_schema_after.json \
  --type database \
  --output compatibility_report.json \
  --format both
```

**输入：** 迁移前后的 Schema 定义
**输出：** 包含中断性变更、迁移脚本和建议的兼容性报告

### 3. 生成回滚流程

```bash
python3 scripts/rollback_generator.py \
  --input migration_plan.json \
  --output rollback_runbook.json \
  --format both
```

**输入：** 步骤 1 中生成的迁移计划
**输出：** 全面的回滚操作手册，包含流程、触发器和沟通模板

## 脚本详情

### 迁移规划器 (`migration_planner.py`)

生成全面的迁移计划，包括：

- 带有依赖关系和验证门禁的**分阶段方法**
- 带有缓解策略的**风险评估**
- 基于复杂性和约束的**时间表估算**
- **回滚触发器**和成功标准
- **利益相关者沟通**模板

**用法：**
```bash
python3 scripts/migration_planner.py [OPTIONS]

Options:
  --input, -i     输入迁移规范文件 (JSON) [必填]
  --output, -o    迁移计划输出文件 (JSON)
  --format, -f    输出格式：json, text, both (默认：both)
  --validate      仅验证迁移规范
```

**输入格式：**
```json
{
  "type": "database|service|infrastructure",
  "pattern": "schema_change|strangler_fig|blue_green",
  "source": "Source system description",
  "target": "Target system description", 
  "constraints": {
    "max_downtime_minutes": 30,
    "data_volume_gb": 2500,
    "dependencies": ["service1", "service2"],
    "compliance_requirements": ["GDPR", "SOX"]
  }
}
```

### 兼容性检查器 (`compatibility_checker.py`)

分析 Schema 版本之间的兼容性：

- **中断性变更检测**（删除字段、类型更改、添加约束）
- **数据迁移需求**识别
- **建议的迁移脚本**生成
- 针对每项变更的**风险评估**

**用法：**
```bash
python3 scripts/compatibility_checker.py [OPTIONS]

Options:
  --before        迁移前 Schema 文件 (JSON) [必填]
  --after         迁移后 Schema 文件 (JSON) [必填]
  --type          Schema 类型：database, api (默认：database)
  --output, -o    兼容性报告输出文件 (JSON)
  --format, -f    输出格式：json, text, both (默认：both)
```

**退出代码：**
- `0`: 无兼容性问题
- `1`: 发现潜在的中断性变更
- `2`: 发现中断性变更

### 回滚生成器 (`rollback_generator.py`)

创建全面的回滚流程：

- **逐阶段回滚**步骤
- 回滚的**自动化触发条件**
- **数据恢复流程** 
- 针对不同受众的**沟通模板**
- 回滚成功的**验证清单**

**用法：**
```bash
python3 scripts/rollback_generator.py [OPTIONS]

Options:
  --input, -i     输入迁移计划文件 (JSON) [必填]
  --output, -o    回滚操作手册输出文件 (JSON)
  --format, -f    输出格式：json, text, both (默认：both)
```

## 支持的迁移模式

### 数据库迁移

- **扩展-收缩模式 (Expand-Contract Pattern)** - 零停机 Schema 演进
- **并行 Schema 模式 (Parallel Schema Pattern)** - 并存的 Schema 迁移
- **事件溯源迁移 (Event Sourcing Migration)** - 事件驱动的数据迁移

### 服务迁移

- **绞杀者植物模式 (Strangler Fig Pattern)** - 逐步替换遗留系统
- **并行运行模式 (Parallel Run Pattern)** - 通过双重执行缓解风险
- **蓝绿部署 (Blue-Green Deployment)** - 零停机服务更新

### 基础设施迁移

- **重新托管 (Lift and Shift)** - 最小改动的快速云迁移
- **混合云迁移 (Hybrid Cloud Migration)** - 逐步采用云端
- **多云迁移 (Multi-Cloud Migration)** - 跨多个提供商的分布

## 示例工作流

### 1. 数据库 Schema 迁移

```bash
# 生成迁移计划
python3 scripts/migration_planner.py \
  --input assets/sample_database_migration.json \
  --output db_migration_plan.json

# 检查 Schema 兼容性
python3 scripts/compatibility_checker.py \
  --before assets/database_schema_before.json \
  --after assets/database_schema_after.json \
  --type database \
  --output schema_compatibility.json

# 生成回滚流程
python3 scripts/rollback_generator.py \
  --input db_migration_plan.json \
  --output db_rollback_runbook.json
```

### 2. 服务迁移

```bash
# 生成服务迁移计划
python3 scripts/migration_planner.py \
  --input assets/sample_service_migration.json \
  --output service_migration_plan.json

# 生成回滚流程
python3 scripts/rollback_generator.py \
  --input service_migration_plan.json \
  --output service_rollback_runbook.json
```

## 输出示例

### 迁移计划结构

```json
{
  "migration_id": "abc123def456",
  "source_system": "Legacy User Service",
  "target_system": "New User Service",
  "migration_type": "service",
  "complexity": "medium",
  "estimated_duration_hours": 72,
  "phases": [
    {
      "name": "preparation",
      "description": "Prepare systems and teams for migration",
      "duration_hours": 8,
      "validation_criteria": ["All backups completed successfully"],
      "rollback_triggers": ["Critical system failure"],
      "risk_level": "medium"
    }
  ],
  "risks": [
    {
      "category": "technical",
      "description": "Service compatibility issues",
      "severity": "high",
      "mitigation": "Comprehensive integration testing"
    }
  ]
}
```

### 兼容性报告结构

```json
{
  "overall_compatibility": "potentially_incompatible",
  "breaking_changes_count": 2,
  "potentially_breaking_count": 3,
  "issues": [
    {
      "type": "required_column_added", 
      "severity": "breaking",
      "description": "Required column 'email_verified_at' added",
      "suggested_migration": "Add default value initially"
    }
  ],
  "migration_scripts": [
    {
      "script_type": "sql",
      "description": "Add email verification columns",
      "script_content": "ALTER TABLE users ADD COLUMN email_verified_at TIMESTAMP;",
      "rollback_script": "ALTER TABLE users DROP COLUMN email_verified_at;"
    }
  ]
}
```

## 最佳实践

### 规划阶段
1. **从风险评估开始** - 在规划之前识别故障模式
2. **为回滚而设计** - 每一步都应有经过测试的回滚流程
3. **在预发布环境 (Staging) 验证** - 在类生产环境中执行完整迁移
4. **规划逐步推广** - 使用特性标志 (Feature Flags) 和流量路由

### 执行阶段
1. **持续监控** - 跟踪技术和业务指标
2. **主动沟通** - 及时告知利益相关者
3. **记录一切** - 维护详细日志以便分析
4. **保持灵活性** - 准备好根据实际表现进行调整

### 验证阶段
1. **自动化验证** - 使用自动化的数据一致性和性能检查
2. **测试业务逻辑** - 端到端验证关键业务流程
3. **负载测试** - 验证预期生产负载下的性能
4. **安全验证** - 确保安全控制正常运行

## 集成

### CI/CD 管道集成

```yaml
# GitHub Actions 工作流示例
name: Migration Validation
on: [push, pull_request]

jobs:
  validate-migration:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v2
      - name: Validate Migration Plan
        run: |
          python3 scripts/migration_planner.py \
            --input migration_spec.json \
            --validate
      - name: Check Compatibility
        run: |
          python3 scripts/compatibility_checker.py \
            --before schema_before.json \
            --after schema_after.json \
            --type database
```

### 监控集成

这些工具生成的指标和告警可以集成到：
- **Prometheus** - 用于指标采集
- **Grafana** - 用于可视化和仪表盘
- **PagerDuty** - 用于事件管理
- **Slack** - 用于团队通知

## 高级功能

### 机器学习集成
- 针对数据一致性问题的异常检测
- 迁移成功概率的预测分析
- 用于迁移优化的自动化模式识别

### 性能优化
- 大规模迁移的并行处理
- 增量对账策略
- 用于验证的统计抽样

### 合规性支持
- GDPR 合规性跟踪
- SOX 审计追踪生成
- HIPAA 安全验证

## 故障排除

### 常见问题

**“迁移计划验证失败”**
- 检查迁移规范中的 JSON 语法
- 确保所有必填字段完整
- 验证约束值是否切实可行

**“兼容性检查器报告误报”**
- 检查排除字段配置
- 检查数据类型映射兼容性
- 调整数值比较的容差设置

**“回滚流程似乎不完整”**
- 确保迁移计划包含所有阶段
- 确认指定了数据库备份位置
- 检查所有依赖关系是否已记录

### 获取帮助

1. **查阅文档** - 查看参考文档中的模式和技术
2. **检查示例文件** - 使用提供的资产作为模板
3. **检查预期输出** - 将您的结果与示例输出进行对比
4. **验证输入** - 确保输入文件符合预期格式

## 贡献

若要扩展或修改 Migration Architect 技能：

1. **添加新模式** - 在 migration_planner.py 中扩展模式模板
2. **增强兼容性检查** - 在 compatibility_checker.py 中添加新的验证规则
3. **改进回滚流程** - 在 rollback_generator.py 中添加专门的回滚步骤
4. **更新文档** - 保持参考文档与新模式同步更新

## 许可证

此技能是 claude-skills 仓库的一部分，遵循相同的许可证条款。
