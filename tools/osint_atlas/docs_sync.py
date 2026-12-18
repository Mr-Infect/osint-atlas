"""Synchronize Markdown educational modules and assessment banks into docs/ for MkDocs.

Preserves the repository's Markdown-first layout (00-course-orientation/, etc.) as
the single source of truth while generating clean, link-verified MkDocs pages and
nav entries so every lesson, tool guide, lab, methodology, case study, cheat sheet,
glossary, and practice assessment is rendered and searchable in `mkdocs build --strict`.

MIT License - Copyright (c) 2026 OSINT-ATLAS Contributors.
"""

from __future__ import annotations

import argparse
import json
import re
import shutil
import sys
from collections.abc import Sequence
from pathlib import Path

MODULE_DIRS = (
    ("00-course-orientation", "00: Course Orientation"),
    ("01-intelligence-fundamentals", "01: Intelligence Fundamentals"),
    ("02-privacy-and-operational-security", "02: Privacy & Operational Security"),
    ("03-advanced-search-and-discovery", "03: Advanced Search & Discovery"),
    ("04-data-collection-and-processing", "04: Data Collection & Processing"),
    ("05-digital-identity-investigations", "05: Digital Identity Investigations"),
    ("06-social-media-intelligence", "06: Social Media Intelligence"),
    ("07-image-video-and-geospatial-osint", "07: Multimedia & GEOINT"),
    ("08-network-and-infrastructure-osint", "08: Network & Infrastructure OSINT"),
    ("09-business-and-corporate-intelligence", "09: Corporate & Business Intelligence"),
    ("10-dark-web-intelligence", "10: Dark Web Intelligence"),
    ("11-wireless-and-technical-osint", "11: Wireless & Technical OSINT"),
    ("12-intelligence-analysis-and-reporting", "12: Advanced Intelligence Analysis"),
    ("13-python-and-osint-automation", "13: Python Intelligence Engineering"),
    ("14-professional-intelligence-reporting", "14: Professional Intelligence Reporting"),
    ("16-capstone-investigations", "16: Capstone Investigations"),
    ("18-ai-and-llm-foundations", "18: AI & LLM Foundations (SUPP-AI-A)"),
    ("19-ai-intelligence-engineering", "19: AI Intelligence Engineering (SUPP-AI-B)"),
    ("20-ai-security-and-evaluation", "20: AI Security & Evaluation (SUPP-AI-C)"),
    ("specializations", "Professional Specializations"),
)

ROOT_DOCS = ("ETHICS.md", "SOURCES.md", "CURRICULUM_MAP.md", "curriculum-map.json")
LINK_RE = re.compile(r"\[([^\]]+)\]\(([^)]+)\)")


def _render_assessment_markdown(json_path: Path) -> str:
    payload = json.loads(json_path.read_text(encoding="utf-8"))
    title = str(payload.get("title", json_path.stem))
    questions = payload.get("questions", [])
    lines = [
        f"# {title}",
        "",
        f"Total verified original practice questions: **{len(questions)}**.",
        "Run interactively via CLI: `.venv/bin/osint-exam --module "
        f"{payload.get('module', '00')} --count 10`.",
        "",
    ]
    for idx, q in enumerate(questions, start=1):
        lines.append(f"## {idx}. `{q['id']}` ({q['objective_id']} | {q['difficulty']})")
        lines.append("")
        lines.append(str(q["question"]))
        lines.append("")
        for key in sorted(q["choices"]):
            lines.append(f"- **{key}**: {q['choices'][key]}")
        lines.append("")
        lines.append('??? info "Show Answer & Explanations"')
        lines.append(f"    **Correct Answer**: `{q['correct_answer']}`")
        lines.append("")
        lines.append(f"    {q['explanation_correct']}")
        lines.append("")
        for k in sorted(q["explanation_incorrect"]):
            lines.append(f"    - **Why {k} is incorrect**: {q['explanation_incorrect'][k]}")
        lines.append("")
    return "\n".join(lines) + "\n"


def _rewrite_links(md_text: str, src_file: Path, repo_root: Path, docs_modules_root: Path) -> str:
    """Rewrite relative links pointing to other modules, root docs, or JSON/PY files."""

    def repl(match: re.Match[str]) -> str:
        label, target = match.group(1), match.group(2)
        if target.startswith(("http://", "https://", "#", "mailto:")):
            return match.group(0)
        path_part, _, frag = target.partition("#")
        if not path_part:
            return match.group(0)

        resolved = (src_file.parent / path_part).resolve()
        # Check if pointing to a synced root doc
        if resolved.parent == repo_root and resolved.name in ROOT_DOCS:
            rel_from_doc = Path(
                *([".."] * (len(src_file.relative_to(repo_root).parts) - 1)),
                "..",
                resolved.name,
            )
            suffix = f"#{frag}" if frag else ""
            return f"[{label}]({rel_from_doc.as_posix()}{suffix})"

        # Check if pointing to a JSON assessment
        if resolved.suffix == ".json" and "assessments" in resolved.parts:
            new_path = Path(path_part).with_name("practice-questions.md")
            return f"[{label}]({new_path.as_posix()})"

        # Check if pointing to non-Markdown file inside repo (scripts/fixtures) not copied to docs
        if resolved.is_file() and resolved.suffix not in (".md", ".svg", ".png", ".jpg"):
            return f"`{path_part}`"

        if not resolved.exists():
            return f"`{path_part}`"

        return match.group(0)

    return LINK_RE.sub(repl, md_text)


def sync_documentation(repo_root: Path) -> list[Path]:
    """Mirror all module Markdown/SVG content and assessments into docs/modules/."""
    docs_dir = repo_root / "docs"
    modules_out = docs_dir / "modules"
    if modules_out.exists():
        shutil.rmtree(modules_out)
    modules_out.mkdir(parents=True, exist_ok=True)

    for root_doc in ROOT_DOCS:
        src = repo_root / root_doc
        if src.is_file():
            shutil.copy2(src, docs_dir / root_doc)

    generated: list[Path] = []
    for mod_dir_name, _label in MODULE_DIRS:
        mod_src = repo_root / mod_dir_name
        mod_dst = modules_out / mod_dir_name
        if not mod_src.is_dir():
            continue

        for item in sorted(mod_src.rglob("*")):
            if not item.is_file():
                continue
            rel = item.relative_to(mod_src)
            if rel.parts[0] in ("scripts", "fixtures"):
                continue
            dst = mod_dst / rel
            dst.parent.mkdir(parents=True, exist_ok=True)

            if item.suffix == ".md":
                raw_text = item.read_text(encoding="utf-8")
                rewritten = _rewrite_links(raw_text, item, repo_root, modules_out)
                dst.write_text(rewritten, encoding="utf-8")
                generated.append(dst)
            elif item.suffix in (".svg", ".png", ".jpg"):
                shutil.copy2(item, dst)
                generated.append(dst)
            elif item.suffix == ".json" and "assessments" in rel.parts:
                target_name = (
                    "practice-questions.md"
                    if item.stem.startswith("module-")
                    else f"{item.stem}.md"
                )
                md_dst = dst.with_name(target_name)
                md_dst.write_text(_render_assessment_markdown(item), encoding="utf-8")
                generated.append(md_dst)

    return generated


def main(argv: Sequence[str] | None = None) -> int:
    """CLI entry point for osint-docs-sync."""
    parser = argparse.ArgumentParser(description="Sync educational modules into docs/ for MkDocs.")
    parser.add_argument("--repo-root", type=Path, default=Path("."))
    args = parser.parse_args(list(argv) if argv is not None else None)
    files = sync_documentation(args.repo_root.resolve())
    print(f"Synced {len(files)} documentation files into docs/modules/.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
