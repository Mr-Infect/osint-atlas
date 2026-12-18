"""Video container inspection, frame PTS timeline extraction, and keyframe preservation tool.

Wraps `/usr/bin/ffprobe` and `/usr/bin/ffmpeg` cleanly with explicit timeouts and
generates SHA-256 manifests over extracted frames for Module 07 & Phase 4 Capstone labs.

MIT License - Copyright (c) 2026 OSINT-ATLAS Contributors.
"""

from __future__ import annotations

import argparse
import json
import shutil
import subprocess
import sys
from collections import Counter
from collections.abc import Sequence
from pathlib import Path

from osint_atlas.evidence_hash import compute_file_hash
from osint_atlas.logging_utils import configure_logging
from osint_atlas.manifest_gen import generate_manifest, write_manifest
from osint_atlas.perceptual_hash import hash_image_file


def inspect_video_container(video_path: Path) -> dict[str, object]:
    """Run ffprobe read-only inspection capturing format atoms, streams, VFR, and PTS frames."""
    if not video_path.is_file():
        raise FileNotFoundError(f"Video file not found: {video_path}")
    ffprobe = shutil.which("ffprobe")
    if not ffprobe:
        raise RuntimeError("ffprobe binary not found on PATH.")

    meta_raw = subprocess.check_output(
        [
            ffprobe,
            "-v",
            "quiet",
            "-print_format",
            "json",
            "-show_format",
            "-show_streams",
            str(video_path),
        ],
        timeout=20,
    )
    meta = json.loads(meta_raw.decode("utf-8"))

    frames_raw = subprocess.check_output(
        [
            ffprobe,
            "-v",
            "quiet",
            "-select_streams",
            "v:0",
            "-show_entries",
            "frame=pict_type,pts_time",
            "-print_format",
            "json",
            str(video_path),
        ],
        timeout=30,
    )
    frames = json.loads(frames_raw.decode("utf-8")).get("frames", [])
    pict_counts = Counter(str(fr.get("pict_type", "?")) for fr in frames)

    video_streams = [s for s in meta.get("streams", []) if s.get("codec_type") == "video"]
    audio_streams = [s for s in meta.get("streams", []) if s.get("codec_type") == "audio"]
    v0 = video_streams[0] if video_streams else {}
    vfr = bool(v0 and v0.get("r_frame_rate") != v0.get("avg_frame_rate"))

    return {
        "file_path": str(video_path),
        "sha256": compute_file_hash(video_path).digest,
        "format_name": meta.get("format", {}).get("format_name"),
        "duration_sec": meta.get("format", {}).get("duration"),
        "format_tags": meta.get("format", {}).get("tags", {}),
        "video_codec": v0.get("codec_name"),
        "width": v0.get("width"),
        "height": v0.get("height"),
        "r_frame_rate": v0.get("r_frame_rate"),
        "avg_frame_rate": v0.get("avg_frame_rate"),
        "vfr_detected": vfr,
        "audio_codecs": [a.get("codec_name") for a in audio_streams],
        "frame_count": len(frames),
        "frame_type_counts": dict(pict_counts),
        "sample_keyframe_pts": [fr.get("pts_time") for fr in frames if fr.get("pict_type") == "I"][
            :20
        ],
    }


def extract_keyframes(
    video_path: Path,
    output_dir: Path,
    *,
    case_id: str = "CASE-VIDEO-07",
) -> dict[str, object]:
    """Extract I-frame keyframes cleanly with `-fps_mode vfr`, pHash, and SHA-256 manifest."""
    if not video_path.is_file():
        raise FileNotFoundError(f"Video file not found: {video_path}")
    ffmpeg = shutil.which("ffmpeg")
    if not ffmpeg:
        raise RuntimeError("ffmpeg binary not found on PATH.")

    frames_dir = output_dir / "keyframes"
    frames_dir.mkdir(parents=True, exist_ok=True)
    manifest_file = frames_dir / "keyframes-manifest.json"
    if manifest_file.exists():
        manifest_file.unlink()
    for stale in frames_dir.glob("keyframe_*.png"):
        stale.unlink()
    subprocess.run(
        [
            ffmpeg,
            "-y",
            "-v",
            "error",
            "-skip_frame",
            "nokey",
            "-i",
            str(video_path),
            "-vsync",
            "vfr",
            str(frames_dir / "keyframe_%04d.png"),
        ],
        check=True,
        timeout=30,
    )
    frame_paths = sorted(frames_dir.glob("keyframe_*.png"))
    hashed = [
        {
            "file": p.name,
            "sha256": compute_file_hash(p).digest,
            "phash": hash_image_file(p).phash_hex,
        }
        for p in frame_paths
    ]
    manifest = generate_manifest(frames_dir, case_id=case_id, collector="osint-video")
    manifest_file = frames_dir / "keyframes-manifest.json"
    write_manifest(manifest, manifest_file)
    return {"extracted_keyframes": len(hashed), "manifest": str(manifest_file), "keyframes": hashed}


def build_parser() -> argparse.ArgumentParser:
    """Create CLI parser for osint-video."""
    parser = argparse.ArgumentParser(
        prog="osint-video",
        description="Inspect video/audio streams with ffprobe and extract hashed keyframes.",
    )
    sub = parser.add_subparsers(dest="cmd", required=True)
    ins = sub.add_parser("inspect", help="Inspect streams, codecs, metadata tags, and PTS")
    ins.add_argument("video_path", type=Path)
    ext = sub.add_parser("keyframes", help="Extract I-frames with perceptual hashes & manifest")
    ext.add_argument("video_path", type=Path)
    ext.add_argument("-o", "--output-dir", type=Path, required=True)
    ext.add_argument("--case-id", default="CASE-VIDEO-07")
    parser.add_argument(
        "--log-level", default="WARNING", choices=("DEBUG", "INFO", "WARNING", "ERROR")
    )
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    """CLI entry point for osint-video."""
    parser = build_parser()
    args = parser.parse_args(list(argv) if argv is not None else None)
    logger = configure_logging(level=args.log_level, json_output=False)
    try:
        if args.cmd == "inspect":
            out = inspect_video_container(args.video_path)
        else:
            out = extract_keyframes(args.video_path, args.output_dir, case_id=args.case_id)
        print(json.dumps(out, indent=2))
        return 0
    except (
        FileNotFoundError,
        RuntimeError,
        ValueError,
        OSError,
        subprocess.SubprocessError,
    ) as exc:
        logger.error("%s", exc)
        return 1


if __name__ == "__main__":
    sys.exit(main())
