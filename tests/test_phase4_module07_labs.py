"""End-to-end execution tests for all 8 Module 07 laboratories and M07 question bank."""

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


def test_module_07_labs_end_to_end() -> None:
    py = sys.executable
    m07 = REPO_ROOT / "07-image-video-and-geospatial-osint" / "labs"
    try:
        for slug in (
            "lab-07-01-image-metadata-investigation",
            "lab-07-02-image-hashing-and-duplicate-detection",
            "lab-07-03-image-manipulation-verification",
            "lab-07-04-video-evidence-reconstruction",
            "lab-07-05-ocr-and-audio-transcription",
            "lab-07-06-coordinate-systems-and-gis",
            "lab-07-07-satellite-imagery-interpretation",
            "lab-07-08-multimedia-verification-investigation",
        ):
            lab_dir = m07 / slug
            _run([py, str(lab_dir / "scripts/setup_lab.py")])
            _run([py, str(lab_dir / "scripts/verify_lab.py")])
    finally:
        for i in range(1, 9):
            shutil.rmtree(REPO_ROOT / "lab-work" / f"lab-07-0{i}", ignore_errors=True)
        lab_work = REPO_ROOT / "lab-work"
        if lab_work.is_dir() and not any(lab_work.iterdir()):
            lab_work.rmdir()


def test_module_07_question_bank_schema_and_uniqueness() -> None:
    qfile = (
        REPO_ROOT
        / "07-image-video-and-geospatial-osint"
        / "assessments"
        / "module-07-questions.json"
    )
    raw = json.loads(qfile.read_text(encoding="utf-8"))
    assert len(raw["questions"]) == 60
    all_questions = load_question_banks(REPO_ROOT)
    m07_questions = [q for q in all_questions if q.module == "07"]
    assert len(m07_questions) == 60
    ids = {q.id for q in m07_questions}
    assert len(ids) == 60
    for q in m07_questions:
        assert q.correct_answer in q.choices
        assert len(q.explanation_incorrect) >= 3
        assert q.objective_id.startswith("GOSI-OBJ-")
        for ref in q.lesson_references:
            assert (REPO_ROOT / ref).exists(), f"Missing lesson ref: {ref}"
