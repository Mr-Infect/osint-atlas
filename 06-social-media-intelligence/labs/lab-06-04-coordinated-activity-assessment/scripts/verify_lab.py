"""Automated verification script for LAB-06-04."""

from __future__ import annotations

import json
from datetime import datetime
from pathlib import Path

LAB_DIR = Path(__file__).resolve().parent.parent
REPO_ROOT = LAB_DIR.parents[2]
WORK_DIR = REPO_ROOT / "lab-work" / "lab-06-04"


def _evaluate_hashtag(
    tag: str,
    posts: list[dict[str, str]],
    acct_dates: dict[str, datetime],
) -> dict[str, object]:
    sub = [p for p in posts if tag in p.get("hashtags", "").split(";")]
    authors = {p["author_id"] for p in sub}
    dates = [acct_dates[a] for a in authors if a in acct_dates]
    span_days = round((max(dates) - min(dates)).total_seconds() / 86400.0, 2) if dates else 0.0
    unique_texts = len({p["text"] for p in sub})
    diversity = round(unique_texts / len(sub), 3) if sub else 0.0
    return {
        "hashtag": tag,
        "posts": len(sub),
        "distinct_authors": len(authors),
        "account_creation_span_days": span_days,
        "text_diversity_ratio": diversity,
    }


def main() -> int:
    accts_file = WORK_DIR / "accounts_blind.json"
    posts_file = WORK_DIR / "posts_blind.json"
    assert accts_file.is_file() and posts_file.is_file(), "Run setup_lab.py first."

    accts = json.loads(accts_file.read_text(encoding="utf-8"))
    posts = json.loads(posts_file.read_text(encoding="utf-8"))
    acct_dates = {
        a["account_id"]: datetime.fromisoformat(a["created_utc"].replace("Z", "+00:00"))
        for a in accts
    }

    grid_stats = _evaluate_hashtag("#GridAudit2026", posts, acct_dates)
    transit_stats = _evaluate_hashtag("#TransitUpdate", posts, acct_dates)

    # Assert stark separation on creation cohort span and text diversity
    assert float(str(grid_stats["account_creation_span_days"])) <= 5.0
    assert float(str(transit_stats["account_creation_span_days"])) >= 500.0
    assert float(str(grid_stats["text_diversity_ratio"])) < 0.15

    report = {
        "assessment": {
            "#GridAudit2026": {**grid_stats, "classification": "coordinated_amplification_indicators"},
            "#TransitUpdate": {**transit_stats, "classification": "organic_event_synchronization"},
        },
        "uncertainty_note": (
            "Public behavioral convergence indicates synchronized amplification; definitive operator "
            "attribution remains unconfirmed without private platform telemetry or infrastructure links."
        ),
    }
    (WORK_DIR / "cib-assessment.json").write_text(json.dumps(report, indent=2), encoding="utf-8")
    print("[PASS] LAB-06-04 checks succeeded.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
