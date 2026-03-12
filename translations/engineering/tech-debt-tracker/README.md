# 技术债追踪器 (Tech Debt Tracker)

一个全面的技术债管理系统，旨在帮助工程团队在代码库中识别、优先排序和跟踪技术债。该技能提供了三个相互关联的工具，构成完整债务管理工作流。

## 概览

技术债就像财务债务——如果不进行系统管理，它会随时间累积并降低团队的交付速度。该技能提供：

- **自动化债务检测**：扫描代码库以识别各种类型的技术债
- **智能优先级排序**：使用成熟的框架根据业务影响对债务进行排序
- **趋势分析**：通过对管理层友好的仪表板跟踪债务的演变

## 工具

### 1. 债务扫描器 (`debt_scanner.py`)

扫描代码库，利用 Python 的 AST 解析和其他语言的正则表达式模式自动检测技术债信号。

**特性：**
- 检测 15 种以上类型的技术债（长函数、复杂度、重复代码、安全问题等）
- 多语言支持（Python、JavaScript、Java、C#、Go 等）
- 可配置的阈值和规则
- 双重输出：面向工具的 JSON 和面向报告的人类可读格式

**用法：**
```bash
# 基础扫描
python scripts/debt_scanner.py /path/to/codebase

# 使用自定义配置和输出
python scripts/debt_scanner.py /path/to/codebase --config config.json --output report.json

# 不同的输出格式
python scripts/debt_scanner.py /path/to/codebase --format both
```

### 2. 债务优先级排序器 (`debt_prioritizer.py`)

获取债务清单，并使用成熟的优先级框架创建优先排序的 backlog。

**特性：**
- 多种优先级框架（延迟成本、WSJF、RICE）
- 带有 ROI 计算的业务影响分析
- Sprint 分配建议
- 带有风险调整的工作量估算
- 管理层和工程报告

**用法：**
```bash
# 基础优先级排序
python scripts/debt_prioritizer.py debt_inventory.json

# 自定义框架和团队规模
python scripts/debt_prioritizer.py inventory.json --framework wsjf --team-size 8

# Sprint 容量规划
python scripts/debt_prioritizer.py inventory.json --sprint-capacity 80 --output backlog.json
```

### 3. 债务仪表板 (`debt_dashboard.py`)

分析历史债务数据，提供趋势分析、健康评分和管理层报告。

**特性：**
- 随时间变化的健康评分趋势
- 债务速率分析（累积 vs 解决）
- 带有业务影响的管理层摘要
- 基于当前趋势的预测
- 战略建议

**用法：**
```bash
# 单个扫描目录
python scripts/debt_dashboard.py --input-dir ./debt_scans/

# 多个特定文件
python scripts/debt_dashboard.py scan1.json scan2.json scan3.json

# 自定义分析周期
python scripts/debt_dashboard.py data.json --period quarterly --team-size 6
```

## 快速入门

### 1. 扫描你的代码库

```bash
# 扫描你的项目
python scripts/debt_scanner.py ~/my-project --output initial_scan.json

# 查看结果
python scripts/debt_scanner.py ~/my-project --format text
```

### 2. 优先排序你的债务

```bash
# 创建优先排序的 backlog
python scripts/debt_prioritizer.py initial_scan.json --output backlog.json

# 查看 Sprint 建议
python scripts/debt_prioritizer.py initial_scan.json --format text
```

### 3. 长期跟踪

```bash
# 在多次扫描后分析趋势
python scripts/debt_dashboard.py scan1.json scan2.json scan3.json --output dashboard.json

# 生成管理层报告
python scripts/debt_dashboard.py --input-dir ./scans/ --format text
```

## 配置

### 扫描器配置

创建 `config.json` 来定制检测规则：

```json
{
  "max_function_length": 50,
  "max_complexity": 10,
  "max_nesting_depth": 4,
  "ignore_patterns": ["*.test.js", "build/", "node_modules/"],
  "file_extensions": {
    "python": [".py"],
    "javascript": [".js", ".jsx", ".ts", ".tsx"]
  }
}
```

### 团队配置

根据团队规模和 Sprint 容量调整工具：

```bash
# 8 人团队，2 周一个 Sprint
python scripts/debt_prioritizer.py inventory.json --team-size 8 --sprint-capacity 160
```

## 示例数据

`assets/` 目录包含用于测试的示例数据：

- `sample_codebase/`：包含各种债务类型的示例代码库
- `sample_debt_inventory.json`：示例债务清单
- `historical_debt_*.json`：用于趋势分析的示例历史数据

在示例数据上尝试工具：

```bash
# 测试扫描器
python scripts/debt_scanner.py assets/sample_codebase

# 测试优先级排序器
python scripts/debt_prioritizer.py assets/sample_debt_inventory.json

# 测试仪表板
python scripts/debt_dashboard.py assets/historical_debt_*.json
```

## 理解输出结果

### 健康评分 (0-100)

- **85-100**：优秀 - 极少债务，可持续的实践
- **70-84**：良好 - 债务水平可控，需要一些关注
- **55-69**：一般 - 债务正在累积，需要集中精力
- **40-54**：较差 - 高债务水平，影响生产力
- **0-39**：严重 - 需要立即采取行动

### 优先级级别

- **严重 (Critical)**：安全问题、阻碍性问题（立即修复）
- **高 (High)**：对质量或交付速度有重大影响（下个 Sprint 修复）
- **中 (Medium)**：中度影响，规划到后续工作中（下个季度修复）
- **低 (Low)**：次要问题，寻找时机修复（方便时修复）

### 债务类别

- **代码质量**：长函数、复杂度、重复代码
- **架构**：设计问题、耦合问题
- **安全**：漏洞、硬编码密钥
- **测试**：缺失测试、覆盖率低
- **文档**：缺失或过时的文档
- **依赖项**：过时的软件包、许可证问题

## 集成到开发工作流

### CI/CD 集成

将债务扫描添加到你的 CI 流水线：

```bash
# 在你的 CI 脚本中
python scripts/debt_scanner.py . --output ci_scan.json
# 与基准线对比，如果发现严重问题则构建失败
```

### Sprint 规划

1. **每周**：运行扫描器以检测新债务
2. **Sprint 规划**：使用优先级排序器进行债务 Story 估点
3. **每月**：生成仪表板进行趋势分析
4. **每季度**：管理层评审并提供战略建议

### 代码评审集成

使用扫描器输出来聚焦代码评审：

```bash
# 扫描 PR 分支
python scripts/debt_scanner.py . --output pr_scan.json

# 与 main 分支基准线对比
# 将评审重点放在产生新债务的区域
```

## 最佳实践

### 债务管理策略

1. **预防**：在 CI 中使用扫描器及早发现债务
2. **优先级排序**：始终根据业务影响确定优先级
3. **分配**：保留 15-20% 的 Sprint 容量用于解决债务
4. **度量**：跟踪健康评分和对交付速度的影响
5. **沟通**：为利益相关者使用仪表板报告

### 常见误区

- **分析瘫痪**：不要花太长时间进行完美的优先级排序
- **仅关注技术**：始终考虑业务影响
- **执行不一致**：确保所有团队使用相同的方法
- **忽略趋势**：关注债务累积率
- **全有或全无**：增量式的债务缩减优于完全不采取行动

### 成功指标

- **健康评分提升**：目标是每季度提升 5 分以上
- **交付速度影响**：将债务对交付速度的影响保持在 20% 以下
- **团队满意度**：调查开发人员对代码质量的满意度
- **事故减少**：跟踪债务与生产环境问题之间的相关性

## 高级用法

### 自定义债务类型

为组织特定的债务模式扩展扫描器：

1. 在 `config.json` 中添加模式
2. 修改扫描器中的检测逻辑
3. 更新优先级排序器中的分类

### 与外部工具集成

- **Jira/GitHub**：将债务项导入为 Ticket
- **SonarQube**：结合静态分析指标
- **APM 工具**：将债务与性能指标关联
- **聊天系统**：将债务告警发送到团队频道

### 自动化报告

设置自动化债务报告：

```bash
#!/bin/bash
# 每日债务监控脚本
python scripts/debt_scanner.py . --output daily_scan.json
python scripts/debt_dashboard.py daily_scan.json --output daily_report.json
# 将报告发送给利益相关者
```

## 故障排除

### 常见问题

**扫描器找不到文件**：检查配置中的 `ignore_patterns`
**优先级排序器给出意外结果**：核实业务影响评分
**仪表板显示趋势平坦**：需要更多的历史数据点

### 性能提示

- 使用 `.gitignore` 模式排除无关文件
- 限制大型单体仓库 (monorepo) 的扫描深度
- 在子集上运行仪表板分析以实现更快迭代

### 获取帮助

1. 查看 `references/` 目录获取详细文档
2. 查看示例数据和预期输出
3. 检查工具源代码以获取定制灵感

## 贡献

该技能旨在根据你组织的需求进行定制：

1. **添加检测规则**：为你的技术栈扩展扫描模式
2. **自定义优先级排序**：为你的业务环境修改评分算法
3. **新的报告格式**：为你的利益相关者添加输出格式
4. **集成钩子**：添加与你现有工具的连接器

代码库在设计时考虑了可扩展性——每个工具都是模块化的，可以独立增强。

---

**请记住**：技术债管理是一个旅程，而不是终点。这些工具可帮助你在开发新功能与保持卓越技术之间做出知情的决策。从细微处着手，衡量影响，并根据对团队有效的方式进行迭代。
