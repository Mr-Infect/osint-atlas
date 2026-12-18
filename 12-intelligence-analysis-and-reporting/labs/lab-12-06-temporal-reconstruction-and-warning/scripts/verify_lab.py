#!/usr/bin/env python3
"""Verification script for LAB-12-06: Multi-Source UTC Timeline Reconstruction & Contradiction Triage."""

from __future__ import annotations

import json
from pathlib import Path

LAB_ID = "LAB-12-06"
REPO_ROOT = Path(__file__).resolve().parents[4]
WORK_DIR = REPO_ROOT / "lab-work" / "lab-12-06-temporal-reconstruction-and-warning"


def main() -> int:
    tl = json.loads((WORK_DIR / "timeline_norm.json").read_text(encoding="utf-8"))
    assert tl["event_count"] == 3 and len(tl["contradictions_detected"]) == 1
    assert tl["events"][0]["event_id"] == "EVT-02"  # 09:00-0500 == 14:00Z precedes 14:30Z!
    assert (WORK_DIR / "timeline.html").is_file()
    print(f"[{LAB_ID}] PASS: Ordered mixed timezones into UTC and caught EVT-01/EVT-02 causal clash.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
