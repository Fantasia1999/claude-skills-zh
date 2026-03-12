---
title: "信息安全经理 - ISO 27001"
description: "信息安全经理 - ISO 27001 - 来自法规与质量领域的 Claude Code 技能。"
---

# 信息安全经理 - ISO 27001

**领域：** 法规与质量 | **技能：** `information-security-manager-iso27001` | **来源：** [`ra-qm-team/information-security-manager-iso27001/SKILL.md`](https://github.com/alirezarezvani/claude-skills/tree/main/ra-qm-team/information-security-manager-iso27001/SKILL.md)

---


# 信息安全经理 - ISO 27001

实施并管理符合 ISO 27001:2022 和医疗监管要求的信息安全管理体系 (ISMS)。

---

## 目录

- [触发短语](#trigger-phrases)
- [快速开始](#quick-start)
- [工具](#tools)
- [工作流](#workflows)
- [参考指南](#reference-guides)
- [验证检查点](#validation-checkpoints)

---

## 触发短语

当听到以下内容时使用此技能：
- "implement ISO 27001" (实施 ISO 27001)
- "ISMS implementation" (ISMS 实施)
- "security risk assessment" (安全风险评估)
- "information security policy" (信息安全策略)
- "ISO 27001 certification" (ISO 27001 认证)
- "security controls implementation" (安全控制措施实施)
- "incident response plan" (事件响应计划)
- "healthcare data security" (医疗数据安全)
- "medical device cybersecurity" (医疗器械网络安全)
- "security compliance audit" (安全合规审计)

---

## 快速开始

### 运行安全风险评估

```bash
python scripts/risk_assessment.py --scope "patient-data-system" --output risk_register.json
```

### 检查合规状态

```bash
python scripts/compliance_checker.py --standard iso27001 --controls-file controls.csv
```

### 生成差距分析报告

```bash
python scripts/compliance_checker.py --standard iso27001 --gap-analysis --output gaps.md
```

---

## 工具

### risk_assessment.py

遵循 ISO 27001 第 6.1.2 条方法的自动化安全风险评估。

**用法：**

```bash
# 完整风险评估
python scripts/risk_assessment.py --scope "cloud-infrastructure" --output risks.json

# 针对医疗保健的特定评估
python scripts/risk_assessment.py --scope "ehr-system" --template healthcare --output risks.json

# 基于资产的快速评估
python scripts/risk_assessment.py --assets assets.csv --output risks.json
```

**参数：**

| 参数 | 是否必填 | 描述 |
|-----------|----------|-------------|
| `--scope` | 是 | 要评估的系统或区域 |
| `--template` | 否 | 评估模板：`general` (通用), `healthcare` (医疗保健), `cloud` (云) |
| `--assets` | 否 | 包含资产清单的 CSV 文件 |
| `--output` | 否 | 输出文件（默认：stdout） |
| `--format` | 否 | 输出格式：`json`, `csv`, `markdown` |

**输出：**
- 带有分类的资产清单
- 威胁与漏洞映射
- 风险评分（可能性 × 影响）
- 处置建议
- 残余风险计算

### compliance_checker.py

验证 ISO 27001/27002 控制措施的实施状态。

**用法：**

```bash
# 检查所有 ISO 27001 控制措施
python scripts/compliance_checker.py --standard iso27001

# 带有建议的差距分析
python scripts/compliance_checker.py --standard iso27001 --gap-analysis

# 检查特定的控制域
python scripts/compliance_checker.py --standard iso27001 --domains "access-control,cryptography"

# 导出合规报告
python scripts/compliance_checker.py --standard iso27001 --output compliance_report.md
```

**参数：**

| 参数 | 是否必填 | 描述 |
|-----------|----------|-------------|
| `--standard` | 是 | 要检查的标准：`iso27001`, `iso27002`, `hipaa` |
| `--controls-file` | 否 | 包含当前控制状态的 CSV 文件 |
| `--gap-analysis` | 否 | 包含补救建议 |
| `--domains` | 否 | 要检查的特定控制域 |
| `--output` | 否 | 输出文件路径 |

**输出：**
- 控制措施实施状态
- 各领域的合规百分比
- 带有优先级的差距分析
- 补救建议

---

## 工作流

### 工作流 1：ISMS 实施

**步骤 1：定义范围和背景**

记录组织背景和 ISMS 边界：
- 识别利益相关方及其要求
- 定义 ISMS 范围和边界
- 记录内部/外部议题

**验证：** 范围声明已由管理层评审并批准。

**步骤 2：进行风险评估**

```bash
python scripts/risk_assessment.py --scope "full-organization" --template general --output initial_risks.json
```

- 识别信息资产
- 评估威胁和漏洞
- 计算风险等级
- 确定风险处置选项

**验证：** 风险登记册包含所有关键资产及指定的负责人。

**步骤 3：选择并实施控制措施**

将风险映射到 ISO 27002 控制措施：

```bash
python scripts/compliance_checker.py --standard iso27002 --gap-analysis --output control_gaps.md
```

控制措施类别：
- 组织类（策略、角色、职责）
- 人员类（筛选、意识、培训）
- 物理类（周界、设备、介质）
- 技术类（访问、加密、网络、应用）

**验证：** 适用性声明 (SoA) 记录了所有控制措施及其理由。

**步骤 4：建立监控**

定义安全指标：
- 事件数量和严重程度趋势
- 控制措施有效性评分
- 培训完成率
- 审计发现项的关闭率

**验证：** 仪表板显示实时合规状态。

### 工作流 2：安全风险评估

**步骤 1：资产识别**

创建资产清单：
| 资产类型 | 示例 | 分类 |
|------------|----------|----------------|
| 信息 | 患者记录，源代码 | 机密 |
| 软件 | EHR 系统，API | 关键 |
| 硬件 | 服务器，医疗设备 | 高 |
| 服务 | 云托管，备份 | 高 |
| 人员 | 管理员账户，开发人员 | 各异 |

**验证：** 所有资产均已分配所有者和分类。

**步骤 2：威胁分析**

按资产类别识别威胁：

| 资产 | 威胁 | 可能性 |
|-------|---------|------------|
| 患者数据 | 未经授权访问，泄露 | 高 |
| 医疗设备 | 恶意软件，篡改 | 中 |
| 云服务 | 配置错误，停机 | 中 |
| 凭据 | 网络钓鱼，暴力破解 | 高 |

**验证：** 威胁模型涵盖了行业前 10 大威胁。

**步骤 3：漏洞评估**

```bash
python scripts/risk_assessment.py --scope "network-infrastructure" --output vuln_risks.json
```

记录漏洞：
- 技术层面（未打补丁的系统，弱配置）
- 流程层面（缺失规程，差距）
- 人员层面（缺乏培训，内部风险）

**验证：** 漏洞扫描结果已映射到风险登记册。

**步骤 4：风险评价与处置**

计算风险：`风险 = 可能性 × 影响`

| 风险等级 | 分值 | 处置 |
|------------|-------|-----------|
| 极其严重 | 20-25 | 需要立即采取行动 |
| 高 | 15-19 | 30 天内制定处置计划 |
| 中 | 10-14 | 90 天内制定处置计划 |
| 低 | 5-9 | 接受或监控 |
| 极低 | 1-4 | 接受 |

**验证：** 所有高/极其严重风险均已有获得批准的处置计划。

### 工作流 3：事件响应

**步骤 1：检测与报告**

事件类别：
- 安全违规（未经授权访问）
- 恶意软件感染
- 数据泄露
- 系统入侵
- 策略违反

**验证：** 事件在检测到后 15 分钟内完成记录。

**步骤 2：分级与分类**

| 严重性 | 准则 | 响应时间 |
|----------|----------|---------------|
| 极其严重 | 数据泄露，系统停机 | 立即 |
| 高 | 活动威胁，重大风险 | 1 小时 |
| 中 | 已受控威胁，有限影响 | 4 小时 |
| 低 | 轻微违规，无影响 | 24 小时 |

**验证：** 已分配严重性，并根据需要触发了升级流程。

**步骤 3：遏制与根除**

立即采取的行动：
1. 隔离受影响系统
2. 保留证据
3. 阻断威胁向量
4. 移除恶意痕迹

**验证：** 遏制已确认，不存在持续的入侵。

**步骤 4：恢复与经验教训**

事件后活动：
1. 从干净的备份中恢复系统
2. 在重新连接前验证完整性
3. 记录时间线和行动方案
4. 进行事件后回顾
5. 更新控制措施和程序

**验证：** 事件后报告在 5 个工作日内完成。

---

## 参考指南

### 何时使用各参考项

**references/iso27001-controls.md**
- SoA 的控制措施选择
- 实施指南
- 证据要求
- 审核准备

**references/risk-assessment-guide.md**
- 风险方法论选择
- 资产分类准则
- 威胁建模方法
- 风险计算方法

**references/incident-response.md**
- 响应程序
- 升级矩阵
- 沟通模板
- 恢复检查清单

---

## 验证检查点

### ISMS 实施验证

| 阶段 | 检查点 | 所需证据 |
|-------|------------|-------------------|
| 范围 | 范围已批准 | 已签署的范围文件 |
| 风险 | 登记册已完成 | 包含所有者的风险登记册 |
| 控制措施 | SoA 已批准 | 适用性声明 |
| 运行 | 指标已激活 | 仪表板截图 |
| 审核 | 内部审核已完成 | 审核报告 |

### 认证就绪度

第一阶段审核前：
- [ ] ISMS 范围已记录并获批准
- [ ] 信息安全策略已发布
- [ ] 风险评估已完成
- [ ] 适用性声明已定稿
- [ ] 内部审核已执行
- [ ] 管理评审已完成
- [ ] 不符合项已处理

第二阶段审核前：
- [ ] 控制措施已实施并运行
- [ ] 获得有效性证据
- [ ] 员工已接受培训并具备意识
- [ ] 事件已记录并管理
- [ ] 已收集 3 个月以上的指标

### 合规性校验

运行定期检查：

```bash
# 每月合规性检查
python scripts/compliance_checker.py --standard iso27001 --output monthly_$(date +%Y%m).md

# 每季度差距分析
python scripts/compliance_checker.py --standard iso27001 --gap-analysis --output quarterly_gaps.md
```

---

## 案例分析：医疗保健风险评估

**场景：** 评估患者数据管理系统的安全风险。

### 步骤 1：定义资产

```bash
python scripts/risk_assessment.py --scope "patient-data-system" --template healthcare
```

**资产库存输出：**
| 资产 ID | 资产 | 类型 | 所有者 | 分类 |
|----------|-------|------|-------|----------------|
| A001 | 患者数据库 | 信息 | DBA 团队 | 机密 |
| A002 | EHR 应用程序 | 软件 | 应用团队 | 关键 |
| A003 | 数据库服务器 | 硬件 | 基础设施团队 | 高 |
| A004 | 管理员凭据 | 访问 | 安全团队 | 关键 |

### 第 2 步：识别风险

**风险登记册输出：**

| 风险 ID | 资产 | 威胁 | 漏洞 | L | I | 评分 |
|---------|-------|--------|---------------|---|---|-------|
| R001 | A001 | 数据泄露 | 加密薄弱 | 3 | 5 | 15 |
| R002 | A002 | SQL 注入 | 输入验证 | 4 | 4 | 16 |
| R003 | A004 | 凭据窃取 | 无 MFA | 4 | 5 | 20 |

### 第 3 步：确定处置方案

| 风险 | 处置 | 控制措施 | 时间线 |
|------|-----------|---------|----------|
| R001 | 缓解 | 实施 AES-256 加密 | 30 天 |
| R002 | 缓解 | 添加输入验证、WAF | 14 天 |
| R003 | 缓解 | 对所有管理员强制执行 MFA | 7 天 |

### 第 4 步：验证实施

```bash
python scripts/compliance_checker.py --controls-file implemented_controls.csv
```

**验证输出：**

```
控制措施实施状态
=============================
密码学 (A.8.24): 已实施
  - 静态 AES-256: 是 (YES)
  - 传输中 TLS 1.3: 是 (YES)

访问控制 (A.8.5): 已实施
  - 已启用 MFA: 是 (YES)
  - 管理员账户: 100% 覆盖率

应用程序安全 (A.8.26): 部分实施
  - 输入验证: 是 (YES)
  - 已部署 WAF: 待定 (PENDING)

整体合规性: 87%
```
