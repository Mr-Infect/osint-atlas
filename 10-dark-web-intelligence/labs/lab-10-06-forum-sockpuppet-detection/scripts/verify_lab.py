#!/usr/bin/env python3
"""Verification script for LAB-10-06: Forum Reconstruction and Sockpuppet Vouch Analysis."""

from __future__ import annotations

import json
from pathlib import Path

LAB_ID = "LAB-10-06"
REPO_ROOT = Path(__file__).resolve().parents[4]
WORK_DIR = REPO_ROOT / "lab-work" / "lab-10-06-forum-sockpuppet-detection"


def main() -> int:
    res = json.loads((WORK_DIR / "forum_analysis.json").read_text(encoding="utf-8"))
    assert res["post_count"] >= 3
    assert len(res["sockpuppet_vouch_alerts"]) >= 1, "Must detect coordinated new-account vouch ring"
    print(f"[{LAB_ID}] PASS: Flagged {len(res['sockpuppet_vouch_alerts'])} sockpuppet vouch alert(s).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
