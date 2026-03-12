#!/usr/bin/env python3
import argparse
import concurrent.futures
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import threading
import time


EXCLUDED_DIRS = {
    ".git",
    ".github",
    ".gemini",
    ".claude",
    ".claude-plugin",
    ".codex",
    "node_modules",
    "__pycache__",
}

DOMAIN_TRANSLATIONS = {
    "Business & Growth": "业务与增长",
    "C-Level Advisory": "C-Level 咨询",
    "Engineering - Core": "工程（核心）",
    "Engineering - POWERFUL": "工程 - POWERFUL",
    "Engineering Team": "工程团队",
    "Finance": "财务",
    "Marketing": "营销",
    "Product": "产品",
    "Product Team": "产品团队",
    "Project Management": "项目管理",
    "RA/QM": "RA/QM",
    "Regulatory & Quality": "法规与质量",
}

DOCS_SKILL_META_RE = re.compile(
    r"\*\*Domain:\*\*\s*(?P<domain>.*?)\s*\|\s*\*\*Skill:\*\*\s*`(?P<skill>.*?)`\s*\|\s*\*\*Source:\*\*\s*\[`(?P<source>.*?)`\]\((?P<url>.*?)\)"
)


PROMPT_RULES = """你是技术文档翻译助手。请将我提供的 Markdown 翻译为简体中文，要求：
1. 保留原有 Markdown 结构、标题层级、列表、表格、代码块、HTML 片段、YAML frontmatter。
2. 仅翻译面向人类阅读的自然语言；命令名、文件路径、URL、代码、标识符、slash command、仓库目录名保持不变。
3. frontmatter 中 `name`、`tags`、`agents`、版本号等机器可读值保持不变；`title`、`description`、`summary` 等面向读者的文案可翻译其值，但不要改字段名。
4. 文风准确、自然，不删减内容，也不要补充原文没有的信息。
5. 仅输出翻译后的 Markdown，不要额外解释。
"""


def build_prompt_input(src_text: str, partial: bool = False) -> str:
    intro = "下面是一份完整 Markdown 文档。" if not partial else "下面是同一 Markdown 文档中的一个片段，请只翻译这个片段并保持片段结构不变。"
    return f"{PROMPT_RULES}\n{intro}\n\n--- 原文开始 ---\n{src_text}\n--- 原文结束 ---\n"


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def load_state(path: Path) -> dict:
    if not path.exists():
        return {"files": {}}
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except Exception:
        return {"files": {}}


def save_state(path: Path, state: dict) -> None:
    path.write_text(json.dumps(state, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def get_upstream_head(upstream: Path) -> str:
    try:
        result = subprocess.run(
            ["git", "-C", str(upstream), "rev-parse", "HEAD"],
            check=True,
            capture_output=True,
            text=True,
        )
        return result.stdout.strip()
    except Exception:
        return ""


def should_include(rel_path: Path) -> bool:
    parts = rel_path.parts
    if any(part in EXCLUDED_DIRS for part in parts[:-1]):
        return False
    if any(part.startswith(".git") for part in parts[:-1]):
        return False
    if len(parts) == 1 and rel_path.suffix == ".md":
        return True
    if rel_path.name == "SKILL.md":
        return True
    if rel_path.name == "README.md":
        return True
    if parts and parts[0] == "docs" and rel_path.suffix == ".md":
        return True
    if parts and parts[0] in {"agents", "commands"} and rel_path.suffix == ".md":
        return True
    return False


def iter_markdown_files(upstream: Path):
    selected = []
    for dirpath, dirnames, filenames in os.walk(upstream):
        dirnames[:] = [
            d for d in dirnames if d not in EXCLUDED_DIRS and not d.startswith(".git")
        ]
        base = Path(dirpath)
        for name in filenames:
            if not name.endswith(".md"):
                continue
            src = base / name
            rel = src.relative_to(upstream)
            if should_include(rel):
                selected.append(rel)
    return sorted(selected)


def normalize_output(text: str) -> str:
    out = text.replace("\r\n", "\n")
    stripped = out.strip()
    if stripped.startswith("```markdown\n") and stripped.endswith("\n```"):
        out = stripped[len("```markdown\n") : -len("\n```")]
    elif stripped.startswith("```md\n") and stripped.endswith("\n```"):
        out = stripped[len("```md\n") : -len("\n```")]
    elif stripped.startswith("```\n") and stripped.endswith("\n```"):
        out = stripped[len("```\n") : -len("\n```")]
    else:
        out = out.lstrip("\n")
    return out.rstrip() + "\n"


def split_frontmatter(text: str):
    match = re.match(r"\A(---\n.*?\n---\n(?:\n)?)", text, flags=re.S)
    if match:
        return match.group(1), text[match.end() :]
    return "", text


def extract_first_h1(text: str) -> str:
    for line in text.splitlines():
        if line.startswith("# "):
            return line[2:].strip()
    return ""


def extract_frontmatter_value(text: str, key: str) -> str:
    frontmatter, _ = split_frontmatter(text)
    if not frontmatter:
        return ""
    match = re.search(rf"^\s*{re.escape(key)}:\s*\"(.*)\"\s*$", frontmatter, flags=re.M)
    if match:
        return match.group(1)
    return ""


def translate_index_description_cell(text: str) -> str:
    return re.sub(r"\(sub-skill of (`[^`]+`)\)", r"（\1 的子技能）", text)


def render_docs_skill_index_page(out_root: Path, rel: Path, src_text: str) -> str | None:
    domain_key = rel.parent.name
    domain_label = DOMAIN_TRANSLATIONS.get(extract_first_h1(src_text).removesuffix(" Skills"), "")
    if not domain_label:
        domain_label = DOMAIN_TRANSLATIONS.get(
            {
                "business-growth": "Business & Growth",
                "c-level-advisor": "C-Level Advisory",
                "engineering": "Engineering - POWERFUL",
                "engineering-team": "Engineering - Core",
                "finance": "Finance",
                "marketing-skill": "Marketing",
                "product-team": "Product",
                "project-management": "Project Management",
                "ra-qm-team": "RA/QM",
            }.get(domain_key, domain_key),
            domain_key,
        )

    count_match = re.search(r"^(\d+) skills in this domain\.$", src_text, flags=re.M)
    count_line = f"此领域共有 {count_match.group(1)} 个技能。" if count_match else ""

    rows = []
    row_re = re.compile(r"^\|\s*\[(?P<label>.*?)\]\((?P<href>[^)]+)\)\s*\|\s*(?P<desc>.*?)\s*\|\s*$")
    for line in src_text.splitlines():
        match = row_re.match(line)
        if not match:
            continue
        href = match.group("href")
        translated_path = out_root / "docs" / "skills" / domain_key / href
        translated_label = match.group("label")
        if translated_path.exists():
            translated_text = translated_path.read_text(encoding="utf-8")
            translated_label = extract_frontmatter_value(translated_text, "title") or extract_first_h1(translated_text) or translated_label
        desc = translate_index_description_cell(match.group("desc"))
        rows.append(f"| [{translated_label}]({href}) | {desc} |")

    if not rows:
        return None

    title = f"{domain_label}技能"
    description = f"适用于 Claude Code、OpenAI Codex 和 OpenClaw 的全部{domain_label}技能。"
    parts = [
        "---",
        f"title: {json.dumps(title, ensure_ascii=False)}",
        f"description: {json.dumps(description, ensure_ascii=False)}",
        "---",
        "",
        f"# {title}",
        "",
    ]
    if count_line:
        parts.extend([count_line, ""])
    parts.extend([
        "| 技能 | 说明 |",
        "|------|------|",
        *rows,
        "",
    ])
    return "\n".join(parts)


def render_docs_skill_page(out_root: Path, src_text: str) -> str | None:
    meta = DOCS_SKILL_META_RE.search(src_text)
    if not meta:
        return None

    source_rel = meta.group("source")
    source_url = meta.group("url")
    skill_slug = meta.group("skill")
    domain_label = DOMAIN_TRANSLATIONS.get(meta.group("domain"), meta.group("domain"))

    translated_source = out_root / source_rel
    if not translated_source.exists():
        return None

    translated_source_text = translated_source.read_text(encoding="utf-8")
    _, body = split_frontmatter(translated_source_text)
    body = body.lstrip("\n")
    title = extract_first_h1(body) or skill_slug
    description = f"{title} - 来自{domain_label}领域的 Claude Code 技能。"

    header = (
        f"---\n"
        f"title: {json.dumps(title, ensure_ascii=False)}\n"
        f"description: {json.dumps(description, ensure_ascii=False)}\n"
        f"---\n\n"
        f"# {title}\n\n"
        f"**领域：** {domain_label} | **技能：** `{skill_slug}` | **来源：** [`{source_rel}`]({source_url})\n\n"
        f"---\n\n\n"
    )
    return header + body.rstrip() + "\n"


def split_blocks(text: str):
    if not text:
        return []
    blocks = []
    current = []
    in_code = False
    fence = None
    for line in text.splitlines(keepends=True):
        stripped = line.strip()
        if stripped.startswith("```") or stripped.startswith("~~~"):
            marker = stripped[:3]
            if not in_code:
                in_code = True
                fence = marker
            elif marker == fence:
                in_code = False
                fence = None
        current.append(line)
        if not in_code and stripped == "":
            blocks.append("".join(current))
            current = []
    if current:
        blocks.append("".join(current))
    return blocks


def split_large_text(text: str, max_chars: int):
    if len(text) <= max_chars:
        return [text]
    chunks = []
    current = ""
    for line in text.splitlines(keepends=True):
        if current and len(current) + len(line) > max_chars:
            chunks.append(current)
            current = line
        else:
            current += line
    if current:
        chunks.append(current)
    return chunks


def chunk_markdown(text: str, target_chars: int = 5000, max_chars: int = 7000):
    frontmatter, body = split_frontmatter(text)
    blocks = split_blocks(body)
    merged = []
    current = ""
    for block in blocks:
        if current and len(current) + len(block) > target_chars:
            merged.append(current)
            current = block
        else:
            current += block
    if current:
        merged.append(current)
    if not merged:
        merged = [""]
    merged[0] = frontmatter + merged[0]

    chunks = []
    for item in merged:
        chunks.extend(split_large_text(item, max_chars))
    return [chunk for chunk in chunks if chunk]


def translate_text(src_text: str, timeout_sec: int, partial: bool = False) -> str:
    prompt_input = build_prompt_input(src_text, partial=partial)
    result = subprocess.run(
        ["gemini", "-p", "请按要求翻译输入内容。", "--output-format", "text"],
        input=prompt_input,
        capture_output=True,
        text=True,
        timeout=timeout_sec,
        check=False,
    )
    if result.returncode != 0:
        stderr = result.stderr.strip() or result.stdout.strip()
        raise RuntimeError(stderr or f"gemini exited with {result.returncode}")
    output = normalize_output(result.stdout)
    if not output.strip():
        raise RuntimeError("empty output from gemini")
    return output


def translate_markdown(src_text: str, timeout_sec: int) -> str:
    if len(src_text) <= 7000:
        return translate_text(src_text, timeout_sec, partial=False)

    chunks = chunk_markdown(src_text)
    if len(chunks) <= 1:
        return translate_text(src_text, timeout_sec, partial=False)

    translated = []
    for chunk in chunks:
        translated.append(translate_text(chunk, timeout_sec, partial=True))
    return "".join(translated)


def translate_one(upstream: Path, out_root: Path, rel: Path, timeout_sec: int, retries: int):
    src = upstream / rel
    dst = out_root / rel
    src_text = src.read_text(encoding="utf-8")
    if rel.parts[:2] == ("docs", "skills") and rel.name == "index.md":
        rendered = render_docs_skill_index_page(out_root, rel, src_text)
        if rendered:
            dst.parent.mkdir(parents=True, exist_ok=True)
            dst.write_text(rendered, encoding="utf-8")
            return rel.as_posix()
    if rel.parts[:2] == ("docs", "skills") and rel.name != "index.md":
        rendered = render_docs_skill_page(out_root, src_text)
        if rendered:
            dst.parent.mkdir(parents=True, exist_ok=True)
            dst.write_text(rendered, encoding="utf-8")
            return rel.as_posix()
    last_error = None
    for attempt in range(1, retries + 1):
        try:
            translated = translate_markdown(src_text, timeout_sec)
            dst.parent.mkdir(parents=True, exist_ok=True)
            dst.write_text(translated, encoding="utf-8")
            return rel.as_posix()
        except Exception as exc:
            last_error = exc
            if attempt < retries:
                time.sleep(min(8, attempt * 2))
    raise RuntimeError(f"{rel.as_posix()}: {last_error}")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Translate selected claude-skills Markdown files into Simplified Chinese via Gemini."
    )
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--incremental", action="store_true", help="Only translate changed files")
    mode.add_argument("--full", action="store_true", help="Translate all selected files")
    parser.add_argument(
        "--upstream",
        default="/path/to/claude-skills",
        help="Path to local upstream claude-skills repository",
    )
    parser.add_argument("--jobs", type=int, default=4, help="Number of parallel Gemini workers")
    parser.add_argument("--timeout", type=int, default=600, help="Per-file Gemini timeout in seconds")
    parser.add_argument("--retries", type=int, default=3, help="Retry count per file")
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    mode = "incremental" if not args.full else "full"

    root = Path(__file__).resolve().parent.parent
    upstream = Path(args.upstream).resolve()
    out_root = root / "translations"
    state_path = root / ".translation-state.json"

    if not upstream.is_dir():
        print(f"Upstream dir not found: {upstream}", file=sys.stderr)
        return 1

    files = iter_markdown_files(upstream)
    state = load_state(state_path)
    known = state.get("files") or {}

    to_process = []
    skipped = 0
    adopted = 0
    for rel in files:
        rel_key = rel.as_posix()
        src_sha = sha256_file(upstream / rel)
        old_sha = ((known.get(rel_key) or {}).get("src_sha256"))
        existing_output = (out_root / rel).exists()
        if mode == "incremental" and old_sha == src_sha:
            skipped += 1
            continue
        if mode == "incremental" and not old_sha and existing_output:
            state.setdefault("files", {}).setdefault(rel_key, {})["src_sha256"] = src_sha
            adopted += 1
            skipped += 1
            continue
        to_process.append((rel, src_sha))

    out_root.mkdir(parents=True, exist_ok=True)
    print(f"selected files: {len(files)}")
    print(f"to translate: {len(to_process)}")
    print(f"skipped: {skipped}")
    print(f"adopted existing outputs: {adopted}")

    if adopted:
        save_state(state_path, state)

    translated = 0
    failures = []
    lock = threading.Lock()

    if to_process:
        with concurrent.futures.ThreadPoolExecutor(max_workers=max(1, args.jobs)) as executor:
            future_map = {
                executor.submit(
                    translate_one,
                    upstream,
                    out_root,
                    rel,
                    args.timeout,
                    args.retries,
                ): (rel, src_sha)
                for rel, src_sha in to_process
            }
            total = len(future_map)
            done = 0
            for future in concurrent.futures.as_completed(future_map):
                rel, src_sha = future_map[future]
                done += 1
                try:
                    rel_key = future.result()
                    with lock:
                        state.setdefault("files", {}).setdefault(rel_key, {})["src_sha256"] = src_sha
                        translated += 1
                        save_state(state_path, state)
                    print(f"[{done}/{total}] translated: {rel_key}")
                except Exception as exc:
                    failures.append(str(exc))
                    print(f"[{done}/{total}] failed: {exc}", file=sys.stderr)

    head = get_upstream_head(upstream)
    if head:
        state["upstream_repo_head"] = head

    save_state(state_path, state)

    print(f"done, translated files: {translated}, skipped: {skipped}, mode: {mode}")
    print(f"state file: {state_path}")

    if failures:
        print("failures:", file=sys.stderr)
        for item in failures:
            print(f"- {item}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
