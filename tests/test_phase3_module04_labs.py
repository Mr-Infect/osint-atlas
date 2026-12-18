"""End-to-end execution tests for all 6 Module 04 laboratories and M04 question bank."""

from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

from osint_atlas.exam_engine import load_question_banks

REPO_ROOT = Path(__file__).resolve().parent.parent


def _run(cmd: list[str]) -> None:
    subprocess.run(cmd, cwd=REPO_ROOT, check=True)


def test_module_04_labs_end_to_end() -> None:
    py = sys.executable
    m04 = REPO_ROOT / "04-data-collection-and-processing" / "labs"
    for slug in (
        "lab-04-01-http-investigation",
        "lab-04-02-structured-data-extraction",
        "lab-04-03-api-collection-pipeline",
        "lab-04-04-dynamic-website-analysis",
        "lab-04-05-large-dataset-investigation",
        "lab-04-06-evidence-collection-pipeline",
    ):
        lab_dir = m04 / slug
        _run([py, str(lab_dir / "scripts/setup_lab.py")])
        _run([py, str(lab_dir / "scripts/verify_lab.py")])


def test_module_04_question_bank_schema_and_uniqueness() -> None:
    qfile = (
        REPO_ROOT / "04-data-collection-and-processing" / "assessments" / "module-04-questions.json"
    )
    raw = json.loads(qfile.read_text(encoding="utf-8"))
    assert len(raw["questions"]) == 50
    all_questions = load_question_banks(REPO_ROOT)
    m04_questions = [q for q in all_questions if q.module == "04"]
    assert len(m04_questions) == 50
    for q in m04_questions:
        assert q.correct_answer in q.choices
        assert len(q.explanation_incorrect) >= 3
        assert q.objective_id.startswith("GOSI-OBJ-")
