"""Analysis of Competing Hypotheses (ACH) matrix evaluator for OSINT-ATLAS.

Evaluates a JSON ACH matrix by computing weighted inconsistency penalties
(refutation-first scoring) and diagnosticity indicators per evidence row.

MIT License - Copyright (c) 2026 OSINT-ATLAS Contributors.
"""

from __future__ import annotations

import argparse
import json
import sys
from collections.abc import Sequence
from pathlib import Path

SCORE_VALUES = {"C": 0.0, "N": 0.0, "I": 1.0, "II": 2.0}


def evaluate_ach_matrix(matrix: dict[str, object]) -> dict[str, object]:
    """Compute inconsistency scores per hypothesis and diagnosticity per evidence item."""
    hypotheses_raw = matrix.get("hypotheses")
    evidence_raw = matrix.get("evidence")
    if not isinstance(hypotheses_raw, dict) or not isinstance(evidence_raw, list):
        raise ValueError("ACH JSON must include 'hypotheses' (object) and 'evidence' (list).")

    hypotheses = {str(k): str(v) for k, v in hypotheses_raw.items()}
    penalties: dict[str, float] = {h: 0.0 for h in hypotheses}
    inconsistent_counts: dict[str, int] = {h: 0 for h in hypotheses}
    evidence_diagnostics: list[dict[str, object]] = []

    for row in evidence_raw:
        if not isinstance(row, dict):
            raise ValueError("Each evidence row must be an object.")
        eid = str(row["id"])
        weight = float(row.get("weight", 1.0))
        ratings = row.get("ratings", {})
        if not isinstance(ratings, dict):
            raise ValueError(f"Evidence '{eid}' ratings must be an object.")

        distinct_vals: set[str] = set()
        for h_id in hypotheses:
            code = str(ratings.get(h_id, "N")).upper()
            if code not in SCORE_VALUES:
                raise ValueError(f"Invalid rating '{code}' for {eid}/{h_id}; use C, N, I, or II.")
            distinct_vals.add(code)
            penalties[h_id] += SCORE_VALUES[code] * weight
            if code in ("I", "II"):
                inconsistent_counts[h_id] += 1

        evidence_diagnostics.append(
            {
                "id": eid,
                "description": str(row.get("description", "")),
                "admiralty": str(row.get("admiralty", "F6")),
                "diagnostic": len(distinct_vals) > 1,
            }
        )

    ranked = sorted(
        (
            {
                "hypothesis_id": h_id,
                "statement": hypotheses[h_id],
                "inconsistency_penalty": round(penalties[h_id], 2),
                "inconsistent_items": inconsistent_counts[h_id],
            }
            for h_id in hypotheses
        ),
        key=lambda item: (float(str(item["inconsistency_penalty"])), str(item["hypothesis_id"])),
    )

    return {
        "case_id": str(matrix.get("case_id", "UNSPECIFIED")),
        "ranked_hypotheses": ranked,
        "evidence_diagnostics": evidence_diagnostics,
    }


def main(argv: Sequence[str] | None = None) -> int:
    """CLI entry point for ach_scorer."""
    parser = argparse.ArgumentParser(
        prog="ach_scorer",
        description="Evaluate an Analysis of Competing Hypotheses (ACH) JSON matrix.",
    )
    parser.add_argument("matrix_path", type=Path, help="Path to ACH JSON matrix")
    parser.add_argument("--json", action="store_true", help="Output structured JSON")
    args = parser.parse_args(list(argv) if argv is not None else None)

    try:
        payload = json.loads(args.matrix_path.read_text(encoding="utf-8"))
        result = evaluate_ach_matrix(payload)
        if args.json:
            print(json.dumps(result, indent=2))
        else:
            print(f"ACH Evaluation — Case: {result['case_id']}")
            print("Ranked Hypotheses (lowest inconsistency penalty is strongest):")
            for item in result["ranked_hypotheses"]:  # type: ignore[attr-defined]
                print(
                    f"  {item['hypothesis_id']}: penalty={item['inconsistency_penalty']} "
                    f"(I count={item['inconsistent_items']}) — {item['statement']}"
                )
            print("Evidence Diagnosticity:")
            for ev in result["evidence_diagnostics"]:  # type: ignore[attr-defined]
                diag = "DIAGNOSTIC" if ev["diagnostic"] else "NON-DIAGNOSTIC"
                print(f"  [{ev['admiralty']}] {ev['id']} ({diag}): {ev['description']}")
        return 0
    except (OSError, ValueError, json.JSONDecodeError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
