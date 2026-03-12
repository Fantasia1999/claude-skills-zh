# 技能测试器 (Skill Tester) - 质量保证元技能

这是一个 POWERFUL 级别的技能，为 claude-skills 生态系统中的技能提供全面的验证、测试和质量评分。

## 概览 (Overview)

技能测试器是一个元技能，通过以下方式确保仓库中所有技能的质量和一致性：

- **结构验证 (Structure Validation)** - 验证目录结构、文件是否存在以及文档标准
- **脚本测试 (Script Testing)** - 测试 Python 脚本的语法、功能和合规性
- **质量评分 (Quality Scoring)** - 提供涵盖多个维度的全面质量评估

## 快速开始

### 验证技能
```bash
# 基础验证
python scripts/skill_validator.py engineering/my-skill

# 针对特定级别进行验证
python scripts/skill_validator.py engineering/my-skill --tier POWERFUL --json
```

### 测试脚本
```bash
# 测试技能中的所有脚本
python scripts/script_tester.py engineering/my-skill

# 使用自定义超时时间进行测试
python scripts/script_tester.py engineering/my-skill --timeout 60 --json
```

### 质量评分
```bash
# 获取质量评估
python scripts/quality_scorer.py engineering/my-skill

# 带有改进建议的详细评分
python scripts/quality_scorer.py engineering/my-skill --detailed --json
```

## 组件 (Components)

### 脚本
- **skill_validator.py** (700+ 行代码) - 验证技能结构和合规性
- **script_tester.py** (800+ 行代码) - 测试脚本功能和质量
- **quality_scorer.py** (1100+ 行代码) - 多维度质量评估

### 参考文档
- **skill-structure-specification.md** - 完整的结构要求
- **tier-requirements-matrix.md** - 特定级别的质量标准
- **quality-scoring-rubric.md** - 详细的评分方法论

### 示例资产
- **sample-skill/** - 用于测试测试器本身的完整示例技能

## 特性 (Features)

### 验证能力
- SKILL.md 格式和内容验证
- 目录结构合规性检查
- Python 脚本语法和导入验证
- Argparse 实现验证
- 特定级别的要求强制执行

### 测试框架
- 使用 AST 解析进行语法验证
- 外部依赖的导入分析
- 带有超时保护的运行时执行测试
- 帮助 (help) 功能验证
- 示例数据处理验证
- 输出格式合规性检查

### 质量评估
- 文档质量评分 (25%)
- 代码质量评估 (25%)
- 完整性评估 (25%)
- 易用性分析 (25%)
- 字母等级分配 (A+ 到 F)
- 级别推荐生成
- 改进路线图创建

## CI/CD 集成

### GitHub Actions 示例
```yaml
name: Skill Quality Gate
on:
  pull_request:
    paths: ['engineering/**']
    
jobs:
  validate-skills:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      - name: Setup Python
        uses: actions/setup-python@v4
        with:
          python-version: '3.11'
      - name: Validate Skills
        run: |
          for skill in $(git diff --name-only ${{ github.event.before }} | grep -E '^engineering/[^/]+/' | cut -d'/' -f1-2 | sort -u); do
            python engineering/skill-tester/scripts/skill_validator.py $skill --json
            python engineering/skill-tester/scripts/script_tester.py $skill
            python engineering/skill-tester/scripts/quality_scorer.py $skill --minimum-score 75
          done
```

### Pre-commit 钩子
```bash
#!/bin/bash
# .git/hooks/pre-commit
python engineering/skill-tester/scripts/skill_validator.py engineering/my-skill --tier STANDARD
if [ $? -ne 0 ]; then
    echo "Skill validation failed. Commit blocked."
    exit 1
fi
```

## 质量标准

### 所有脚本
- **零外部依赖** - 仅限 Python 标准库
- **全面的错误处理** - 有意义的错误消息和恢复机制
- **双输出支持** - 同时支持 JSON 和人类可读格式
- **完善的文档** - 全面的 docstrings 和注释
- **CLI 最佳实践** - 带有帮助文本的完整 argparse 实现

### 验证准确性
- **结构检查** - 100% 准确的目录和文件验证
- **内容分析** - 对 SKILL.md 和文档的深度解析
- **代码分析** - 基于 AST 的 Python 代码验证
- **合规性评分** - 客观、可重复的质量评估

## 自我测试 (Self-Testing)

skill-tester 可以验证自身：

```bash
# 验证 skill-tester 结构
python scripts/skill_validator.py . --tier POWERFUL

# 测试 skill-tester 脚本
python scripts/script_tester.py .

# 为 skill-tester 质量评分
python scripts/quality_scorer.py . --detailed
```

## 高级用法

### 批量验证
```bash
# 验证仓库中的所有技能
find engineering/ -maxdepth 1 -type d | while read skill; do
  echo "Validating $skill..."
  python engineering/skill-tester/scripts/skill_validator.py "$skill"
done
```

### 质量监控
```bash
# 为所有技能生成质量报告
python engineering/skill-tester/scripts/quality_scorer.py engineering/ \
  --batch --json > quality_report.json
```

### 自定义评分阈值
```bash
# 强制执行最低质量评分
python scripts/quality_scorer.py engineering/my-skill --minimum-score 80
# 退出代码 0 = 通过, 1 = 失败, 2 = 需要改进
```

## 错误处理 (Error Handling)

所有脚本都提供全面的错误处理：
- **文件系统错误** - 文件缺失、权限问题、无效路径
- **内容错误** - 格式错误的 YAML、无效的 JSON、编码问题
- **执行错误** - 脚本超时、运行时失败、导入错误
- **验证错误** - 标准违规、合规性失败

## 输出格式 (Output Formats)

### 人类可读格式
```
=== SKILL VALIDATION REPORT ===
Skill: engineering/my-skill
Overall Score: 85.2/100 (B+)
Tier Recommendation: STANDARD

STRUCTURE VALIDATION:
  ✓ PASS: SKILL.md found
  ✓ PASS: README.md found
  ✓ PASS: scripts/ directory found

SUGGESTIONS:
  • Add references/ directory
  • Improve error handling in main.py
```

### JSON 格式
```json
{
  "skill_path": "engineering/my-skill",
  "overall_score": 85.2,
  "letter_grade": "B+",
  "tier_recommendation": "STANDARD",
  "dimensions": {
    "Documentation": {"score": 88.5, "weight": 0.25},
    "Code Quality": {"score": 82.0, "weight": 0.25},
    "Completeness": {"score": 85.5, "weight": 0.25},
    "Usability": {"score": 84.8, "weight": 0.25}
  }
}
```

## 需求 (Requirements)

- **Python 3.7+** - 无需外部依赖
- **文件系统访问** - 对技能目录的读取权限
- **执行权限** - 运行 Python 脚本进行测试的能力

## 贡献 (Contributing)

有关详细文档和贡献指南，请参阅 [SKILL.md](SKILL.md)。

skill-tester 本身作为 POWERFUL 级别质量标准的参考实现。
