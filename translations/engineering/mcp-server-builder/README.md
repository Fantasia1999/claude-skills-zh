# MCP Server Builder

使用面向生产的工具，基于 OpenAPI 合约生成并验证 MCP 服务。此技能可帮助团队快速启动，并在交付前确保 Schema 质量。

## 快速入门

```bash
# 从 OpenAPI 生成脚手架
python3 scripts/openapi_to_mcp.py \
  --input openapi.json \
  --server-name my-mcp \
  --language python \
  --output-dir ./generated \
  --format text

# 验证生成的清单 (Manifest)
python3 scripts/mcp_validator.py --input generated/tool_manifest.json --strict --format text
```

## 包含的工具

- `scripts/openapi_to_mcp.py`: OpenAPI -> `tool_manifest.json` + 初始服务脚手架
- `scripts/mcp_validator.py`: 对 MCP 工具定义进行结构和质量验证

## 参考资料

- `references/openapi-extraction-guide.md`
- `references/python-server-template.md`
- `references/typescript-server-template.md`
- `references/validation-checklist.md`

## 安装

### Claude Code

```bash
cp -R engineering/mcp-server-builder ~/.claude/skills/mcp-server-builder
```

### OpenAI Codex

```bash
cp -R engineering/mcp-server-builder ~/.codex/skills/mcp-server-builder
```

### OpenClaw

```bash
cp -R engineering/mcp-server-builder ~/.openclaw/skills/mcp-server-builder
```
