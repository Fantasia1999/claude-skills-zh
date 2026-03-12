---
title: "PR 审查专家 (PR Review Expert)"
description: "PR 审查专家 (PR Review Expert) - 来自工程 - POWERFUL领域的 Claude Code 技能。"
---

# PR 审查专家 (PR Review Expert)

**领域：** 工程 - POWERFUL | **技能：** `pr-review-expert` | **来源：** [`engineering/pr-review-expert/SKILL.md`](https://github.com/alirezarezvani/claude-skills/tree/main/engineering/pr-review-expert/SKILL.md)

---


# PR 审查专家 (PR Review Expert)

**等级：** 强大 (POWERFUL)
**类别：** 工程 (Engineering)
**领域：** 代码审查 / 质量保证 (Code Review / Quality Assurance)

---

## 概述

针对 GitHub PR 和 GitLab MR 提供结构化、系统化的代码审查。不仅限于代码风格的琐碎建议——该技能还执行爆炸半径分析、安全扫描、破坏性变更检测以及测试覆盖率增量计算。生成一份包含 30 多个检查项并按优先级排列发现结果的审查报告。

---

## 核心能力

- **爆炸半径分析** — 追踪哪些文件、服务和下游消费者可能会受到破坏
- **安全扫描** — SQL 注入、XSS、身份验证绕过、密钥泄露、依赖项漏洞
- **测试覆盖率增量** — 新代码与新测试的比例
- **破坏性变更检测** — API 合约、数据库模式迁移、配置键
- **票据关联** — 验证 Jira/Linear 票据是否存在且与范围匹配
- **性能影响** — N+1 查询、包大小回归、内存分配

---

## 何时使用

- 在合并任何触及共享库、API 或数据库模式的 PR/MR 之前
- 当 PR 较大（变更超过 200 行）且需要结构化审查时
- 引导新贡献者，其 PR 需要彻底的反馈
- 安全敏感的代码路径（身份验证、支付、个人身份信息处理）
- 事件发生后 — 主动审查类似的 PR

---

## 获取 Diff

### GitHub (gh CLI)
```bash
# 在终端查看 diff
gh pr diff <PR_NUMBER>

# 获取 PR 元数据（标题、正文、标签、关联的问题）
gh pr view <PR_NUMBER> --json title,body,labels,assignees,milestone

# 列出变更的文件
gh pr diff <PR_NUMBER> --name-only

# 检查 CI 状态
gh pr checks <PR_NUMBER>

# 将 diff 下载到文件进行分析
gh pr diff <PR_NUMBER> > /tmp/pr-<PR_NUMBER>.diff
```

### GitLab (glab CLI)
```bash
# 查看 MR diff
glab mr diff <MR_IID>

# 以 JSON 格式查看 MR 详情
glab mr view <MR_IID> --output json

# 列出变更的文件
glab mr diff <MR_IID> --name-only

# 下载 diff
glab mr diff <MR_IID> > /tmp/mr-<MR_IID>.diff
```

---

## 工作流

### 第 1 步 — 获取上下文

```bash
PR=123
gh pr view $PR --json title,body,labels,milestone,assignees | jq .
gh pr diff $PR --name-only
gh pr diff $PR > /tmp/pr-$PR.diff
```

### 第 2 步 — 爆炸半径分析

针对每个变更的文件，识别：

1. **直接依赖项** — 谁导入了此文件？
```bash
# 查找所有导入已变更模块的文件
grep -r "from ['\"].*changed-module['\"]" src/ --include="*.ts" -l
grep -r "require(['\"].*changed-module" src/ --include="*.js" -l

# Python
grep -r "from changed_module import\|import changed_module" . --include="*.py" -l
```

2. **服务边界** — 此变更是否跨越了服务？
```bash
# 检查变更的文件是否跨越多个服务（单体仓库）
gh pr diff $PR --name-only | cut -d/ -f1-2 | sort -u
```

3. **共享合约** — 类型、接口、模式 (schemas)
```bash
gh pr diff $PR --name-only | grep -E "types/|interfaces/|schemas/|models/"
```

**爆炸半径严重程度：**
- 紧急 (CRITICAL) — 共享库、数据库模型、身份验证中间件、API 合约
- 高 (HIGH) — 被超过 3 个其他服务使用的服务、共享配置、环境变量
- 中 (MEDIUM) — 单个服务内部变更、工具函数
- 低 (LOW) — UI 组件、测试文件、文档

### 第 3 步 — 安全扫描

```bash
DIFF=/tmp/pr-$PR.diff

# SQL 注入 — 原始查询字符串插值
grep -n "query\|execute\|raw(" $DIFF | grep -E '\$\{|f"|%s|format\('

# 硬编码密钥
grep -nE "(password|secret|api_key|token|private_key)\s*=\s*['\"][^'\"]{8,}" $DIFF

# AWS 密钥模式
grep -nE "AKIA[0-9A-Z]{16}" $DIFF

# 代码中的 JWT 密钥
grep -nE "jwt\.sign\(.*['\"][^'\"]{20,}['\"]" $DIFF

# XSS 向量
grep -n "dangerouslySetInnerHTML\|innerHTML\s*=" $DIFF

# 身份验证绕过模式
grep -n "bypass\|skip.*auth\|noauth\|TODO.*auth" $DIFF

# 不安全的哈希算法
grep -nE "md5\(|sha1\(|createHash\(['\"]md5|createHash\(['\"]sha1" $DIFF

# eval / exec
grep -nE "\beval\(|\bexec\(|\bsubprocess\.call\(" $DIFF

# 原型污染
grep -n "__proto__\|constructor\[" $DIFF

# 路径遍历风险
grep -nE "path\.join\(.*req\.|readFile\(.*req\." $DIFF
```

### 第 4 步 — 测试覆盖率增量

```bash
# 计算变更的源文件与测试文件数量
CHANGED_SRC=$(gh pr diff $PR --name-only | grep -vE "\.test\.|\.spec\.|__tests__")
CHANGED_TESTS=$(gh pr diff $PR --name-only | grep -E "\.test\.|\.spec\.|__tests__")

echo "变更的源文件数量: $(echo "$CHANGED_SRC" | wc -w)"
echo "变更的测试文件数量:   $(echo "$CHANGED_TESTS" | wc -w)"

# 新逻辑行数与新测试行数的比例
LOGIC_LINES=$(grep "^+" /tmp/pr-$PR.diff | grep -v "^+++" | wc -l)
echo "新增行数: $LOGIC_LINES"

# 在本地运行覆盖率
npm test -- --coverage --changedSince=main 2>/dev/null | tail -20
pytest --cov --cov-report=term-missing 2>/dev/null | tail -20
```

**覆盖率增量规则：**
- 新增函数没有测试 → 标记
- 删除测试但没有删除对应代码 → 标记
- 覆盖率下降超过 5% → 阻止合并
- 身份验证/支付路径 → 要求 100% 覆盖率

### 第 5 步 — 破坏性变更检测

#### API 合约变更
```bash
# OpenAPI/Swagger 规范变更
grep -n "openapi\|swagger" /tmp/pr-$PR.diff | head -20

# REST 路由删除或重命名
grep "^-" /tmp/pr-$PR.diff | grep -E "router\.(get|post|put|delete|patch)\("

# GraphQL 模式删除
grep "^-" /tmp/pr-$PR.diff | grep -E "^-\s*(type |field |Query |Mutation )"

# TypeScript 接口删除
grep "^-" /tmp/pr-$PR.diff | grep -E "^-\s*(export\s+)?(interface|type) "
```

#### 数据库模式 (DB Schema) 变更
```bash
# 添加了迁移文件
gh pr diff $PR --name-only | grep -E "migrations?/|alembic/|knex/"

# 破坏性操作
grep -E "DROP TABLE|DROP COLUMN|ALTER.*NOT NULL|TRUNCATE" /tmp/pr-$PR.diff

# 索引删除（性能回归风险）
grep "DROP INDEX\|remove_index" /tmp/pr-$PR.diff
```

#### 配置 / 环境变量变更
```bash
# 代码中引用的新环境变量（生产环境可能缺失）
grep "^+" /tmp/pr-$PR.diff | grep -oE "process\.env\.[A-Z_]+" | sort -u

# 删除的环境变量（可能破坏运行中的实例）
grep "^-" /tmp/pr-$PR.diff | grep -oE "process\.env\.[A-Z_]+" | sort -u
```

### 第 6 步 — 性能影响

```bash
# N+1 查询模式（循环内的数据库调用）
grep -n "\.find\|\.findOne\|\.query\|db\." /tmp/pr-$PR.diff | grep "^+" | head -20
# 然后检查 forEach/map/for 循环的周围上下文

# 繁重的新依赖项
grep "^+" /tmp/pr-$PR.diff | grep -E '"[a-z@].*":\s*"[0-9^~]' | head -20

# 无界循环
grep -n "while (true\|while(true" /tmp/pr-$PR.diff | grep "^+"

# 缺失 await（意外的顺序执行 Promise）
grep -n "await.*await" /tmp/pr-$PR.diff | grep "^+" | head -10

# 大内存分配
grep -n "new Array([0-9]\{4,\}\|Buffer\.alloc" /tmp/pr-$PR.diff | grep "^+"
```

---

## 票据关联验证

```bash
# 从 PR 正文中提取票据引用
gh pr view $PR --json body | jq -r '.body' | \
  grep -oE "(PROJ-[0-9]+|[A-Z]+-[0-9]+|https://linear\.app/[^)\"]+)" | sort -u

# 验证 Jira 票据是否存在（需要 JIRA_API_TOKEN）
TICKET="PROJ-123"
curl -s -u "user@company.com:$JIRA_API_TOKEN" \
  "https://your-org.atlassian.net/rest/api/3/issue/$TICKET" | \
  jq '{key, summary: .fields.summary, status: .fields.status.name}'

# Linear 票据
LINEAR_ID="abc-123"
curl -s -H "Authorization: $LINEAR_API_KEY" \
  -H "Content-Type: application/json" \
  --data "{\"query\": \"{ issue(id: \\\"$LINEAR_ID\\\") { title state { name } } }\"}" \
  https://api.linear.app/graphql | jq .
```

---

## 完整审查清单 (30+ 项)

```markdown
## 代码审查清单

### 范围与上下文
- [ ] PR 标题准确描述了变更
- [ ] PR 描述解释了“为什么”，而不仅仅是“做了什么”
- [ ] 关联的 Jira/Linear 票据存在且与范围匹配
- [ ] 没有无关的变更（范围蔓延）
- [ ] 破坏性变更已在 PR 正文中记录

### 爆炸半径
- [ ] 识别了所有导入已变更模块的文件
- [ ] 已检查跨服务依赖项
- [ ] 已审查共享类型/接口/模式是否发生破坏
- [ ] 新的环境变量已在 .env.example 中记录
- [ ] 数据库迁移是可逆的（具有 down() / rollback）

### 安全
- [ ] 没有硬编码密钥或 API 令牌
- [ ] SQL 查询使用参数化输入（无字符串插值）
- [ ] 用户输入在使用前经过验证/清理
- [ ] 所有新端点都有身份验证/授权检查
- [ ] 没有 XSS 向量 (innerHTML, dangerouslySetInnerHTML)
- [ ] 已检查新依赖项是否存在已知的 CVE
- [ ] 日志中没有敏感数据（个人身份信息、令牌、密码）
- [ ] 文件上传经过验证（类型、大小、内容类型）
- [ ] 为新端点正确配置了 CORS

### 测试
- [ ] 新的公共函数具有单元测试
- [ ] 覆盖了边缘情况（空值、null、最大值）
- [ ] 测试了错误路径（不仅仅是正常路径）
- [ ] 针对 API 端点变更的集成测试
- [ ] 没有在无明确理由的情况下删除测试
- [ ] 测试名称清楚地描述了它们验证的内容

### 破坏性变更
- [ ] 没有在无弃用通知的情况下删除 API 端点
- [ ] 没有向现有的 API 响应中添加必填字段
- [ ] 没有在无两阶段迁移计划的情况下删除数据库列
- [ ] 没有删除可能在生产环境中设置的环境变量
- [ ] 对外部 API 消费者保持向后兼容

### 性能
- [ ] 没有引入 N+1 查询模式
- [ ] 为新的查询模式添加了数据库索引
- [ ] 没有在可能巨大的数据集上使用无界循环
- [ ] 没有在无正当理由的情况下引入繁重的新依赖项
- [ ] 异步操作被正确 await
- [ ] 为昂贵的重复操作考虑了缓存

### 代码质量
- [ ] 没有死代码或未使用的导入
- [ ] 存在错误处理（没有空的 catch 块）
- [ ] 与现有的模式和约定保持一致
- [ ] 复杂的逻辑具有解释性注释
- [ ] 没有未解决的 TODO（或已在票据中跟踪）
```

---

## 输出格式

将你的审查评论结构化为：

```
## PR 审查报告: [PR 标题] (#NUMBER)

爆炸半径: 高 — 更改了 5 个服务使用的 lib/auth
安全: 发现 1 处（中等严重程度）
测试: 覆盖率增量 +2%
破坏性变更: 未检测到

--- 必须修复 (阻塞性) ---

1. src/db/users.ts:42 存在 SQL 注入风险
   WHERE 子句中存在原始字符串插值。
   修复建议: db.query("SELECT * WHERE id = $1", [userId])

--- 应该修复 (非阻塞性) ---

2. POST /api/admin/reset 缺失身份验证检查
   在执行破坏性操作前没有角色验证。

--- 建议 ---

3. src/services/reports.ts:88 存在 N+1 模式
   在 results.map() 内调用了 findUser() — 请使用 findManyUsers(ids) 进行批量处理

--- 表现良好 ---
- 新身份验证流程的测试覆盖率很彻底
- 数据库迁移具有正确的 down() 回滚方法
- 错误处理与代码库其余部分保持一致
```

---

## 常见陷阱

- **审查代码风格而非实质内容** — 让 Linter 处理风格；专注于逻辑、安全和正确性
- **忽略爆炸半径** — 共享工具函数中 5 行代码的变更可能会破坏 20 个服务
- **批准未经测试的正常路径** — 始终验证错误路径是否具有覆盖率
- **忽视迁移风险** — 添加 NOT NULL 需要默认值或两阶段迁移
- **间接密钥泄露** — 错误消息/日志中的密钥，而不仅仅是硬编码的值
- **跳过大型 PR** — 如果 PR 太大而无法正确审查，请请求将其拆分

---

## 最佳实践

1. 在查看代码前先阅读关联的票据 — 上下文可防止误报
2. 在审查前检查 CI 状态 — 不要审查构建失败的代码
3. 将爆炸半径和安全置于风格之上
4. 针对非琐碎的身份验证或性能变更，在本地进行复现
5. 清楚标记每条评论：“nit: (细节)”、“must: (必须)”、“question: (疑问)”、“suggestion: (建议)”
6. 在一轮审查中集中处理所有评论 — 不要零星提供反馈
7. 认可优秀的模式，而不仅仅是指出问题 — 具体的表扬有助于改善文化
