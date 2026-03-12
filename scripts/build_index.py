#!/usr/bin/env python3
import os
import re
from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent
BASE = ROOT / "translations"
OUT = ROOT / "INDEX_ZH.md"

GROUP_TITLES = {
    "(root)": "仓库文档",
    "docs": "Docs 站点文档",
    "agents": "Agents",
    "commands": "Commands",
    "business-growth": "business-growth",
    "c-level-advisor": "c-level-advisor",
    "engineering": "engineering",
    "engineering-team": "engineering-team",
    "finance": "finance",
    "marketing-skill": "marketing-skill",
    "product-team": "product-team",
    "project-management": "project-management",
    "ra-qm-team": "ra-qm-team",
}

GROUP_ORDER = [
    "(root)",
    "docs",
    "commands",
    "agents",
    "business-growth",
    "c-level-advisor",
    "engineering",
    "engineering-team",
    "finance",
    "marketing-skill",
    "product-team",
    "project-management",
    "ra-qm-team",
]


def strip_frontmatter(text: str) -> str:
    if text.startswith("---"):
        parts = text.split("---", 2)
        if len(parts) >= 3:
            return parts[2]
    return text


def extract_summary(text: str) -> str:
    body = strip_frontmatter(text)
    in_code = False
    for line in body.splitlines():
        s = line.strip()
        if s.startswith("```"):
            in_code = not in_code
            continue
        if in_code or not s:
            continue
        if s.startswith("#"):
            continue
        if s.startswith("- "):
            s = s[2:].strip()
        s = re.sub(r"\s+", " ", s)
        if len(s) > 88:
            return s[:85] + "..."
        return s
    return "（无摘要）"


def main() -> None:
    groups = {key: [] for key in GROUP_ORDER}
    if not BASE.exists():
        OUT.write_text("# claude-skills 中文索引\n\n> 尚未生成翻译内容。\n", encoding="utf-8")
        print(OUT)
        print("count 0")
        return

    for path in sorted(BASE.rglob("*.md")):
        rel = path.relative_to(ROOT).as_posix()
        inner = path.relative_to(BASE)
        group = inner.parts[0] if len(inner.parts) > 1 else "(root)"
        if group not in groups:
            groups[group] = []
        text = path.read_text(encoding="utf-8", errors="ignore")
        groups[group].append((inner.as_posix(), rel, extract_summary(text)))

    with OUT.open("w", encoding="utf-8") as f:
        f.write("# claude-skills 中文索引\n\n")
        f.write(
            "> 自动生成：列出 `translations/` 中的中文文档，并为每个文件抽取一句话摘要。\n\n"
        )
        total = 0
        for group in GROUP_ORDER + sorted(k for k in groups if k not in GROUP_ORDER):
            items = groups.get(group) or []
            if not items:
                continue
            f.write(f"## {GROUP_TITLES.get(group, group)}\n\n")
            for display, rel, summary in items:
                f.write(f"- [`{display}`]({rel})：{summary}\n")
                total += 1
            f.write("\n")

    print(OUT)
    print("count", sum(len(v) for v in groups.values()))


if __name__ == "__main__":
    main()
