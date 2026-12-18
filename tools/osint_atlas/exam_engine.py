"""Local CLI assessment and certification-preparation engine for OSINT-ATLAS.

Supports loading module/certification question banks, filtering by objective
or difficulty, randomized timed sessions, automatic grading, objective-level
analytics, weak-area remediation recommendations, and JSON/CSV export.

MIT License - Copyright (c) 2026 OSINT-ATLAS Contributors.
"""

from __future__ import annotations

import argparse
import csv
import json
import random
import sys
import time
from collections.abc import Sequence
from dataclasses import asdict, dataclass
from datetime import datetime, timezone
from pathlib import Path

from osint_atlas.logging_utils import configure_logging


@dataclass(frozen=True)
class Question:
    """Single multiple-choice assessment item."""

    id: str
    module: str
    objective_id: str
    difficulty: str
    question_type: str
    question: str
    choices: dict[str, str]
    correct_answer: str
    explanation_correct: str
    explanation_incorrect: dict[str, str]
    lesson_references: list[str]
    verification_status: str


@dataclass(frozen=True)
class GradedItem:
    """Graded response for one question."""

    question_id: str
    objective_id: str
    selected_answer: str
    correct_answer: str
    is_correct: bool
    explanation_correct: str
    selected_distractor_explanation: str
    lesson_references: list[str]


@dataclass(frozen=True)
class ExamResult:
    """Complete graded examination summary."""

    session_id: str
    completed_at_utc: str
    elapsed_seconds: float
    time_limit_minutes: int | None
    timed_out: bool
    total_questions: int
    correct_count: int
    score_percent: float
    passed_gosi_threshold: bool
    objective_breakdown: dict[str, dict[str, float | int]]
    weak_objectives: list[str]
    recommendations: list[str]
    items: list[GradedItem]


def load_question_banks(repo_root: Path) -> list[Question]:
    """Load all verified questions from module and specialization assessment JSON files."""
    questions: list[Question] = []
    seen_ids: set[str] = set()
    patterns = ("[0-9][0-9]-*/assessments/*.json", "specializations/*/assessments/*.json")
    paths = sorted({p for pat in patterns for p in repo_root.glob(pat)})
    for path in paths:
        payload = json.loads(path.read_text(encoding="utf-8"))
        raw_items = payload.get("questions", []) if isinstance(payload, dict) else payload
        for item in raw_items:
            qid = str(item["id"])
            if qid in seen_ids:
                raise ValueError(f"Duplicate question id '{qid}' in {path}")
            seen_ids.add(qid)
            questions.append(
                Question(
                    id=qid,
                    module=str(item["module"]),
                    objective_id=str(item["objective_id"]),
                    difficulty=str(item["difficulty"]),
                    question_type=str(item["question_type"]),
                    question=str(item["question"]),
                    choices={str(k): str(v) for k, v in item["choices"].items()},
                    correct_answer=str(item["correct_answer"]),
                    explanation_correct=str(item["explanation_correct"]),
                    explanation_incorrect={
                        str(k): str(v) for k, v in item["explanation_incorrect"].items()
                    },
                    lesson_references=[str(r) for r in item["lesson_references"]],
                    verification_status=str(item["verification_status"]),
                )
            )
    return questions


def select_questions(
    questions: Sequence[Question],
    module_filter: str | None = None,
    objective_filter: str | None = None,
    difficulty_filter: str | None = None,
    count: int | None = None,
    seed: int | None = None,
    *,
    gosi_only: bool = False,
) -> list[Question]:
    """Filter and deterministically or randomly sample questions."""
    filtered = list(questions)
    if gosi_only:
        filtered = [q for q in filtered if q.objective_id.startswith("GOSI-")]
    if module_filter:
        filtered = [q for q in filtered if q.module == module_filter]
    if objective_filter:
        filtered = [q for q in filtered if q.objective_id == objective_filter]
    if difficulty_filter:
        filtered = [q for q in filtered if q.difficulty.lower() == difficulty_filter.lower()]

    rng = random.Random(seed)
    rng.shuffle(filtered)
    if count is not None and count > 0:
        return filtered[:count]
    return filtered


def grade_responses(
    questions: Sequence[Question],
    answers: dict[str, str],
    elapsed_seconds: float = 0.0,
    time_limit_minutes: int | None = None,
    timed_out: bool = False,
    passing_threshold: float = 69.0,
) -> ExamResult:
    """Grade submitted answers and produce objective-level diagnostics."""
    graded: list[GradedItem] = []
    obj_stats: dict[str, dict[str, int]] = {}
    correct_count = 0

    for q in questions:
        chosen = answers.get(q.id, "").strip().upper()
        is_correct = chosen == q.correct_answer.upper()
        if is_correct:
            correct_count += 1
        stat = obj_stats.setdefault(q.objective_id, {"total": 0, "correct": 0})
        stat["total"] += 1
        if is_correct:
            stat["correct"] += 1

        distractor_msg = ""
        if not is_correct:
            distractor_msg = q.explanation_incorrect.get(chosen, "No valid answer choice selected.")

        graded.append(
            GradedItem(
                question_id=q.id,
                objective_id=q.objective_id,
                selected_answer=chosen or "UNANSWERED",
                correct_answer=q.correct_answer,
                is_correct=is_correct,
                explanation_correct=q.explanation_correct,
                selected_distractor_explanation=distractor_msg,
                lesson_references=q.lesson_references,
            )
        )

    total = len(questions)
    score = round((correct_count / total) * 100.0, 2) if total > 0 else 0.0

    breakdown: dict[str, dict[str, float | int]] = {}
    weak: list[str] = []
    recs: list[str] = []
    for obj_id, st in sorted(obj_stats.items()):
        pct = round((st["correct"] / st["total"]) * 100.0, 2) if st["total"] else 0.0
        breakdown[obj_id] = {
            "total": st["total"],
            "correct": st["correct"],
            "percent": pct,
        }
        if pct < 80.0:
            weak.append(obj_id)
            lessons = sorted(
                {
                    ref
                    for g in graded
                    if g.objective_id == obj_id and not g.is_correct
                    for ref in g.lesson_references
                }
            )
            if lessons:
                recs.append(f"{obj_id} ({pct}%): Review {', '.join(lessons)}")
            else:
                recs.append(f"{obj_id} ({pct}%): Review module study guide and labs")

    now = datetime.now(timezone.utc)
    return ExamResult(
        session_id=f"exam-{now.strftime('%Y%m%dT%H%M%SZ')}",
        completed_at_utc=now.isoformat(),
        elapsed_seconds=round(elapsed_seconds, 2),
        time_limit_minutes=time_limit_minutes,
        timed_out=timed_out,
        total_questions=total,
        correct_count=correct_count,
        score_percent=score,
        passed_gosi_threshold=score >= passing_threshold,
        objective_breakdown=breakdown,
        weak_objectives=weak,
        recommendations=recs,
        items=graded,
    )


def export_result(result: ExamResult, output_path: Path, fmt: str) -> None:
    """Write exam result to JSON or CSV."""
    output_path.parent.mkdir(parents=True, exist_ok=True)
    if fmt == "json":
        output_path.write_text(json.dumps(asdict(result), indent=2) + "\n", encoding="utf-8")
        return

    with output_path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.writer(handle)
        writer.writerow(
            [
                "session_id",
                "question_id",
                "objective_id",
                "selected_answer",
                "correct_answer",
                "is_correct",
            ]
        )
        for item in result.items:
            writer.writerow(
                [
                    result.session_id,
                    item.question_id,
                    item.objective_id,
                    item.selected_answer,
                    item.correct_answer,
                    item.is_correct,
                ]
            )


def run_interactive_exam(
    questions: Sequence[Question],
    time_limit_minutes: int | None = None,
) -> ExamResult:
    """Conduct an interactive CLI quiz session."""
    start = time.monotonic()
    deadline = start + (time_limit_minutes * 60) if time_limit_minutes else None
    answers: dict[str, str] = {}
    timed_out = False

    for idx, q in enumerate(questions, start=1):
        if deadline is not None and time.monotonic() >= deadline:
            timed_out = True
            print("\nTime limit reached. Submitting exam...")
            break
        print(f"\n[{idx}/{len(questions)}] ({q.objective_id} | {q.difficulty}) {q.question}")
        for key in sorted(q.choices):
            print(f"  {key}) {q.choices[key]}")
        valid = set(q.choices.keys())
        while True:
            raw = input("Your answer (or 'q' to finish early): ").strip().upper()
            if raw == "Q":
                elapsed = time.monotonic() - start
                return grade_responses(
                    questions,
                    answers,
                    elapsed_seconds=elapsed,
                    time_limit_minutes=time_limit_minutes,
                    timed_out=timed_out,
                )
            if raw in valid:
                answers[q.id] = raw
                break
            print(f"Please choose one of: {', '.join(sorted(valid))}")

    elapsed = time.monotonic() - start
    return grade_responses(
        questions,
        answers,
        elapsed_seconds=elapsed,
        time_limit_minutes=time_limit_minutes,
        timed_out=timed_out,
    )


def build_parser() -> argparse.ArgumentParser:
    """Create CLI argument parser for osint-exam."""
    parser = argparse.ArgumentParser(
        prog="osint-exam",
        description="Local OSINT-ATLAS certification practice and assessment engine.",
    )
    parser.add_argument("--repo-root", type=Path, default=Path("."))
    parser.add_argument("--module", default=None, help="Filter by module/specialization ID")
    parser.add_argument(
        "--gosi-only",
        action="store_true",
        help="Restrict exam exclusively to core GOSI-OBJ-* items",
    )
    parser.add_argument(
        "--objective",
        default=None,
        help="Filter by objective ID (e.g., GOSI-OBJ-01)",
    )
    parser.add_argument(
        "--difficulty",
        default=None,
        help="Filter by difficulty (beginner/intermediate/advanced)",
    )
    parser.add_argument("--count", type=int, default=10, help="Number of questions")
    parser.add_argument("--seed", type=int, default=None, help="Random seed for reproducibility")
    parser.add_argument("--time-limit", type=int, default=None, help="Time limit in minutes")
    parser.add_argument(
        "--answers-file",
        type=Path,
        default=None,
        help="Non-interactive JSON map of {question_id: choice} for batch grading",
    )
    parser.add_argument("--export", type=Path, default=None, help="Path to export JSON/CSV results")
    parser.add_argument("--format", choices=("json", "csv"), default="json")
    parser.add_argument(
        "--list-stats",
        action="store_true",
        help="Print question bank summary and exit",
    )
    parser.add_argument(
        "--log-level",
        default="WARNING",
        choices=("DEBUG", "INFO", "WARNING", "ERROR"),
    )
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    """CLI entry point for osint-exam."""
    parser = build_parser()
    args = parser.parse_args(list(argv) if argv is not None else None)
    logger = configure_logging(level=args.log_level)

    try:
        all_questions = load_question_banks(args.repo_root.resolve())
        if args.list_stats:
            by_obj: dict[str, int] = {}
            for q in all_questions:
                by_obj[q.objective_id] = by_obj.get(q.objective_id, 0) + 1
            print(f"Total verified questions: {len(all_questions)}")
            for obj_id, cnt in sorted(by_obj.items()):
                print(f"  {obj_id}: {cnt}")
            return 0

        selected = select_questions(
            all_questions,
            module_filter=args.module,
            objective_filter=args.objective,
            difficulty_filter=args.difficulty,
            count=args.count,
            seed=args.seed,
            gosi_only=args.gosi_only,
        )
        if not selected:
            print("No questions matched the specified filters.", file=sys.stderr)
            return 1

        if args.answers_file is not None:
            raw_ans = json.loads(args.answers_file.read_text(encoding="utf-8"))
            answers = {str(k): str(v) for k, v in raw_ans.items()}
            result = grade_responses(selected, answers, time_limit_minutes=args.time_limit)
        else:
            result = run_interactive_exam(selected, time_limit_minutes=args.time_limit)

        print(
            f"\nScore: {result.correct_count}/{result.total_questions} "
            f"({result.score_percent}%) | GOSI >=69% benchmark: {result.passed_gosi_threshold}"
        )
        print("Objective breakdown:")
        for obj_id, st in result.objective_breakdown.items():
            print(f"  {obj_id}: {st['correct']}/{st['total']} ({st['percent']}%)")
        if result.recommendations:
            print("Remediation recommendations:")
            for rec in result.recommendations:
                print(f"  - {rec}")

        if args.export is not None:
            export_result(result, args.export, args.format)
            print(f"Exported results to {args.export}")
        return 0
    except (OSError, ValueError, json.JSONDecodeError) as exc:
        logger.error("%s", exc)
        return 1


if __name__ == "__main__":
    sys.exit(main())
