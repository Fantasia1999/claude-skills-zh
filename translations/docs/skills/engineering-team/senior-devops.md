---
title: "高级 DevOps (Senior Devops)"
description: "高级 DevOps (Senior Devops) - 来自工程（核心）领域的 Claude Code 技能。"
---

# 高级 DevOps (Senior Devops)

**领域：** 工程（核心） | **技能：** `senior-devops` | **来源：** [`engineering-team/senior-devops/SKILL.md`](https://github.com/alirezarezvani/claude-skills/tree/main/engineering-team/senior-devops/SKILL.md)

---


# 高级 DevOps (Senior Devops)

为高级 DevOps 提供的完整工具包，包含现代工具和最佳实践。

## 快速开始

### 核心能力

本技能通过自动化脚本提供三项核心能力：

```bash
# 脚本 1: Pipeline Generator — 为 GitHub Actions 或 CircleCI 构建 CI/CD 流水线脚手架
python scripts/pipeline_generator.py ./app --platform=github --stages=build,test,deploy

# 脚本 2: Terraform Scaffolder — 为 AWS/GCP/Azure 生成并验证 IaC 模块
python scripts/terraform_scaffolder.py ./infra --provider=aws --module=ecs-service --verbose

# 脚本 3: Deployment Manager — 编排支持回滚的容器部署
python scripts/deployment_manager.py deploy --env=production --image=app:1.2.3 --strategy=blue-green
```

## 核心能力

### 1. 流水线生成器 (Pipeline Generator)

为 GitHub Actions 或 CircleCI 构建 CI/CD 流水线配置脚手架，包含构建、测试、安全扫描和部署等阶段。

**示例 — GitHub Actions 工作流：**
```yaml
# .github/workflows/ci.yml
name: CI/CD Pipeline
on:
  push:
    branches: [main, develop]
  pull_request:
    branches: [main]

jobs:
  build-and-test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - name: Set up Node.js
        uses: actions/setup-node@v4
        with:
          node-version: '20'
          cache: 'npm'
      - run: npm ci
      - run: npm run lint
      - run: npm test -- --coverage
      - name: Upload coverage
        uses: codecov/codecov-action@v4

  build-docker:
    needs: build-and-test
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - name: Build and push image
        uses: docker/build-push-action@v5
        with:
          push: ${{ github.ref == 'refs/heads/main' }}
          tags: ghcr.io/${{ github.repository }}:${{ github.sha }}

  deploy:
    needs: build-docker
    if: github.ref == 'refs/heads/main'
    runs-on: ubuntu-latest
    steps:
      - name: Deploy to ECS
        run: |
          aws ecs update-service \
            --cluster production \
            --service app-service \
            --force-new-deployment
```

**用法：**
```bash
python scripts/pipeline_generator.py <项目路径> --platform=github|circleci --stages=build,test,deploy
```

### 2. Terraform 脚手架 (Terraform Scaffolder)

生成、验证并规划 Terraform 模块。强制执行一致的模块结构，并在执行任何 apply 之前运行 `terraform validate` + `terraform plan`。

**示例 — AWS ECS 服务模块：**
```hcl
# modules/ecs-service/main.tf
resource "aws_ecs_task_definition" "app" {
  family                   = var.service_name
  requires_compatibilities = ["FARGATE"]
  network_mode             = "awsvpc"
  cpu                      = var.cpu
  memory                   = var.memory

  container_definitions = jsonencode([{
    name      = var.service_name
    image     = var.container_image
    essential = true
    portMappings = [{
      containerPort = var.container_port
      protocol      = "tcp"
    }]
    environment = [for k, v in var.env_vars : { name = k, value = v }]
    logConfiguration = {
      logDriver = "awslogs"
      options = {
        awslogs-group         = "/ecs/${var.service_name}"
        awslogs-region        = var.aws_region
        awslogs-stream-prefix = "ecs"
      }
    }
  }])
}

resource "aws_ecs_service" "app" {
  name            = var.service_name
  cluster         = var.cluster_id
  task_definition = aws_ecs_task_definition.app.arn
  desired_count   = var.desired_count
  launch_type     = "FARGATE"

  network_configuration {
    subnets          = var.private_subnet_ids
    security_groups  = [aws_security_group.app.id]
    assign_public_ip = false
  }

  load_balancer {
    target_group_arn = aws_lb_target_group.app.arn
    container_name   = var.service_name
    container_port   = var.container_port
  }
}
```

**用法：**
```bash
python scripts/terraform_scaffolder.py <目标路径> --provider=aws|gcp|azure --module=ecs-service|gke-deployment|aks-service [--verbose]
```

### 3. 部署管理器 (Deployment Manager)

使用蓝/绿或滚动策略编排部署，包含健康检查门禁以及失败时的自动回滚。

**示例 — Kubernetes 蓝/绿部署（针对 blue 槽位的特定元素）：**
```yaml
# k8s/deployment-blue.yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: app-blue
  labels:
    app: myapp
    slot: blue      # slot 标签用于区分蓝色和绿色
spec:
  replicas: 3
  selector:
    matchLabels:
      app: myapp
      slot: blue
  template:
    metadata:
      labels:
        app: myapp
        slot: blue
    spec:
      containers:
        - name: app
          image: ghcr.io/org/app:1.2.3
          readinessProbe:       # 门禁：Pod 必须在流量切换前通过检查
            httpGet:
              path: /healthz
              port: 8080
            initialDelaySeconds: 10
            periodSeconds: 5
          resources:
            requests:
              cpu: "250m"
              memory: "256Mi"
            limits:
              cpu: "500m"
              memory: "512Mi"
```

**用法：**
```bash
python scripts/deployment_manager.py deploy \
  --env=staging|production \
  --image=app:1.2.3 \
  --strategy=blue-green|rolling \
  --health-check-url=https://app.example.com/healthz

python scripts/deployment_manager.py rollback --env=production --to-version=1.2.2
python scripts/deployment_manager.py --analyze --env=production   # 审计当前状态
```

## 资源

- 模式参考：`references/cicd_pipeline_guide.md` — 详细的 CI/CD 模式、最佳实践、反模式
- 工作流指南：`references/infrastructure_as_code.md` — IaC 分步流程、优化、故障排除
- 技术指南：`references/deployment_strategies.md` — 部署策略配置、安全注意事项、可扩展性
- 工具脚本：`scripts/` 目录

## 开发工作流

### 1. 基础设施变更 (Terraform)

```bash
# 构建脚手架或更新模块
python scripts/terraform_scaffolder.py ./infra --provider=aws --module=ecs-service --verbose

# 验证并规划 — 在应用前查看差异
terraform -chdir=infra init
terraform -chdir=infra validate
terraform -chdir=infra plan -out=tfplan

# 仅在计划审查后应用
terraform -chdir=infra apply tfplan

# 验证资源是否健康
aws ecs describe-services --cluster production --services app-service \
  --query 'services[0].{Status:status,Running:runningCount,Desired:desiredCount}'
```

### 2. 应用程序部署

```bash
# 生成或更新流水线配置
python scripts/pipeline_generator.py . --platform=github --stages=build,test,security,deploy

# 构建并标记镜像
docker build -t ghcr.io/org/app:$(git rev-parse --short HEAD) .
docker push ghcr.io/org/app:$(git rev-parse --short HEAD)

# 通过健康检查门禁进行部署
python scripts/deployment_manager.py deploy \
  --env=production \
  --image=app:$(git rev-parse --short HEAD) \
  --strategy=blue-green \
  --health-check-url=https://app.example.com/healthz

# 验证 Pod 是否正在运行
kubectl get pods -n production -l app=myapp
kubectl rollout status deployment/app-blue -n production

# 验证后切换流量
kubectl patch service app-svc -n production \
  -p '{"spec":{"selector":{"slot":"blue"}}}'
```

### 3. 回滚程序

```bash
# 通过部署管理器立即回滚
python scripts/deployment_manager.py rollback --env=production --to-version=1.2.2

# 或者通过 kubectl 回滚
kubectl rollout undo deployment/app -n production
kubectl rollout status deployment/app -n production

# 验证回滚是否成功
kubectl get pods -n production -l app=myapp
curl -sf https://app.example.com/healthz || echo "ROLLBACK FAILED — escalate"
```

## 故障排除

请查看 `references/deployment_strategies.md` 中的综合故障排除章节。
