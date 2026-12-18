"""Integration tests verifying all 7 Module 13 labs and 60 Module 13 questions."""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

from osint_atlas.curriculum_validator import validate_question_bank

REPO_ROOT = Path(__file__).resolve().parents[1]
M13_DIR = REPO_ROOT / "13-python-and-osint-automation"


def test_module13_all_7_labs_setup_and_verify() -> None:
    labs = sorted((M13_DIR / "labs").glob("lab-13-*"))
    assert len(labs) == 7
    for lab in labs:
        setup = lab / "scripts" / "setup_lab.py"
        verify = lab / "scripts" / "verify_lab.py"
        assert setup.is_file() and verify.is_file()
        subprocess.run([sys.executable, str(setup)], cwd=REPO_ROOT, check=True)
        out = subprocess.run(
            [sys.executable, str(verify)],
            cwd=REPO_ROOT,
            capture_output=True,
            text=True,
            check=True,
        )
        assert "PASS:" in out.stdout


def test_module13_question_bank() -> None:
    q_path = M13_DIR / "assessments" / "module-13-questions.json"
    assert q_path.is_file()
    seen_ids: set[str] = set()
    seen_stems: set[str] = set()
    assert validate_question_bank(q_path, seen_ids, seen_stems) == []
    assert len(seen_ids) == 60
