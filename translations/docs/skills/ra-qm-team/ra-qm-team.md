---
title: "法规事务与质量管理技能"
description: "法规事务与质量管理技能 - 来自法规与质量领域的 Claude Code 技能。"
---

# 法规事务与质量管理技能

**领域：** 法规与质量 | **技能：** `ra-qm-team` | **来源：** [`ra-qm-team/SKILL.md`](https://github.com/alirezarezvani/claude-skills/tree/main/ra-qm-team/SKILL.md)

---


# 法规事务与质量管理技能

12 个适用于医疗技术（HealthTech 和 MedTech）机构的生产级合规技能。

## 快速开始

### Claude Code
```
/read ra-qm-team/regulatory-affairs-head/SKILL.md
```

### Codex CLI
```bash
npx agent-skills-cli add alirezarezvani/claude-skills/ra-qm-team
```

## 技能概览

| 技能 | 文件夹 | 重点 |
|-------|--------|-------|
| 法规事务主管 (Regulatory Affairs Head) | `regulatory-affairs-head/` | FDA/MDR 策略、提交 |
| 质量经理 (QMR) | `quality-manager-qmr/` | QMS 治理、管理评审 |
| 质量经理 (ISO 13485) | `quality-manager-qms-iso13485/` | QMS 实施、文件控制 |
| 风险管理专家 | `risk-management-specialist/` | ISO 14971、FMEA、风险文件 |
| CAPA 专员 | `capa-officer/` | 根本原因分析、纠正措施 |
| 质量文档经理 | `quality-documentation-manager/` | 文件控制、21 CFR Part 11 |
| QMS 审核专家 | `qms-audit-expert/` | ISO 13485 内部审核 |
| ISMS 审核专家 | `isms-audit-expert/` | ISO 27001 安全审核 |
| 信息安全经理 | `information-security-manager-iso27001/` | ISMS 实施 |
| MDR 745 专家 | `mdr-745-specialist/` | 欧盟 MDR 分类、CE 标记 |
| FDA 顾问专家 | `fda-consultant-specialist/` | 510(k)、PMA、QSR 合规 |
| GDPR/DSGVO 专家 | `gdpr-dsgvo-expert/` | 隐私合规、DPIA |

## Python 工具

17 个脚本，全部仅使用标准库：

```bash
python3 risk-management-specialist/scripts/risk_matrix_calculator.py --help
python3 gdpr-dsgvo-expert/scripts/gdpr_compliance_checker.py --help
```

## 规则

- 仅加载您需要的特定技能 SKILL.md
- 务必根据现行法规验证合规性输出
