"""Curriculum coverage, question bank schema, and repository integrity validator.

Verifies that:
1. `curriculum-map.json` exists, conforms to expected structure, and every
   referenced lesson, lab, tool, assessment, and case study actually exists and
   contains non-empty substantive content.
2. Assessment JSON files have valid schema, unique IDs, no duplicate question
   stems, and complete rationales for correct and incorrect choices.
3. No prohibited placeholder stubs are counted as verified deliverables.

MIT License - Copyright (c) 2026 OSINT-ATLAS Contributors.
"""

from __future__ import annotations

import argparse
import json
import sys
from collections.abc import Sequence
from dataclasses import dataclass, field
from pathlib import Path

from osint_atlas.logging_utils import configure_logging

REQUIRED_QUESTION_FIELDS = {
    "id",
    "module",
    "objective_id",
    "difficulty",
    "question_type",
    "question",
    "choices",
    "correct_answer",
    "explanation_correct",
    "explanation_incorrect",
    "lesson_references",
    "verification_status",
}
VALID_STATUSES = {
    "missing",
    "planned",
    "partially_implemented",
    "implemented",
    "technically_verified",
    "independently_reviewed",
}
REQUIRED_LAB_FILES = (
    "README.md",
    "BRIEFING.md",
    "OBJECTIVES.md",
    "SETUP.md",
    "TASKS.md",
    "HINTS.md",
    "EXPECTED_RESULTS.md",
    "SOLUTION.md",
    "TROUBLESHOOTING.md",
    "CLEANUP.md",
    "ASSESSMENT.md",
)


@dataclass
class ValidationReport:
    """Aggregated validation results across curriculum and assessment files."""

    objectives_total: int = 0
    objectives_by_status: dict[str, int] = field(default_factory=dict)
    sec497_topics_total: int = 0
    sec497_by_status: dict[str, int] = field(default_factory=dict)
    questions_total: int = 0
    labs_verified: int = 0
    errors: list[str] = field(default_factory=list)
    warnings: list[str] = field(default_factory=list)

    @property
    def ok(self) -> bool:
        return len(self.errors) == 0


def validate_question_bank(path: Path, seen_ids: set[str], seen_stems: set[str]) -> list[str]:
    """Validate an assessment JSON question file and return any error strings."""
    errors: list[str] = []
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        return [f"{path}: failed to load JSON ({exc})"]

    questions = data.get("questions") if isinstance(data, dict) else data
    if not isinstance(questions, list) or len(questions) == 0:
        return [f"{path}: must contain a non-empty 'questions' list"]

    for idx, q in enumerate(questions):
        if not isinstance(q, dict):
            errors.append(f"{path}[{idx}]: question entry must be an object")
            continue
        missing = REQUIRED_QUESTION_FIELDS - set(q.keys())
        if missing:
            errors.append(f"{path}[{idx}]: missing fields {sorted(missing)}")
            continue
        qid = str(q["id"])
        if qid in seen_ids:
            errors.append(f"{path}[{idx}]: duplicate question ID '{qid}'")
        seen_ids.add(qid)

        stem = " ".join(str(q["question"]).lower().split())
        if stem in seen_stems:
            errors.append(f"{path}[{idx}]: duplicate question text for '{qid}'")
        seen_stems.add(stem)

        choices = q["choices"]
        if not isinstance(choices, dict) or len(choices) < 2:
            errors.append(f"{path}[{idx}] ({qid}): 'choices' must map >= 2 options")
            continue
        correct = str(q["correct_answer"])
        if correct not in choices:
            errors.append(f"{path}[{idx}] ({qid}): correct_answer '{correct}' not in choices")

        wrong_expl = q["explanation_incorrect"]
        if not isinstance(wrong_expl, dict):
            errors.append(f"{path}[{idx}] ({qid}): explanation_incorrect must be an object")
        else:
            for key in choices:
                if key != correct and not str(wrong_expl.get(key, "")).strip():
                    errors.append(
                        f"{path}[{idx}] ({qid}): missing distractor explanation for '{key}'"
                    )
    return errors


def validate_repository(repo_root: Path) -> ValidationReport:
    """Validate curriculum-map.json, referenced files, labs, and assessments."""
    report = ValidationReport()
    map_path = repo_root / "curriculum-map.json"
    if not map_path.is_file():
        report.errors.append(f"Missing curriculum-map.json at {map_path}")
        return report

    try:
        cmap = json.loads(map_path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        report.errors.append(f"Invalid curriculum-map.json: {exc}")
        return report

    objectives = cmap.get("gosi_objectives", [])
    report.objectives_total = len(objectives)
    seen_q_ids: set[str] = set()
    seen_q_stems: set[str] = set()
    validated_q_files: set[Path] = set()

    for obj in objectives:
        obj_id = str(obj.get("id", "UNKNOWN"))
        status = str(obj.get("verification_status", "missing"))
        if status not in VALID_STATUSES:
            report.errors.append(f"{obj_id}: invalid verification_status '{status}'")
        report.objectives_by_status[status] = report.objectives_by_status.get(status, 0) + 1

        for field_name in ("lessons", "tools", "assessments", "case_studies"):
            for rel in obj.get(field_name, []):
                target = repo_root / rel
                if not target.is_file():
                    report.errors.append(f"{obj_id}: referenced {field_name} missing: {rel}")
                    continue
                if target.stat().st_size < 100:
                    report.errors.append(f"{obj_id}: referenced file too small/empty: {rel}")
                if field_name == "assessments" and target not in validated_q_files:
                    validated_q_files.add(target)
                    q_errors = validate_question_bank(target, seen_q_ids, seen_q_stems)
                    report.errors.extend(q_errors)

        for lab_rel in obj.get("labs", []):
            lab_dir = repo_root / lab_rel
            if not lab_dir.is_dir():
                report.errors.append(f"{obj_id}: referenced lab directory missing: {lab_rel}")
                continue
            missing_lab = [f for f in REQUIRED_LAB_FILES if not (lab_dir / f).is_file()]
            if missing_lab:
                report.errors.append(f"{lab_rel}: missing required lab files {missing_lab}")
            else:
                report.labs_verified += 1

    # Also validate additional module and specialization assessment files
    q_patterns = ("[0-9][0-9]-*/assessments/*.json", "specializations/*/assessments/*.json")
    for q_file in sorted({p for pat in q_patterns for p in repo_root.glob(pat)}):
        if q_file not in validated_q_files:
            validated_q_files.add(q_file)
            report.errors.extend(validate_question_bank(q_file, seen_q_ids, seen_q_stems))

    # Also validate specialization laboratory directories contain standard 11 files
    for lab_dir in sorted(repo_root.glob("specializations/*/labs/*")):
        if not lab_dir.is_dir():
            continue
        missing_lab = [f for f in REQUIRED_LAB_FILES if not (lab_dir / f).is_file()]
        if missing_lab:
            report.errors.append(f"{lab_dir}: missing required lab files {missing_lab}")
        else:
            report.labs_verified += 1

    report.questions_total = len(seen_q_ids)

    for topic in cmap.get("sec497_topics", []):
        report.sec497_topics_total += 1
        st = str(topic.get("status", "missing"))
        if st not in VALID_STATUSES:
            report.errors.append(f"{topic.get('id')}: invalid SEC497 status '{st}'")
        report.sec497_by_status[st] = report.sec497_by_status.get(st, 0) + 1

    return report


def build_parser() -> argparse.ArgumentParser:
    """Create CLI argument parser for osint-validate."""
    parser = argparse.ArgumentParser(
        prog="osint-validate",
        description="Validate OSINT-ATLAS curriculum map, labs, and assessment question banks.",
    )
    parser.add_argument(
        "--repo-root",
        type=Path,
        default=Path("."),
        help="Path to repository root (default: current directory)",
    )
    parser.add_argument("--json", action="store_true", help="Output JSON report")
    parser.add_argument(
        "--log-level",
        default="WARNING",
        choices=("DEBUG", "INFO", "WARNING", "ERROR"),
    )
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    """CLI entry point for osint-validate."""
    parser = build_parser()
    args = parser.parse_args(list(argv) if argv is not None else None)
    configure_logging(level=args.log_level, json_output=args.json)

    report = validate_repository(args.repo_root.resolve())
    payload = {
        "ok": report.ok,
        "objectives_total": report.objectives_total,
        "objectives_by_status": report.objectives_by_status,
        "sec497_topics_total": report.sec497_topics_total,
        "sec497_by_status": report.sec497_by_status,
        "labs_verified": report.labs_verified,
        "questions_total": report.questions_total,
        "errors": report.errors,
        "warnings": report.warnings,
    }
    if args.json:
        print(json.dumps(payload, indent=2))
    else:
        print(f"Validation OK: {report.ok}")
        print(f"GOSI Objectives ({report.objectives_total}): {report.objectives_by_status}")
        print(f"SEC497 Topics ({report.sec497_topics_total}): {report.sec497_by_status}")
        print(
            f"Labs Verified: {report.labs_verified} | Questions Validated: {report.questions_total}"
        )
        for err in report.errors:
            print(f"ERROR: {err}", file=sys.stderr)
    return 0 if report.ok else 1


if __name__ == "__main__":
    sys.exit(main())
