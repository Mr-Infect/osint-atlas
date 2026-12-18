"""Tests for manifest_gen and exam_engine."""

from __future__ import annotations

import json
from pathlib import Path

from osint_atlas.exam_engine import (
    export_result,
    grade_responses,
    load_question_banks,
    select_questions,
)
from osint_atlas.exam_engine import main as exam_main
from osint_atlas.manifest_gen import generate_manifest, write_manifest
from osint_atlas.manifest_gen import main as manifest_main


def test_manifest_create_and_verify_cli(tmp_path: Path) -> None:
    ev_dir = tmp_path / "evidence"
    ev_dir.mkdir()
    (ev_dir / "one.txt").write_text("fact-1\n", encoding="utf-8")
    (ev_dir / "two.json").write_text('{"k": "v"}\n', encoding="utf-8")

    manifest = generate_manifest(ev_dir, case_id="CASE-TEST-01", collector="tester")
    assert manifest["file_count"] == 2
    manifest_file = ev_dir / "manifest.json"
    write_manifest(manifest, manifest_file)

    assert manifest_main(["verify", str(manifest_file)]) == 0


def test_exam_engine_load_grade_and_export(tmp_path: Path) -> None:
    repo_root = Path(__file__).resolve().parent.parent
    questions = load_question_banks(repo_root)
    assert len(questions) >= 16

    sample = select_questions(questions, module_filter="01", count=4, seed=42)
    assert len(sample) == 4

    answers = {q.id: q.correct_answer for q in sample}
    # Force one wrong answer to verify weak objective & distractor reporting
    first = sample[0]
    wrong_choice = next(k for k in first.choices if k != first.correct_answer)
    answers[first.id] = wrong_choice

    result = grade_responses(sample, answers)
    assert result.total_questions == 4
    assert result.correct_count == 3
    assert result.score_percent == 75.0
    assert result.passed_gosi_threshold is True
    assert len(result.weak_objectives) == 1

    out_json = tmp_path / "result.json"
    out_csv = tmp_path / "result.csv"
    export_result(result, out_json, "json")
    export_result(result, out_csv, "csv")
    assert json.loads(out_json.read_text(encoding="utf-8"))["score_percent"] == 75.0
    assert "question_id" in out_csv.read_text(encoding="utf-8")

    answers_file = tmp_path / "answers.json"
    answers_file.write_text(json.dumps(answers), encoding="utf-8")
    rc = exam_main(
        [
            "--repo-root",
            str(repo_root),
            "--module",
            "01",
            "--count",
            "4",
            "--seed",
            "42",
            "--answers-file",
            str(answers_file),
        ]
    )
    assert rc == 0
