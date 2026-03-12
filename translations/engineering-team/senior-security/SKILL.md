---
name: "senior-security"
description: 用于威胁建模、漏洞分析、安全架构设计和渗透测试的安全工程工具包。包含 STRIDE 分析、OWASP 指南、密码学模式和安全扫描工具。当用户询问安全评审、威胁分析、漏洞评估、安全编码实践、安全审计、攻击面分析、CVE 修复或安全最佳实践时使用。
triggers:
  - security architecture
  - threat modeling
  - STRIDE analysis
  - penetration testing
  - vulnerability assessment
  - secure coding
  - OWASP
  - application security
  - cryptography implementation
  - secret scanning
  - security audit
  - zero trust
---

# 高级安全工程师 (Senior Security Engineer)

用于威胁建模、漏洞分析、安全架构设计和渗透测试的安全工程工具。

---

## 目录

- [威胁建模工作流](#威胁建模工作流)
- [安全架构工作流](#安全架构工作流)
- [漏洞评估工作流](#漏洞评估工作流)
- [安全代码审查工作流](#安全代码审查工作流)
- [事件响应工作流](#事件响应工作流)
- [安全工具参考](#安全工具参考)
- [工具与参考资料](#工具与参考资料)

---

## 威胁建模工作流

使用 STRIDE 方法论识别并分析安全威胁。

### 工作流：执行威胁建模

1. 定义系统范围和边界：
   - 识别需要保护的资产
   - 映射信任边界
   - 记录数据流
2. 创建数据流图 (DFD)：
   - 外部实体（用户、服务）
   - 过程（应用程序组件）
   - 数据存储（数据库、缓存）
   - 数据流（API、网络连接）
3. 对每个 DFD 元素应用 STRIDE（参见下方的 [每个元素的 STRIDE 矩阵](#每个元素的-stride-矩阵)）
4. 使用 DREAD 进行风险评分：
   - 潜在破坏性 (Damage potential) (1-10)
   - 重现性 (Reproducibility) (1-10)
   - 可利用性 (Exploitability) (1-10)
   - 受影响用户 (Affected users) (1-10)
   - 可发现性 (Discoverability) (1-10)
5. 按风险评分排列威胁优先级
6. 为每个威胁定义缓解措施
7. 记录在威胁建模报告中
8. **验证：** 已分析所有 DFD 元素；已应用 STRIDE；已对威胁评分；已映射缓解措施

### STRIDE 威胁类别

| 类别 | 安全属性 | 防御重点 |
|----------|-------------------|------------------|
| 仿冒 (Spoofing) | 认证 | MFA、证书、强认证 |
| 篡改 (Tampering) | 完整性 | 签名、校验和、验证 |
| 抵赖 (Repudiation) | 不可否认性 | 审计日志、数字签名 |
| 信息泄露 (Information Disclosure) | 机密性 | 加密、访问控制 |
| 拒绝服务 (Denial of Service) | 可用性 | 速率限制、冗余 |
| 权限提升 (Elevation of Privilege) | 授权 | RBAC、最小权限 |

### 每个元素的 STRIDE 矩阵

| DFD 元素 | S | T | R | I | D | E |
|-------------|---|---|---|---|---|---|
| 外部实体 | X | | X | | | |
| 过程 | X | X | X | X | X | X |
| 数据存储 | | X | X | X | X | |
| 数据流 | | X | | X | X | |

参见：[references/threat-modeling-guide.md](references/threat-modeling-guide.md)

---

## 安全架构工作流

使用纵深防御原则设计安全系统。

### 工作流：设计安全架构

1. 定义安全需求：
   - 合规性要求（GDPR、HIPAA、PCI-DSS）
   - 数据分类（公开、内部、机密、受限）
   - 威胁模型输入
2. 应用纵深防御层：
   - 边界：WAF、DDoS 防护、速率限制
   - 网络：分段、IDS/IPS、mTLS
   - 主机：打补丁、EDR、加固
   - 应用：输入验证、认证、安全编码
   - 数据：静态和传输中加密
3. 实施零信任原则：
   - 显式验证（每个请求）
   - 最小权限访问 (JIT/JEA)
   - 假设已遭入侵（分段、监控）
4. 配置认证和授权：
   - 身份提供商 (IdP) 选择
   - MFA 要求
   - RBAC/ABAC 模型
5. 设计加密策略：
   - 密钥管理方案
   - 算法选择
   - 证书生命周期
6. 规划安全监控：
   - 日志聚合
   - SIEM 集成
   - 告警规则
7. 记录架构决策
8. **验证：** 已定义纵深防御层；已应用零信任；已记录加密策略；已规划监控

### 纵深防御层

```
第 1 层：边界 (PERIMETER)
  WAF, DDoS 缓解, DNS 过滤, 速率限制

第 2 层：网络 (NETWORK)
  分段, IDS/IPS, 网络监控, VPN, mTLS

第 3 层：主机 (HOST)
  端点防护, 操作系统加固, 补丁管理, 日志记录

第 4 层：应用 (APPLICATION)
  输入验证, 认证, 安全编码, SAST

第 5 层：数据 (DATA)
  静态/传输加密, 访问控制, DLP, 备份
```

### 认证模式选择

| 使用场景 | 推荐模式 |
|----------|---------------------|
| Web 应用程序 | 带有 OIDC 的 OAuth 2.0 + PKCE |
| API 认证 | 带有短过期时间的 JWT + 刷新令牌 |
| 服务间通信 | 带有证书轮转的 mTLS |
| CLI/自动化 | 带有 IP 白名单的 API 密钥 |
| 高安全性需求 | FIDO2/WebAuthn 硬件密钥 |

参见：[references/security-architecture-patterns.md](references/security-architecture-patterns.md)

---

## 漏洞评估工作流

识别并修复应用程序中的安全漏洞。

### 工作流：执行漏洞评估

1. 定义评估范围：
   - 范围内系统和应用
   - 测试方法（黑盒、灰盒、白盒）
   - 参与规则
2. 收集信息：
   - 技术栈清单
   - 架构文档
   - 历史漏洞报告
3. 执行自动化扫描：
   - SAST（静态分析）
   - DAST（动态分析）
   - 依赖扫描
   - 密钥检测
4. 执行手动测试：
   - 业务逻辑漏洞
   - 认证绕过
   - 授权问题
   - 注入漏洞
5. 按严重程度对发现项进行分类：
   - 严重 (Critical)：立即面临利用风险
   - 高 (High)：影响重大，较易利用
   - 中 (Medium)：中等影响或利用难度
   - 低 (Low)：轻微影响
6. 制定修复计划：
   - 按风险排列优先级
   - 指定负责人
   - 设定截止日期
7. 验证修复并记录
8. **验证：** 已定义范围；已完成自动化和手动测试；已对发现项分类；已跟踪修复进度

有关 OWASP Top 10 漏洞说明和测试指南，请参考 [owasp.org/Top10](https://owasp.org/Top10)。

### 漏洞严重性矩阵

| 影响 \ 可利用性 | 容易 | 中等 | 困难 |
|-------------------------|------|----------|-----------|
| 严重 | 严重 | 严重 | 高 |
| 高 | 严重 | 高 | 中 |
| 中 | 高 | 中 | 低 |
| 低 | 中 | 低 | 低 |

---

## 安全代码审查工作流

在部署前审查代码中的安全漏洞。

### 工作流：执行安全代码审查

1. 确立审查范围：
   - 变更的文件和函数
   - 安全敏感区域（认证、加密、输入处理）
   - 第三方集成
2. 运行自动化分析：
   - SAST 工具 (Semgrep, CodeQL, Bandit)
   - 密钥扫描
   - 依赖漏洞检查
3. 审查认证代码：
   - 密码处理（哈希、存储）
   - 会话管理
   - 令牌验证
4. 审查授权代码：
   - 访问控制检查
   - RBAC 实施
   - 权限边界
5. 审查数据处理：
   - 输入验证
   - 输出编码
   - SQL 查询构建
   - 文件路径处理
6. 审查加密代码：
   - 算法选择
   - 密钥管理
   - 随机数生成
7. 记录带有严重程度的发现项
8. **验证：** 已通过自动化扫描；已审查认证/授权；已检查数据处理；已验证加密；已记录发现项

### 安全代码审查清单

| 类别 | 检查项 | 风险 |
|----------|-------|------|
| 输入验证 | 所有用户输入都经过验证和清理 | 注入 |
| 输出编码 | 应用了适合上下文的编码 | XSS |
| 认证 | 密码使用 Argon2/bcrypt 进行哈希处理 | 凭据窃取 |
| 会话 | 设置了安全的 Cookie 标志 (HttpOnly, Secure, SameSite) | 会话劫持 |
| 授权 | 所有端点均有服务器端权限检查 | 权限提升 |
| SQL | 仅使用参数化查询 | SQL 注入 |
| 文件访问 | 拒绝路径遍历序列 | 路径遍历 |
| 密钥 | 无硬编码凭据或密钥 | 信息泄露 |
| 依赖项 | 更新了已知的有漏洞软件包 | 供应链风险 |
| 日志记录 | 敏感数据未记录在日志中 | 信息泄露 |

### 安全 vs 不安全模式

| 模式 | 问题 | 安全替代方案 |
|---------|-------|-------------------|
| SQL 字符串格式化 | SQL 注入 | 使用带有占位符的参数化查询 |
| Shell 命令构建 | 命令注入 | 使用带有参数列表的 subprocess，不使用 shell |
| 路径拼接 | 路径遍历 | 验证并规范化路径 |
| 密码使用 MD5/SHA1 | 弱哈希 | 使用 Argon2id 或 bcrypt |
| 使用 Math.random 生成令牌 | 可预测值 | 使用 crypto.getRandomValues |

### 内联代码示例

**SQL 注入 — 不安全 vs. 安全 (Python)：**

```python
# ❌ 不安全：字符串格式化允许 SQL 注入
query = f"SELECT * FROM users WHERE username = '{username}'"
cursor.execute(query)

# ✅ 安全：参数化查询 —— 用户输入绝不会被解释为 SQL
query = "SELECT * FROM users WHERE username = %s"
cursor.execute(query, (username,))
```

**使用 Argon2id 进行密码哈希 (Python)：**

```python
from argon2 import PasswordHasher

ph = PasswordHasher()          # 使用安全默认值 (time_cost, memory_cost)

# 注册时
hashed = ph.hash(plain_password)

# 登录时 — 失败时抛出 argon2.exceptions.VerifyMismatchError
ph.verify(hashed, plain_password)
```

**密钥扫描 — 核心模式匹配 (Python)：**

```python
import re, pathlib

SECRET_PATTERNS = {
    "aws_access_key":  re.compile(r"AKIA[0-9A-Z]{16}"),
    "github_token":    re.compile(r"ghp_[A-Za-z0-9]{36}"),
    "private_key":     re.compile(r"-----BEGIN (RSA |EC )?PRIVATE KEY-----"),
    "generic_secret":  re.compile(r'(?i)(password|secret|api_key)\s*=\s*["\']?\S{8,}'),
}

def scan_file(path: pathlib.Path) -> list[dict]:
    findings = []
    for lineno, line in enumerate(path.read_text(errors="replace").splitlines(), 1):
        for name, pattern in SECRET_PATTERNS.items():
            if pattern.search(line):
                findings.append({"file": str(path), "line": lineno, "type": name})
    return findings
```

---

## 事件响应工作流

响应并控制安全事件。

### 工作流：处理安全事件

1. 识别与分类：
   - 验证事件真实性
   - 评估初始范围和严重程度
   - 启动事件响应小组
2. 遏制威胁：
   - 隔离受影响系统
   - 封锁恶意 IP/账号
   - 禁用受损凭据
3. 根除根因：
   - 清除恶意软件/后门
   - 修复漏洞
   - 更新配置
4. 恢复业务：
   - 从干净的备份恢复
   - 验证系统完整性
   - 监控是否再次发生
5. 执行复盘 (Post-mortem)：
   - 重建时间轴
   - 根因分析
   - 经验教训
6. 实施改进：
   - 更新检测规则
   - 增强控制措施
   - 更新操作手册 (Runbooks)
7. 记录并报告
8. **验证：** 威胁已遏制；根因已消除；系统已恢复；复盘已完成；改进已实施

### 事件严重性级别

| 级别 | 响应时间 | 升级流程 |
|-------|---------------|------------|
| P1 - 严重 (正在发生的入侵/数据泄露) | 立即 | CISO, 法务, 高管 |
| P2 - 高 (已确认，已遏制) | 1 小时 | 安全负责人, IT 总监 |
| P3 - 中 (潜在，调查中) | 4 小时 | 安全团队 |
| P4 - 低 (可疑，影响较小) | 24 小时 | 值班工程师 |

### 事件响应清单

| 阶段 | 动作 |
|-------|---------|
| 识别 | 验证告警，评估范围，确定严重程度 |
| 遏制 | 隔离系统，保存证据，封锁访问 |
| 根除 | 清除威胁，修复漏洞，重置凭据 |
| 恢复 | 恢复服务，验证完整性，加强监控 |
| 经验教训 | 记录时间轴，识别差距，更新流程 |

---

## 安全工具参考

### 推荐安全工具

| 类别 | 工具 |
|----------|-------|
| SAST | Semgrep, CodeQL, Bandit (Python), ESLint 安全插件 |
| DAST | OWASP ZAP, Burp Suite, Nikto |
| 依赖扫描 | Snyk, Dependabot, npm audit, pip-audit |
| 密钥检测 | GitLeaks, TruffleHog, detect-secrets |
| 容器安全 | Trivy, Clair, Anchore |
| 基础设施 | Checkov, tfsec, ScoutSuite |
| 网络 | Wireshark, Nmap, Masscan |
| 渗透测试 | Metasploit, sqlmap, Burp Suite Pro |

### 加密算法选择

| 使用场景 | 算法 | 密钥长度 |
|----------|-----------|----------|
| 对称加密 | AES-256-GCM | 256 bits |
| 密码哈希 | Argon2id | N/A (使用默认值) |
| 消息认证 | HMAC-SHA256 | 256 bits |
| 数字签名 | Ed25519 | 256 bits |
| 密钥交换 | X25519 | 256 bits |
| TLS | TLS 1.3 | N/A |

参见：[references/cryptography-implementation.md](references/cryptography-implementation.md)

---

## 工具与参考资料

### 脚本

| 脚本 | 用途 |
|--------|---------|
| [threat_modeler.py](scripts/threat_modeler.py) | 带有 DREAD 风险评分的 STRIDE 威胁分析；支持 JSON 和文本输出；交互式引导模式 |
| [secret_scanner.py](scripts/secret_scanner.py) | 检测超过 20 种模式的硬编码密钥和凭据；支持 CI/CD 集成 |

用法请参考 [安全代码审查工作流](#内联代码示例) 中的内联代码示例及脚本源文件。

### 参考资料

| 文档 | 内容 |
|----------|---------|
| [security-architecture-patterns.md](references/security-architecture-patterns.md) | 零信任、纵深防御、认证模式、API 安全 |
| [threat-modeling-guide.md](references/threat-modeling-guide.md) | STRIDE 方法论、攻击树、DREAD 评分、DFD 创建 |
| [cryptography-implementation.md](references/cryptography-implementation.md) | AES-GCM, RSA, Ed25519, 密码哈希, 密钥管理 |

---

## 安全标准参考

### 安全响应头清单

| 响应头 | 推荐值 |
|--------|-------------------|
| Content-Security-Policy | default-src self; script-src self |
| X-Frame-Options | DENY |
| X-Content-Type-Options | nosniff |
| Strict-Transport-Security | max-age=31536000; includeSubDomains |
| Referrer-Policy | strict-origin-when-cross-origin |
| Permissions-Policy | geolocation=(), microphone=(), camera=() |

有关合规性框架要求（OWASP ASVS, CIS Benchmarks, NIST CSF, PCI-DSS, HIPAA, SOC 2），请参考各自的官方文档。

---

## 相关技能

| 技能 | 集成点 |
|-------|-------------------|
| [senior-devops](../senior-devops/) | CI/CD 安全, 基础设施加固 |
| [senior-secops](../senior-secops/) | 安全监控, 事件响应 |
| [senior-backend](../senior-backend/) | 安全 API 开发 |
| [senior-architect](../senior-architect/) | 安全架构决策 |
