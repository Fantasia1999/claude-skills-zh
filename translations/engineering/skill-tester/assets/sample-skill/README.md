# 示例文本处理器

一个基础文本处理技能，演示了 claude-skills 生态系统的 BASIC 层级要求。

## 快速开始

```bash
# 分析文本文件
python scripts/text_processor.py analyze sample.txt

# 获取 JSON 输出
python scripts/text_processor.py analyze sample.txt --format json

# 将文本转换为大写  
python scripts/text_processor.py transform sample.txt --mode upper

# 处理多个文件
python scripts/text_processor.py batch text_files/ --verbose
```

## 特性

- 字数统计和文本统计信息
- 文本转换（大写、小写、标题、反转）
- 批量文件处理
- JSON 和人类可读的输出格式
- 全面的错误处理

## 要求

- Python 3.7 或更高版本
- 无外部依赖（仅限标准库）

## 使用方法

请参阅 [SKILL.md](SKILL.md) 获取详细文档和示例。

## 测试

`assets/` 目录中提供了示例数据文件，用于测试功能。
