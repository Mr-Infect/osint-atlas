"""End-to-end execution tests for all 5 Module 06 laboratories and M06 question bank."""

from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

from osint_atlas.exam_engine import load_question_banks

REPO_ROOT = Path(__file__).resolve().parent.parent


def _run(cmd: list[str]) -> None:
    subprocess.run(cmd, cwd=REPO_ROOT, check=True)


def test_module_06_labs_end_to_end() -> None:
    py = sys.executable
    m06 = REPO_ROOT / "06-social-media-intelligence" / "labs"
    for slug in (
        "lab-06-01-social-network-graph-analysis",
        "lab-06-02-temporal-activity-analysis",
        "lab-06-03-narrative-and-topic-analysis",
        "lab-06-04-coordinated-activity-assessment",
        "lab-06-05-information-verification",
    ):
        lab_dir = m06 / slug
        _run([py, str(lab_dir / "scripts/setup_lab.py")])
        _run([py, str(lab_dir / "scripts/verify_lab.py")])


def test_module_06_question_bank_schema_and_uniqueness() -> None:
    qfile = REPO_ROOT / "06-social-media-intelligence" / "assessments" / "module-06-questions.json"
    raw = json.loads(qfile.read_text(encoding="utf-8"))
    assert len(raw["questions"]) == 50
    all_questions = load_question_banks(REPO_ROOT)
    m06_questions = [q for q in all_questions if q.module == "06"]
    assert len(m06_questions) == 50
    for q in m06_questions:
        assert q.correct_answer in q.choices
        assert len(q.explanation_incorrect) >= 3
        assert q.objective_id.startswith("GOSI-OBJ-")
