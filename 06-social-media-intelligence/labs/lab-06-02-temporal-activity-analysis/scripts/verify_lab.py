"""Automated verification script for LAB-06-02."""

from __future__ import annotations

import json
from pathlib import Path

from osint_atlas.temporal_analyzer import analyze_temporal_activity, export_timeline_svg, load_posts

LAB_DIR = Path(__file__).resolve().parent.parent
REPO_ROOT = LAB_DIR.parents[2]
WORK_DIR = REPO_ROOT / "lab-work" / "lab-06-02"


def main() -> int:
    posts_path = WORK_DIR / "posts.json"
    assert posts_path.is_file(), "Run setup_lab.py first."

    posts = load_posts(posts_path)
    rep15 = analyze_temporal_activity(posts, bin_minutes=15, z_threshold=2.5, sync_window_sec=60)
    bursts = rep15.get("burst_bins", [])
    syncs = rep15.get("sync_events", [])
    assert isinstance(bursts, list) and len(bursts) >= 2
    assert isinstance(syncs, list) and len(syncs) >= 5
    tags_in_bursts = {str(b.get("top_hashtag", "")) for b in bursts}
    assert "#TransitUpdate" in tags_in_bursts

    svg_path = WORK_DIR / "timeline.svg"
    export_timeline_svg(rep15, svg_path)
    assert "<svg" in svg_path.read_text(encoding="utf-8")
    (WORK_DIR / "temporal-15m.json").write_text(json.dumps(rep15, indent=2), encoding="utf-8")

    print("[PASS] LAB-06-02 checks succeeded.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
