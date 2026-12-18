"""End-to-end execution tests for all 8 Module 08 laboratories and M08 question bank."""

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


def test_module_08_labs_end_to_end() -> None:
    py = sys.executable
    m08 = REPO_ROOT / "08-network-and-infrastructure-osint" / "labs"
    try:
        for slug in (
            "lab-08-01-ip-addressing-and-infrastructure-mapping",
            "lab-08-02-dns-investigation",
            "lab-08-03-historical-dns-and-rdap-correlation",
            "lab-08-04-asn-and-bgp-analysis",
            "lab-08-05-tls-and-certificate-analysis",
            "lab-08-06-certificate-transparency-investigation",
            "lab-08-07-email-header-and-authentication-forensics",
            "lab-08-08-authorized-organizational-exposure-assessment",
        ):
            lab_dir = m08 / slug
            _run([py, str(lab_dir / "scripts/setup_lab.py")])
            _run([py, str(lab_dir / "scripts/verify_lab.py")])
    finally:
        for i in range(1, 9):
            shutil.rmtree(REPO_ROOT / "lab-work" / f"lab-08-0{i}", ignore_errors=True)
        lab_work = REPO_ROOT / "lab-work"
        if lab_work.is_dir() and not any(lab_work.iterdir()):
            lab_work.rmdir()


def test_module_08_question_bank_schema_and_uniqueness() -> None:
    qfile = (
        REPO_ROOT
        / "08-network-and-infrastructure-osint"
        / "assessments"
        / "module-08-questions.json"
    )
    raw = json.loads(qfile.read_text(encoding="utf-8"))
    assert len(raw["questions"]) == 60
    all_questions = load_question_banks(REPO_ROOT)
    m08_questions = [q for q in all_questions if q.module == "08"]
    assert len(m08_questions) == 60
    assert len({q.id for q in m08_questions}) == 60
    for q in m08_questions:
        assert q.correct_answer in q.choices
        assert len(q.explanation_incorrect) >= 3
        assert q.objective_id.startswith("GOSI-OBJ-")
        for ref in q.lesson_references:
            assert (REPO_ROOT / ref).exists(), f"Missing lesson ref: {ref}"
