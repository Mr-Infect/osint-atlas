"""Synthetic dark-web forum thread parser & sockpuppet reputation anomaly analyzer.

MIT License - Copyright (c) 2026 OSINT-ATLAS Contributors.
"""

from __future__ import annotations

import argparse
import json
import sys
from collections import defaultdict
from collections.abc import Sequence
from datetime import datetime
from pathlib import Path

from osint_atlas.logging_utils import configure_logging


def _parse_iso(ts: str) -> datetime:
    return datetime.fromisoformat(ts.replace("Z", "+00:00"))


def analyze_forum_posts(posts: list[dict[str, object]]) -> dict[str, object]:
    """Reconstruct thread timelines and flag new-account sockpuppet vouch clusters."""
    by_author: dict[str, dict[str, object]] = {}
    for p in posts:
        auth = str(p.get("author", "unknown"))
        by_author[auth] = {
            "account_created_utc": p.get("account_created_utc"),
            "reputation": p.get("reputation", 0),
            "pgp_fpr": p.get("pgp_fpr", "NONE"),
        }

    sockpuppet_warnings: list[dict[str, object]] = []
    threads: dict[str, list[dict[str, object]]] = defaultdict(list)

    for p in sorted(posts, key=lambda x: str(x.get("timestamp_utc", ""))):
        tid = str(p.get("thread_id", "unknown"))
        auth = str(p.get("author", "unknown"))
        raw_vouchers = p.get("vouched_by")
        vouchers = [str(v) for v in raw_vouchers] if isinstance(raw_vouchers, list) else []
        created_s = str(p.get("account_created_utc", ""))
        post_s = str(p.get("timestamp_utc", ""))
        age_days: float | None = None
        if created_s and post_s:
            age_days = round(
                (_parse_iso(post_s) - _parse_iso(created_s)).total_seconds() / 86400.0, 2
            )

        if len(vouchers) >= 3 and (age_days is not None and age_days <= 7.0):
            sockpuppet_warnings.append(
                {
                    "post_id": p.get("post_id"),
                    "author": auth,
                    "account_age_days": age_days,
                    "voucher_count": len(vouchers),
                    "note": (
                        "New account with sudden clustered vouches (sockpuppet padding pattern)."
                    ),
                }
            )
        threads[tid].append(
            {
                "post_id": p.get("post_id"),
                "author": auth,
                "timestamp_utc": post_s,
                "account_age_days": age_days,
                "has_pgp_key": str(p.get("pgp_fpr", "NONE")).upper() != "NONE",
            }
        )

    return {
        "post_count": len(posts),
        "unique_authors": len(by_author),
        "threads": dict(threads),
        "sockpuppet_vouch_alerts": sockpuppet_warnings,
        "attribution_disclaimer": (
            "Handle reuse or linguistic similarity does not identify a real-world individual."
        ),
    }


def build_parser() -> argparse.ArgumentParser:
    """Create CLI parser for osint-dw-forum."""
    p = argparse.ArgumentParser(
        prog="osint-dw-forum",
        description="Analyze synthetic dark web forum threads for sockpuppets and timelines.",
    )
    p.add_argument("input", help="Path to synthetic forum JSON")
    p.add_argument("-o", "--output", default=None)
    return p


def main(argv: Sequence[str] | None = None) -> int:
    """CLI entry point for osint-dw-forum."""
    parser = build_parser()
    args = parser.parse_args(list(argv) if argv is not None else None)
    logger = configure_logging(level="WARNING", json_output=False)
    try:
        raw = json.loads(Path(args.input).read_text(encoding="utf-8"))
        posts = raw.get("posts", raw) if isinstance(raw, dict) else raw
        out = json.dumps(analyze_forum_posts(posts), indent=2)
        if args.output:
            Path(args.output).write_text(out, encoding="utf-8")
        else:
            print(out)
        return 0
    except (OSError, ValueError) as exc:
        logger.error("Forum analysis failed: %s", exc)
        return 1


if __name__ == "__main__":
    sys.exit(main())
