# Interview System Designer

一个用于设计、优化和校准面试流程的全面工具包。该技能提供了创建特定职位的面试环（interview loops）、生成基于能力的题库以及分析招聘数据中的偏见和校准问题的工具。

## 概览

Interview System Designer 技能包括三个强大的 Python 工具和全面的参考资料，帮助您构建公平、有效且可扩展的招聘流程：

1. **Interview Loop Designer** - 为任何角色和级别生成校准后的面试环
2. **Question Bank Generator** - 创建带有评分标准（scoring rubrics）的基于能力的面试题
3. **Hiring Calibrator** - 分析面试数据以检测偏见和校准问题

## 工具

### 1. Interview Loop Designer (`loop_designer.py`)

生成针对特定角色、级别和团队定制的完整面试环。

**功能：**
- 特定角色的能力映射（SWE、PM、设计师、数据、DevOps、领导力）
- 适合级别的面试轮次（从初级到首席）
- 优化的时间表和时间分配
- 面试官技能要求
- 标准化评分卡模板

**用法：**
```bash
# 基本用法
python3 loop_designer.py --role "Senior Software Engineer" --level senior

# 指定团队和自定义能力
python3 loop_designer.py --role "Product Manager" --level mid --team growth --competencies leadership,strategy,analytics

# 使用 JSON 输入文件
python3 loop_designer.py --input assets/sample_role_definitions.json --output loops/

# 指定输出格式
python3 loop_designer.py --role "Staff Data Scientist" --level staff --format json --output data_scientist_loop.json
```

**输入选项：**
- `--role`: 职位名称（例如 "Senior Software Engineer", "Product Manager"）
- `--level`: 经验级别（junior, mid, senior, staff, principal）
- `--team`: 团队或部门（可选）
- `--competencies`: 以逗号分隔的特定能力列表
- `--input`: 包含角色定义的 JSON 文件
- `--output`: 输出目录或文件路径
- `--format`: 输出格式 (json, text, both) - 默认值：both

**示例输出：**
```
Interview Loop Design for Senior Software Engineer (Senior Level)
============================================================
Total Duration: 300 minutes (5h 0m)
Total Rounds: 5

INTERVIEW ROUNDS
----------------------------------------
Round 1: Technical Phone Screen
Duration: 45 minutes
Format: Virtual
Focus Areas: Coding Fundamentals, Problem Solving

Round 2: System Design  
Duration: 75 minutes
Format: Collaborative Whitboard
Focus Areas: System Thinking, Architectural Reasoning
...
```

### 2. Question Bank Generator (`question_bank_generator.py`)

创建按能力领域组织的全面面试题库。

**功能：**
- 基于能力的题目组织
- 适合级别的难度梯度
- 多种题目类型（技术、行为、情景）
- 带有校准示例的详细评分标准
- 后续追问建议和对话指南

**用法：**
```bash
# 为特定能力生成题目
python3 question_bank_generator.py --role "Frontend Engineer" --competencies react,typescript,system-design

# 创建行为面试题库
python3 question_bank_generator.py --role "Product Manager" --question-types behavioral,leadership --num-questions 15

# 为多个级别生成题目
python3 question_bank_generator.py --role "DevOps Engineer" --levels junior,mid,senior --output questions/
```

**输入选项：**
- `--role`: 职位名称
- `--level`: 经验级别（默认：senior）
- `--competencies`: 以逗号分隔的特定能力列表
- `--question-types`: 包含的类型（technical, behavioral, situational）
- `--num-questions`: 生成的题目数量（默认：20）
- `--input`: 包含角色要求的 JSON 文件
- `--output`: 输出目录或文件路径
- `--format`: 输出格式 (json, text, both) - 默认值：both

**题目类型：**
- **Technical**: 编程问题、系统设计、领域特定挑战
- **Behavioral**: 关注过去经验的 STAR 法则问题
- **Situational**: 测试决策能力的假设性情景

### 3. Hiring Calibrator (`hiring_calibrator.py`)

分析面试评分以检测偏见、校准问题，并提供建议。

**功能：**
- 跨人口统计特征的统计偏见检测
- 面试官校准分析
- 评分分布和趋势分析
- 具体的指导建议
- 包含可行性见解的全面报告

**用法：**
```bash
# 全面分析
python3 hiring_calibrator.py --input assets/sample_interview_results.json --analysis-type comprehensive

# 关注特定领域
python3 hiring_calibrator.py --input interview_data.json --analysis-type bias --competencies technical,leadership

# 随时间变化的趋势分析
python3 hiring_calibrator.py --input historical_data.json --trend-analysis --period quarterly
```

**输入选项：**
- `--input`: 包含面试结果数据的 JSON 文件（必需）
- `--analysis-type`: 分析类型 (comprehensive, bias, calibration, interviewer, scoring)
- `--competencies`: 以逗号分隔的特定能力列表
- `--trend-analysis`: 启用随时间变化的趋势分析
- `--period`: 趋势的时间周期 (daily, weekly, monthly, quarterly)
- `--output`: 输出文件路径
- `--format`: 输出格式 (json, text, both) - 默认值：both

**分析类型：**
- **Comprehensive**: 包括偏见、校准和建议的完整分析
- **Bias**: 关注人口统计和面试官偏见模式
- **Calibration**: 面试官一致性和认同度分析
- **Interviewer**: 个人面试官表现和培训需求
- **Scoring**: 评分分布和模式分析

## 数据格式

### 角色定义输入 (JSON)
```json
{
  "role": "Senior Software Engineer",
  "level": "senior", 
  "team": "platform",
  "competencies": ["system_design", "technical_leadership", "mentoring"],
  "requirements": {
    "years_experience": "5-8",
    "technical_skills": ["Python", "AWS", "Kubernetes"],
    "leadership_experience": true
  }
}
```

### 面试结果输入 (JSON)
```json
[
  {
    "candidate_id": "candidate_001",
    "role": "Senior Software Engineer",
    "interviewer_id": "interviewer_alice", 
    "date": "2024-01-15T09:00:00Z",
    "scores": {
      "coding_fundamentals": 3.5,
      "system_design": 4.0,
      "technical_leadership": 3.0,
      "communication": 3.5
    },
    "overall_recommendation": "Hire",
    "gender": "male",
    "ethnicity": "asian",
    "years_experience": 6
  }
]
```

## 参考资料

### 能力矩阵模板 (`references/competency_matrix_templates.md`)
- 所有工程角色的全面能力矩阵
- 针对不同级别的期望（从初级到首席）
- 评估标准和成长路径
- 针对不同公司阶段和行业的定制指南

### 偏见缓解清单 (`references/bias_mitigation_checklist.md`)
- 面试前准备清单
- 面试流程偏见预防策略
- 实时偏见干预技术
- 法律合规提醒
- 应急响应协议

### 复盘促动指南 (`references/debrief_facilitation_guide.md`)
- 结构化复盘会议框架
- 基于证据的讨论技术
- 偏见干预策略
- 决策归档标准
- 常见挑战及解决方案

## 示例数据

`assets/` 目录包含用于测试的示例数据：

- `sample_role_definitions.json`: 各种职位的角色定义示例
- `sample_interview_results.json`: 包含多个候选人和面试官的面试数据示例

## 预期输出

`expected_outputs/` 目录包含工具输出示例：

- JSON 和人类可读格式的面试环设计
- 带有评分标准和校准示例的题库
- 包含偏见检测和建议的校准分析报告

## 最佳实践

### 面试环设计
1. **能力聚焦**：使面试轮次与角色关键能力保持一致
2. **级别校准**：根据经验水平调整期望和题目难度
3. **时间优化**：在评估深度与候选人体验之间取得平衡
4. **面试官培训**：确保面试官合格且经过校准

### 题库开发
1. **基于证据**：专注于可观察的行为和具体的例子
2. **偏见缓解**：使用能减少主观解读的结构化问题
3. **校准**：包含不同质量回答的示例以保持一致性
4. **持续改进**：根据预测效度定期更新题目

### 校准分析
1. **定期监控**：每季度分析一次招聘数据以发现偏见模式
2. **迅速行动**：通过有针对性的指导立即解决校准问题
3. **数据质量**：确保数据收集完整且一致
4. **法律合规**：监控歧视性模式并记录更正情况

## 安装与设置

无需外部依赖 - 仅使用 Python 3 标准库。

```bash
# 克隆或下载技能目录
cd interview-system-designer/

# 使脚本可执行（可选）
chmod +x *.py

# 使用示例数据进行测试
python3 loop_designer.py --role "Senior Software Engineer" --level senior
python3 question_bank_generator.py --role "Product Manager" --level mid  
python3 hiring_calibrator.py --input assets/sample_interview_results.json
```

## 集成

### 与现有系统集成
- **ATS 集成**：将面试环导出为申请人跟踪系统（ATS）的结构化数据
- **日历系统**：使用排程输出自动创建面试时间块
- **人力资源分析**：将校准报告导入更广泛的多样性和包容性仪表板

### 自定义工作流
- **批量处理**：处理多个角色或历史数据集
- **自动化报告**：安排定期的校准分析
- **自定义能力**：使用公司特定能力扩展框架

## 故障排除

### 常见问题

**"Role not found"（未找到角色）错误：**
- 该工具会映射常见的变体（engineer → software_engineer）
- 对于自定义角色，请使用最接近的标准角色并指定自定义能力

**"Insufficient data"（数据不足）错误：**
- 进行统计分析至少需要 5 场面试
- 确保面试数据包含必需字段（candidate_id, interviewer_id, scores, date）

**缺少输出文件：**
- 检查输出目录的文件权限
- 确保磁盘空间充足
- 验证 JSON 输入文件格式是否有效

### 性能注意事项

- 面试环生成：< 1 秒
- 题库生成：20 个题目约 1-3 秒
- 校准分析：50 场面试约 1-5 秒，呈线性扩展

## 贡献

要扩展此技能：

1. **新角色**：在 `_init_competency_frameworks()` 中添加能力框架
2. **新题目类型**：在各自的生成器中扩展题目模板
3. **新分析类型**：在招聘校准器中添加分析方法
4. **自定义输出**：针对不同的输出需求修改格式化函数

## 许可与使用

此技能旨在供公司内部用于招聘流程优化。所有偏见检测和缓解功能应由法律顾问审查，以确保符合当地劳动法。

如有疑问或需要支持，请参阅每个脚本的 docstring 中的详细文档以及提供的参考资料。
