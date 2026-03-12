---
name: "decision-logger"
description: "董事会会议决策的双层记忆架构。管理原始转录稿（第一层）和已批准的决策（第二层）。用于在董事会会议后记录决策、使用 /cs:decisions 查看过往决策，或使用 /cs:review 检查逾期的行动项。在第五阶段创始人批准后，由 board-meeting 技能自动调用。"
license: MIT
metadata:
  version: 1.0.0
  author: Alireza Rezvani
  category: c-level
  domain: decision-memory
  updated: 2026-03-05
  python-tools: scripts/decision_tracker.py
---

# 决策记录器 (Decision Logger)

双层记忆系统。第一层存储所有内容。第二层仅存储创始人批准的内容。未来的会议仅读取第二层 —— 这可以防止过去辩论中产生的虚假共识干扰新的审议。

## 关键词
决策日志, 记忆, 已批准的决策, 行动项, 董事会会议纪要, /cs:decisions, /cs:review, 冲突检测, DO_NOT_RESURFACE

## 快速开始

```bash
python scripts/decision_tracker.py --demo             # 查看示例输出
python scripts/decision_tracker.py --summary          # 概览 + 逾期
python scripts/decision_tracker.py --overdue          # 已过截止日期的行动
python scripts/decision_tracker.py --conflicts        # 矛盾检测
python scripts/decision_tracker.py --owner "CTO"      # 按负责人过滤
python scripts/decision_tracker.py --search "pricing" # 搜索决策
```

---

## 命令

| 命令 | 效果 |
|---------|--------|
| `/cs:decisions` | 最近 10 条已批准的决策 |
| `/cs:decisions --all` | 完整历史记录 |
| `/cs:decisions --owner CMO` | 按负责人过滤 |
| `/cs:decisions --topic pricing` | 按关键词搜索 |
| `/cs:review` | 7 天内到期的行动项 |
| `/cs:review --overdue` | 已过截止日期的项目 |

---

## 双层架构

### 第一层 — 原始转录稿
**位置：** `memory/board-meetings/YYYY-MM-DD-raw.md`
- 完整的第二阶段代理贡献、第三阶段批判、第四阶段综合
- 所有辩论，包括被否决的论点
- **永不自动加载。** 仅在创始人明确要求时加载。
- 90 天后归档 → `memory/board-meetings/archive/YYYY/`

### 第二层 — 已批准的决策
**位置：** `memory/board-meetings/decisions.md`
- 仅包含创始人批准的决策、行动项、用户更正
- **在每次董事会会议的第一阶段自动加载**
- 仅限追加。决策永不删除 —— 只会被取代。
- 第五阶段后由幕僚长 (Chief of Staff) 管理。代理不得直接写入。

---

## 决策条目格式

```markdown
## [YYYY-MM-DD] — [议程项目标题]

**决策：** [关于所做决定的清晰陈述。]
**负责人：** [一个人或角色 — 负责执行。]
**截止日期：** [YYYY-MM-DD]
**复核日期：** [YYYY-MM-DD]
**理由：** [为什么选择此方案而非其他方案。1-2 句话。]

**用户覆盖：** [如果创始人更改了代理建议 — 更改了什么以及原因。如果不适用则留空。]

**已否决：**
- [提案] — [原因] [DO_NOT_RESURFACE]

**行动项：**
- [ ] [行动] — 负责人：[姓名] — 到期日：[YYYY-MM-DD] — 复核日：[YYYY-MM-DD]

**取代：** [同一主题之前决策的日期，如有]
**被取代：** [如果以后被覆盖，则追溯填入]
**原始转录稿：** memory/board-meetings/[DATE]-raw.md
```

---

## 冲突检测

在记录之前，幕僚长 (Chief of Staff) 会检查：
1. **DO_NOT_RESURFACE 违规** — 新决策与之前否决的提案匹配
2. **主题矛盾** — 同一主题下存在两个结论不同的有效决策
3. **负责人冲突** — 同一行动在不同决策中分配给了不同的人

当发现冲突时：
```
⚠️ 决策冲突
新增：[文本]
冲突项：[日期] — [现有文本]

选项：(1) 取代旧项  (2) 合并  (3) 交由创始人决定
```

**DO_NOT_RESURFACE 强制执行：**
```
🚫 已拦截：“[提案]”已在 [日期] 被否决。原因：[原因]。
若要重启：创始人必须明确说明“重启 [日期] 的 [主题]”。
```

---

## 记录工作流（第五阶段后）

1. 创始人批准综合报告
2. 写入第一层原始转录稿 → `YYYY-MM-DD-raw.md`
3. 针对 `decisions.md` 检查冲突
4. 呈现冲突 → 等待创始人解决
5. 将已批准的条目追加到 `decisions.md`
6. 确认：决策已记录，行动已跟踪，DO_NOT_RESURFACE 标记已添加

---

## 标记行动项完成

```markdown
- [x] [行动] — 负责人：[姓名] — 完成日期：[日期] — 结果：[一句话说明]
```

永不删除已完成的项目。历史记录即档案。

---

## 文件结构

```
memory/board-meetings/
├── decisions.md       # 第二层：仅限追加，创始人批准
├── YYYY-MM-DD-raw.md  # 第一层：每次会议的完整转录稿
└── archive/YYYY/      # 90 天后的原始文件
```

---

## 参考资料
- `templates/decision-entry.md` — 带有字段规则的单一条目模板
- `scripts/decision_tracker.py` — CLI 解析器、逾期跟踪器、冲突检测器
