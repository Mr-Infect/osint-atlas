"""Setup script for LAB-07-04: synthesize multi-scene H.264 + AAC test video."""

from __future__ import annotations

import shutil
import subprocess
from pathlib import Path

LAB_DIR = Path(__file__).resolve().parent.parent
REPO_ROOT = LAB_DIR.parents[2]
WORK_DIR = REPO_ROOT / "lab-work" / "lab-07-04"


def main() -> int:
    WORK_DIR.mkdir(parents=True, exist_ok=True)
    ffmpeg = shutil.which("ffmpeg")
    if not ffmpeg:
        raise RuntimeError("ffmpeg binary required for LAB-07-04 setup.")

    out_mp4 = WORK_DIR / "synthetic_event.mp4"
    # Concatenate two distinct visual/audio scenes cleanly via filter_complex
    subprocess.run(
        [
            ffmpeg,
            "-y",
            "-v",
            "error",
            "-f",
            "lavfi",
            "-i",
            "testsrc2=size=320x240:rate=10:duration=1.5",
            "-f",
            "lavfi",
            "-i",
            "sine=frequency=440:sample_rate=16000:duration=1.5",
            "-f",
            "lavfi",
            "-i",
            "smptebars=size=320x240:rate=10:duration=1.5",
            "-f",
            "lavfi",
            "-i",
            "sine=frequency=880:sample_rate=16000:duration=1.5",
            "-filter_complex",
            "[0:v][1:a][2:v][3:a]concat=n=2:v=1:a=1[v][a]",
            "-map",
            "[v]",
            "-map",
            "[a]",
            "-c:v",
            "libx264",
            "-pix_fmt",
            "yuv420p",
            "-g",
            "15",
            "-c:a",
            "aac",
            "-metadata",
            "creation_time=2026-11-10T12:00:00Z",
            str(out_mp4),
        ],
        check=True,
        timeout=30,
    )
    print(f"[OK] LAB-07-04 workspace prepared at {WORK_DIR}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
