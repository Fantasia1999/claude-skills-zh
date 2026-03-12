# Release Manager

一个全面的发布管理工具包，用于根据约定式提交（conventional commits）和行业最佳实践自动执行变更日志（changelog）生成、版本晋升和发布规划。

## 概览

Release Manager 技能提供了三个强大的 Python 脚本和全面的文档，用于管理软件发布：

1. **changelog_generator.py** - 从 git 历史记录生成结构化的变更日志
2. **version_bumper.py** - 确定正确的语义化版本（semantic version）晋升
3. **release_planner.py** - 评估发布准备就绪情况并生成协调计划

## 快速入门

### 先决条件

- Python 3.7+
- 带有约定式提交消息的 Git 仓库
- 无需外部依赖（仅使用 Python 标准库）

### 基本用法

```bash
# 从近期提交生成变更日志
git log --oneline --since="1 month ago" | python changelog_generator.py

# 确定自上次标签以来的版本晋升
git log --oneline $(git describe --tags --abbrev=0)..HEAD | python version_bumper.py -c "1.2.3"

# 评估发布准备就绪情况
python release_planner.py --input assets/sample_release_plan.json
```

## 脚本参考

### changelog_generator.py

解析约定式提交并以多种格式生成结构化变更日志。

**输入选项：**
- Git log 文本（单行或完整格式）
- 提交的 JSON 数组
- 标准输入（Stdin）或文件输入

**输出格式：**
- Markdown (Keep a Changelog 格式)
- JSON 结构化数据
- 包含发布统计信息的两者

```bash
# 从 git log 生成（推荐）
git log --oneline --since="last release" | python changelog_generator.py \
  --version "2.1.0" \
  --date "2024-01-15" \
  --base-url "https://github.com/yourorg/yourrepo"

# 从 JSON 文件生成
python changelog_generator.py \
  --input assets/sample_commits.json \
  --input-format json \
  --format both \
  --summary

# 使用自定义输出
git log --format="%h %s" v1.0.0..HEAD | python changelog_generator.py \
  --version "1.1.0" \
  --output CHANGELOG_DRAFT.md
```

**特性：**
- 解析约定式提交类型（feat, fix, docs 等）
- 按变更日志类别（Added, Fixed, Changed 等）对提交进行分组
- 提取议题引用（#123, fixes #456）
- 识别破坏性变更（breaking changes）
- 链接到提交和 PR
- 生成发布摘要统计信息

### version_bumper.py

分析提交以根据约定式提交确定语义化版本晋升。

**晋升规则：**
- **MAJOR:** 破坏性变更（`feat!:` 或 `BREAKING CHANGE:`）
- **MINOR:** 新特性（`feat:`）
- **PATCH:** 错误修复（`fix:`, `perf:`, `security:`）
- **NONE:** 仅文档、测试、琐事（chores）

```bash
# 基本版本晋升确定
git log --oneline v1.2.3..HEAD | python version_bumper.py --current-version "1.2.3"

# 使用预发布版本
python version_bumper.py \
  --current-version "1.2.3" \
  --prerelease alpha \
  --input assets/sample_commits.json \
  --input-format json

# 包含晋升命令和文件更新
git log --oneline $(git describe --tags --abbrev=0)..HEAD | \
  python version_bumper.py \
  --current-version "$(git describe --tags --abbrev=0)" \
  --include-commands \
  --include-files \
  --analysis
```

**特性：**
- 支持预发布版本（alpha, beta, rc）
- 生成 npm, Python, Rust, Git 的晋升命令
- 提供文件更新代码片段
- 详细的提交分析和分类
- 针对特定提交类型的自定义规则
- JSON 和文本输出格式

### release_planner.py

评估发布准备就绪情况并生成全面的发布协调计划。

**输入：** 包含特性、质量门禁（quality gates）和利益相关者的 JSON 发布计划

```bash
# 评估发布准备就绪情况
python release_planner.py --input assets/sample_release_plan.json

# 生成完整的发布包
python release_planner.py \
  --input release_plan.json \
  --output-format markdown \
  --include-checklist \
  --include-communication \
  --include-rollback \
  --output release_report.md
```

**特性：**
- 特性就绪情况评估与审批追踪
- 质量门禁验证与报告
- 利益相关者沟通计划
- 回滚流程生成
- 风险分析与时间线评估
- 可自定义的测试覆盖率阈值
- 多种输出格式（文本、JSON、Markdown）

## 文件结构

```
release-manager/
├── SKILL.md                              # 全面的方法论指南
├── README.md                             # 本文件
├── changelog_generator.py                # 变更日志生成脚本
├── version_bumper.py                     # 版本晋升确定脚本
├── release_planner.py                    # 发布准备就绪评估脚本
├── references/                           # 参考文档
│   ├── conventional-commits-guide.md     # 约定式提交规范
│   ├── release-workflow-comparison.md    # Git Flow vs GitHub Flow vs Trunk-based 对比
│   └── hotfix-procedures.md              # 紧急发布流程
├── assets/                               # 用于测试的示例数据
│   ├── sample_git_log.txt               # 示例 git log 输出
│   ├── sample_git_log_full.txt          # 详细的 git log 格式
│   ├── sample_commits.json              # JSON 提交数据
│   └── sample_release_plan.json         # 发布计划模板
└── expected_outputs/                     # 脚本预期输出示例
    ├── changelog_example.md             # 预期的变更日志格式
    ├── version_bump_example.txt         # 版本晋升输出
    └── release_readiness_example.txt    # 发布评估报告
```

## 集成示例

### CI/CD 流水线集成

```yaml
# .github/workflows/release.yml
name: Automated Release
on:
  push:
    branches: [main]

jobs:
  release:
    runs-on: ubuntu-latest
    steps:
    - uses: actions/checkout@v3
      with:
        fetch-depth: 0  # 需要完整历史记录
        
    - name: Determine version bump
      id: version
      run: |
        CURRENT=$(git describe --tags --abbrev=0)
        git log --oneline $CURRENT..HEAD | \
          python scripts/version_bumper.py -c $CURRENT --output-format json > bump.json
        echo "new_version=$(jq -r '.recommended_version' bump.json)" >> $GITHUB_OUTPUT
        
    - name: Generate changelog
      run: |
        git log --oneline ${{ steps.version.outputs.current_version }}..HEAD | \
          python scripts/changelog_generator.py \
          --version "${{ steps.version.outputs.new_version }}" \
          --base-url "https://github.com/${{ github.repository }}" \
          --output CHANGELOG_ENTRY.md
          
    - name: Create release
      uses: actions/create-release@v1
      with:
        tag_name: v${{ steps.version.outputs.new_version }}
        release_name: Release ${{ steps.version.outputs.new_version }}
        body_path: CHANGELOG_ENTRY.md
```

### Git Hooks 集成

```bash
#!/bin/bash
# .git/hooks/pre-commit
# 验证约定式提交格式

commit_msg_file=$1
commit_msg=$(cat $commit_msg_file)

# 简单验证（commitlint 中提供更复杂的验证）
if ! echo "$commit_msg" | grep -qE "^(feat|fix|docs|style|refactor|test|chore|perf|ci|build)(\(.+\))?(!)?:"; then
    echo "❌ 提交消息不符合约定式提交格式"
    echo "预期格式: type(scope): description"
    echo "示例:"
    echo "  feat(auth): add OAuth2 integration"
    echo "  fix(api): resolve race condition"
    echo "  docs: update installation guide"
    exit 1
fi

echo "✅ 提交消息格式有效"
```

### 发布规划自动化

```python
#!/usr/bin/env python3
# generate_release_plan.py - 从项目管理工具自动生成发布计划

import json
import requests
from datetime import datetime, timedelta

def generate_release_plan_from_github(repo, milestone):
    """从 GitHub milestone 和 PR 生成发布计划。"""
    
    # 获取里程碑详情
    milestone_url = f"https://api.github.com/repos/{repo}/milestones/{milestone}"
    milestone_data = requests.get(milestone_url).json()
    
    # 获取关联的议题/PR
    issues_url = f"https://api.github.com/repos/{repo}/issues?milestone={milestone}&state=all"
    issues = requests.get(issues_url).json()
    
    release_plan = {
        "release_name": milestone_data["title"],
        "version": "TBD",  # 手动填充或从里程碑提取
        "target_date": milestone_data["due_on"],
        "features": []
    }
    
    for issue in issues:
        if issue.get("pull_request"):  # 这是一个 PR
            feature = {
                "id": f"GH-{issue['number']}",
                "title": issue["title"],
                "description": issue["body"][:200] + "..." if len(issue["body"]) > 200 else issue["body"],
                "type": "feature",  # 可以从标签解析
                "assignee": issue["assignee"]["login"] if issue["assignee"] else "",
                "status": "ready" if issue["state"] == "closed" else "in_progress",
                "pull_request_url": issue["pull_request"]["html_url"],
                "issue_url": issue["html_url"],
                "risk_level": "medium",  # 可以从标签解析
                "qa_approved": "qa-approved" in [label["name"] for label in issue["labels"]],
                "pm_approved": "pm-approved" in [label["name"] for label in issue["labels"]]
            }
            release_plan["features"].append(feature)
    
    return release_plan

# 用法
if __name__ == "__main__":
    plan = generate_release_plan_from_github("yourorg/yourrepo", "5")
    with open("release_plan.json", "w") as f:
        json.dump(plan, f, indent=2)
    
    print("已生成 release_plan.json")
    print("运行: python release_planner.py --input release_plan.json")
```

## 高级用法

### 自定义提交类型规则

```bash
# 定义版本晋升的自定义规则
python version_bumper.py \
  --current-version "1.2.3" \
  --custom-rules '{"security": "patch", "breaking": "major"}' \
  --ignore-types "docs,style,test"
```

### 多仓库发布协调

```bash
#!/bin/bash
# multi_repo_release.sh - 协调多个仓库的发布

repos=("frontend" "backend" "mobile" "docs")
base_version="2.1.0"

for repo in "${repos[@]}"; do
    echo "正在处理 $repo..."
    cd "$repo"
    
    # 为该仓库生成变更日志
    git log --oneline --since="1 month ago" | \
        python ../scripts/changelog_generator.py \
        --version "$base_version" \
        --output "CHANGELOG_$repo.md"
    
    # 确定版本晋升
    git log --oneline $(git describe --tags --abbrev=0)..HEAD | \
        python ../scripts/version_bumper.py \
        --current-version "$(git describe --tags --abbrev=0)" > "VERSION_$repo.txt"
    
    cd ..
done

echo "已为所有仓库生成变更日志和版本建议"
```

### 与 Slack/Teams 集成

```python
#!/usr/bin/env python3
# notify_release_status.py

import json
import requests
import subprocess

def send_slack_notification(webhook_url, message):
    payload = {"text": message}
    requests.post(webhook_url, json=payload)

def get_release_status():
    """从发布规划器获取当前发布状态。"""
    result = subprocess.run(
        ["python", "release_planner.py", "--input", "release_plan.json", "--output-format", "json"],
        capture_output=True, text=True
    )
    return json.loads(result.stdout)

# 在 CI/CD 中使用
status = get_release_status()
if status["assessment"]["overall_status"] == "blocked":
    message = f"🚫 发布 {status['version']} 已被阻塞 (BLOCKED)\n"
    message += f"问题: {', '.join(status['assessment']['blocking_issues'])}"
    send_slack_notification(SLACK_WEBHOOK_URL, message)
elif status["assessment"]["overall_status"] == "ready":
    message = f"✅ 发布 {status['version']} 已准备就绪 (READY)，可以部署！"
    send_slack_notification(SLACK_WEBHOOK_URL, message)
```

## 最佳实践

### 提交消息指南

1. 在整个团队中**一致地使用约定式提交**
2. 提交描述要**具体**：“fix: resolve race condition in user creation” 优于 “fix: bug”
3. 适用时**引用议题**：“Closes #123” 或 “Fixes #456”
4. 使用 `!` 或 `BREAKING CHANGE:` 页脚**明确标记破坏性变更**
5. 尽可能将**首行保持在 50 个字符以内**

### 发布规划

1. **尽早规划发布**，并附带明确的特性列表和目标日期
2. **设置质量门禁**并严格遵守（测试覆盖率、安全扫描等）
3. **追踪所有相关利益相关者的审批**情况
4. 在部署前**记录回滚流程**
5. 与内部团队和外部用户进行**清晰的沟通**

### 版本管理

1. 严格**遵循语义化版本控制**，以实现可预测的发布
2. **使用预发布版本**进行 Beta 测试和逐步推出
3. 使用正确的版本号**一致地标记发布标签**
4. 尽可能**保持向后兼容性**，以避免大版本晋升
5. 通过迁移指南**全面地记录破坏性变更**

## 故障排除

### 常见问题

**“未找到有效的提交 (No valid commits found)”**
- 确保 git log 包含提交消息
- 检查提交是否遵循约定式格式
- 验证输入格式（git-log vs json）

**“版本格式无效 (Invalid version format)”**
- 使用语义化版本：1.2.3，而不是 1.2 或 v1.2.3.beta
- 预发布格式：1.2.3-alpha.1

**“缺失必要的审批 (Missing required approvals)”**
- 检查发布计划中的特性风险等级
- 高/关键风险特性需要额外的审批
- 在 JSON 文件中更新审批状态

### 调试模式

所有脚本都支持详细输出以便调试：

```bash
# 添加调试日志
python changelog_generator.py --input sample.txt --debug

# 验证输入数据
python -c "import json; print(json.load(open('release_plan.json')))" 

# 先使用示例数据进行测试
python release_planner.py --input assets/sample_release_plan.json
```

## 贡献

在扩展这些脚本时：

1. **保持现有命令行界面的向后兼容性**
2. 为新特性**添加全面的测试**
3. **更新文档**，包括本 README 和 SKILL.md
4. **遵循 Python 标准**（PEP 8，在有帮助的地方使用类型提示）
5. **仅使用标准库**以避免引入依赖

## 许可证

本技能是 claude-skills 仓库的一部分，并遵循相同的许可证条款。

---

有关详细的方法论和背景信息，请参阅 [SKILL.md](SKILL.md)。
有关具体的流程指导，请参阅 [references](references/) 目录。
如需测试脚本，请使用 [assets](assets/) 目录中的示例数据。
