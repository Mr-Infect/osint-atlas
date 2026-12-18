#!/usr/bin/env python3
"""Setup script for LAB-10-06: Forum Reconstruction and Sockpuppet Vouch Analysis."""

from __future__ import annotations

import json
from pathlib import Path

LAB_ID = "LAB-10-06"
REPO_ROOT = Path(__file__).resolve().parents[4]
WORK_DIR = REPO_ROOT / "lab-work" / "lab-10-06-forum-sockpuppet-detection"


def main() -> int:
    WORK_DIR.mkdir(parents=True, exist_ok=True)
    from osint_atlas.dw_forum_parser import analyze_forum_posts
    raw = json.loads((REPO_ROOT / "10-dark-web-intelligence" / "datasets" / "synthetic_forum.json").read_text(encoding="utf-8"))
    analysis = analyze_forum_posts(raw["posts"])
    (WORK_DIR / "forum_analysis.json").write_text(json.dumps(analysis, indent=2), encoding="utf-8")
    print(f"[{LAB_ID}] Generated forum analysis at {WORK_DIR}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
