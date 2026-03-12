# TDD 指南 - 测试驱动开发技能

**版本**: 1.0.0
**最后更新**: 2025年11月5日
**作者**: Claude Skills Factory

一个为 Claude Code 提供的全面测试驱动开发技能，支持多语言和测试框架，提供智能测试生成、覆盖率分析、框架集成以及 TDD 工作流指导。

## 目录

- [概述](#overview)
- [功能特性](#features)
- [安装](#installation)
- [快速上手](#quick-start)
- [Python 模块](#python-modules)
- [使用示例](#usage-examples)
- [配置](#configuration)
- [支持的框架](#supported-frameworks)
- [输出格式](#output-formats)
- [最佳实践](#best-practices)
- [故障排除](#troubleshooting)
- [贡献](#contributing)
- [许可证](#license)

## 概述

TDD 指南技能通过提供以下功能，改变了工程团队实施测试驱动开发的方式：

- **智能测试生成**：将需求转换为可执行的测试用例
- **覆盖率分析**：解析 LCOV、JSON、XML 报告并识别覆盖缺口
- **多框架支持**：Jest、Pytest、JUnit、Vitest 等
- **TDD 工作流指导**：分步进行红-绿-重构（red-green-refactor）指导
- **质量指标**：全面的测试和代码质量分析
- **上下文感知输出**：针对桌面端、CLI 或 API 使用进行了优化

## 功能特性

### 测试生成（3 项能力）
1. **从需求生成测试用例** - 用户故事 → 测试用例
2. **创建测试桩（Stubs）** - 带有框架模式的标准脚手架
3. **生成测试固件（Fixtures）** - 真实的测试数据和边界值

### TDD 工作流（3 项能力）
1. **红-绿-重构指导** - 阶段性的验证指导
2. **建议缺失的场景** - 识别未测试的边缘情况
3. **评审测试质量** - 隔离性、断言、命名分析

### 覆盖率与指标（6 个类别）
1. **测试覆盖率** - 带有缺口分析的行/分支/函数覆盖率
2. **代码复杂度** - 圈复杂度/认知复杂度分析
3. **测试质量** - 断言、隔离性、命名的评分
4. **测试数据** - 边界值、边缘情况
5. **测试执行** - 耗时、慢测试、不稳定性分析
6. **缺失的测试** - 未覆盖的路径和错误处理程序

### 框架集成（4 项能力）
1. **多框架适配器** - Jest, Pytest, JUnit, Vitest, Mocha
2. **生成样板代码** - 正确的导入和测试结构
3. **配置运行器** - 设置和覆盖率配置
4. **框架检测** - 自动识别测试框架

## 安装

### Claude Code (桌面端)

1. **下载技能文件夹**：
   ```bash
   # 选项 A：从仓库克隆
   git clone https://github.com/your-org/tdd-guide-skill.git

   # 选项 B：下载并解压 ZIP 文件
   ```

2. **安装到 Claude 技能目录**：
   ```bash
   # 项目级（推荐用于团队项目）
   cp -r tdd-guide /path/to/your/project/.claude/skills/

   # 用户级（对所有项目可用）
   cp -r tdd-guide ~/.claude/skills/
   ```

3. **验证安装**：
   ```bash
   ls ~/.claude/skills/tdd-guide/
   # 应显示：SKILL.md, *.py 文件, 示例文件
   ```

### Claude Apps (浏览器)

1. 使用 `skill-creator` 技能导入 ZIP 文件
2. 或通过技能界面手动上传文件

### Claude API

```python
# 通过 API 上传技能
import anthropic

client = anthropic.Anthropic(api_key="your-api-key")

# 创建包含文件的技能
skill = client.skills.create(
    name="tdd-guide",
    files=["tdd-guide/SKILL.md", "tdd-guide/*.py"]
)
```

## 快速上手

### 1. 根据需求生成测试

```
@tdd-guide

为密码验证函数生成测试：
- 最少 8 个字符
- 至少包含 1 个大写字母、1 个小写字母、1 个数字、1 个特殊字符

语言：TypeScript
框架：Jest
```

### 2. 分析覆盖率

```
@tdd-guide

分析以下路径的覆盖率：coverage/lcov.info
目标：80% 覆盖率
优先提供改进建议
```

### 3. TDD 工作流

```
@tdd-guide

指导我使用 TDD 实现用户身份验证。

需求：邮箱/密码登录，会话管理
框架：Pytest
```

## Python 模块

该技能包含 **8 个 Python 模块**，按功能组织：

### 核心模块 (7 个文件)

1. **test_generator.py** (450 行)
   - 从需求生成测试用例
   - 创建具有正确结构的测试桩
   - 基于代码分析建议缺失的场景
   - 支持多种测试类型（单元测试、集成测试、e2e）

2. **coverage_analyzer.py** (380 行)
   - 解析 LCOV、JSON、XML 覆盖率报告
   - 计算行/分支/函数覆盖率
   - 识别覆盖缺口并进行优先级排序
   - 生成可操作的建议

3. **metrics_calculator.py** (420 行)
   - 圈复杂度和认知复杂度分析
   - 测试质量评分（隔离性、断言、命名）
   - 测试异味（test smell）检测
   - 执行指标分析

4. **framework_adapter.py** (480 行)
   - 多框架适配器 (Jest, Pytest, JUnit, Vitest, Mocha)
   - 生成特定框架的导入和结构
   - 断言语法转换
   - Setup/teardown 钩子生成

5. **tdd_workflow.py** (380 行)
   - 红-绿-重构阶段指导
   - 阶段验证与推进
   - 重构建议
   - 工作流状态管理

6. **fixture_generator.py** (340 行)
   - 边界值生成
   - 边缘情况场景创建
   - 从 Schema 生成 Mock 数据
   - 固件文件导出 (JSON, YAML, Python)

7. **format_detector.py** (280 行)
   - 自动语言检测
   - 测试框架识别
   - 覆盖率格式检测
   - 项目结构分析

### 工具模块 (1 个文件)

8. **output_formatter.py** (260 行)
   - 上下文感知格式化（桌面端、CLI、API）
   - 渐进式披露
   - Token 高效型报告
   - 摘要视图与详细视图

### 总代码行数
- **Python**: 约 3,400 行
- **文档**: 约 1,200 行
- **示例**: 约 200 行
- **总计**: 约 4,400 行

## 使用示例

### 示例 1：从用户故事生成测试

**输入**：
```
@tdd-guide

用户故事：作为一名用户，我想将商品添加到购物车

验收标准：
- 添加带有数量的单个商品
- 如果商品已存在，更新数量
- 验证数量为正数
- 返回更新后的购物车总额

语言：Python
框架：Pytest
```

**输出**：
```python
import pytest
from shopping_cart import ShoppingCart

class TestShoppingCart:
    """购物车功能的测试套件。"""

    def test_add_single_item_successfully(self):
        """应该成功添加带有数量的单个商品。"""
        cart = ShoppingCart()
        cart.add_item('apple', quantity=3, price=1.50)

        assert len(cart.items) == 1
        assert cart.items['apple']['quantity'] == 3
        assert cart.get_total() == 4.50

    def test_update_quantity_for_existing_item(self):
        """如果商品已存在，应该更新数量。"""
        cart = ShoppingCart()
        cart.add_item('apple', quantity=3, price=1.50)
        cart.add_item('apple', quantity=2, price=1.50)

        assert cart.items['apple']['quantity'] == 5
        assert cart.get_total() == 7.50

    def test_reject_negative_quantity(self):
        """应该验证数量为正数。"""
        cart = ShoppingCart()

        with pytest.raises(ValueError, match="Quantity must be positive"):
            cart.add_item('apple', quantity=-1, price=1.50)
```

### 示例 2：带有建议的覆盖率分析

**输入**：
```
@tdd-guide

分析覆盖率：

[覆盖率报告数据]
SF:src/auth/login.ts
DA:1,5
DA:2,5
DA:3,3
DA:4,0
DA:5,0
...

目标：80% 覆盖率
```

**输出**：
```markdown
## 覆盖率摘要

- 行覆盖率: 65.0%
- 分支覆盖率: 58.3%
- 函数覆盖率: 75.0%

⚠️ **65.0%** 覆盖率 (黄色) - 低于 80% 的阈值

## 改进建议

### 🔴 紧急 (P0)

1. **未覆盖错误处理路径**
   - 行动：为身份验证失败场景添加测试
   - 文件：`src/auth/login.ts`
   - 行号：45-52, 67-70

2. **验证逻辑中的分支覆盖缺口**
   - 行动：测试输入验证中的所有条件分支
   - 文件：`src/auth/login.ts`
   - 行号：23-28

### 🟡 重要 (P1)

1. **缺失边缘情况**
   - 行动：为密码长度添加边界测试（7, 8, 9 个字符）
   - 影响：中等
```

### 示例 3：TDD 红-绿-重构指导

**输入**：
```
@tdd-guide

指导邮箱验证的 TDD 过程。

需求：邮箱必须包含 @ 和有效的域名

阶段：红 (RED，编写失败的测试)
```

**输出**：
```markdown
## TDD 阶段：红 (RED)

### 目标
编写一个失败的测试，描述期望的邮箱验证行为

### 步骤
1. ✅ 阅读需求：邮箱必须包含 @ 和有效的域名
2. ✅ 思考预期行为
3. ⏳ 编写验证该行为的测试
4. ⏳ 运行测试并确保其失败
5. ⏳ 验证失败原因是正确的（不是语法错误）

### 测试模板 (Jest)

```typescript
describe('EmailValidator', () => {
  it('should accept valid email format', () => {
    // 安排 (Arrange)
    const validator = new EmailValidator();

    // 执行 (Act)
    const result = validator.validate('user@example.com');

    // 断言 (Assert)
    expect(result).toBe(true);
  });

  it('should reject email without @ symbol', () => {
    const validator = new EmailValidator();
    const result = validator.validate('userexample.com');
    expect(result).toBe(false);
  });
});
```

### 下一步
1. 运行测试（它应该会失败）
2. 验证失败信息："EmailValidator is not defined" 或类似错误
3. 分享测试结果以进入绿 (GREEN) 阶段
```

### 示例 4：测试质量评审

**输入**：
```
@tdd-guide

评审测试质量：

def test_user_login():
    result = login("admin", "password123")
    assert result
    assert result["status"] == "success"
    assert result["token"]
    assert result["user"]["id"] > 0
    assert result["user"]["role"] == "admin"
```

**输出**：
```markdown
## 测试质量分析

**综合评分**: 62/100

### 检测到的问题

1. **断言轮盘赌 (Assertion Roulette)** (高严重性)
   - 单个测试中有 5 个断言
   - **修复**: 拆分为多个关注点明确的测试

2. **测试隔离性差** (中严重性)
   - 测试依赖于数据库状态（需存在 "admin" 用户）
   - **修复**: 使用 fixtures 或 mocks 提供用户数据

3. **弱断言** (中严重性)
   - `assert result["token"]` 仅检查真值（可能是任何字符串）
   - **修复**: `assert len(result["token"]) > 20` 或使用正则表达式

4. **缺少命名上下文** (低严重性)
   - 测试名称未描述正在测试的内容
   - **修复**: `test_successful_login_returns_valid_token_and_user_data`

### 推荐的重构

```python
@pytest.fixture
def admin_user():
    return {"username": "admin", "password": "password123"}

def test_successful_login_returns_success_status(admin_user):
    """测试有效的凭据是否返回成功状态。"""
    result = login(admin_user["username"], admin_user["password"])
    assert result["status"] == "success"

def test_successful_login_returns_valid_jwt_token(admin_user):
    """测试成功的登录是否返回 JWT 令牌。"""
    result = login(admin_user["username"], admin_user["password"])
    assert len(result["token"]) > 20
    assert result["token"].count('.') == 2  # JWT 格式

def test_successful_login_returns_user_data(admin_user):
    """测试成功的登录是否包含用户信息。"""
    result = login(admin_user["username"], admin_user["password"])
    assert result["user"]["id"] > 0
    assert result["user"]["role"] == "admin"
```

### 质量提升
- 隔离性得分: 55 → 90 (使用 fixtures)
- 命名质量: 40 → 85 (描述性名称)
- 测试专注度: 30 → 95 (每个测试一个断言)
```

## 配置

### 环境变量

```bash
# 设置首选测试框架
export TDD_DEFAULT_FRAMEWORK="jest"

# 设置覆盖率阈值
export TDD_COVERAGE_THRESHOLD=80

# 设置输出详细程度
export TDD_VERBOSE=true

# 设置输出格式
export TDD_OUTPUT_FORMAT="markdown"  # 或 "json", "terminal"
```

### 技能配置 (可选)

在项目根目录创建 `.tdd-guide.json`：

```json
{
  "framework": "jest",
  "language": "typescript",
  "coverage_threshold": 80,
  "test_directory": "tests/",
  "quality_rules": {
    "max_assertions_per_test": 3,
    "require_descriptive_names": true,
    "enforce_isolation": true
  },
  "output": {
    "format": "markdown",
    "verbose": false,
    "max_recommendations": 10
  }
}
```

## 支持的框架

### JavaScript/TypeScript
- **Jest** 29+ (推荐用于 React, Node.js)
- **Vitest** 0.34+ (推荐用于 Vite 项目)
- **Mocha** 10+ 与 Chai
- **Jasmine** 4+

### Python
- **Pytest** 7+ (推荐)
- **unittest** (Python 标准库)
- **nose2** 0.12+

### Java
- **JUnit 5** 5.9+ (推荐)
- **TestNG** 7+
- **Mockito** 5+ (打桩支持)

### 覆盖率工具
- **Istanbul/nyc** (JavaScript)
- **c8** (JavaScript, V8 原生)
- **coverage.py** (Python)
- **pytest-cov** (Python)
- **JaCoCo** (Java)
- **Cobertura** (多语言)

## 输出格式

### Markdown (Claude 桌面端)
- 带有标题、表格、代码块的富文本格式
- 视觉指示器 (✅, ⚠️, ❌)
- 渐进式披露（先显示摘要，根据需要显示详情）
- 代码示例的语法高亮

### 终端 (Claude Code CLI)
- 简洁的文本输出
- 清晰的章节分隔符
- 极简格式以保证可读性
- 快速扫描关键信息

### JSON (API/CI 集成)
- 用于自动化处理的结构化数据
- 机器可读的指标
- 适用于 CI/CD 流水线
- 易于与其他工具集成

## 最佳实践

### 测试生成
1. **从需求开始** - 清晰的规格说明能产生更好的测试
2. **先覆盖正常路径** - 然后添加错误处理和边缘情况
3. **一个测试只测试一个行为** - 专注的测试更易于维护
4. **使用描述性名称** - 测试即文档

### 覆盖率分析
1. **目标设定为 80% 以上覆盖率** - 在安全性和工作量之间取得平衡
2. **优先考虑关键路径** - 并非所有代码都需要 100% 覆盖
3. **分支覆盖率很重要** - 仅有行覆盖率是不够的
4. **追踪趋势** - 覆盖率应随时间不断提高

### TDD 工作流
1. **小步迭代** - 编写一个测试，使其通过，然后重构
2. **频繁运行测试** - 快速反馈循环至关重要
3. **经常提交** - 每个绿色阶段都是一个安全检查点
4. **自信地重构** - 测试是你的安全网

### 测试质量
1. **隔离测试** - 测试之间不共享状态
2. **快速执行** - 单元测试每个应 <100ms
3. **确定性** - 相同的输入始终产生相同的输出
4. **清晰的失败信息** - 良好的错误消息能节省调试时间

## 故障排除

### 常见问题

**问题**：生成的测试语法与我的框架不匹配
```
解决方案：显式指定框架
示例："使用 Pytest 生成测试" 或 "框架：Jest"
```

**问题**：无法识别覆盖率报告
```
解决方案：验证格式 (LCOV, JSON, XML)
尝试：粘贴原始覆盖率数据而非文件路径
检查：文件是否存在且可读
```

**问题**：建议太多，应接不暇
```
解决方案：要求按优先级输出
示例："仅显示 P0（紧急）建议"
限制："仅显示前 5 条建议"
```

**问题**：测试质量评分似乎不正确
```
检查：确保提供了完整的测试上下文（包括 setup/teardown）
验证：测试文件包含实际测试代码，而非仅有桩代码
上下文：质量取决于隔离性、断言和命名
```

**问题**：框架检测不正确
```
解决方案：显式指定框架
示例："使用 JUnit 5" 或 "框架：Vitest"
检查：确保代码中存在相关的导入语句
```

## 文件结构

```
tdd-guide/
├── SKILL.md                          # 技能定义 (YAML + 文档)
├── README.md                         # 本文件
├── HOW_TO_USE.md                     # 使用示例
│
├── test_generator.py                 # 测试生成核心
├── coverage_analyzer.py              # 覆盖率解析与分析
├── metrics_calculator.py              # 质量指标计算
├── framework_adapter.py              # 多框架支持
├── tdd_workflow.py                   # 红-绿-重构指导
├── fixture_generator.py              # 测试数据与固件生成
├── format_detector.py                # 自动格式检测
├── output_formatter.py               # 上下文感知输出
│
├── sample_input_typescript.json      # TypeScript 示例
├── sample_input_python.json          # Python 示例
├── sample_coverage_report.lcov       # LCOV 覆盖率示例
└── expected_output.json              # 预期输出结构
```

## 贡献

我们欢迎各种贡献！参与方式如下：

1. Fork 本仓库
2. 创建特性分支 (`git checkout -b feature/improvement`)
3. 进行更改
4. 为新功能添加测试
5. 运行验证：`python -m pytest tests/`
6. 提交更改 (`git commit -m "Add: 特性描述"`)
7. 推送到分支 (`git push origin feature/improvement`)
8. 开启一个 Pull Request

### 开发环境设置

```bash
# 克隆仓库
git clone https://github.com/your-org/tdd-guide-skill.git
cd tdd-guide-skill

# 安装开发依赖
pip install -r requirements-dev.txt

# 运行测试
pytest tests/ -v

# 运行 Linter
pylint *.py

# 运行类型检查
mypy *.py
```

## 版本历史

### v1.0.0 (2025年11月5日)
- 初始版本发布
- 支持 TypeScript, JavaScript, Python, Java
- 提供 Jest, Pytest, JUnit, Vitest 框架适配器
- 支持 LCOV, JSON, XML 覆盖率解析
- TDD 工作流指导（红-绿-重构）
- 测试质量指标与分析
- 上下文感知的输出格式化
- 全面的文档说明

## 许可证

MIT 许可证 - 详见 LICENSE 文件

## 支持

- **文档**: 查看 HOW_TO_USE.md 获取详细示例
- **问题**: 通过 GitHub issues 报告错误
- **疑问**: 在 Claude Code 社区论坛提问
- **更新**: 关注仓库以获取最新版本

## 致谢

基于 Claude Skills Factory 工具包构建，遵循测试驱动开发最佳实践，并参考了：
- Kent Beck 的《测试驱动开发：实例精解》
- Martin Fowler 的重构目录
- Gerard Meszaros 的《xUnit 测试模式》
- 《测试驱动的面向对象软件开发》(Growing Object-Oriented Software, Guided by Tests)

---

**准备好改进你的测试流程了吗？** 立即安装 TDD 指南技能并开始生成高质量测试吧！
