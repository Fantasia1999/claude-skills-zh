---
name: tdd
description: 生成测试、分析覆盖率并运行 TDD 工作流。用法：/tdd <generate|coverage|validate> [选项]
---

# /tdd

使用 TDD Guide 技能生成测试、分析覆盖率并验证测试质量。

## 用法

```
/tdd generate <file-or-dir>     为源文件生成测试
/tdd coverage <test-dir>        分析测试覆盖率和差距
/tdd validate <test-file>       验证测试质量（断言、边缘案例）
```

## 示例

```
/tdd generate src/auth/login.ts
/tdd coverage tests/ --threshold 80
/tdd validate tests/auth.test.ts
```

## 脚本
- `engineering-team/tdd-guide/scripts/test_generator.py` — 测试用例生成（库模块）
- `engineering-team/tdd-guide/scripts/coverage_analyzer.py` — 覆盖率分析（库模块）
- `engineering-team/tdd-guide/scripts/tdd_workflow.py` — TDD 工作流编排（库模块）
- `engineering-team/tdd-guide/scripts/fixture_generator.py` — 测试固件生成（库模块）
- `engineering-team/tdd-guide/scripts/metrics_calculator.py` — TDD 指标计算（库模块）

> **注意：** 这些脚本是库模块，没有 CLI 入口点。请在 Python 中导入它们，或通过 SKILL.md 工作流指南使用。

## 技能参考
→ `engineering-team/tdd-guide/SKILL.md`
