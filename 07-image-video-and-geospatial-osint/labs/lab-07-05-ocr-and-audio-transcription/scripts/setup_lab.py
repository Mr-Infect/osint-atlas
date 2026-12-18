"""Setup script for LAB-07-05: synthetic OCR document image & 16kHz WAV audio fixture."""

from __future__ import annotations

import shutil
import subprocess
from pathlib import Path

LAB_DIR = Path(__file__).resolve().parent.parent
REPO_ROOT = LAB_DIR.parents[2]
WORK_DIR = REPO_ROOT / "lab-work" / "lab-07-05"


def main() -> int:
    WORK_DIR.mkdir(parents=True, exist_ok=True)
    conv = shutil.which("convert")
    ffmpeg = shutil.which("ffmpeg")
    if not conv or not ffmpeg:
        raise RuntimeError("Both ImageMagick convert and ffmpeg are required for LAB-07-05 setup.")

    ref_notice = "NORTHWIND AUDIT 2026\nINVOICE 8042 PAID"
    (WORK_DIR / "ref_notice.txt").write_text(ref_notice + "\n", encoding="utf-8")

    # Render crisp large high-contrast black-on-white PNG so Tesseract LSTM decodes cleanly
    subprocess.run(
        [
            conv,
            "-size",
            "800x260",
            "xc:white",
            "-fill",
            "black",
            "-pointsize",
            "42",
            "-gravity",
            "Center",
            "-annotate",
            "+0+0",
            ref_notice,
            str(WORK_DIR / "notice_scan.png"),
        ],
        check=True,
    )

    # Generate clean 16kHz mono PCM audio fixture + spectrogram
    wav = WORK_DIR / "sample_16k.wav"
    subprocess.run(
        [
            ffmpeg,
            "-y",
            "-v",
            "error",
            "-f",
            "lavfi",
            "-i",
            "sine=frequency=1000:sample_rate=16000:duration=1.2",
            "-ac",
            "1",
            "-ar",
            "16000",
            "-c:a",
            "pcm_s16le",
            str(wav),
        ],
        check=True,
    )
    subprocess.run(
        [
            ffmpeg,
            "-y",
            "-v",
            "error",
            "-i",
            str(wav),
            "-lavfi",
            "showspectrumpic=s=640x320:legend=disabled",
            str(WORK_DIR / "audio_spectrogram.png"),
        ],
        check=True,
    )

    # Write reference & noisy ASR transcript fixtures for WER/CER exercise
    (WORK_DIR / "ref_transcript.txt").write_text(
        "Civic bridge inspection confirmed INV 8042 clear.\n", encoding="utf-8"
    )
    (WORK_DIR / "noisy_asr_transcript.txt").write_text(
        "Civic bridge inspection confirmed INV B042 closed.\n", encoding="utf-8"
    )
    print(f"[OK] LAB-07-05 workspace prepared at {WORK_DIR}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
