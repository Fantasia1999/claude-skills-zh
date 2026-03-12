# 依赖项审计员 (Dependency Auditor)

这是一个用于分析、审计和管理多语言软件项目依赖项的全能工具包。该技能提供漏洞扫描、许可证合规性检查以及升级路径规划，且无需外部依赖。

## 概览

依赖项审计员 (Dependency Auditor) 技能由三个主要的 Python 脚本组成，它们协同工作以提供完整的依赖项管理能力：

- **`dep_scanner.py`**：漏洞扫描和依赖项分析
- **`license_checker.py`**：许可证合规性和冲突检测
- **`upgrade_planner.py`**：升级路径规划和风险评估

## 功能特性

### 🔍 漏洞扫描
- 支持多语言依赖解析（JavaScript, Python, Go, Rust, Ruby, Java）
- 内置包含常见 CVE 模式的漏洞数据库
- CVSS 评分与风险评估
- 支持 JSON 和易于人类阅读的输出格式
- 支持 CI/CD 集成

### ⚖️ 许可证合规性
- 全面的许可证分类和兼容性分析
- 自动检测项目与依赖项许可证之间的冲突
- 商业使用和分发的风险评估
- 合规性评分与报告

### 📈 升级规划
- 具有破坏性变更预测的语义化版本分析
- 基于风险的升级优先级排序
- 带有回滚流程的分阶段迁移计划
- 专注于安全的升级建议

## 安装

无需外部依赖！所有脚本仅使用 Python 标准库。

```bash
# 克隆或下载 dependency-auditor 技能
cd engineering/dependency-auditor/scripts

# 为脚本添加可执行权限
chmod +x dep_scanner.py license_checker.py upgrade_planner.py
```

## 快速上手

### 1. 扫描漏洞

```bash
# 基础漏洞扫描
python dep_scanner.py /path/to/your/project

# 用于自动化的 JSON 输出
python dep_scanner.py /path/to/your/project --format json --output scan_results.json

# 发现高危漏洞时令 CI/CD 失败
python dep_scanner.py /path/to/your/project --fail-on-high
```

### 2. 检查许可证合规性

```bash
# 基础许可证合规性检查
python license_checker.py /path/to/your/project

# 严格政策执行
python license_checker.py /path/to/your/project --policy strict

# 使用现有的依赖项清单
python license_checker.py /path/to/project --inventory scan_results.json --format json
```

### 3. 规划依赖项升级

```bash
# 从依赖项清单生成升级计划
python upgrade_planner.py scan_results.json

# 自定义时间线和风险筛选
python upgrade_planner.py scan_results.json --timeline 60 --risk-threshold medium

# 仅限安全更新
python upgrade_planner.py scan_results.json --security-only --format json
```

## 详细用法

### 依赖项扫描器 (`dep_scanner.py`)

依赖项扫描器解析项目文件以提取依赖项，并根据内置的漏洞数据库对其进行检查。

#### 支持的文件格式
- **JavaScript/Node.js**：package.json, package-lock.json, yarn.lock
- **Python**：requirements.txt, pyproject.toml, Pipfile.lock, poetry.lock
- **Go**：go.mod, go.sum
- **Rust**：Cargo.toml, Cargo.lock
- **Ruby**：Gemfile, Gemfile.lock

#### 命令行选项

```bash
python dep_scanner.py [PROJECT_PATH] [OPTIONS]

必要参数:
  PROJECT_PATH          要扫描的项目目录路径

可选参数:
  --format {text,json}  输出格式 (默认: text)
  --output FILE         输出文件路径 (默认: stdout)
  --fail-on-high        如果发现高危漏洞，则以错误代码退出
  --quick-scan          执行快速扫描 (跳过传递依赖)

示例:
  python dep_scanner.py /app
  python dep_scanner.py . --format json --output results.json
  python dep_scanner.py /project --fail-on-high --quick-scan
```

#### 输出格式

**文本输出：**
```
============================================================
依赖项安全扫描报告
============================================================
扫描日期: 2024-02-16T15:30:00.000Z
项目: /example/sample-web-app

摘要:
  总依赖项: 23
  唯一依赖项: 19
  生态系统: npm
  发现漏洞: 1
    高危 (High): 1
    中危 (Medium): 0
    低危 (Low): 0

受漏洞影响的依赖项:
------------------------------
软件包: lodash v4.17.20 (npm)
  • CVE-2021-23337: lodash 中的原型污染漏洞
    严重程度: HIGH (CVSS: 7.2)
    修复版本: 4.17.21

建议:
--------------------
1. 紧急：立即处理 1 个高危漏洞
2. 将 lodash 从 4.17.20 更新至 4.17.21 以修复 CVE-2021-23337
```

**JSON 输出：**
```json
{
  "timestamp": "2024-02-16T15:30:00.000Z",
  "project_path": "/example/sample-web-app",
  "dependencies": [
    {
      "name": "lodash",
      "version": "4.17.20",
      "ecosystem": "npm",
      "direct": true,
      "vulnerabilities": [
        {
          "id": "CVE-2021-23337",
          "summary": "Prototype pollution in lodash",
          "severity": "HIGH",
          "cvss_score": 7.2
        }
      ]
    }
  ],
  "recommendations": [
    "Update lodash from 4.17.20 to 4.17.21 to fix CVE-2021-23337"
  ]
}
```

### 许可证检查器 (`license_checker.py`)

许可证检查器分析依赖项许可证的合规性并检测潜在冲突。

#### 命令行选项

```bash
python license_checker.py [PROJECT_PATH] [OPTIONS]

必要参数:
  PROJECT_PATH          要分析的项目目录路径

可选参数:
  --inventory FILE      依赖项清单 JSON 文件的路径
  --format {text,json}  输出格式 (默认: text)  
  --output FILE         输出文件路径 (默认: stdout)
  --policy {permissive,strict}  许可证政策严格程度 (默认: permissive)
  --warn-conflicts      显示潜在冲突的警告

示例:
  python license_checker.py /app
  python license_checker.py . --format json --output compliance.json
  python license_checker.py /app --inventory deps.json --policy strict
```

#### 许可证分类

该工具将许可证分为以下风险类别：

- **宽松型 (低风险)**：MIT, Apache-2.0, BSD, ISC
- **弱 Copyleft (中风险)**：LGPL, MPL
- **强 Copyleft (高风险)**：GPL, AGPL
- **专有 (高风险)**：商业许可证
- **未知 (极高风险)**：无法识别的许可证

#### 兼容性矩阵

该工具包含一个全面的兼容性矩阵，用于检查：
- 项目许可证 vs. 依赖项许可证
- GPL 污染检测
- 商业使用限制
- 分发要求

### 升级规划器 (`upgrade_planner.py`)

升级规划器分析依赖项清单并创建优先排序的升级计划。

#### 命令行选项

```bash
python upgrade_planner.py [INVENTORY_FILE] [OPTIONS]

必要参数:
  INVENTORY_FILE        依赖项清单 JSON 文件的路径

可选参数:
  --timeline DAYS       升级计划的时间线（天） (默认: 90)
  --format {text,json}  输出格式 (默认: text)
  --output FILE         输出文件路径 (默认: stdout)
  --risk-threshold {safe,low,medium,high,critical}  最大风险等级 (默认: high)
  --security-only       仅规划包含安全修复的升级

示例:
  python upgrade_planner.py deps.json
  python upgrade_planner.py inventory.json --timeline 60 --format json
  python upgrade_planner.py deps.json --security-only --risk-threshold medium
```

#### 风险评估

升级按风险等级分类：

- **安全 (Safe)**：没有破坏性变更的补丁更新
- **低 (Low)**：具有向后兼容性的次要版本更新
- **中 (Medium)**：包含潜在 API 变更的更新
- **高 (High)**：具有破坏性变更的主要版本更新
- **关键 (Critical)**：影响核心功能的更新

#### 分阶段规划

该工具创建三阶段升级计划：

1. **第一阶段 (占时间线的 30%)**：安全修复和安全更新
2. **第二阶段 (占时间线的 40%)**：常规维护更新
3. **第三阶段 (占时间线的 30%)**：需要仔细规划的主要版本更新

## 集成示例

### CI/CD 流水线集成

#### GitHub Actions 示例

```yaml
name: Dependency Audit
on: [push, pull_request, schedule]

jobs:
  audit:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      
      - name: Setup Python
        uses: actions/setup-python@v4
        with:
          python-version: '3.9'
      
      - name: Run Vulnerability Scan
        run: |
          python scripts/dep_scanner.py . --format json --output scan.json
          python scripts/dep_scanner.py . --fail-on-high
      
      - name: Check License Compliance
        run: |
          python scripts/license_checker.py . --inventory scan.json --policy strict
      
      - name: Generate Upgrade Plan
        run: |
          python scripts/upgrade_planner.py scan.json --output upgrade-plan.txt
      
      - name: Upload Reports
        uses: actions/upload-artifact@v3
        with:
          name: dependency-reports
          path: |
            scan.json
            upgrade-plan.txt
```

#### Jenkins Pipeline 示例

```groovy
pipeline {
    agent any
    
    stages {
        stage('Dependency Audit') {
            steps {
                script {
                    // 漏洞扫描
                    sh 'python scripts/dep_scanner.py . --format json --output scan.json'
                    
                    // 许可证合规性
                    sh 'python scripts/license_checker.py . --inventory scan.json --format json --output compliance.json'
                    
                    // 升级规划
                    sh 'python scripts/upgrade_planner.py scan.json --format json --output upgrades.json'
                }
                
                // 归档报告
                archiveArtifacts artifacts: '*.json', fingerprint: true
                
                // 发现高危漏洞时令构建失败
                sh 'python scripts/dep_scanner.py . --fail-on-high'
            }
        }
    }
    
    post {
        always {
            // 发布报告
            publishHTML([
                allowMissing: false,
                alwaysLinkToLastBuild: true,
                keepAll: true,
                reportDir: '.',
                reportFiles: '*.json',
                reportName: 'Dependency Audit Report'
            ])
        }
    }
}
```

### 自动化依赖项更新

#### 每周安全更新脚本

```bash
#!/bin/bash
# weekly-security-updates.sh

set -e

echo "正在运行每周安全依赖项更新..."

# 扫描漏洞
python scripts/dep_scanner.py . --format json --output current-scan.json

# 生成仅限安全的升级计划
python scripts/upgrade_planner.py current-scan.json --security-only --output security-upgrades.txt

# 检查是否有可用的安全更新
if grep -q "URGENT" security-upgrades.txt; then
    echo "发现安全更新！正在创建自动化 PR..."
    
    # 创建分支
    git checkout -b "automated-security-updates-$(date +%Y%m%d)"
    
    # 应用更新 (以 npm 为例)
    npm audit fix --only=prod
    
    # 提交并推送
    git add .
    git commit -m "chore: automated security dependency updates"
    git push origin HEAD
    
    # 创建 PR (使用 GitHub CLI)
    gh pr create \
        --title "Automated Security Updates" \
        --body-file security-upgrades.txt \
        --label "security,dependencies,automated"
else
    echo "未发现关键安全更新。"
fi
```

## 示例文件

`assets/` 目录包含用于测试的示例依赖项文件：

- `sample_package.json`：具有各种依赖项的 Node.js 项目
- `sample_requirements.txt`：Python 项目依赖项
- `sample_go.mod`：Go 模块依赖项

`expected_outputs/` 目录包含显示预期格式和内容的示例报告。

## 进阶用法

### 自定义漏洞数据库

你可以通过修改 `dep_scanner.py` 中的 `_load_vulnerability_database()` 方法来扩展内置漏洞数据库：

```python
def _load_vulnerability_database(self):
    """从多个来源加载漏洞数据库。"""
    db = self._load_builtin_database()
    
    # 加载自定义漏洞
    custom_db_path = os.environ.get('CUSTOM_VULN_DB')
    if custom_db_path and os.path.exists(custom_db_path):
        with open(custom_db_path, 'r') as f:
            custom_vulns = json.load(f)
            db.update(custom_vulns)
    
    return db
```

### 自定义许可证政策

通过修改许可证数据库来创建自定义许可证政策：

```python
# 添加自定义许可证
custom_license = LicenseInfo(
    name='Custom Internal License',
    spdx_id='CUSTOM-1.0',
    license_type=LicenseType.PROPRIETARY,
    risk_level=RiskLevel.HIGH,
    description='Internal company license',
    restrictions=['Internal use only'],
    obligations=['Attribution required']
)
```

### 多项目分析

要分析多个项目，可以创建一个封装脚本：

```python
#!/usr/bin/env python3
import os
import json
import subprocess
from pathlib import Path

projects = ['/path/to/project1', '/path/to/project2', '/path/to/project3']
results = {}

for project in projects:
    project_name = Path(project).name
    
    # 运行漏洞扫描
    scan_result = subprocess.run([
        'python', 'scripts/dep_scanner.py', 
        project, '--format', 'json'
    ], capture_output=True, text=True)
    
    if scan_result.returncode == 0:
        results[project_name] = json.loads(scan_result.stdout)

# 生成合并报告
with open('consolidated-report.json', 'w') as f:
    json.dump(results, f, indent=2)
```

## 故障排除

### 常见问题

1. **权限错误**
   ```bash
   chmod +x scripts/*.py
   ```

2. **Python 版本兼容性**
   - 需要 Python 3.7 或更高版本
   - 仅使用标准库模块

3. **大型项目**
   - 使用 `--quick-scan` 进行更快的分析
   - 考虑排除庞大的 node_modules 目录

4. **误报**
   - 手动审查漏洞匹配结果
   - 考虑改进版本范围解析

### 调试模式

通过设置环境变量启用调试日志：

```bash
export DEPENDENCY_AUDIT_DEBUG=1
python scripts/dep_scanner.py /your/project
```

## 贡献

1. **添加新的包管理器**：扩展 `supported_files` 字典并添加相应的解析器
2. **漏洞数据库**：向内置数据库添加新的 CVE 条目
3. **许可证支持**：向许可证数据库添加新的许可证类型
4. **风险评估**：改进风险评分算法

## 参考资料

- [SKILL.md](SKILL.md)：全面的技能文档
- [references/](references/)：最佳实践和兼容性指南
- [assets/](assets/)：用于测试的示例依赖项文件
- [expected_outputs/](expected_outputs/)：示例报告和输出

## 许可证

本技能依据 MIT 许可证授权。详见项目许可证文件。

---

**注意**：此工具提供自动分析以辅助依赖项管理决策。对于关键应用，请务必审查建议并咨询安全与法律团队。
