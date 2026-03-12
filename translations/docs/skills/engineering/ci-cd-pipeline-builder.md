---
title: "CI/CD 流水线生成器"
description: "CI/CD 流水线生成器 - 来自工程 - POWERFUL领域的 Claude Code 技能。"
---

# CI/CD 流水线生成器

**领域：** 工程 - POWERFUL | **技能：** `ci-cd-pipeline-builder` | **来源：** [`engineering/ci-cd-pipeline-builder/SKILL.md`](https://github.com/alirezarezvani/claude-skills/tree/main/engineering/ci-cd-pipeline-builder/SKILL.md)

---


# CI/CD 流水线生成器

**等级：** 强大 (POWERFUL)  
**类别：** 工程  
**领域：** DevOps / 自动化

## 概览

使用此技能根据检测到的项目技术栈信号（而非凭空猜测）生成实用的 CI/CD 流水线。它专注于快速生成基准、可重复检查以及具备环境感知能力的部署阶段。

## 核心能力

- 检测仓库文件中的语言/运行时/工具链
- 推荐 CI 阶段（`lint`、`test`、`build`、`deploy`）
- 生成 GitHub Actions 或 GitLab CI 入门流水线
- 根据检测到的技术栈包含缓存和矩阵策略
- 为自动化输出机器可读的检测结果
- 保持流水线逻辑与项目锁文件和构建命令一致

## 适用场景

- 为新仓库引导 CI
- 替换脆弱的复制而来的流水线文件
- 在 GitHub Actions 和 GitLab CI 之间迁移
- 审计流水线步骤是否与实际技术栈匹配
- 在进行自定义加固之前创建可重复的基准

## 关键工作流

### 1. 检测技术栈

```bash
python3 scripts/stack_detector.py --repo . --format text
python3 scripts/stack_detector.py --repo . --format json > detected-stack.json
```

支持通过 stdin 或 `--input` 文件输入，用于离线分析负载。

### 2. 从检测结果生成流水线

```bash
python3 scripts/pipeline_generator.py \
  --input detected-stack.json \
  --platform github \
  --output .github/workflows/ci.yml \
  --format text
```

或直接从仓库端到端生成：

```bash
python3 scripts/pipeline_generator.py --repo . --platform gitlab --output .gitlab-ci.yml
```

### 3. 合并前验证

1. 确认项目中存在相应命令（`test`、`lint`、`build`）。
2. 在可能的情况下，在本地运行生成的流水线。
3. 确保所需的机密信息/环境变量已记录。
4. 保持部署作业受受保护的分支/环境限制。

### 4. 安全地添加部署阶段

- 从仅限 CI（`lint/test/build`）开始。
- 添加带有明确环境上下文的暂存（staging）部署。
- 添加带有手动关卡/审批的生产（production）部署。
- 保持回滚/滚动发布命令明确且可审计。

## 脚本接口

- `python3 scripts/stack_detector.py --help`
  - 从仓库文件中检测技术栈信号
  - 从 stdin/`--input` 读取可选的 JSON 输入
- `python3 scripts/pipeline_generator.py --help`
  - 根据检测负载生成 GitHub/GitLab YAML
  - 写入 stdout 或 `--output`

## 常见陷阱

1. 将 Node 流水线复制到 Python/Go 仓库
2. 在测试稳定之前启用部署作业
3. 忘记依赖项缓存键
4. 为每个琐碎的分支运行昂贵的矩阵构建
5. 缺少生产部署作业的分支保护
6. 在 YAML 中硬编码机密信息，而不是使用 CI 机密存储

## 最佳实践

1. 先检测技术栈，再生成流水线。
2. 将生成的基准纳入版本控制。
3. 每次添加一个优化（缓存、矩阵、拆分作业）。
4. 在部署作业前要求 CI 通过（green CI）。
5. 为生产凭据使用受保护的环境。
6. 当技术栈发生重大变化时重新生成流水线。

## 参考资料

- [references/github-actions-templates.md](references/github-actions-templates.md)
- [references/gitlab-ci-templates.md](references/gitlab-ci-templates.md)
- [references/deployment-gates.md](references/deployment-gates.md)
- [README.md](README.md)

## 检测启发式方法

技术栈检测器优先考虑确定性的文件信号，而非启发式方法：

- 锁文件（Lockfiles）决定包管理器偏好
- 语言清单（Language manifests）决定运行时系列
- 脚本命令（如果存在）驱动 lint/test/build 命令
- 缺失脚本将触发保守的占位符命令

## 生成策略

从最小、可靠的流水线开始：

1. 检出并设置运行时
2. 使用缓存策略安装依赖项
3. 在单独的步骤中运行 lint、test、build
4. 仅在通过检查后发布制品（artifacts）

然后层叠高级行为（矩阵构建、安全扫描、部署关卡）。

## 平台决策说明

- GitHub Actions 用于紧密的 GitHub 生态系统集成
- GitLab CI 用于自托管环境中的集成 SCM + CI
- 每个仓库保持一个规范的流水线源，以减少偏差

## 验证清单

1. 生成的 YAML 解析成功。
2. 仓库中存在所有引用的命令。
3. 缓存策略与包管理器匹配。
4. 所需的机密信息已记录，而非嵌入。
5. 分支/受保护环境规则符合组织策略。

## 扩展指南

- 当运行时间超过 10 分钟时，按阶段拆分长作业。
- 仅在兼容性确实需要时引入测试矩阵。
- 将部署作业与 CI 作业分离，以保持快速反馈。
- 将流水线时长和不稳定性作为一级指标进行跟踪。
