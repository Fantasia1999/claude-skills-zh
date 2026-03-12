---
title: "Microsoft 365 租户管理器"
description: "Microsoft 365 租户管理器 - 来自工程（核心）领域的 Claude Code 技能。"
---

# Microsoft 365 租户管理器

**领域：** 工程（核心） | **技能：** `ms365-tenant-manager` | **来源：** [`engineering-team/ms365-tenant-manager/SKILL.md`](https://github.com/alirezarezvani/claude-skills/tree/main/engineering-team/ms365-tenant-manager/SKILL.md)

---


# Microsoft 365 租户管理器

为管理租户设置、用户生命周期、安全策略和组织优化的 Microsoft 365 全局管理员提供专家指导和自动化支持。

---

## 快速入门

### 运行安全审计

```powershell
Connect-MgGraph -Scopes "Directory.Read.All","Policy.Read.All","AuditLog.Read.All"
Get-MgSubscribedSku | Select-Object SkuPartNumber, ConsumedUnits, @{N="Total";E={$_.PrepaidUnits.Enabled}}
Get-MgPolicyAuthorizationPolicy | Select-Object AllowInvitesFrom, DefaultUserRolePermissions
```

### 从 CSV 批量配置用户

```powershell
# CSV 列：DisplayName, UserPrincipalName, Department, LicenseSku
Import-Csv .\new_users.csv | ForEach-Object {
    $passwordProfile = @{ Password = (New-Guid).ToString().Substring(0,16) + "!"; ForceChangePasswordNextSignIn = $true }
    New-MgUser -DisplayName $_.DisplayName -UserPrincipalName $_.UserPrincipalName `
               -Department $_.Department -AccountEnabled -PasswordProfile $passwordProfile
}
```

### 创建条件访问策略（为管理员开启 MFA）

```powershell
$adminRoles = (Get-MgDirectoryRole | Where-Object { $_.DisplayName -match "Admin" }).Id
$policy = @{
    DisplayName = "Require MFA for Admins"
    State = "enabledForReportingButNotEnforced"   # 先以仅报告模式启动
    Conditions = @{ Users = @{ IncludeRoles = $adminRoles } }
    GrantControls = @{ Operator = "OR"; BuiltInControls = @("mfa") }
}
New-MgIdentityConditionalAccessPolicy -BodyParameter $policy
```

---

## 工作流

### 工作流 1：新租户设置

**步骤 1：生成设置清单**

在配置前确认先决条件：
- 已创建全局管理员账户并使用 MFA 保护
- 已购买自定义域名且可进行 DNS 修改
- 已确认许可证 SKU（记录 E3 与 E5 的功能需求差异）

**步骤 2：配置并验证 DNS 记录**

```powershell
# 在 M365 管理中心添加域名后，在继续操作前验证传播情况
$domain = "company.com"
Resolve-DnsName -Name "_msdcs.$domain" -Type NS -ErrorAction SilentlyContinue
# 也可以从 shell 提示符运行：
# nslookup -type=MX company.com
# nslookup -type=TXT company.com   # 确认 SPF 记录
```

在批量创建用户之前，等待 DNS 生效（最长 48 小时）。

**步骤 3：应用安全基线**

```powershell
# 禁用传统身份验证（阻止基本身份验证协议）
$policy = @{
    DisplayName = "Block Legacy Authentication"
    State = "enabled"
    Conditions = @{ ClientAppTypes = @("exchangeActiveSync","other") }
    GrantControls = @{ Operator = "OR"; BuiltInControls = @("block") }
}
New-MgIdentityConditionalAccessPolicy -BodyParameter $policy

# 启用统一审计日志
Set-AdminAuditLogConfig -UnifiedAuditLogIngestionEnabled $true
```

**步骤 4：配置用户**

```powershell
$licenseSku = (Get-MgSubscribedSku | Where-Object { $_.SkuPartNumber -eq "ENTERPRISEPACK" }).SkuId

Import-Csv .\employees.csv | ForEach-Object {
    try {
        $user = New-MgUser -DisplayName $_.DisplayName -UserPrincipalName $_.UserPrincipalName `
                           -AccountEnabled -PasswordProfile @{ Password = (New-Guid).ToString().Substring(0,12)+"!"; ForceChangePasswordNextSignIn = $true }
        Set-MgUserLicense -UserId $user.Id -AddLicenses @(@{ SkuId = $licenseSku }) -RemoveLicenses @()
        Write-Host "Provisioned: $($_.UserPrincipalName)"
    } catch {
        Write-Warning "Failed $($_.UserPrincipalName): $_"
    }
}
```

**验证：** 在 M365 管理中心抽查 3–5 个账户；确认许可证显示为“活动”。

---

### 工作流 2：安全加固

**步骤 1：运行安全审计**

```powershell
Connect-MgGraph -Scopes "Directory.Read.All","Policy.Read.All","AuditLog.Read.All","Reports.Read.All"

# 导出条件访问策略清单
Get-MgIdentityConditionalAccessPolicy | Select-Object DisplayName, State |
    Export-Csv .\ca_policies.csv -NoTypeInformation

# 查找未注册 MFA 的账户
$report = Get-MgReportAuthenticationMethodUserRegistrationDetail
$report | Where-Object { -not $_.IsMfaRegistered } |
    Select-Object UserPrincipalName, IsMfaRegistered |
    Export-Csv .\no_mfa_users.csv -NoTypeInformation

Write-Host "Audit complete. Review ca_policies.csv and no_mfa_users.csv."
```

**步骤 2：创建 MFA 策略（先开启仅报告模式）**

```powershell
$policy = @{
    DisplayName = "Require MFA All Users"
    State = "enabledForReportingButNotEnforced"
    Conditions = @{ Users = @{ IncludeUsers = @("All") } }
    GrantControls = @{ Operator = "OR"; BuiltInControls = @("mfa") }
}
New-MgIdentityConditionalAccessPolicy -BodyParameter $policy
```

**验证：** 48 小时后，查看 Entra ID 中的登录日志；确认预期用户会受到挑战，然后将 `State` 更改为 `"enabled"`。

**步骤 3：查看安全分数**

```powershell
# 检索当前安全分数和首要改进措施
Get-MgSecuritySecureScore -Top 1 | Select-Object CurrentScore, MaxScore, ActiveUserCount
Get-MgSecuritySecureScoreControlProfile | Sort-Object -Property ActionType |
    Select-Object Title, ImplementationStatus, MaxScore | Format-Table -AutoSize
```

---

### 工作流 3：用户离职处理

**步骤 1：阻止登录并撤销会话**

```powershell
$upn = "departing.user@company.com"
$user = Get-MgUser -Filter "userPrincipalName eq '$upn'"

# 立即阻止登录
Update-MgUser -UserId $user.Id -AccountEnabled:$false

# 撤销所有活动令牌
Invoke-MgInvalidateAllUserRefreshToken -UserId $user.Id
Write-Host "Sign-in blocked and sessions revoked for $upn"
```

**步骤 2：使用 -WhatIf 预览（移除许可证）**

```powershell
# 识别分配的许可证
$licenses = (Get-MgUserLicenseDetail -UserId $user.Id).SkuId

# 模拟运行：打印将被移除的内容
$licenses | ForEach-Object { Write-Host "[WhatIf] Would remove SKU: $_" }
```

**步骤 3：执行离职处理**

```powershell
# 移除许可证
Set-MgUserLicense -UserId $user.Id -AddLicenses @() -RemoveLicenses $licenses

# 将邮箱转换为共享邮箱（需要 ExchangeOnlineManagement 模块）
Set-Mailbox -Identity $upn -Type Shared

# 从所有组中移除
Get-MgUserMemberOf -UserId $user.Id | ForEach-Object {
    try { Remove-MgGroupMemberByRef -GroupId $_.Id -DirectoryObjectId $user.Id } catch {}
}
Write-Host "Offboarding complete for $upn"
```

**验证：** 在 M365 管理中心确认账户显示为“已阻止”，没有活动许可证，且邮箱类型为“共享”。

---

## 最佳实践

### 租户设置

1. 在添加用户之前启用 MFA
2. 为条件访问配置命名位置
3. 使用带有 PIM 的独立管理账户
4. 在批量创建用户之前验证自定义域名（及其 DNS 传播）
5. 应用 Microsoft 安全分数（Secure Score）建议

### 安全运维

1. 条件访问策略先以仅报告模式启动
2. 在强制执行新策略前，查阅 48 小时的登录日志
3. 严禁在脚本中硬编码凭据 —— 使用 Azure Key Vault 或 `Get-Credential`
4. 为所有操作启用统一审计日志
5. 进行季度安全审查和安全分数核查

### PowerShell 自动化

1. 优先使用 Microsoft Graph（`Microsoft.Graph` 模块）而非旧版 MSOnline
2. 包含 `try/catch` 块进行错误处理
3. 实现 `Write-Host`/`Write-Warning` 日志记录以供审计追踪
4. 在执行批量破坏性操作前使用 `-WhatIf` 或模拟运行输出
5. 先在非生产租户中进行测试

---

## 参考指南

**references/powershell-templates.md**
- 即插即用的脚本模板
- 条件访问策略示例
- 批量用户配置脚本
- 安全审计脚本

**references/security-policies.md**
- 条件访问配置
- MFA 强制策略
- DLP 和保留策略
- 安全基线设置

**references/troubleshooting.md**
- 常见错误解决
- PowerShell 模块问题
- 权限故障排除
- DNS 传播问题

---

## 限制

| 约束条件 | 影响 |
|------------|--------|
| 需要全局管理员权限 | 完整的租户设置需要最高权限 |
| API 速率限制 | 批量操作可能会受限 |
| 许可证依赖 | 高级功能需要 E3/E5 许可证 |
| 混合场景 | 本地 AD 需要额外配置 |
| PowerShell 前提条件 | 需要 Microsoft.Graph 模块 |

### 必需的 PowerShell 模块

```powershell
Install-Module Microsoft.Graph -Scope CurrentUser
Install-Module ExchangeOnlineManagement -Scope CurrentUser
Install-Module MicrosoftTeams -Scope CurrentUser
```

### 必需的权限

- **全局管理员 (Global Administrator)** — 完整租户设置
- **用户管理员 (User Administrator)** — 用户管理
- **安全管理员 (Security Administrator)** — 安全策略
- **Exchange 管理员 (Exchange Administrator)** — 邮箱管理
