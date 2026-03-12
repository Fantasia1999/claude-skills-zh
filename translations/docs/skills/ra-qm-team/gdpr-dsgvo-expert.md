---
title: "GDPR/DSGVO 专家"
description: "GDPR/DSGVO 专家 - 来自法规与质量领域的 Claude Code 技能。"
---

# GDPR/DSGVO 专家

**领域：** 法规与质量 | **技能：** `gdpr-dsgvo-expert` | **来源：** [`ra-qm-team/gdpr-dsgvo-expert/SKILL.md`](https://github.com/alirezarezvani/claude-skills/tree/main/ra-qm-team/gdpr-dsgvo-expert/SKILL.md)

---


# GDPR/DSGVO 专家

用于欧盟通用数据保护条例 (GDPR) 和德国联邦数据保护法 (BDSG) 合规的工具与指南。

---

## 目录

- [工具](#工具)
  - [GDPR 合规性检查器](#gdpr-合规性检查器)
  - [DPIA 生成器](#dpia-生成器)
  - [数据主体权利跟踪器](#数据主体权利跟踪器)
- [参考指南](#参考指南)
- [工作流](#工作流)

---

## 工具

### GDPR 合规性检查器

扫描代码库中潜在的 GDPR 合规性问题，包括个人数据模式和风险代码实践。

```bash
# 扫描项目目录
python scripts/gdpr_compliance_checker.py /path/to/project

# 用于 CI/CD 集成的 JSON 输出
python scripts/gdpr_compliance_checker.py . --json --output report.json
```

**检测内容：**
- 个人数据模式（电子邮件、电话、IP 地址）
- 特殊类别数据（健康、生物识别、宗教）
- 财务数据（信用卡、IBAN）
- 风险代码模式：
  - 记录个人数据日志
  - 缺少同意机制
  - 无限期数据保留
  - 未加密的敏感数据
  - 禁用的删除功能

**输出：**
- 合规性评分 (0-100)
- 风险分类（严重、高、中）
- 带有 GDPR 条款引用的优先建议

---

### DPIA 生成器

根据第 35 条的要求生成数据保护影响评估 (DPIA) 文档。

```bash
# 获取输入模板
python scripts/dpia_generator.py --template > input.json

# 生成 DPIA 报告
python scripts/dpia_generator.py --input input.json --output dpia_report.md
```

**功能：**
- 自动 DPIA 阈值评估
- 基于处理特征的风险识别
- 法律依据要求文档
- 缓解建议
- Markdown 报告生成

**评估的 DPIA 触发条件：**
- 系统性监控 (第 35(3)(c) 条)
- 大规模特殊类别数据 (第 35(3)(b) 条)
- 自动化决策 (第 35(3)(a) 条)
- WP29 高风险标准

---

### 数据主体权利跟踪器

管理 GDPR 第 15-22 条下的数据主体权利请求。

```bash
# 添加新请求
python scripts/data_subject_rights_tracker.py add \
  --type access --subject "John Doe" --email "john@example.com"

# 列出所有请求
python scripts/data_subject_rights_tracker.py list

# 更新状态
python scripts/data_subject_rights_tracker.py status --id DSR-202601-0001 --update verified

# 生成合规报告
python scripts/data_subject_rights_tracker.py report --output compliance.json

# 生成回复模板
python scripts/data_subject_rights_tracker.py template --id DSR-202601-0001
```

**支持的权利：**

| 权利 | 条款 | 截止日期 |
|-------|---------|----------|
| 访问权 | 第 15 条 | 30 天 |
| 更正权 | 第 16 条 | 30 天 |
| 删除权 | 第 17 条 | 30 天 |
| 限制处理权 | 第 18 条 | 30 天 |
| 数据可携带权 | 第 20 条 | 30 天 |
| 反对权 | 第 21 条 | 30 天 |
| 自动化决策 | 第 22 条 | 30 天 |

**功能：**
- 带有逾期警报的截止日期跟踪
- 身份验证工作流
- 回复模板生成
- 合规性报告

---

## 参考指南

### GDPR 合规指南
`references/gdpr_compliance_guide.md`

全面的实施指南，涵盖：
- 处理的法律依据 (第 6 条)
- 特殊类别要求 (第 9 条)
- 数据主体权利实施
- 问责制要求 (第 30 条)
- 国际传输 (第五章)
- 数据泄露通知 (第 33-34 条)

### 德国 BDSG 要求
`references/german_bdsg_requirements.md`

德国特定要求，包括：
- 数据保护官 (DPO) 任命阈值 (BDSG 第 38 条 - 20 名以上员工)
- 雇佣数据处理 (BDSG 第 26 条)
- 视频监控规则 (BDSG 第 4 条)
- 信用评分要求 (BDSG 第 31 条)
- 州级数据保护法 (Landesdatenschutzgesetze)
- 劳资委员会的共同决策权

### DPIA 方法论
`references/dpia_methodology.md`

逐步 DPIA 流程：
- 阈值评估标准
- WP29 高风险指标
- 风险评估方法论
- 缓解措施类别
- DPO 和监管机构咨询
- 模板和检查表

---

## 工作流

### 工作流 1：新处理活动评估

```
步骤 1：在代码库上运行合规性检查器
        → python scripts/gdpr_compliance_checker.py /path/to/code

步骤 2：查看调查结果和合规性评分
        → 解决严重和高风险问题

步骤 3：确定是否需要 DPIA
        → 检查 references/dpia_methodology.md 阈值标准

步骤 4：如果需要 DPIA，生成评估
        → python scripts/dpia_generator.py --template > input.json
        → 填写处理详情
        → python scripts/dpia_generator.py --input input.json --output dpia.md

步骤 5：记录在处理活动记录中
```

### 工作流 2：数据主体请求处理
```
步骤 1：在追踪器中记录请求
        → python scripts/data_subject_rights_tracker.py add --type [type] ...

步骤 2：验证身份（采取相称的措施）
        → python scripts/data_subject_rights_tracker.py status --id [ID] --update verified

步骤 3：从系统中收集数据
        → python scripts/data_subject_rights_tracker.py status --id [ID] --update in_progress

步骤 4：生成响应
        → python scripts/data_subject_rights_tracker.py template --id [ID]

步骤 5：发送响应并完成
        → python scripts/data_subject_rights_tracker.py status --id [ID] --update completed

步骤 6：监控合规性
        → python scripts/data_subject_rights_tracker.py report
```

### 工作流 3：德国 BDSG 合规性检查

```
步骤 1：确定是否需要任命 DPO
        → 20 名以上员工自动处理个人数据
        → 或者处理过程需要进行 DPIA
        → 或者业务涉及数据传输/市场研究

步骤 2：如果涉及员工，请查阅 § 26 BDSG
        → 记录员工数据的法律依据
        → 检查职工委员会的要求

步骤 3：如果是视频监控，请遵守 § 4 BDSG
        → 安装标识
        → 记录必要性
        → 限制保留期限

步骤 4：向监管机构注册 DPO
        → 监管机构列表请参阅 references/german_bdsg_requirements.md
```

---

## GDPR 核心概念

### 法律依据（第 6 条）

- **同意**：营销、新闻通讯、分析（必须是自愿、具体、知情的）
- **合同**：订单履行、服务交付
- **法律义务**：税务记录、劳动法
- **正当利益**：欺诈预防、安全（需要进行利益平衡测试）

### 特殊类别数据（第 9 条）

需要明确同意或符合第 9(2) 条的例外情况：
- 健康数据
- 生物识别数据
- 种族/民族血统
- 政治观点
- 宗教信仰
- 工会会员身份
- 基因数据
- 性取向

### 数据主体权利

所有权利必须在 **30 天**内履行（复杂请求可延长至 90 天）：
- **访问权**：提供数据副本和处理信息
- **更正权**：更正不准确的数据
- **删除权**：删除数据（法律义务要求的例外）
- **限制处理权**：在问题解决期间限制处理
- **数据可携带权**：以机器可读格式提供数据
- **反对权**：停止基于正当利益的处理

### 德国 BDSG 补充条款

| 主题 | BDSG 条款 | 关键要求 |
|-------|--------------|-----------------|
| DPO 阈值 | § 38 | 20 名以上员工 = 强制任命 DPO |
| 雇佣 | § 26 | 详细的员工数据规则 |
| 视频 | § 4 | 标识和比例原则 |
| 评分 | § 31 | 可解释的算法 |
