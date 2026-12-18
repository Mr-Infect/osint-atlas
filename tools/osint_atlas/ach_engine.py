"""Analysis of Competing Hypotheses (ACH) matrix engine (`Local processing`).

Implements Richards Heuer's falsification-centered ACH methodology: hypotheses, evidence,
consistency ratings (`CC`, `C`, `N`, `I`, `II`), evidence dependency de-duplication,
leave-one-out sensitivity checks, Markdown/JSON export, and explicit non-probability warnings.
MIT License - Copyright (c) 2026 OSINT-ATLAS Contributors.
"""

from __future__ import annotations

import argparse
import json
import sys
from collections.abc import Sequence
from dataclasses import asdict, dataclass
from pathlib import Path

from osint_atlas.logging_utils import configure_logging

# Penalty weights focus strictly on *inconsistency* counts for falsification.
RATING_PENALTIES: dict[str, float] = {
    "CC": 0.0,
    "C": 0.0,
    "N": 0.0,
    "I": 1.0,
    "II": 2.0,
}

RELIABILITY_MULTIPLIERS: dict[str, float] = {
    "high": 1.5,
    "medium": 1.0,
    "low": 0.5,
}


@dataclass(frozen=True)
class HypothesisRanking:
    """Falsification summary for a single competing hypothesis."""

    hypothesis_id: str
    title: str
    inconsistency_count: int
    weighted_inconsistency_score: float
    supporting_count: int
    least_disproven_rank: int
    sensitive_evidence_ids: list[str]


def evaluate_ach_matrix(case_spec: dict[str, object]) -> dict[str, object]:
    """Compute ACH inconsistency rankings, diagnosticity, and leave-one-out sensitivity."""
    hyps = case_spec.get("hypotheses", [])
    evs = case_spec.get("evidence", [])
    if not isinstance(hyps, list) or len(hyps) < 2:
        raise ValueError("ACH matrix requires at least 2 hypotheses.")
    if not isinstance(evs, list) or not evs:
        raise ValueError("ACH matrix requires at least 1 evidence item.")

    hyp_ids = [str(h["id"]) for h in hyps if isinstance(h, dict) and "id" in h]
    hyp_titles = {str(h["id"]): str(h.get("title", h["id"])) for h in hyps if isinstance(h, dict)}

    scores: dict[str, float] = {hid: 0.0 for hid in hyp_ids}
    inc_counts: dict[str, int] = {hid: 0 for hid in hyp_ids}
    sup_counts: dict[str, int] = {hid: 0 for hid in hyp_ids}
    seen_dep_groups: set[str] = set()
    evidence_diagnostics: list[dict[str, object]] = []
    per_ev_penalties: dict[str, dict[str, float]] = {}

    for ev in evs:
        if not isinstance(ev, dict):
            continue
        eid = str(ev["id"])
        rel = str(ev.get("reliability", "medium")).lower()
        if rel not in RELIABILITY_MULTIPLIERS:
            raise ValueError(f"{eid}: invalid reliability '{rel}' (use high|medium|low).")
        mult = RELIABILITY_MULTIPLIERS[rel]

        dep_group = str(ev.get("dependency_group", "")).strip()
        duplicate_dep = False
        if dep_group:
            if dep_group in seen_dep_groups:
                duplicate_dep = True
            seen_dep_groups.add(dep_group)

        ratings = ev.get("ratings", {})
        if not isinstance(ratings, dict):
            raise ValueError(f"{eid}: ratings must map hypothesis IDs to CC/C/N/I/II.")

        penalties_here: dict[str, float] = {}
        distinct_vals: set[str] = set()
        for hid in hyp_ids:
            code = str(ratings.get(hid, "N")).strip().upper()
            if code not in RATING_PENALTIES:
                raise ValueError(f"{eid} -> {hid}: invalid code '{code}' (use CC|C|N|I|II).")
            distinct_vals.add(code)
            raw_pen = RATING_PENALTIES[code]
            weight = 0.0 if duplicate_dep else raw_pen * mult
            penalties_here[hid] = weight
            if not duplicate_dep:
                scores[hid] += weight
                if code in ("I", "II"):
                    inc_counts[hid] += 1
                elif code in ("C", "CC"):
                    sup_counts[hid] += 1

        per_ev_penalties[eid] = penalties_here
        diagnosticity = "LOW (non-discriminating)" if len(distinct_vals) <= 1 else "DIAGNOSTIC"
        evidence_diagnostics.append(
            {
                "evidence_id": eid,
                "description": str(ev.get("description", "")),
                "reliability": rel,
                "dependency_discounted": duplicate_dep,
                "diagnosticity": diagnosticity,
            }
        )

    ordered = sorted(hyp_ids, key=lambda h: (scores[h], inc_counts[h], h))
    top_hid = ordered[0]

    # Sensitivity analysis: drop each independent evidence item one by one and check rank flip
    rankings: list[HypothesisRanking] = []
    flips: list[dict[str, str]] = []
    for rank, hid in enumerate(ordered, start=1):
        sens_ids: list[str] = []
        for eid, pmap in per_ev_penalties.items():
            wo = {h: scores[h] - pmap[h] for h in hyp_ids}
            wo_top = min(hyp_ids, key=lambda h: (wo[h], h))
            if wo_top != top_hid:
                sens_ids.append(eid)
                if hid == top_hid:
                    flips.append({"evidence_id": eid, "new_leading_hypothesis": wo_top})
        rankings.append(
            HypothesisRanking(
                hypothesis_id=hid,
                title=hyp_titles[hid],
                inconsistency_count=inc_counts[hid],
                weighted_inconsistency_score=round(scores[hid], 3),
                supporting_count=sup_counts[hid],
                least_disproven_rank=rank,
                sensitive_evidence_ids=sorted(set(sens_ids)),
            )
        )

    return {
        "analytical_question": str(case_spec.get("question", "Unspecified ACH inquiry")),
        "least_disproven_hypothesis": top_hid,
        "rankings": [asdict(r) for r in rankings],
        "evidence_diagnostics": evidence_diagnostics,
        "sensitivity_flips": flips,
        "analyst_notes": str(case_spec.get("analyst_notes", "")),
        "human_review_required": True,
        "disclaimer": (
            "ACH inconsistency scores identify which hypothesis is LEAST refuted by current "
            "evidence; they are NOT mathematical posterior probabilities."
        ),
    }


def render_ach_markdown(result: dict[str, object]) -> str:
    """Export ACH summary and sensitivity analysis cleanly to Markdown."""
    lines = [
        f"# ACH Matrix Assessment: {result['analytical_question']}",
        "",
        f"- **Least Disproven Hypothesis**: `{result['least_disproven_hypothesis']}`",
        "",
        "## Hypothesis Rankings (Lower Weighted Inconsistency = Better Fit)",
        "| Rank | ID | Hypothesis | Inconsistencies (`I`/`II`) | Weighted Penalty | Support |",
        "| :--- | :--- | :--- | :--- | :--- | :--- |",
    ]
    raw_ranks = result.get("rankings", [])
    if isinstance(raw_ranks, list):
        for r in raw_ranks:
            if not isinstance(r, dict):
                continue
            lines.append(
                f"| {r['least_disproven_rank']} | `{r['hypothesis_id']}` | {r['title']} | "
                f"{r['inconsistency_count']} | {r['weighted_inconsistency_score']} | "
                f"{r['supporting_count']} |"
            )
    lines.extend(["", f"> **Caution**: {result['disclaimer']}"])
    return "\n".join(lines) + "\n"


def build_parser() -> argparse.ArgumentParser:
    """Create CLI parser for osint-ach."""
    p = argparse.ArgumentParser(
        prog="osint-ach",
        description="Evaluate Analysis of Competing Hypotheses (ACH) matrices with sensitivity.",
    )
    p.add_argument("input", help="Path to ACH JSON case file")
    p.add_argument("--markdown", default=None, help="Optional Markdown matrix report output path")
    p.add_argument("-o", "--output", default=None, help="Optional JSON output path")
    return p


def main(argv: Sequence[str] | None = None) -> int:
    """CLI entry point for osint-ach."""
    parser = build_parser()
    args = parser.parse_args(list(argv) if argv is not None else None)
    logger = configure_logging(level="WARNING", json_output=False)
    try:
        spec = json.loads(Path(args.input).read_text(encoding="utf-8"))
        if not isinstance(spec, dict):
            raise ValueError("ACH input file must be a JSON object.")
        res = evaluate_ach_matrix(spec)
        if args.markdown:
            Path(args.markdown).write_text(render_ach_markdown(res), encoding="utf-8")
        out = json.dumps(res, indent=2)
        if args.output:
            Path(args.output).write_text(out + "\n", encoding="utf-8")
        else:
            print(out)
        return 0
    except (OSError, ValueError, json.JSONDecodeError) as exc:
        logger.error("ACH evaluation failed: %s", exc)
        return 1


if __name__ == "__main__":
    sys.exit(main())
