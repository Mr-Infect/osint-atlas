"""Integration tests for Module 14 reporting labs/bank and Capstone P6-01."""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

from osint_atlas.curriculum_validator import REQUIRED_LAB_FILES, validate_question_bank

REPO_ROOT = Path(__file__).resolve().parents[1]
M14_DIR = REPO_ROOT / "14-professional-intelligence-reporting"
CAP6_DIR = REPO_ROOT / "16-capstone-investigations" / "capstone-phase-06-all-source-intelligence"


def test_module14_all_5_labs_and_40_questions() -> None:
    labs = sorted((M14_DIR / "labs").glob("lab-14-*"))
    assert len(labs) == 5
    for lab in labs:
        subprocess.run(
            [sys.executable, str(lab / "scripts" / "setup_lab.py")], cwd=REPO_ROOT, check=True
        )
        res = subprocess.run(
            [sys.executable, str(lab / "scripts" / "verify_lab.py")],
            cwd=REPO_ROOT,
            capture_output=True,
            text=True,
            check=True,
        )
        assert "PASS:" in res.stdout

    seen_ids: set[str] = set()
    seen_stems: set[str] = set()
    assert (
        validate_question_bank(
            M14_DIR / "assessments" / "module-14-questions.json", seen_ids, seen_stems
        )
        == []
    )
    assert len(seen_ids) == 40


def test_phase6_all_source_capstone() -> None:
    for req in REQUIRED_LAB_FILES:
        assert (CAP6_DIR / req).is_file(), f"Missing {req}"
    assert (CAP6_DIR / "rubric.md").is_file()
    assert (CAP6_DIR / "example_report.md").is_file()
    subprocess.run(
        [sys.executable, str(CAP6_DIR / "scripts" / "setup_lab.py")], cwd=REPO_ROOT, check=True
    )
    res = subprocess.run(
        [sys.executable, str(CAP6_DIR / "scripts" / "verify_lab.py")],
        cwd=REPO_ROOT,
        capture_output=True,
        text=True,
        check=True,
    )
    assert "PASS:" in res.stdout
