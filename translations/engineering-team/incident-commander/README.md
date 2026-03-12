# 事故指挥官技能 (Incident Commander Skill)

一个全面的事故响应框架，提供从检测、解决到事故后复盘管理技术事故的结构化工具。

## 概览 (Overview)

本技能实现了来自大规模 SRE 和 DevOps 团队经过实战检验的最佳实践，提供：

- **自动化严重程度分级** - 智能事故分类
- **时间轴重建** - 将散乱的事件转化为连贯的叙述
- **事故后复盘 (PIR) 生成** - 带有 RCA（根因分析）框架的结构化 PIR
- **沟通模板** - 预置的利益相关者沟通内容
- **全面文档** - 事故响应参考指南

## 快速上手 (Quick Start)

### 事故分级 (Classify an Incident)

```bash
# 从 JSON 文件
python scripts/incident_classifier.py --input incident.json --format text

# 从标准输入文本
echo "Database is down affecting all users" | python scripts/incident_classifier.py --format text

# 交互模式
python scripts/incident_classifier.py --interactive
```

### 重建时间轴 (Reconstruct Timeline)

```bash
# 分析事件时间轴
python scripts/timeline_reconstructor.py --input events.json --format text

# 带有差异分析
python scripts/timeline_reconstructor.py --input events.json --gap-analysis --format markdown
```

### 生成 PIR 文档 (Generate PIR Document)

```bash
# 基础 PIR
python scripts/pir_generator.py --incident incident.json --format markdown

# 包含时间轴的全面 PIR
python scripts/pir_generator.py --incident incident.json --timeline timeline.json --rca-method fishbone
```

## 脚本 (Scripts)

### incident_classifier.py

**用途：** 分析事故描述并提供严重程度分级、团队建议和响应模板。

**输入：** 包含事故详情的 JSON 对象或纯文本描述。
**输出：** JSON + 可读性强的分类报告。

**输入示例：**
```json
{
  "description": "Database connection timeouts causing 500 errors",
  "service": "payment-api",
  "affected_users": "80%",
  "business_impact": "high"
}
```

**核心功能：**
- SEV1-4 严重程度分级
- 建议的响应团队
- 初始操作优先级
- 沟通模板
- 响应时间表

### timeline_reconstructor.py

**用途：** 从带有时间戳的事件中重建事故时间轴，识别阶段并进行差异分析。

**输入：** 带有时间戳事件的 JSON 数组。
**输出：** 格式化的时间轴，包含阶段分析和指标。

**输入示例：**
```json
[
  {
    "timestamp": "2024-01-01T12:00:00Z",
    "source": "monitoring",
    "message": "High error rate detected",
    "severity": "critical",
    "actor": "system"
  }
]
```

**核心功能：**
- 阶段检测（检测 → 分类 → 缓解 → 解决）
- 持续时间分析
- 缺口识别
- 沟通有效性分析
- 响应指标

### pir_generator.py

**用途：** 使用多种 RCA 框架生成全面的事故后复盘 (Post-Incident Review) 文档。

**输入：** 事故数据 JSON，可选的时间轴数据。
**输出：** 带有 RCA 分析的结构化 PIR 文档。

**核心功能：**
- 多种 RCA 方法（5 Whys, 鱼骨图, 时间轴, 领结分析）
- 自动化行动项生成
- 经验教训分类
- 跟进计划
- 完整性评估

## 示例数据 (Sample Data)

`assets/` 目录包含用于测试的示例数据文件：

- `sample_incident_classification.json` - 数据库连接池耗尽事故
- `sample_timeline_events.json` - 包含跨阶段 21 个事件的完整时间轴
- `sample_incident_pir_data.json` - 用于生成 PIR 的全面事故数据
- `simple_incident.json` - 用于基础测试的最小化事故
- `simple_timeline_events.json` - 简单的 4 事件时间轴

## 预期输出 (Expected Outputs)

`expected_outputs/` 目录包含展示每个脚本产出内容的参考输出：

- `incident_classification_text_output.txt` - 详细的分类报告
- `timeline_reconstruction_text_output.txt` - 完整的时间轴分析
- `pir_markdown_output.md` - 完整的 PIR 文档
- `simple_incident_classification.txt` - 基础分类示例

## 参考文档 (Reference Documentation)

### references/incident_severity_matrix.md
完整的严重程度分类系统，包含：
- SEV1-4 的定义和标准
- 响应要求和时间表
- 升级路径
- 沟通要求
- 决策树和示例

### references/rca_frameworks_guide.md  
根因分析详细指南：
- 5 Whys 方法论
- 鱼骨图 (石川图) 分析
- 时间轴分析技术
- 高风险事故的领结分析 (Bow Tie analysis)
- 框架选择指南

### references/communication_templates.md
标准化的沟通模板：
- 特定严重程度的通知模板
- 面向特定利益相关者的消息
- 升级沟通
- 解决通知
- 客户沟通指南

## 使用模式 (Usage Patterns)

### 端到端事故工作流

1. **初始分类**
```bash
echo "Payment API returning 500 errors for 70% of requests" | \
  python scripts/incident_classifier.py --format text
```

2. **时间轴重建**（收集事件后）
```bash
python scripts/timeline_reconstructor.py \
  --input events.json \
  --gap-analysis \
  --format markdown \
  --output timeline.md
```

3. **PIR 生成**（事故解决后）
```bash
python scripts/pir_generator.py \
  --incident incident.json \
  --timeline timeline.md \
  --rca-method fishbone \
  --output pir.md
```

### 集成示例

**CI/CD 流水线集成：**
```bash
# 对部署问题进行分级
cat deployment_error.log | python scripts/incident_classifier.py --format json
```

**监控集成：**
```bash
# 处理告警事件
curl -s "monitoring-api/events" | python scripts/timeline_reconstructor.py --format text
```

**故障演练生成：**
利用分类输出自动选择合适的故障演练方案 (runbooks) 和升级流程。

## 质量标准 (Quality Standards)

- **零外部依赖** - 所有脚本仅使用 Python 标准库
- **双重输出格式** - 同时支持 JSON（机器可读）和文本（人类可读）
- **健壮的输入处理** - 优雅处理缺失或格式错误的数据
- **专业默认设置** - 带有主见的、经受过实战考验的配置
- **全面测试** - 包含示例数据和预期输出

## 技术要求 (Technical Requirements)

- Python 3.6+
- 无需外部依赖
- 兼容标准 Unix 工具（管道、重定向）
- 跨平台兼容

## 严重程度分类参考 (Severity Classification Reference)

| 严重程度 | 描述 | 响应时间 | 更新频率 |
|----------|-------------|---------------|------------------|
| **SEV1** | 完全停机 | 5 分钟 | 每 15 分钟 |
| **SEV2** | 重大降级 | 15 分钟 | 每 30 分钟 |
| **SEV3** | 轻微影响 | 2 小时 | 关键里程碑时 |
| **SEV4** | 低影响 | 1-2 天 | 每周 |

## 获取帮助 (Getting Help)

每个脚本都包含详尽的帮助信息：
```bash
python scripts/incident_classifier.py --help
python scripts/timeline_reconstructor.py --help  
python scripts/pir_generator.py --help
```

关于方法论的问题，请参阅 `references/` 目录中的参考文档。

## 贡献 (Contributing)

添加新功能时：
1. 保持零外部依赖
2. 向 `assets/` 添加全面的示例
3. 更新 `expected_outputs/` 中的预期输出
4. 遵循既有的参数解析和输出格式模式

## 许可证 (License)

本技能是 claude-skills 仓库的一部分。详情请参阅主仓库的 LICENSE。
