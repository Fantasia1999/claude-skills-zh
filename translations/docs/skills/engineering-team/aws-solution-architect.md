---
title: "AWS 解决方案架构师"
description: "AWS 解决方案架构师 - 来自工程（核心）领域的 Claude Code 技能。"
---

# AWS 解决方案架构师

**领域：** 工程（核心） | **技能：** `aws-solution-architect` | **来源：** [`engineering-team/aws-solution-architect/SKILL.md`](https://github.com/alirezarezvani/claude-skills/tree/main/engineering-team/aws-solution-architect/SKILL.md)

---


# AWS 解决方案架构师

使用基础设施即代码 (IaC) 模板为初创公司设计可扩展且具有成本效益的 AWS 架构。

---

## 工作流

### 步骤 1：收集需求

收集应用程序规范：

```
- 应用程序类型（Web 应用、移动后端、数据流水线、SaaS）
- 预期用户数和每秒请求数
- 预算约束（每月支出限额）
- 团队规模和 AWS 经验水平
- 合规性要求（GDPR、HIPAA、SOC 2）
- 可用性要求（SLA、RPO/RTO）
```

### 步骤 2：设计架构

运行架构设计器以获取模式建议：

```bash
python scripts/architecture_designer.py --input requirements.json
```

**示例输出：**

```json
{
  "recommended_pattern": "serverless_web",
  "service_stack": ["S3", "CloudFront", "API Gateway", "Lambda", "DynamoDB", "Cognito"],
  "estimated_monthly_cost_usd": 35,
  "pros": ["运维开销低", "按需付费", "自动扩展"],
  "cons": ["冷启动", "15 分钟 Lambda 限制", "最终一致性"]
}
```

从推荐模式中选择：
- **无服务器 Web (Serverless Web)**：S3 + CloudFront + API Gateway + Lambda + DynamoDB
- **事件驱动微服务 (Event-Driven Microservices)**：EventBridge + Lambda + SQS + Step Functions
- **三层架构 (Three-Tier)**：ALB + ECS Fargate + Aurora + ElastiCache
- **GraphQL 后端 (GraphQL Backend)**：AppSync + Lambda + DynamoDB + Cognito

有关详细模式规范，请参阅 `references/architecture_patterns.md`。

**验证检查点：** 在继续步骤 3 之前，确认推荐的模式符合团队的运维成熟度和合规性要求。

### 步骤 3：生成 IaC 模板

为所选模式创建基础设施即代码：

```bash
# 无服务器堆栈 (CloudFormation)
python scripts/serverless_stack.py --app-name my-app --region us-east-1
```

**示例 CloudFormation YAML 输出（核心无服务器资源）：**

```yaml
AWSTemplateFormatVersion: '2010-09-09'
Transform: AWS::Serverless-2016-10-31

Parameters:
  AppName:
    Type: String
    Default: my-app

Resources:
  ApiFunction:
    Type: AWS::Serverless::Function
    Properties:
      Handler: index.handler
      Runtime: nodejs20.x
      MemorySize: 512
      Timeout: 30
      Environment:
        Variables:
          TABLE_NAME: !Ref DataTable
      Policies:
        - DynamoDBCrudPolicy:
            TableName: !Ref DataTable
      Events:
        ApiEvent:
          Type: Api
          Properties:
            Path: /{proxy+}
            Method: ANY

  DataTable:
    Type: AWS::DynamoDB::Table
    Properties:
      BillingMode: PAY_PER_REQUEST
      AttributeDefinitions:
        - AttributeName: pk
          AttributeType: S
        - AttributeName: sk
          AttributeType: S
      KeySchema:
        - AttributeName: pk
          KeyType: HASH
        - AttributeName: sk
          KeyType: RANGE
```

> 包含 API Gateway、Cognito、IAM 角色和 CloudWatch 日志的完整模板由 `serverless_stack.py` 生成，也可在 `references/architecture_patterns.md` 中找到。

**示例 CDK TypeScript 代码段（三层架构模式）：**

```typescript
import * as ecs from 'aws-cdk-lib/aws-ecs';
import * as ec2 from 'aws-cdk-lib/aws-ec2';
import * as rds from 'aws-cdk-lib/aws-rds';

const vpc = new ec2.Vpc(this, 'AppVpc', { maxAzs: 2 });

const cluster = new ecs.Cluster(this, 'AppCluster', { vpc });

const db = new rds.ServerlessCluster(this, 'AppDb', {
  engine: rds.DatabaseClusterEngine.auroraPostgres({
    version: rds.AuroraPostgresEngineVersion.VER_15_2,
  }),
  vpc,
  scaling: { minCapacity: 0.5, maxCapacity: 4 },
});
```

### 步骤 4：审查成本

分析预估成本和优化机会：

```bash
python scripts/cost_optimizer.py --resources current_setup.json --monthly-spend 2000
```

**示例输出：**

```json
{
  "current_monthly_usd": 2000,
  "recommendations": [
    { "action": "调整 RDS 大小 db.r5.2xlarge → db.r5.large", "savings_usd": 420, "priority": "high" },
    { "action": "以 40% 利用率购买 1 年期 Compute Savings Plan", "savings_usd": 310, "priority": "high" },
    { "action": "将 >90 天的 S3 对象移至 Glacier Instant Retrieval", "savings_usd": 85, "priority": "medium" }
  ],
  "total_potential_savings_usd": 815
}
```

输出包括：
- 各服务的每月费用明细
- 调整大小建议
- Savings Plans 机会
- 潜在的每月节省额

### 步骤 5：部署

部署生成的基础设施：

```bash
# CloudFormation
aws cloudformation create-stack \
  --stack-name my-app-stack \
  --template-body file://template.yaml \
  --capabilities CAPABILITY_IAM

# CDK
cdk deploy

# Terraform
terraform init && terraform apply
```

### 步骤 6：验证并处理故障

验证部署并设置监控：

```bash
# 检查堆栈状态
aws cloudformation describe-stacks --stack-name my-app-stack

# 设置 CloudWatch 告警
aws cloudwatch put-metric-alarm --alarm-name high-errors ...
```

**如果堆栈创建失败：**

1. 检查失败原因：
   ```bash
   aws cloudformation describe-stack-events \
     --stack-name my-app-stack \
     --query 'StackEvents[?ResourceStatus==`CREATE_FAILED`]'
   ```
2. 查看 CloudWatch Logs 以获取 Lambda 或 ECS 错误。
3. 修复模板或资源配置。
4. 在重试前删除失败的堆栈：
   ```bash
   aws cloudformation delete-stack --stack-name my-app-stack
   # 等待删除完成
   aws cloudformation wait stack-delete-complete --stack-name my-app-stack
   # 重新部署
   aws cloudformation create-stack ...
   ```

**常见失败原因：**
- IAM 权限错误 → 验证 `--capabilities CAPABILITY_IAM` 和角色信任策略
- 资源额度超限 → 通过 Service Quotas 控制台请求增加配额
- 模板语法无效 → 在部署前运行 `aws cloudformation validate-template --template-body file://template.yaml`

---

## 工具

### architecture_designer.py

根据需求生成架构模式。

```bash
python scripts/architecture_designer.py --input requirements.json --output design.json
```

**输入：** 包含应用类型、规模、预算、合规需求的 JSON
**输出：** 推荐模式、服务栈、成本估算、优缺点

### serverless_stack.py

创建无服务器 CloudFormation 模板。

```bash
python scripts/serverless_stack.py --app-name my-app --region us-east-1
```

**输出：** 生产就绪的 CloudFormation YAML，包含：
- API Gateway + Lambda
- DynamoDB 表
- Cognito 用户池
- 最小特权原则的 IAM 角色
- CloudWatch 日志

### cost_optimizer.py

分析成本并推荐优化方案。

```bash
python scripts/cost_optimizer.py --resources inventory.json --monthly-spend 5000
```

**输出：** 针对以下方面的建议：
- 闲置资源移除
- 实例规格调整
- 预留容量购买
- 存储层级转换
- NAT Gateway 替代方案

---

## 快速开始

### MVP 架构 (< $100/月)

```
提问："为一个拥有 1000 个用户的移动应用设计一个无服务器 MVP 后端"

结果：
- 使用 Lambda + API Gateway 构建 API
- 使用 DynamoDB 按需付费模式存储数据
- 使用 Cognito 进行身份验证
- 使用 S3 + CloudFront 处理静态资产
- 预估：$20-50/月
```

### 扩展架构 ($500-2000/月)

```
提问："为一个拥有 5 万名用户的 SaaS 平台设计一个可扩展架构"

结果：
- 使用 ECS Fargate 处理容器化 API
- 使用 Aurora Serverless 处理关系型数据
- 使用 ElastiCache 进行会话缓存
- 使用 CloudFront 作为 CDN
- 使用 CodePipeline 进行 CI/CD
- 多可用区 (Multi-AZ) 部署
```

### 成本优化

```
提问："优化我的 AWS 设置以降低 30% 的成本。当前支出：$3000/月"

提供：当前资源清单（EC2、RDS、S3 等）

结果：
- 识别闲置资源
- 规格调整建议
- Savings Plans 分析
- 存储生命周期策略
- 目标节省额：$900/月
```

### IaC 生成

```
提问："为具有自动扩展功能的三层 Web 应用生成 CloudFormation"

结果：
- 带有公有/私有子网的 VPC
- 带有 HTTPS 的 ALB
- 带有自动扩展功能的 ECS Fargate
- 带有读取副本的 Aurora
- 安全组和 IAM 角色
```

---

## 输入需求

为架构设计提供以下详细信息：

| 需求 | 描述 | 示例 |
|-------------|-------------|---------|
| 应用程序类型 | 你正在构建的内容 | SaaS 平台、移动后端 |
| 预期规模 | 用户数、请求数/秒 | 10k 用户、100 RPS |
| 预算 | 每月 AWS 限额 | 最高 $500/月 |
| 团队背景 | 规模、AWS 经验 | 3 名开发人员，中级水平 |
| 合规性 | 监管需求 | HIPAA, GDPR, SOC 2 |
| 可用性 | 运行时间要求 | 99.9% SLA, 1 小时 RPO |

**JSON 格式：**

```json
{
  "application_type": "saas_platform",
  "expected_users": 10000,
  "requests_per_second": 100,
  "budget_monthly_usd": 500,
  "team_size": 3,
  "aws_experience": "intermediate",
  "compliance": ["SOC2"],
  "availability_sla": "99.9%"
}
```

---

## 输出格式

### 架构设计

- 带有原理解释的模式建议
- 服务栈图 (ASCII)
- 每月成本估算和权衡分析

### IaC 模板

- **CloudFormation YAML**：生产就绪的 SAM/CFN 模板
- **CDK TypeScript**：类型安全的基础设施代码
- **Terraform HCL**：多云兼容的配置

### 成本分析

- 包含优化建议的当前支出明细
- 优先行动清单（高/中/低）和实施检查表

---

## 参考文档

| 文档 | 内容 |
|----------|----------|
| `references/architecture_patterns.md` | 6 种模式：无服务器、微服务、三层架构、数据处理、GraphQL、多区域 |
| `references/service_selection.md` | 计算、数据库、存储、消息传递的选择决策矩阵 |
| `references/best_practices.md` | 无服务器设计、成本优化、安全加固、可扩展性 |
