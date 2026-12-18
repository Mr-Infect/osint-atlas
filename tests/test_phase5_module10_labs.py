"""Integration tests for Module 10 Dark Web labs, Cyber Range, and assessment banks."""

from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

from osint_atlas.curriculum_validator import validate_question_bank

REPO_ROOT = Path(__file__).resolve().parents[1]
M10_DIR = REPO_ROOT / "10-dark-web-intelligence"


def test_module10_cyber_range_verification() -> None:
    res = subprocess.run(
        [sys.executable, str(M10_DIR / "cyber-range" / "scripts" / "verify_range.py")],
        cwd=REPO_ROOT,
        capture_output=True,
        text=True,
        check=True,
    )
    assert "[PASS]" in res.stdout


def test_module10_all_14_labs_setup_and_verify() -> None:
    labs = sorted((M10_DIR / "labs").glob("lab-10-*"))
    assert len(labs) == 14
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


def test_module10_question_banks_and_held_out_exam() -> None:
    q_main = M10_DIR / "assessments" / "module-10-questions.json"
    q_spec = M10_DIR / "assessments" / "dark-web-specialization-exam.json"
    assert q_main.is_file() and q_spec.is_file()

    seen_ids: set[str] = set()
    seen_stems: set[str] = set()
    assert validate_question_bank(q_main, seen_ids, seen_stems) == []
    assert len(seen_ids) == 120
    assert validate_question_bank(q_spec, seen_ids, seen_stems) == []
    assert len(seen_ids) == 160

    spec_data = json.loads(q_spec.read_text(encoding="utf-8"))
    assert len(spec_data["questions"]) == 40
