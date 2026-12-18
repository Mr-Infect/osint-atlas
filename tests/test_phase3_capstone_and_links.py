"""End-to-end tests for Phase 3 Mini-Capstone, dataset manifests, and internal links."""

from __future__ import annotations

import re
import subprocess
import sys
from pathlib import Path

from osint_atlas.evidence_hash import verify_hash_list
from osint_atlas.exam_engine import load_question_banks

REPO_ROOT = Path(__file__).resolve().parent.parent
LINK_RE = re.compile(r"\[[^\]]+\]\(([^)]+)\)")


def test_capstone_phase_03_end_to_end() -> None:
    cap_dir = (
        REPO_ROOT / "16-capstone-investigations" / "capstone-phase-03-intelligence-data-pipeline"
    )
    subprocess.run(
        [sys.executable, str(cap_dir / "scripts/setup_lab.py")], cwd=REPO_ROOT, check=True
    )
    subprocess.run(
        [sys.executable, str(cap_dir / "scripts/verify_lab.py")], cwd=REPO_ROOT, check=True
    )


def test_committed_phase3_dataset_manifests_verify() -> None:
    m05_manifest = (
        REPO_ROOT
        / "05-digital-identity-investigations"
        / "datasets"
        / "synthetic-identities-small"
        / "manifest.json"
    )
    m06_manifest = (
        REPO_ROOT
        / "06-social-media-intelligence"
        / "datasets"
        / "synthetic-social-small"
        / "manifest.json"
    )
    for manifest in (m05_manifest, m06_manifest):
        ok, msgs = verify_hash_list(manifest)
        assert ok, f"Manifest verification failed for {manifest}: {msgs}"


def test_full_question_bank_no_duplicates() -> None:
    questions = load_question_banks(REPO_ROOT)
    assert len(questions) >= 246
    ids = [q.id for q in questions]
    prompts = [q.question.strip().lower() for q in questions]
    assert len(ids) == len(set(ids)), "Duplicate question IDs detected"
    assert len(prompts) == len(set(prompts)), "Duplicate question text detected"


def test_phase3_markdown_internal_links_resolve() -> None:
    roots = (
        REPO_ROOT / "04-data-collection-and-processing",
        REPO_ROOT / "05-digital-identity-investigations",
        REPO_ROOT / "06-social-media-intelligence",
        REPO_ROOT / "16-capstone-investigations",
    )
    broken: list[str] = []
    for root in roots:
        for md in root.rglob("*.md"):
            text = md.read_text(encoding="utf-8")
            # Ignore fenced code blocks so sample snippets are not parsed as links
            stripped = re.sub(r"```.*?```", "", text, flags=re.DOTALL)
            for match in LINK_RE.finditer(stripped):
                target = match.group(1)
                if target.startswith(("http://", "https://", "#", "mailto:")):
                    continue
                path_part, _, _ = target.partition("#")
                if not path_part:
                    continue
                resolved = (md.parent / path_part).resolve()
                if not resolved.exists():
                    broken.append(f"{md.relative_to(REPO_ROOT)} -> {target}")
    assert not broken, f"Broken internal links found: {broken}"
