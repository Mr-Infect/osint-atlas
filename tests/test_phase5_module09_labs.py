"""End-to-end execution tests for all 5 Module 09 labs and M09 question bank."""

from __future__ import annotations

import json
import shutil
import subprocess
import sys
from pathlib import Path

from osint_atlas.exam_engine import load_question_banks

REPO_ROOT = Path(__file__).resolve().parent.parent


def _run(cmd: list[str]) -> None:
    subprocess.run(cmd, cwd=REPO_ROOT, check=True)


def test_module_09_labs_end_to_end() -> None:
    py = sys.executable
    m09 = REPO_ROOT / "09-business-and-corporate-intelligence" / "labs"
    try:
        for slug in (
            "lab-09-01-corporate-registration-and-entity-verification",
            "lab-09-02-corporate-ownership-and-subsidiary-graph-analysis",
            "lab-09-03-public-financial-statement-interpretation",
            "lab-09-04-vendor-due-diligence-and-supply-chain-risk",
            "lab-09-05-corporate-impersonation-and-digital-exposure",
        ):
            ld = m09 / slug
            _run([py, str(ld / "scripts/setup_lab.py")])
            _run([py, str(ld / "scripts/verify_lab.py")])
    finally:
        for i in range(1, 6):
            shutil.rmtree(REPO_ROOT / "lab-work" / f"lab-09-0{i}", ignore_errors=True)


def test_module_09_question_bank_schema_and_uniqueness() -> None:
    qfile = (
        REPO_ROOT
        / "09-business-and-corporate-intelligence"
        / "assessments"
        / "module-09-questions.json"
    )
    raw = json.loads(qfile.read_text(encoding="utf-8"))
    assert len(raw["questions"]) == 40
    all_qs = load_question_banks(REPO_ROOT)
    m09_qs = [q for q in all_qs if q.module == "09"]
    assert len(m09_qs) == 40
    assert len({q.id for q in m09_qs}) == 40
    for q in m09_qs:
        assert q.correct_answer in q.choices
        assert len(q.explanation_incorrect) >= 3
        for ref in q.lesson_references:
            assert (REPO_ROOT / ref).exists(), f"Missing lesson ref: {ref}"
