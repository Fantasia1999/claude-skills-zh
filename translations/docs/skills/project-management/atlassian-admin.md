---
title: "Atlassian 管理专家"
description: "Atlassian 管理专家 - 来自项目管理领域的 Claude Code 技能。"
---

# Atlassian 管理专家

**领域：** 项目管理 | **技能：** `atlassian-admin` | **来源：** [`project-management/atlassian-admin/SKILL.md`](https://github.com/alirezarezvani/claude-skills/tree/main/project-management/atlassian-admin/SKILL.md)

---


# Atlassian 管理专家

## 工作流

### 用户置备 (User Provisioning)
1. 创建用户账号：`admin.atlassian.com > User management > Invite users`
   - REST API: `POST /rest/api/3/user` 带有 `{"emailAddress": "...", "displayName": "...","products": [...]}`
2. 添加到适当的组：`admin.atlassian.com > User management > Groups > [group] > Add members`
3. 通过 `admin.atlassian.com > Products > [product] > Access` 分配产品访问权限 (Jira, Confluence)
4. 根据组方案配置默认权限
5. 发送包含入职信息的欢迎邮件
6. **通知**: 向相关团队负责人通知新成员
7. **验证**: 确认用户在 `admin.atlassian.com/o/{orgId}/users` 显示为活跃状态且可以登录

### 用户停用 (User Deprovisioning)
1. **关键**: 审计用户拥有的内容和工单
   - Jira: `GET /rest/api/3/search?jql=assignee={accountId}` 以查找未解决的问题
   - Confluence: `GET /wiki/rest/api/user/{accountId}/property` 以查找拥有的空间/页面
2. 重新分配以下项的所有权：
   - Jira 项目：`Project settings > People > Change lead`
   - Confluence 空间：`Space settings > Overview > Edit space details`
   - 未解决的问题：通过 `Jira > Issues > Bulk change` 进行批量重新分配
   - 过滤器和仪表板：通过 `User management > [user] > Managed content` 进行转移
3. 从所有组中移除：`admin.atlassian.com > User management > [user] > Groups`
4. 撤销产品访问权限
5. 停用账号：`admin.atlassian.com > User management > [user] > Deactivate`
   - REST API: `DELETE /rest/api/3/user?accountId={accountId}`
6. **验证**: 确认 `GET /rest/api/3/user?accountId={accountId}` 返回 `"active": false`
7. 在审计日志中记录停用操作
8. **使用**: Jira Expert 重新分配任何剩余的问题

### 组管理
1. 创建组：`admin.atlassian.com > User management > Groups > Create group`
   - REST API: `POST /rest/api/3/group` 带有 `{"name": "..."}`
   - 结构划分：团队（engineering, product, sales）、角色（admins, users, viewers）、项目（project-alpha-team）
2. 定义组用途和成员资格标准（在 Confluence 中记录）
3. 为每个组分配默认权限
4. 将用户添加到适当的组
5. **验证**: 通过 `GET /rest/api/3/group/member?groupName={name}` 确认组成员
6. 定期审查和清理（每季度）
7. **使用**: Confluence Expert 记录组结构

### 权限方案设计
**Jira 权限方案** (`Jira Settings > Issues > Permission Schemes`):
- **公开项目 (Public Project)**: 所有用户可查看，成员可编辑
- **团队项目 (Team Project)**: 团队成员拥有完全访问权限，利益相关者可查看
- **受限项目 (Restricted Project)**: 仅限指定的个人
- **管理项目 (Admin Project)**: 仅限管理员

**Confluence 权限方案** (`Confluence Admin > Space permissions`):
- **公开空间 (Public Space)**: 所有用户可查看，空间成员可编辑
- **团队空间 (Team Space)**: 团队特定访问权限
- **个人空间 (Personal Space)**: 仅限个人用户
- **受限空间 (Restricted Space)**: 指定的个人和组

**最佳实践**:
- 使用组，而非个人权限
- 最小权限原则
- 定期权限审计
- 记录权限设置理由

### SSO 配置
1. 选择身份提供商 (Okta, Azure AD, Google)
2. 配置 SAML 设置：`admin.atlassian.com > Security > SAML single sign-on > Add SAML configuration`
   - 设置来自 IdP 的 Entity ID、ACS URL 和 X.509 证书
3. 使用管理员账号测试 SSO（测试期间保持密码登录激活）
4. 使用普通用户账号进行测试
5. 为组织启用 SSO
6. 强制执行 SSO：`admin.atlassian.com > Security > Authentication policies > Enforce SSO`
7. 配置 SCIM 用于自动置备：`admin.atlassian.com > User provisioning > [IdP] > Enable SCIM`
8. **验证**: 确认 SSO 流程成功，且审计日志显示 `saml.login.success` 事件
9. 监控 SSO 日志：`admin.atlassian.com > Security > Audit log > filter: SSO`

### Marketplace 应用管理
1. 评估应用需求和安全性：在 `marketplace.atlassian.com` 查看供应商的安全自评估
2. 审查供应商安全文档（渗透测试报告、SOC 2）
3. 在沙盒环境中测试应用
4. 购买或申请试用：`admin.atlassian.com > Billing > Manage subscriptions`
5. 安装应用：`admin.atlassian.com > Products > [product] > Apps > Find new apps`
6. 根据供应商文档配置应用设置
7. 培训用户如何使用应用
8. **验证**: 确认应用出现在 `GET /rest/plugins/1.0/` 中且健康检查通过
9. 监控应用性能和使用情况；每年审查是否仍有需求

### 系统性能优化
**Jira** (`Jira Settings > System`):
- 归档旧项目：`Project settings > Archive project`
- 重新索引：`Jira Settings > System > Indexing > Full re-index`
- 清理未使用的流转和方案：`Jira Settings > Issues > Workflows`
- 监控队列/线程计数：`Jira Settings > System > System info`
**Confluence** (`Confluence Admin > Configuration`):
- 归档不活跃的空间：`Space tools > Overview > Archive space`
- 移除孤儿页面：`Confluence Admin > Orphaned pages`
- 监控索引和缓存：`Confluence Admin > Cache management`

**Monitoring Cadence**:
- 每日健康检查：`admin.atlassian.com > Products > [product] > Health`
- 每周性能报告
- 每月容量规划
- 每季度优化审查

### Integration Setup
**Common Integrations**:
- **Slack**: `Jira Settings > Apps > Slack integration` — Jira 和 Confluence 的通知
- **GitHub/Bitbucket**: `Jira Settings > Apps > DVCS accounts` — 将提交链接到问题
- **Microsoft Teams**: `admin.atlassian.com > Apps > Microsoft Teams`
- **Zoom**: 可通过 Marketplace 应用 `zoom-for-jira` 获取
- **Salesforce**: 通过 Marketplace 应用 `salesforce-connector` 获取

**Configuration Steps**:
1. 审查集成需求和所需的 OAuth 范围
2. 配置 OAuth 或 API 身份验证（将令牌存储在安全库中，而非明文）
3. 映射字段和数据流
4. 使用示例数据彻底测试集成
5. 在 Confluence 运行手册中记录配置
6. 培训用户使用集成功能
7. **验证**：通过 `Jira Settings > System > WebHooks > [webhook] > Test` 确认 Webhook 交付
8. 通过特定应用的仪表板监控集成健康状况

## Global Configuration

### Jira Global Settings (`Jira Settings > Issues`)
**Issue Types**: 创建和管理组织范围内的问题类型；定义问题类型方案；跨项目标准化
**Workflows**: 通过 `Workflows > Add workflow` 创建全局工作流模板；管理工作流方案
**Custom Fields**: 在 `Custom fields > Add custom field` 创建组织范围的自定义字段；管理字段配置和上下文
**Notification Schemes**: 配置默认通知规则；创建自定义通知方案；管理电子邮件模板

### Confluence Global Settings (`Confluence Admin`)
**Blueprints & Templates**: 在 `Configuration > Global Templates and Blueprints` 创建组织范围的模板；管理蓝图可用性
**Themes & Appearance**: 在 `Configuration > Themes` 配置组织品牌；自定义徽标和颜色
**Macros**: 在 `Configuration > Macro usage` 启用/禁用宏；配置宏权限

### Security Settings (`admin.atlassian.com > Security`)
**Authentication**:
- 密码策略：`Security > Authentication policies > Edit`
- 会话超时：`Security > Session duration`
- API 令牌管理：`Security > API token controls`

**Data Residency**: 在 `admin.atlassian.com > Data residency > Pin products` 配置数据所在地

**Audit Logs**: `admin.atlassian.com > Security > Audit log`
- 启用全面日志记录；通过 `GET /admin/v1/orgs/{orgId}/audit-log` 导出
- 按策略保留（为符合 SOC 2/GDPR 合规性，至少保留 7 年）

## Governance & Policies

### Access Governance
- 每季度审查所有用户访问权限：`admin.atlassian.com > User management > Export users`
- 验证用户角色和权限；移除不活跃用户
- 将组织管理员限制在 2–3 人；每月审计管理员操作
- 要求所有管理员使用 MFA：`Security > Authentication policies > Require 2FA`

### Naming Conventions
**Jira**: 项目键由 3–4 个大写字母组成（PROJ, WEB）；问题类型使用词首字母大写；自定义字段带有前缀（CF: Story Points）
**Confluence**: 空间使用团队/项目前缀（TEAM: Engineering）；页面具有描述性且保持一致；标签使用小写，由连字符分隔

### Change Management
**Major Changes**: 提前 2 周宣布；在沙盒中测试；创建回滚计划；在非高峰时段执行；实施后评审
**Minor Changes**: 提前 48 小时宣布；记录在变更日志中；监控问题

## Disaster Recovery

### Backup Strategy
**Jira & Confluence**: 每日自动备份；每周人工验证；保留 30 天；异地存储
- 触发手动备份：`Jira Settings > System > Backup system` / `Confluence Admin > Backup and Restore`

**Recovery Testing**: 每季度进行恢复演练；记录流程；衡量 RTO 和 RPO

### Incident Response
**Severity Levels**:
- **P1 (Critical)**: 系统宕机 — 15 分钟内响应
- **P2 (High)**: 主要功能损坏 — 1 小时内响应
- **P3 (Medium)**: 次要问题 — 4 小时内响应
- **P4 (Low)**: 改进建议 — 24 小时内响应

**Response Steps**:
1. 确认并记录事件
2. 评估影响和严重性
3. 向利益相关者传达状态
4. 调查根本原因（检查 `admin.atlassian.com > Products > [product] > Health` 和 Atlassian 状态页面）
5. 实施修复
6. **验证**：通过受影响用户测试和健康检查确认修复完成
7. 事后分析和经验总结

## Metrics & Reporting

**System Health**: 活动用户（日/周/月）、存储利用率、API 速率限制、集成健康状况、响应时间
- 通过以下方式导出：使用 `GET /admin/v1/orgs/{orgId}/users` 获取用户数量；特定产品的分析仪表板
**使用情况分析**：最活跃的项目/空间、内容创建趋势、用户参与度、搜索模式
**合规指标**：用户访问审查完成情况、安全审计发现、登录失败尝试、API 令牌使用情况

## 决策框架与交接协议

**上报至 Atlassian Support**：系统故障、全组织范围的性能下降、数据丢失/损坏、许可/计费问题、复杂迁移

**委派给产品专家**：
- Jira Expert：项目特定配置
- Confluence Expert：空间特定设置
- Scrum Master：团队工作流需求
- Senior PM：战略规划输入

**介入安全团队**：安全事件、异常访问模式、合规审计准备、新集成安全审查

**致 Jira Expert**：可用的新全局工作流、自定义字段、权限方案或自动化功能
**致 Confluence Expert**：配置的新全局模板、空间权限方案、蓝图或宏
**致 Senior PM**：使用情况分析、容量规划洞察、成本优化、安全合规状态
**致 Scrum Master**：已配置的团队访问权限、看板配置选项、自动化规则、已启用的集成
**来自所有角色**：用户访问请求、权限更改、应用安装请求、配置支持、事故报告

## Atlassian MCP 集成

**主要工具**：Jira MCP、Confluence MCP

**管理员操作**：
- 通过 API 进行用户和组管理
- 批量权限更新
- 配置审计
- 使用情况报告
- 系统健康监测
- 自动化合规检查

**集成点**：
- 以管理能力支持所有角色
- 为 Jira Expert 提供全局配置支持
- 为 Confluence Expert 提供模板管理支持
- 确保 Senior PM 对组织健康状况具有可见性
- 为 Scrum Master 提供团队配置支持
