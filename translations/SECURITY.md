# 安全政策

## 支持的版本

我们为以下版本发布更新和安全修复：

| 版本  | 支持情况           |
| ----- | ------------------ |
| 1.x.x | :white_check_mark: |
| < 1.0 | :x:                |

目前所有技能均处于版本 1.0.0 并获得积极支持。

## 报告漏洞

我们非常重视安全性。如果您在此仓库中发现安全漏洞，请遵循以下步骤：

### 1. 请勿公开提交 Issue

请**不要**为安全漏洞创建公开的 GitHub issue。这有助于在我们制定修复方案时保护用户。

### 2. 私下联系我们

通过以下方式报告安全漏洞：

**主要联系方式：**
- **网站：** [alirezarezvani.com](https://alirezarezvani.com)（使用联系表单）
- **Medium：** [@alirezarezvani](https://medium.com/@alirezarezvani)（私信）

**应包含的信息：**
- 漏洞类型
- 漏洞的完整详情
- 复现步骤
- 潜在影响
- 建议的修复方案（如果您有的话）
- 您的联系方式

### 3. 响应时间表

我们旨在根据以下时间表响应安全报告：

- **初步响应：** 48 小时内
- **漏洞评估：** 1 周内
- **修复开发：** 基于严重程度（见下文）
- **公开披露：** 修复程序部署后

### 严重级别

**紧急 (24-48 小时)：**
- 远程代码执行
- 未经授权访问敏感数据
- 权限提升

**高 (1 周)：**
- 数据泄露
- 身份验证绕过
- 重大的安全弱点

**中 (2 周)：**
- 跨站脚本攻击 (XSS)
- 信息泄露
- 安全配置错误

**低 (1 个月)：**
- 轻微的信息泄露
- 违反最佳实践
- 非关键性的安全性改进

---

## 用户安全最佳实践

### 使用技能时

**1. 执行前审查 Python 脚本**

运行脚本前，请务必审查脚本的行为：
```bash
# 先阅读脚本
cat scripts/tool.py

# 检查以下内容：
# - 外部网络调用
# - 文件系统修改
# - 环境变量访问
# - 可疑的导入
```

**2. 在沙箱环境中运行脚本**

对于不受信任或新的脚本：
```bash
# 使用虚拟环境
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt

# 或者使用 Docker
docker run -it --rm -v $(pwd):/work python:3.11 python /work/scripts/tool.py
```

**3. 验证 SKILL.md 内容**

检查 SKILL.md 是否：
- 不请求敏感信息
- 具有清晰、文档化的工作流程
- 遵循 Anthropic 的规范
- 具有有效的 YAML frontmatter

**4. 使用 allowed-tools 限制**

如果技能的 frontmatter 中包含 `allowed-tools`，则该技能仅限于使用这些工具：
```yaml
---
allowed-tools: Read, Grep, Glob
---
```
这提供了一个额外的安全层。

---

## 技能开发中的安全性

### 安全编码实践

**对于 Python 脚本：**

**应当：**
- ✅ 验证所有输入
- ✅ 使用参数化查询（如果使用数据库）
- ✅ 优雅地处理错误
- ✅ 将文件系统访问限制在必要的目录内
- ✅ 使用类型提示以提高安全性
- ✅ 对用户输入进行消毒（Sanitize）

**不应当：**
- ❌ 对用户输入使用 eval() 或 exec()
- ❌ 使用未经消毒的输入执行 shell 命令
- ❌ 在代码中存储凭据
- ❌ 发起未经检查的网络请求
- ❌ 访问敏感系统文件
- ❌ 使用具有已知漏洞的已弃用库

**示例 - 安全输入处理：**
```python
import os
import re

def safe_read_file(filename: str) -> str:
    """通过验证安全地读取文件。"""
    # 验证文件名
    if not re.match(r'^[a-zA-Z0-9._-]+$', filename):
        raise ValueError("Invalid filename")

    # 防止目录遍历
    if '..' in filename or filename.startswith('/'):
        raise ValueError("Invalid file path")

    # 从安全目录读取
    safe_dir = os.path.join(os.getcwd(), 'data')
    full_path = os.path.join(safe_dir, filename)

    # 验证路径是否在安全目录内
    if not full_path.startswith(safe_dir):
        raise ValueError("Path outside safe directory")

    with open(full_path, 'r') as f:
        return f.read()
```

### 依赖管理

**保持最小依赖：**
- 优先使用 Python 标准库
- 记录所有外部依赖项
- 固定依赖版本
- 定期更新以获取安全补丁

**检查依赖项：**
```bash
# 审计 Python 依赖项
pip install safety
safety check

# 或者使用 pip-audit
pip install pip-audit
pip-audit
```

---

## 漏洞披露流程

### 对于维护者

当报告漏洞时：

1. **确认收悉** (48 小时)
   - 确认我们已收到报告
   - 提供预期的后续时间表

2. **评估严重程度** (1 周)
   - 评估影响和范围
   - 确定优先级
   - 分配严重级别评分

3. **开发修复程序** (基于严重程度)
   - 在私有分支中创建补丁
   - 进行彻底测试
   - 准备安全公告

4. **部署修复程序**
   - 合并到 main 分支
   - 标记新版本
   - 发布 GitHub 安全公告

5. **公开披露**
   - 在 CHANGELOG 中宣布
   - 感谢报告者（如果愿意）
   - 提供缓解指南

---

## 安全特性

### 当前的安全措施

**仓库：**
- 所有技能开源（透明审查）
- MIT 许可证（明确的使用条款）
- 未提交任何密钥或凭据
- 为敏感文件设置了干净的 .gitignore

**Python 脚本：**
- 优先使用标准库（最小攻击面）
- 核心工具中无网络调用
- 限制文件系统访问
- 已实施输入验证

**文档：**
- 清晰的使用说明
- 记录了安全注意事项
- 包含最佳实践
- 提供安全示例

### 计划中的安全增强功能

**v1.1.0:**
- 自动依赖项扫描
- GitHub Dependabot 集成
- 启用安全公告
- CI/CD 中的漏洞扫描

---

## 负责任的披露

我们感谢满足以下条件的安全研究人员：
- 以负责任的方式报告漏洞
- 在公开披露前给我们留出修复时间
- 提供详细的复现步骤
- 提出潜在的修复方案

### 致谢

负责任披露的安全研究人员将获得：
- 在 CHANGELOG 中署名（如果愿意）
- 在安全公告中被提及
- 在 README 中被认可（可选）
- 在社交媒体上公开感谢（经许可）

---

## 联系方式

对于安全相关的咨询：

- **网站：** [alirezarezvani.com](https://alirezarezvani.com)
- **博客：** [medium.com/@alirezarezvani](https://medium.com/@alirezarezvani)
- **GitHub Issues：** 仅用于非安全 Bug

**请勿通过公开渠道报告安全漏洞。**

---

## 其他资源

- [OWASP Top 10](https://owasp.org/www-project-top-ten/)
- [Python 安全最佳实践](https://python.readthedocs.io/en/stable/library/security_warnings.html)
- [GitHub 安全公告](https://docs.github.com/en/code-security/security-advisories)

---

感谢您帮助维护 Claude Skills 库及其用户的安全！
