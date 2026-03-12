---
name: "tdd-guide"
description: "测试驱动开发（TDD）技能，用于编写单元测试、生成测试固件（fixtures）和模拟对象（mocks）、分析覆盖率缺口，并在 Jest、Pytest、JUnit、Vitest 和 Mocha 框架中指导红-绿-重构（red-green-refactor）工作流。当用户要求编写测试、提高测试覆盖率、练习 TDD、生成模拟或存根（stubs），或提到 Jest、pytest 或 JUnit 等测试框架时使用。处理从源代码生成测试、解析覆盖率报告（LCOV/JSON/XML）、质量评分，以及针对 TypeScript、JavaScript、Python 和 Java 项目的框架转换。"
triggers:
  - generate tests
  - analyze coverage
  - TDD workflow
  - red green refactor
  - Jest tests
  - Pytest tests
  - JUnit tests
  - coverage report
---

# TDD 指南

用于生成测试、分析覆盖率，并指导跨 Jest、Pytest、JUnit 和 Vitest 的红-绿-重构工作流的测试驱动开发技能。

---

## 工作流

### 从代码生成测试

1. 提供源代码（TypeScript、JavaScript、Python、Java）
2. 指定目标框架（Jest、Pytest、JUnit、Vitest）
3. 根据需求运行 `test_generator.py`
4. 审查生成的测试存根
5. **验证：** 测试通过编译并覆盖正常路径、错误情况和边缘情况

### 分析覆盖率缺口

1. 从测试运行器生成覆盖率报告（`npm test -- --coverage`）
2. 针对 LCOV/JSON/XML 报告运行 `coverage_analyzer.py`
3. 审查按优先级排序的缺口（P0/P1/P2）
4. 为未覆盖的路径生成缺失的测试
5. **验证：** 覆盖率达到目标阈值（通常为 80%+）

### TDD 新功能开发

1. 首先编写失败的测试（红色阶段 - RED）
2. 运行 `tdd_workflow.py --phase red` 进行验证
3. 实现最少代码以通过测试（绿色阶段 - GREEN）
4. 运行 `tdd_workflow.py --phase green` 进行验证
5. 在保持测试为绿色的前提下进行重构（重构阶段 - REFACTOR）
6. **验证：** 每个循环后所有测试均通过

---

## 示例

### 测试生成 — 输入 → 输出 (Pytest)

**输入源函数 (`math_utils.py`):**
```python
def divide(a: float, b: float) -> float:
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b
```

**命令：**
```bash
python scripts/test_generator.py --input math_utils.py --framework pytest
```

**生成的测试输出 (`test_math_utils.py`):**
```python
import pytest
from math_utils import divide

class TestDivide:
    def test_divide_positive_numbers(self):
        assert divide(10, 2) == 5.0

    def test_divide_negative_numerator(self):
        assert divide(-10, 2) == -5.0

    def test_divide_float_result(self):
        assert divide(1, 3) == pytest.approx(0.333, rel=1e-3)

    def test_divide_by_zero_raises_value_error(self):
        with pytest.raises(ValueError, match="Cannot divide by zero"):
            divide(10, 0)

    def test_divide_zero_numerator(self):
        assert divide(0, 5) == 0.0
```

---

### 覆盖率分析 — P0/P1/P2 示例输出

**命令：**
```bash
python scripts/coverage_analyzer.py --report lcov.info --threshold 80
```

**示例输出：**
```
Coverage Report — Overall: 63% (threshold: 80%)

P0 — 关键缺口（未覆盖的错误路径）：
  auth/login.py:42-58   handle_expired_token()       0% covered
  payments/process.py:91-110  handle_payment_failure()   0% covered

P1 — 高价值缺口（核心逻辑分支）：
  users/service.py:77   update_profile() — else branch  0% covered
  orders/cart.py:134    apply_discount() — zero-qty guard  0% covered

P2 — 低风险缺口（工具/辅助函数）：
  utils/formatting.py:12  format_currency()            0% covered

建议：优先为 P0 项目生成测试以达到 80% 阈值。
```

---

## 核心工具

| 工具 | 用途 | 用法 |
|------|---------|-------|
| `test_generator.py` | 从代码/需求生成测试用例 | `python scripts/test_generator.py --input source.py --framework pytest` |
| `coverage_analyzer.py` | 解析并分析覆盖率报告 | `python scripts/coverage_analyzer.py --report lcov.info --threshold 80` |
| `tdd_workflow.py` | 指导红-绿-重构循环 | `python scripts/tdd_workflow.py --phase red --test test_auth.py` |
| `fixture_generator.py` | 生成测试数据和模拟对象 | `python scripts/fixture_generator.py --entity User --count 5` |

其他脚本：`framework_adapter.py`（在框架之间转换）、`metrics_calculator.py`（质量指标）、`format_detector.py`（检测语言/框架）、`output_formatter.py`（CLI/桌面/CI 输出）。

---

## 输入要求

**用于测试生成：**
- 源代码（文件路径或粘贴的内容）
- 目标框架（Jest、Pytest、JUnit、Vitest）
- 覆盖范围（单元、集成、边缘情况）

**用于覆盖率分析：**
- 覆盖率报告文件（LCOV、JSON 或 XML 格式）
- 可选：用于提供上下文的源代码
- 可选：目标阈值百分比

**用于 TDD 工作流：**
- 功能需求或用户故事
- 当前阶段（RED、GREEN、REFACTOR）
- 测试代码和实现状态

---

## 局限性

| 范围 | 详情 |
|-------|---------|
| 专注于单元测试 | 集成测试和 E2E 测试需要不同的模式 |
| 静态分析 | 无法执行测试或测量运行时行为 |
| 语言支持 | 最适合 TypeScript、JavaScript、Python、Java |
| 报告格式 | 仅支持 LCOV、JSON、XML；其他格式需要转换 |
| 生成的测试 | 提供脚手架；复杂逻辑需要人工审查 |

**何时使用其他工具：**
- E2E 测试：Playwright、Cypress、Selenium
- 性能测试：k6、JMeter、Locust
- 安全测试：OWASP ZAP、Burp Suite
