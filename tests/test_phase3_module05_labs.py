"""End-to-end execution tests for all 4 Module 05 laboratories and M05 question bank."""

from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

from osint_atlas.exam_engine import load_question_banks

REPO_ROOT = Path(__file__).resolve().parent.parent


def _run(cmd: list[str]) -> None:
    subprocess.run(cmd, cwd=REPO_ROOT, check=True)


def test_module_05_labs_end_to_end() -> None:
    py = sys.executable
    m05 = REPO_ROOT / "05-digital-identity-investigations" / "labs"
    for slug in (
        "lab-05-01-identity-collision-investigation",
        "lab-05-02-entity-resolution-engineering",
        "lab-05-03-account-authenticity-assessment",
        "lab-05-04-authorized-exposure-assessment",
    ):
        lab_dir = m05 / slug
        _run([py, str(lab_dir / "scripts/setup_lab.py")])
        _run([py, str(lab_dir / "scripts/verify_lab.py")])


def test_module_05_question_bank_schema_and_uniqueness() -> None:
    qfile = (
        REPO_ROOT
        / "05-digital-identity-investigations"
        / "assessments"
        / "module-05-questions.json"
    )
    raw = json.loads(qfile.read_text(encoding="utf-8"))
    assert len(raw["questions"]) == 50
    all_questions = load_question_banks(REPO_ROOT)
    m05_questions = [q for q in all_questions if q.module == "05"]
    assert len(m05_questions) == 50
    for q in m05_questions:
        assert q.correct_answer in q.choices
        assert len(q.explanation_incorrect) >= 3
        assert q.objective_id.startswith("GOSI-OBJ-")
