"""Automated verification script for LAB-07-04."""

from __future__ import annotations

from pathlib import Path

from osint_atlas.evidence_hash import verify_hash_list
from osint_atlas.perceptual_hash import hamming_distance
from osint_atlas.video_inspector import extract_keyframes, inspect_video_container

LAB_DIR = Path(__file__).resolve().parent.parent
REPO_ROOT = LAB_DIR.parents[2]
WORK_DIR = REPO_ROOT / "lab-work" / "lab-07-04"


def main() -> int:
    mp4 = WORK_DIR / "synthetic_event.mp4"
    assert mp4.is_file(), "Run setup_lab.py first."

    info = inspect_video_container(mp4)
    assert info["video_codec"] == "h264"
    assert "aac" in info["audio_codecs"]  # type: ignore[operator]
    assert int(str(info["frame_count"])) >= 25
    tags = info["format_tags"]
    assert isinstance(tags, dict) and str(tags.get("creation_time", "")).startswith("2026-11-10")

    out_dir = WORK_DIR / "out"
    kf = extract_keyframes(mp4, out_dir, case_id="CASE-LAB-07-04")
    frames = kf["keyframes"]
    assert isinstance(frames, list) and len(frames) >= 2
    assert hamming_distance(str(frames[0]["phash"]), str(frames[-1]["phash"])) > 0

    ok, msgs = verify_hash_list(out_dir / "keyframes" / "keyframes-manifest.json")
    assert ok, f"Keyframe manifest verify failed: {msgs}"

    print("[PASS] LAB-07-04 checks succeeded.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
