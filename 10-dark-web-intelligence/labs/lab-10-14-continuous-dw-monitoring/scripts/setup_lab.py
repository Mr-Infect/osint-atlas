#!/usr/bin/env python3
"""Setup script for LAB-10-14: Continuous Dark Web Watchlist Monitoring and Alert Pipeline."""

from __future__ import annotations

import json
from pathlib import Path

LAB_ID = "LAB-10-14"
REPO_ROOT = Path(__file__).resolve().parents[4]
WORK_DIR = REPO_ROOT / "lab-work" / "lab-10-14-continuous-dw-monitoring"


def main() -> int:
    WORK_DIR.mkdir(parents=True, exist_ok=True)
    from osint_atlas.dw_monitor import run_monitoring_pipeline
    adv_path = str(REPO_ROOT / "10-dark-web-intelligence" / "datasets" / "synthetic_advisories.json")
    forum_path = str(REPO_ROOT / "10-dark-web-intelligence" / "datasets" / "synthetic_forum.json")
    res = run_monitoring_pipeline([adv_path, forum_path], watch_domain="riverwatch-example.test")
    (WORK_DIR / "monitor_digest.json").write_text(json.dumps(res, indent=2), encoding="utf-8")
    print(f"[{LAB_ID}] Executed monitoring pipeline into {WORK_DIR}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
