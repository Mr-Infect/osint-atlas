#!/usr/bin/env python3
"""Verification script for LAB-10-14: Continuous Dark Web Watchlist Monitoring and Alert Pipeline."""

from __future__ import annotations

import json
from pathlib import Path

LAB_ID = "LAB-10-14"
REPO_ROOT = Path(__file__).resolve().parents[4]
WORK_DIR = REPO_ROOT / "lab-work" / "lab-10-14-continuous-dw-monitoring"


def main() -> int:
    digest = json.loads((WORK_DIR / "monitor_digest.json").read_text(encoding="utf-8"))
    assert len(digest["provenance"]) == 2 and digest["human_review_required"] is True
    assert digest["unique_items"] >= 2
    print(f"[{LAB_ID}] PASS: Verified automated watchlist digest over {len(digest['provenance'])} feeds.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
