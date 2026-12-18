"""Bayesian updating & binary classification metrics utility (`Local processing`).

Computes exact Bayes posterior probabilities (highlighting base-rate neglect false-positive
traps), binary confusion matrices (precision, recall, specificity, F1), and Brier score
calibration over probabilistic forecasts.
MIT License - Copyright (c) 2026 OSINT-ATLAS Contributors.
"""

from __future__ import annotations

import argparse
import json
import sys
from collections.abc import Sequence
from pathlib import Path

from osint_atlas.logging_utils import configure_logging


def bayes_update(
    *, prior: float, sensitivity: float, false_positive_rate: float
) -> dict[str, object]:
    """Compute posterior P(H|E) via Bayes' theorem plus likelihood ratio and base-rate insight."""
    for name, val in (
        ("prior", prior),
        ("sensitivity", sensitivity),
        ("false_positive_rate", false_positive_rate),
    ):
        if not 0.0 <= val <= 1.0:
            raise ValueError(f"{name} must fall inside [0.0, 1.0]; received {val}.")

    p_e_given_h = sensitivity
    p_e_given_not_h = false_positive_rate
    p_e = p_e_given_h * prior + p_e_given_not_h * (1.0 - prior)
    if p_e == 0.0:
        raise ValueError("Marginal evidence probability P(E) is zero; posterior undefined.")

    posterior = (p_e_given_h * prior) / p_e
    lr = (p_e_given_h / p_e_given_not_h) if p_e_given_not_h > 0 else float("inf")
    return {
        "prior": round(prior, 6),
        "sensitivity_tpr": round(sensitivity, 6),
        "false_positive_rate": round(false_positive_rate, 6),
        "marginal_p_evidence": round(p_e, 6),
        "likelihood_ratio_positive": round(lr, 4) if lr != float("inf") else "inf",
        "posterior_probability": round(posterior, 6),
        "base_rate_warning": (
            "Rare priors yield mostly false positives even with >95% detector accuracy unless "
            "corroborated independently."
            if posterior < 0.5 and prior < 0.1
            else "Posterior reflects combined prior base rate and test likelihood ratio."
        ),
    }


def evaluate_classification(
    predictions: list[int], ground_truth: list[int], *, forecast_probs: list[float] | None = None
) -> dict[str, object]:
    """Compute confusion matrix metrics, F1 score, and optional Brier score calibration."""
    if len(predictions) != len(ground_truth) or not predictions:
        raise ValueError("predictions and ground_truth must be non-empty lists of equal length.")
    tp = fp = tn = fn = 0
    for pred, gt in zip(predictions, ground_truth, strict=True):
        p = bool(pred)
        g = bool(gt)
        if p and g:
            tp += 1
        elif p and not g:
            fp += 1
        elif not p and g:
            fn += 1
        else:
            tn += 1

    precision = tp / (tp + fp) if (tp + fp) > 0 else 0.0
    recall = tp / (tp + fn) if (tp + fn) > 0 else 0.0
    specificity = tn / (tn + fp) if (tn + fp) > 0 else 0.0
    fpr = fp / (fp + tn) if (fp + tn) > 0 else 0.0
    f1 = (2 * precision * recall / (precision + recall)) if (precision + recall) > 0 else 0.0

    brier: float | None = None
    if forecast_probs is not None:
        if len(forecast_probs) != len(ground_truth):
            raise ValueError("forecast_probs length must match ground_truth.")
        brier = round(
            sum(
                (float(prob) - int(bool(gt))) ** 2
                for prob, gt in zip(forecast_probs, ground_truth, strict=True)
            )
            / len(ground_truth),
            6,
        )

    return {
        "total_records": len(predictions),
        "confusion_matrix": {"tp": tp, "fp": fp, "tn": tn, "fn": fn},
        "precision": round(precision, 4),
        "recall_sensitivity": round(recall, 4),
        "specificity": round(specificity, 4),
        "false_positive_rate": round(fpr, 4),
        "f1_score": round(f1, 4),
        "brier_score": brier,
    }


def build_parser() -> argparse.ArgumentParser:
    """Create CLI parser for osint-bayes."""
    p = argparse.ArgumentParser(
        prog="osint-bayes",
        description="Compute Bayes posterior probability updates and confusion/Brier evaluations.",
    )
    sub = p.add_subparsers(dest="cmd", required=True)
    b = sub.add_parser("update", help="Compute Bayes posterior P(H|E)")
    b.add_argument("--prior", type=float, required=True)
    b.add_argument("--sensitivity", type=float, required=True)
    b.add_argument("--fpr", type=float, required=True)

    c = sub.add_parser("eval", help="Evaluate JSON predictions + ground truth matrix")
    c.add_argument("input", help="JSON file with 'predictions', 'ground_truth', optional 'probs'")
    return p


def main(argv: Sequence[str] | None = None) -> int:
    """CLI entry point for osint-bayes."""
    parser = build_parser()
    args = parser.parse_args(list(argv) if argv is not None else None)
    logger = configure_logging(level="WARNING", json_output=False)
    try:
        if args.cmd == "update":
            res = bayes_update(
                prior=float(args.prior),
                sensitivity=float(args.sensitivity),
                false_positive_rate=float(args.fpr),
            )
        else:
            raw = json.loads(Path(args.input).read_text(encoding="utf-8"))
            res = evaluate_classification(
                [int(x) for x in raw["predictions"]],
                [int(x) for x in raw["ground_truth"]],
                forecast_probs=([float(x) for x in raw["probs"]] if "probs" in raw else None),
            )
        print(json.dumps(res, indent=2))
        return 0
    except (OSError, ValueError, KeyError, json.JSONDecodeError) as exc:
        logger.error("Bayesian calculation failed: %s", exc)
        return 1


if __name__ == "__main__":
    sys.exit(main())
