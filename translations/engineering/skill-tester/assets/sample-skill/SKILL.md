# 示例文本处理器 (Sample Text Processor)

---

**Name**: sample-text-processor
**Tier**: BASIC
**Category**: 文本处理 (Text Processing)
**Dependencies**: 无（仅限 Python 标准库）
**Author**: Claude Skills 工程团队
**Version**: 1.0.0
**Last Updated**: 2026-02-16

---

## 描述

示例文本处理器是一个简单的技能，旨在演示 claude-skills 生态系统中预期的基本结构和功能。该技能提供基础文本处理能力，包括字数统计、字符分析和基本文本转换。

该技能作为 BASIC 层级要求的参考实现，可用作创建新技能的模板。它展示了符合生态系统最佳实践的标准文件结构、文档规范和实现模式。

该技能处理文本文件，并以人类可读和 JSON 格式提供统计数据和转换结果，展示了 claude-skills 仓库中技能的双重输出要求。

## 特性

### 核心功能
- **字数统计分析**：统计总字数、唯一词数和词频
- **字符统计**：分析字符数、行数和特殊字符
- **文本转换**：将文本转换为大写、小写或标题格式 (title case)
- **文件处理**：处理单个文本文件或批量处理目录
- **双重输出格式**：生成 JSON 和人类可读格式的结果

### 技术特性
- 带有全面参数解析的命令行界面 (CLI)
- 针对常见文件和处理问题的错误处理
- 批量操作的进度报告
- 可配置的输出格式和详细程度
- 跨平台兼容性，仅依赖标准库

## 用法

### 基础文本分析
```bash
python text_processor.py analyze document.txt
python text_processor.py analyze document.txt --output results.json
```

### 文本转换
```bash
python text_processor.py transform document.txt --mode uppercase
python text_processor.py transform document.txt --mode title --output transformed.txt
```

### 批量处理
```bash
python text_processor.py batch text_files/ --output results/
python text_processor.py batch text_files/ --format json --output batch_results.json
```

## 示例

### 示例 1：基础字数统计
```bash
$ python text_processor.py analyze sample.txt
=== TEXT ANALYSIS RESULTS ===
File: sample.txt
Total words: 150
Unique words: 85
Total characters: 750
Lines: 12
Most frequent word: "the" (8 occurrences)
```

### 示例 2：JSON 输出
```bash
$ python text_processor.py analyze sample.txt --format json
{
  "file": "sample.txt",
  "statistics": {
    "total_words": 150,
    "unique_words": 85,
    "total_characters": 750,
    "lines": 12,
    "most_frequent": {
      "word": "the",
      "count": 8
    }
  }
}
```

### 示例 3：文本转换
```bash
$ python text_processor.py transform sample.txt --mode title
Original: "hello world from the text processor"
Transformed: "Hello World From The Text Processor"
```

## 安装

该技能仅需要 Python 3.7 或更高版本以及标准库。不需要外部依赖项。

1. 克隆或下载技能目录
2. 进入 scripts 目录
3. 直接使用 Python 运行文本处理器

```bash
cd scripts/
python text_processor.py --help
```

## 配置

文本处理器支持通过命令行参数进行各种配置：

- `--format`：输出格式 (json, text)
- `--verbose`：启用详细输出和进度报告
- `--output`：指定输出文件或目录
- `--encoding`：指定文本文件编码（默认：utf-8）

## 架构

该技能遵循简单的模块化架构：

- **TextProcessor 类**：核心处理逻辑和统计计算
- **OutputFormatter 类**：处理双重输出格式的生成
- **FileManager 类**：管理文件 I/O 操作和批量处理
- **CLI 接口**：命令行参数解析和用户交互

## 错误处理

该技能包含针对以下情况的全面错误处理：
- 文件未找到或权限错误
- 无效编码或损坏的文本文件
- 超大文件的内存限制
- 输出目录创建和写入权限
- 无效的命令行参数和参数

## 性能考量

- 通过流式处理实现大文本文件的高效内存使用
- 使用字典查找优化字数统计
- 针对大数据集提供带进度报告的批量处理
- 针对国际化文本的可配置编码检测

## 贡献

该技能作为参考实现，欢迎通过以下方式贡献以演示最佳实践：

1. 遵循 PEP 8 代码规范
2. 包含全面的 docstrings
3. 添加带有示例数据的测试用例
4. 更新任何新特性的文档
5. 确保向后兼容性

## 局限性

作为 BASIC 层级技能，特意省略了一些高级特性：
- 复杂的文本分析（情感分析、语言检测）
- 高级文件格式支持（PDF、Word 文档）
- 数据库集成或外部 API 调用
- 针对超大数据集的并行处理

该技能展示了 claude-skills 生态系统中 BASIC 层级技能所需的基本结构和质量标准，同时保持简单并专注于核心功能。
