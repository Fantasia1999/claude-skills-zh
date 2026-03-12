---
title: "环境变量与机密管理器"
description: "环境变量与机密管理器 - 来自工程 - POWERFUL领域的 Claude Code 技能。"
---

# 环境变量与机密管理器

**领域：** 工程 - POWERFUL | **技能：** `env-secrets-manager` | **来源：** [`engineering/env-secrets-manager/SKILL.md`](https://github.com/alirezarezvani/claude-skills/tree/main/engineering/env-secrets-manager/SKILL.md)

---


# 环境变量与机密管理器

**级别：** POWERFUL
**类别：** Engineering
**领域：** 安全 / DevOps / 配置管理

---

## 概述

完整的环境变量与机密管理工作流：涵盖开发/预发布/生产环境的 .env 文件生命周期、.env.example 自动生成、必要变量验证、git 历史记录中的机密泄漏检测以及凭证轮换指南。集成了 HashiCorp Vault、AWS SSM、1Password CLI 和 Doppler。

---

## 核心能力

- **.env 生命周期** — 创建、验证并在不同环境间同步
- **.env.example 生成** — 移除具体值，保留键和注释
- **验证脚本** — 启动时针对缺失的必要变量执行快速失败（fail-fast）
- **机密泄漏检测** — 对 git 历史记录和工作树进行正则表达式扫描
- **轮换工作流** — 检测 → 确定范围 → 轮换 → 部署 → 验证
- **机密管理器集成** — Vault KV v2、AWS SSM、1Password、Doppler

---

## 适用场景

- 设置新项目 — 构建 .env.example 骨架和验证逻辑
- 每次提交前 — 扫描是否意外暂存了机密信息
- 安全事件响应 — 泄漏凭证的轮换程序
- 新开发人员入职 — 确保他们获取完整的变量，而非部分
- 环境差异调查 — 生产环境表现与预发布环境不一致时

---

## .env 文件结构

### 规范布局
```bash
# .env.example — 提交至 git（无具体值）
# .env.local   — 开发人员本地机器（已加入 gitignore）
# .env.staging — CI/CD 或机密管理器引用
# .env.prod    — 严禁存在于磁盘；运行时从机密管理器拉取

# Application
APP_NAME=
APP_ENV=                    # dev | staging | prod
APP_PORT=3000               # 未设置时的默认端口
APP_SECRET=                 # 必须：JWT 签名机密（至少 32 字符）
APP_URL=                    # 必须：公开基础 URL

# Database
DATABASE_URL=               # 必须：完整连接字符串
DATABASE_POOL_MIN=2
DATABASE_POOL_MAX=10

# Auth
AUTH_JWT_SECRET=            # 必须
AUTH_JWT_EXPIRY=3600        # 秒
AUTH_REFRESH_SECRET=        # 必须

# Third-party APIs
STRIPE_SECRET_KEY=          # 生产环境必须
STRIPE_WEBHOOK_SECRET=      # 生产环境必须
SENDGRID_API_KEY=

# Storage
AWS_ACCESS_KEY_ID=
AWS_SECRET_ACCESS_KEY=
AWS_REGION=eu-central-1
AWS_S3_BUCKET=

# Monitoring
SENTRY_DSN=
DD_API_KEY=
```

---

## .gitignore 模式

将以下内容添加到项目的 `.gitignore` 中：

```gitignore
# 环境文件 — 严禁提交这些文件
.env
.env.local
.env.development
.env.development.local
.env.test.local
.env.staging
.env.staging.local
.env.production
.env.production.local
.env.prod
.env.*.local

# 机密文件
*.pem
*.key
*.p12
*.pfx
secrets.json
secrets.yaml
secrets.yml
credentials.json
service-account.json

# AWS
.aws/credentials

# Terraform 状态（可能包含机密）
*.tfstate
*.tfstate.backup
.terraform/

# Kubernetes 机密
*-secret.yaml
*-secrets.yaml
```

---

## .env.example 自动生成

```bash
#!/bin/bash
# scripts/gen-env-example.sh
# 从 .env 中移除具体值，保留键、默认值和注释

INPUT="${1:-.env}"
OUTPUT="${2:-.env.example}"

if [ ! -f "$INPUT" ]; then
  echo "错误: 未找到 $INPUT"
  exit 1
fi

python3 - "$INPUT" "$OUTPUT" << 'PYEOF'
import sys, re

input_file = sys.argv[1]
output_file = sys.argv[2]
lines = []

with open(input_file) as f:
    for line in f:
        stripped = line.rstrip('\n')
        # 原样保留空行和注释
        if stripped == '' or stripped.startswith('#'):
            lines.append(stripped)
            continue
        # 匹配 KEY=VALUE 或 KEY="VALUE"
        m = re.match(r'^([A-Z_][A-Z0-9_]*)=(.*)$', stripped)
        if m:
            key = m.group(1)
            value = m.group(2).strip('"\'')
            # 保留非敏感默认值（端口、区域、特性标志等）
            safe_defaults = re.compile(
                r'^(APP_PORT|APP_ENV|APP_NAME|AWS_REGION|DATABASE_POOL_|LOG_LEVEL|'
                r'FEATURE_|CACHE_TTL|RATE_LIMIT_|PAGINATION_|TIMEOUT_)',
                re.I
            )
            sensitive = re.compile(
                r'(SECRET|KEY|TOKEN|PASSWORD|PASS|CREDENTIAL|DSN|AUTH|PRIVATE|CERT)',
                re.I
            )
            if safe_defaults.match(key) and value:
                lines.append(f"{key}={value}  # 默认值")
            else:
                lines.append(f"{key}=")
        else:
            lines.append(stripped)

with open(output_file, 'w') as f:
    f.write('\n'.join(lines) + '\n')

print(f"已从 {input_file} 生成 {output_file}")
PYEOF
```

使用方法：
```bash
bash scripts/gen-env-example.sh .env .env.example
# 提交 .env.example，严禁提交 .env
git add .env.example
```

---

## 必要变量验证脚本
→ 详见 references/validation-detection-rotation.md

## 机密管理器集成

### HashiCorp Vault KV v2
```bash
# 设置
export VAULT_ADDR="https://vault.internal.company.com"
export VAULT_TOKEN="$(vault login -method=oidc -format=json | jq -r '.auth.client_token')"

# 写入机密
vault kv put secret/myapp/prod \
  DATABASE_URL="postgres://user:pass@host/db" \
  APP_SECRET="$(openssl rand -base64 32)"

# 将机密读取到环境变量中
eval $(vault kv get -format=json secret/myapp/prod | \
  jq -r '.data.data | to_entries[] | "export \(.key)=\(.value)"')

# 在 CI/CD 中 (GitHub Actions)
# 使用 vault-action: hashicorp/vault-action@v2
```

### AWS SSM Parameter Store
```bash
# 写入 (SecureString = 使用 KMS 加密)
aws ssm put-parameter \
  --name "/myapp/prod/DATABASE_URL" \
  --value "postgres://..." \
  --type "SecureString" \
  --key-id "alias/myapp-secrets"

# 将应用/环境的所有参数读取到 shell 中
eval $(aws ssm get-parameters-by-path \
  --path "/myapp/prod/" \
  --with-decryption \
  --query "Parameters[*].[Name,Value]" \
  --output text | \
  awk '{split($1,a,"/"); print "export " a[length(a)] "=\"" $2 "\""}')

# 在 Node.js 启动时
# 在服务器启动前使用 @aws-sdk/client-ssm 拉取参数
```

### 1Password CLI
```bash
# 身份验证
eval $(op signin)

# 获取特定字段
op read "op://MyVault/MyApp Prod/STRIPE_SECRET_KEY"

# 将某个条目的所有字段导出为环境变量
op item get "MyApp Prod" --format json | \
  jq -r '.fields[] | select(.value != null) | "export \(.label)=\"\(.value)\""' | \
  grep -E "^export [A-Z_]+" | source /dev/stdin

# .env 注入
op inject -i .env.tpl -o .env
# .env.tpl 使用 {{ op://Vault/Item/field }} 语法
```

### Doppler
```bash
# 设置
doppler setup  # 交互式：选择项目 + 配置

# 运行注入了机密的任何命令
doppler run -- node server.js
doppler run -- npm run dev

# 导出到 .env (仅限本地开发 — 严禁提交输出结果)
doppler secrets download --no-file --format env > .env.local

# 拉取特定机密
doppler secrets get DATABASE_URL --plain

# 同步到另一个环境
doppler secrets upload --project myapp --config staging < .env.staging.example
```

---

## 环境差异检测

检查预发布（staging）和生产（prod）环境是否具有相同的键集（值可能不同）：

```bash
#!/bin/bash
# scripts/check-env-drift.sh

# 从两个环境中拉取键名（而非具体值）
STAGING_KEYS=$(doppler secrets --project myapp --config staging --format json 2>/dev/null | \
  jq -r 'keys[]' | sort)
PROD_KEYS=$(doppler secrets --project myapp --config prod --format json 2>/dev/null | \
  jq -r 'keys[]' | sort)

ONLY_IN_STAGING=$(comm -23 <(echo "$STAGING_KEYS") <(echo "$PROD_KEYS"))
ONLY_IN_PROD=$(comm -13 <(echo "$STAGING_KEYS") <(echo "$PROD_KEYS"))

if [ -n "$ONLY_IN_STAGING" ]; then
  echo "存在于 STAGING 但不存在于 PROD 的键："
  echo "$ONLY_IN_STAGING" | sed 's/^/  /'
fi

if [ -n "$ONLY_IN_PROD" ]; then
  echo "存在于 PROD 但不存在于 STAGING 的键："
  echo "$ONLY_IN_PROD" | sed 's/^/  /'
fi

if [ -z "$ONLY_IN_STAGING" ] && [ -z "$ONLY_IN_PROD" ]; then
  echo "✅ 未检测到环境差异 — staging 和 prod 拥有相同的键集"
fi
```

---

## 常见陷阱

- **提交了 .env 而非 .env.example** — 第一天就将 `.env` 加入 .gitignore；使用 pre-commit 钩子
- **在 CI/CD 日志中存储机密** — 严禁 `echo $SECRET`；在 CI 设置中遮蔽变量
- **仅在一个地方进行轮换** — 机密通常出现在 Heroku、Vercel、Docker、K8s、CI 等多处 — 必须更新所有位置
- **轮换 JWT 机密后忘记让会话失效** — 所有用户都将被登出；请提前沟通
- **在 .env.example 中使用真实数值** — 示例文件是公开的；务必移除所有敏感信息
- **轮换后未进行监控** — 轮换后 24 小时内观察审计日志，以捕获未经授权的旧凭证使用行为
- **弱机密** — `APP_SECRET=mysecret` 称不上机密。请使用 `openssl rand -base64 32`

---

## 最佳实践

1. **机密管理器是唯一事实来源** — .env 文件仅用于本地开发；生产环境严禁使用
2. **定期轮换**，而非仅在发生事故后 — 长期使用的密钥至少每季度轮换一次
3. **最小权限原则** — 每个服务应获得拥有最小权限的独立 API 密钥
4. **审计访问** — 在 Vault/SSM 中记录每一次机密读取行为；针对异常访问发送警报
5. **严禁在日志中记录机密** — 添加日志清洗中间件以遮蔽已知的机密模式
6. **使用短期凭证** — 优先使用 OIDC/实例角色，而非长期有效的访问密钥
7. **按环境隔离机密** — 严禁在开发环境和生产环境之间共享密钥
8. **编写轮换操作手册（Runbook）** — 在事故发生前就准备好，而非在事故处理过程中临时编写
