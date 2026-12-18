"""Ground-truth evaluation engine for record linkage (confusion matrix, precision, recall, F1).

MIT License - Copyright (c) 2026 OSINT-ATLAS Contributors.
"""

from __future__ import annotations

import argparse
import csv
import json
import sys
from collections.abc import Sequence
from dataclasses import asdict, dataclass
from pathlib import Path

from osint_atlas.logging_utils import configure_logging


@dataclass(frozen=True)
class LinkageEvaluation:
    """Pairwise precision/recall/F1 summary against ground truth."""

    true_positives: int
    false_positives: int
    false_negatives: int
    precision: float
    recall: float
    f1_score: float
    sample_false_positives: list[list[str]]
    sample_false_negatives: list[list[str]]


def _norm_pair(a: str, b: str) -> tuple[str, str]:
    return (a, b) if a < b else (b, a)


def evaluate_predictions(
    predicted_links_path: Path,
    ground_truth_json: Path,
    *,
    include_review: bool = False,
) -> LinkageEvaluation:
    """Compare predicted link pairs JSON against synthetic ground-truth pairs."""
    if not predicted_links_path.is_file() or not ground_truth_json.is_file():
        raise FileNotFoundError("Predicted links JSON or ground-truth JSON not found.")

    pred_payload = json.loads(predicted_links_path.read_text(encoding="utf-8"))
    gt_payload = json.loads(ground_truth_json.read_text(encoding="utf-8"))

    pred_set: set[tuple[str, str]] = set()
    for link in pred_payload.get("links", []):
        band = link.get("decision_band", "candidate_link")
        if band == "candidate_link" or (include_review and band == "clerical_review"):
            pred_set.add(_norm_pair(str(link["left_id"]), str(link["right_id"])))

    true_set: set[tuple[str, str]] = {
        _norm_pair(str(p[0]), str(p[1])) for p in gt_payload.get("true_pairs", [])
    }

    tp_pairs = pred_set & true_set
    fp_pairs = sorted(pred_set - true_set)
    fn_pairs = sorted(true_set - pred_set)

    tp = len(tp_pairs)
    fp = len(fp_pairs)
    fn = len(fn_pairs)

    precision = round(tp / (tp + fp), 4) if (tp + fp) > 0 else 0.0
    recall = round(tp / (tp + fn), 4) if (tp + fn) > 0 else 0.0
    f1 = (
        round((2.0 * precision * recall) / (precision + recall), 4)
        if (precision + recall) > 0
        else 0.0
    )

    return LinkageEvaluation(
        true_positives=tp,
        false_positives=fp,
        false_negatives=fn,
        precision=precision,
        recall=recall,
        f1_score=f1,
        sample_false_positives=[[a, b] for a, b in fp_pairs[:10]],
        sample_false_negatives=[[a, b] for a, b in fn_pairs[:10]],
    )


def build_parser() -> argparse.ArgumentParser:
    """Create CLI parser for osint-eval-linkage."""
    parser = argparse.ArgumentParser(
        prog="osint-eval-linkage",
        description="Evaluate entity-resolution link predictions against ground-truth clusters.",
    )
    parser.add_argument("predictions_json", type=Path)
    parser.add_argument("ground_truth_json", type=Path)
    parser.add_argument("--include-review", action="store_true")
    parser.add_argument("-o", "--output", type=Path, default=None)
    parser.add_argument("--format", choices=("json", "csv"), default="json")
    parser.add_argument(
        "--log-level", default="WARNING", choices=("DEBUG", "INFO", "WARNING", "ERROR")
    )
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    """CLI entry point for osint-eval-linkage."""
    parser = build_parser()
    args = parser.parse_args(list(argv) if argv is not None else None)
    logger = configure_logging(level=args.log_level, json_output=False)
    try:
        report = evaluate_predictions(
            args.predictions_json, args.ground_truth_json, include_review=args.include_review
        )
        if args.output is not None:
            args.output.parent.mkdir(parents=True, exist_ok=True)
            if args.format == "json":
                args.output.write_text(json.dumps(asdict(report), indent=2), encoding="utf-8")
            else:
                with args.output.open("w", encoding="utf-8", newline="") as f:
                    w = csv.DictWriter(
                        f,
                        fieldnames=[
                            "true_positives",
                            "false_positives",
                            "false_negatives",
                            "precision",
                            "recall",
                            "f1_score",
                        ],
                    )
                    w.writeheader()
                    w.writerow(
                        {
                            "true_positives": report.true_positives,
                            "false_positives": report.false_positives,
                            "false_negatives": report.false_negatives,
                            "precision": report.precision,
                            "recall": report.recall,
                            "f1_score": report.f1_score,
                        }
                    )
        print(json.dumps(asdict(report), indent=2))
        return 0
    except (FileNotFoundError, ValueError, OSError, json.JSONDecodeError) as exc:
        logger.error("%s", exc)
        return 1


if __name__ == "__main__":
    sys.exit(main())
