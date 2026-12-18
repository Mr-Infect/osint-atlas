"""Integration tests for curriculum validator, ACH scorer, and all Phase 1 labs."""

from __future__ import annotations

import re
import subprocess
import sys
from pathlib import Path

from osint_atlas.curriculum_validator import validate_repository
from osint_atlas.docs_sync import MODULE_DIRS

REPO_ROOT = Path(__file__).resolve().parent.parent
LINK_RE = re.compile(r"\[[^\]]+\]\(([^)]+)\)")


def test_curriculum_validation_passes() -> None:
    report = validate_repository(REPO_ROOT)
    assert report.ok, f"Curriculum validation errors: {report.errors}"
    assert report.objectives_total == 6
    assert report.sec497_topics_total >= 25
    assert report.labs_verified >= 15
    assert report.questions_total >= 96


def test_internal_markdown_links_resolve() -> None:
    broken: list[tuple[str, str]] = []
    for mod_dir, _label in MODULE_DIRS:
        for md in sorted((REPO_ROOT / mod_dir).rglob("*.md")):
            txt = md.read_text(encoding="utf-8")
            for match in LINK_RE.finditer(txt):
                target = match.group(1)
                if target.startswith(("http://", "https://", "#", "mailto:")):
                    continue
                path_part = target.partition("#")[0]
                if not path_part:
                    continue
                if not (md.parent / path_part).resolve().exists():
                    broken.append((str(md.relative_to(REPO_ROOT)), target))
    assert not broken, f"Broken internal Markdown links: {broken}"


def test_phase_1_labs_end_to_end() -> None:
    py = sys.executable

    # Lab 00-01
    lab01 = (
        REPO_ROOT / "00-course-orientation/labs/lab-00-01-research-workspace-and-hash-verification"
    )
    subprocess.run([py, str(lab01 / "scripts/setup_lab.py")], cwd=REPO_ROOT, check=True)
    subprocess.run([py, str(lab01 / "scripts/verify_lab.py")], cwd=REPO_ROOT, check=True)

    # Lab 00-02
    lab02 = (
        REPO_ROOT
        / "00-course-orientation/labs/lab-00-02-investigation-notebook-and-evidence-workflow"
    )
    subprocess.run([py, str(lab02 / "scripts/setup_lab.py")], cwd=REPO_ROOT, check=True)
    subprocess.run(
        [
            py,
            "-m",
            "osint_atlas.manifest_gen",
            "create",
            str(REPO_ROOT / "lab-work/lab-00-02/evidence/raw"),
            "--case-id",
            "CASE-2026-ATLAS-002",
            "--collector",
            "pytest-runner",
        ],
        cwd=REPO_ROOT,
        check=True,
    )
    subprocess.run([py, str(lab02 / "scripts/verify_lab.py")], cwd=REPO_ROOT, check=True)

    # Lab 01-01
    lab11 = (
        REPO_ROOT / "01-intelligence-fundamentals/labs/lab-01-01-admiralty-grading-and-ach-triage"
    )
    subprocess.run([py, str(lab11 / "scripts/setup_lab.py")], cwd=REPO_ROOT, check=True)
    subprocess.run([py, str(lab11 / "scripts/verify_lab.py")], cwd=REPO_ROOT, check=True)
