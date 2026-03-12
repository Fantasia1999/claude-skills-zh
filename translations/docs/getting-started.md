---
title: 入门指南
description: "如何为 Claude Code、OpenAI Codex、Gemini CLI 和 OpenClaw 安装和使用 Claude Code 技能与插件。"
---

# 入门指南

## 安装

选择你的平台并按照步骤操作：

=== "Claude Code"

    <ol class="install-steps">
      <li>
        <strong>添加市场</strong>
        <pre><code>/plugin marketplace add alirezarezvani/claude-skills</code></pre>
      </li>
      <li>
        <strong>安装所需的技能</strong>
        <pre><code>/plugin install engineering-skills@claude-code-skills</code></pre>
      </li>
      <li>
        <strong>立即使用</strong> —— 技能将激活为 slash command 或上下文专业知识。
      </li>
    </ol>

=== "OpenAI Codex"

    ```bash
    npx agent-skills-cli add alirezarezvani/claude-skills --agent codex
    ```

    或者手动克隆并安装：

    ```bash
    git clone https://github.com/alirezarezvani/claude-skills.git
    ./scripts/codex-install.sh
    ```

=== "Gemini CLI"

    ```bash
    git clone https://github.com/alirezarezvani/claude-skills.git
    ./scripts/gemini-install.sh
    ```

    或者使用同步脚本生成技能索引：

    ```bash
    python3 scripts/sync-gemini-skills.py
    ```

=== "OpenClaw"

    ```bash
    bash <(curl -s https://raw.githubusercontent.com/alirezarezvani/claude-skills/main/scripts/openclaw-install.sh)
    ```

=== "Manual"

    ```bash
    git clone https://github.com/alirezarezvani/claude-skills.git
    # 将任何技能文件夹复制到 ~/.claude/skills/
    ```

<hr class="section-divider">

## 可用捆绑包

| 捆绑包 | 安装命令 | 技能数量 |
|--------|----------------|--------|
| **工程核心 (Engineering Core)** | `/plugin install engineering-skills@claude-code-skills` | 23 |
| **工程增强 (Engineering POWERFUL)** | `/plugin install engineering-advanced-skills@claude-code-skills` | 25 |
| **产品 (Product)** | `/plugin install product-skills@claude-code-skills` | 8 |
| **营销 (Marketing)** | `/plugin install marketing-skills@claude-code-skills` | 42 |
| **合规与质量 (Regulatory & Quality)** | `/plugin install ra-qm-skills@claude-code-skills` | 12 |
| **项目管理 (Project Management)** | `/plugin install pm-skills@claude-code-skills` | 6 |
| **C-Level 咨询** | `/plugin install c-level-skills@claude-code-skills` | 28 |
| **业务与增长 (Business & Growth)** | `/plugin install business-growth-skills@claude-code-skills` | 4 |
| **财务 (Finance)** | `/plugin install finance-skills@claude-code-skills` | 2 |

或者安装单个技能：`/plugin install skill-name@claude-code-skills`

<hr class="section-divider">

## 使用方法

### Slash Commands

```
/pw:generate     # 生成 Playwright 测试
/pw:fix          # 修复不稳定的测试失败
/si:review       # 审查自动记忆健康状况
/si:promote      # 将学习成果沉淀到 CLAUDE.md
/cs:board        # 触发 C-suite 董事会会议
```

### 上下文提示词

```
使用 senior-architect 技能，审查我们的微服务架构并识别前 3 个可扩展性风险。
```

```
使用 content-creator 技能，撰写一篇关于 AI 增强开发的博客文章。针对 SEO 进行优化。
```

<hr class="section-divider">

## Python 工具

所有 240 个工具仅使用标准库 —— 无需 pip 安装，全部经过验证。

```bash
# 在安装前对技能进行安全审计
python3 engineering/skill-security-auditor/scripts/skill_security_auditor.py /path/to/skill/

# 分析品牌调性
python3 marketing-skill/content-production/scripts/brand_voice_analyzer.py article.txt

# RICE 优先级排序
python3 product-team/product-manager-toolkit/scripts/rice_prioritizer.py features.csv

# 生成落地页 (TSX + Tailwind)
python3 product-team/landing-page-generator/scripts/landing_page_scaffolder.py config.json --format tsx

# 技术债评分
python3 c-level-advisor/cto-advisor/scripts/tech_debt_analyzer.py /path/to/codebase
```

<hr class="section-divider">

## 安全

!!! warning "始终审计不可信的技能"

    在安装来自第三方源的技能之前，请运行安全审计工具：

    ```bash
    python3 engineering/skill-security-auditor/scripts/skill_security_auditor.py /path/to/skill/
    ```

    返回 **PASS** / **WARN** / **FAIL** 以及修复指南。扫描命令注入、数据外泄、提示词注入和供应链风险。

<hr class="section-divider">

## 创建你自己的技能

每个技能都是一个文件夹：

```
my-skill/
  SKILL.md       # 指令 + 工作流
  scripts/       # Python CLI 工具（可选）
  references/    # 领域知识（可选）
  assets/        # 模板（可选）
```

请参阅 [Skills & Agents Factory](https://github.com/alirezarezvani/claude-code-skills-agents-factory) 获取完整指南。

<hr class="section-divider">

## 常见问题解答

??? question "我需要 API 密钥吗？"
    不需要。技能在本地运行，无需外部 API 调用。所有 Python 工具仅使用标准库。

??? question "我可以安装单个技能而不是捆绑包吗？"
    是的。对任何单个技能使用 `/plugin install skill-name@claude-code-skills`。

??? question "技能之间会发生冲突吗？"
    不会。每个技能都是独立的，没有交叉依赖。

??? question "如何更新已安装的技能？"
    重新运行安装命令。插件系统将从市场获取最新版本。

??? question "升级到 v2.1.2 会破坏我的设置吗？"
    不会。v2.1.2 完全向下兼容。现有的 SKILL.md 文件、脚本和参考文献保持不变。新功能（TSX 输出、品牌调性集成）是可选的附加项。

??? question "这适用于 Gemini CLI 吗？"
    是的。运行 `./scripts/gemini-install.sh` 为 Gemini CLI 设置技能。同步脚本 (`scripts/sync-gemini-skills.py`) 会自动生成技能索引。
