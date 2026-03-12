# 可观测性设计器 (Observability Designer)

一个用于设计生产就绪型可观测性策略的全面工具包，包括 SLI/SLO 框架、告警优化和仪表盘生成。

## 概述 (Overview)

Observability Designer 技能提供了三个强大的 Python 脚本，帮助您创建、优化和维护可观测性系统：

- **SLO 设计器 (SLO Designer)**：生成完整的 SLI/SLO 框架，包含错误预算和燃烧率告警
- **告警优化器 (Alert Optimizer)**：分析并优化现有的告警配置，以减少噪音并提高有效性
- **仪表盘生成器 (Dashboard Generator)**：创建包含基于角色的布局和下钻路径的全面仪表盘规范

## 快速入门 (Quick Start)

### 前置条件

- Python 3.7+
- 无需外部依赖（仅使用 Python 标准库）

### 基本用法

```bash
# 为服务生成 SLO 框架
python3 scripts/slo_designer.py --service-type api --criticality critical --user-facing true --service-name payment-service

# 优化现有告警
python3 scripts/alert_optimizer.py --input assets/sample_alerts.json --analyze-only

# 生成仪表盘规范
python3 scripts/dashboard_generator.py --service-type web --name "Customer Portal" --role sre
```

## 脚本文档 (Scripts Documentation)

### SLO 设计器 (`slo_designer.py`)

根据服务特性生成全面的 SLO 框架。

#### 功能特点
- **自动 SLI 选择**：根据服务类型推荐合适的 SLI
- **目标设定**：根据服务关键程度建议 SLO 目标
- **错误预算计算**：计算错误预算和燃烧率阈值
- **多窗口燃烧率告警**：生成 4 窗口燃烧率告警规则
- **SLA 建议**：提供面向客户的 SLA 指导

#### 用法示例

```bash
# 从服务定义文件生成
python3 scripts/slo_designer.py --input assets/sample_service_api.json --output slo_framework.json

# 从命令行参数生成
python3 scripts/slo_designer.py \
    --service-type api \
    --criticality critical \
    --user-facing true \
    --service-name payment-service \
    --output payment_slos.json

# 仅生成并显示摘要
python3 scripts/slo_designer.py --input assets/sample_service_web.json --summary-only
```

#### 服务定义格式

```json
{
  "name": "payment-service",
  "type": "api",
  "criticality": "critical",
  "user_facing": true,
  "description": "Handles payment processing",
  "team": "payments",
  "environment": "production",
  "dependencies": [
    {
      "name": "user-service",
      "type": "api",
      "criticality": "high"
    }
  ]
}
```

#### 支持的服务类型
- **api**：REST API、GraphQL 服务
- **web**：Web 应用程序、SPA
- **database**：数据库服务、数据存储
- **queue**：消息队列、事件流
- **batch**：批处理作业
- **ml**：机器学习服务

#### 关键程度级别 (Criticality Levels)
- **critical**：99.99% 可用性，<100ms P95 延迟，<0.1% 错误率
- **high**：99.9% 可用性，<200ms P95 延迟，<0.5% 错误率
- **medium**：99.5% 可用性，<500ms P95 延迟，<1% 错误率
- **low**：99% 可用性，<1s P95 延迟，<2% 错误率

### 告警优化器 (`alert_optimizer.py`)

分析现有的告警配置并提供优化建议。

#### 功能特点
- **噪音检测**：识别误报率高的告警
- **覆盖范围分析**：查找监控覆盖范围中的缺口
- **重复检测**：定位冗余或重叠的告警
- **阈值分析**：审查告警阈值的适当性
- **疲劳评估**：评估告警量和路由配置

#### 用法示例

```bash
# 分析现有告警
python3 scripts/alert_optimizer.py --input assets/sample_alerts.json --analyze-only

# 生成优化后的配置
python3 scripts/alert_optimizer.py \
    --input assets/sample_alerts.json \
    --output optimized_alerts.json

# 生成 HTML 报告
python3 scripts/alert_optimizer.py \
    --input assets/sample_alerts.json \
    --report alert_analysis.html \
    --format html
```

#### 告警配置格式

```json
{
  "alerts": [
    {
      "alert": "HighLatency",
      "expr": "histogram_quantile(0.95, rate(http_request_duration_seconds_bucket[5m])) > 0.5",
      "for": "5m",
      "labels": {
        "severity": "warning",
        "service": "payment-service"
      },
      "annotations": {
        "summary": "High request latency detected",
        "runbook_url": "https://runbooks.company.com/high-latency"
      },
      "historical_data": {
        "fires_per_day": 2.5,
        "false_positive_rate": 0.15
      }
    }
  ],
  "services": [
    {
      "name": "payment-service",
      "criticality": "critical"
    }
  ]
}
```

#### 分析类别
- **黄金指标 (Golden Signals)**：延迟、流量、错误、饱和度
- **资源利用率**：CPU、内存、磁盘、网络
- **业务指标**：营收、转化率、用户参与度
- **安全**：认证失败、可疑活动
- **可用性**：运行时间、健康检查

### 仪表盘生成器 (`dashboard_generator.py`)

创建具有基于角色优化的全面仪表盘规范。

#### 功能特点
- **基于角色的布局**：针对 SRE、Developer、Executive 和 Ops 人格进行优化
- **黄金指标覆盖**：自动包含关键监控指标
- **特定服务类型的面板**：根据服务特性定制面板
- **交互元素**：模板变量、下钻路径、时间范围控制
- **Grafana 兼容性**：生成兼容 Grafana 的 JSON

#### 用法示例

```bash
# 从服务定义生成
python3 scripts/dashboard_generator.py \
    --input assets/sample_service_web.json \
    --output dashboard.json

# 针对特定角色优化
python3 scripts/dashboard_generator.py \
    --service-type api \
    --name "Payment Service" \
    --role developer \
    --output payment_dev_dashboard.json

# 生成兼容 Grafana 的 JSON
python3 scripts/dashboard_generator.py \
    --input assets/sample_service_api.json \
    --output dashboard.json \
    --format grafana

# 附带文档
python3 scripts/dashboard_generator.py \
    --service-type web \
    --name "Customer Portal" \
    --output portal_dashboard.json \
    --doc-output portal_docs.md
```

#### 目标角色 (Target Roles)

- **sre**：专注于可用性、延迟、错误、资源利用率
- **developer**：强调延迟、错误、吞吐量、业务指标
- **executive**：突出可用性、业务指标、用户体验
- **ops**：优先考虑资源利用率、容量、告警、部署

#### 面板类型
- **Stat**：带有阈值的单值显示
- **Gauge**：资源利用率和容量指标
- **Timeseries**：趋势分析和历史数据
- **Table**：Top N 列表和详细细分
- **Heatmap**：分布和相关性分析

## 示例数据 (Sample Data)

`assets/` 目录包含用于测试的示例配置：

- `sample_service_api.json`：关键 API 服务定义
- `sample_service_web.json`：高优先级 Web 应用程序定义
- `sample_alerts.json`：包含优化机会的告警配置

`expected_outputs/` 目录显示了每个脚本的示例输出：

- `sample_slo_framework.json`：API 服务的完整 SLO 框架
- `optimized_alerts.json`：优化后的告警配置
- `sample_dashboard.json`：SRE 仪表盘规范

## 最佳实践 (Best Practices)

### SLO 设计
- 每个服务从 1-2 个 SLO 开始并逐步迭代
- 选择直接影响用户体验的 SLI
- 根据用户需求而非技术能力设定目标
- 使用错误预算来平衡可靠性和交付速度

### 告警优化
- 每个告警必须是可操作的 (actionable)
- 针对症状而非原因进行告警
- 使用多窗口燃烧率告警来保护 SLO
- 实施适当的升级和路由策略

### 仪表盘设计
- 遵循视觉层级的 F 模式
- 在不同仪表盘之间使用一致的颜色语义
- 包含用于有效排查故障的下钻路径
- 针对目标角色的特定需求进行优化

## 集成模式 (Integration Patterns)

### CI/CD 集成
```bash
# 在服务上线期间生成 SLO
python3 scripts/slo_designer.py --input service-config.json --output slos.json

# 在流水线中验证告警配置
python3 scripts/alert_optimizer.py --input alerts.json --analyze-only --report validation.html

# 为新服务自动生成仪表盘
python3 scripts/dashboard_generator.py --input service-config.json --format grafana --output dashboard.json
```

### 监控栈集成
- **Prometheus**：生成的告警规则和记录规则
- **Grafana**：可直接导入的仪表盘 JSON
- **Alertmanager**：路由和升级策略
- **PagerDuty**：升级配置

### GitOps 工作流
1. 在版本控制中存储服务定义
2. 在 CI/CD 中生成可观测性配置
3. 通过 GitOps 部署配置
4. 监控有效性并进行迭代

## 高级用法 (Advanced Usage)

### 自定义 SLO 目标
通过在服务定义中包含自定义目标来覆盖默认值：

```json
{
  "name": "special-service",
  "type": "api",
  "criticality": "high",
  "custom_slos": {
    "availability_target": 0.9995,
    "latency_p95_target_ms": 150,
    "error_rate_target": 0.002
  }
}
```

### 告警规则模板
为可重复使用的告警规则使用模板变量：

```yaml
# 生成的 Prometheus 告警规则
- alert: {{ service_name }}_HighLatency
  expr: histogram_quantile(0.95, rate(http_request_duration_seconds_bucket{service="{{ service_name }}"}[5m])) > {{ latency_threshold }}
  for: 5m
  labels:
    severity: warning
    service: "{{ service_name }}"
```

### 仪表盘变体
为不同的用例生成多个仪表盘变体：

```bash
# SRE 运维仪表盘
python3 scripts/dashboard_generator.py --input service.json --role sre --output sre-dashboard.json

# 开发者调试仪表盘
python3 scripts/dashboard_generator.py --input service.json --role developer --output dev-dashboard.json

# 高管业务仪表盘
python3 scripts/dashboard_generator.py --input service.json --role executive --output exec-dashboard.json
```

## 故障排除 (Troubleshooting)

### 常见问题

#### 脚本执行错误
- 确保已安装 Python 3.7+
- 检查文件路径和权限
- 验证输入文件中的 JSON 语法

#### 无效的服务定义
- 必填字段：`name`、`type`、`criticality`
- 有效的服务类型：`api`、`web`、`database`、`queue`、`batch`、`ml`
- 有效的关键程度级别：`critical`、`high`、`medium`、`low`

#### 缺失历史数据
- 告警历史数据是可选的，但有助于改进分析
- 在可用时包含 `fires_per_day` 和 `false_positive_rate`
- 使用监控系统 API 来填充历史指标

### 调试模式
通过设置环境变量开启详细日志：

```bash
export DEBUG=1
python3 scripts/slo_designer.py --input service.json
```

## 贡献 (Contributing)

### 开发设置
```bash
# 克隆仓库
git clone <repository-url>
cd engineering/observability-designer

# 运行测试
python3 -m pytest tests/

# 代码检查
python3 -m flake8 scripts/
```

### 添加新功能
1. 遵循现有的代码模式和错误处理机制
2. 包含全面的 docstring 和类型提示
3. 为新功能添加测试用例
4. 更新文档和示例

## 支持 (Support)

如有疑问、问题或功能请求：
- 检查现有文档和示例
- 查看 `references/` 中的参考资料
- 提交 issue 并附带详细的复现步骤
- 报告 bug 时请包含示例配置

---

*此技能是 Claude Skills 市场的一部分。有关可观测性最佳实践的更多信息，请参阅 `references/` 目录中的参考文档。*
