"""Automated verification script for LAB-07-05."""

from __future__ import annotations

import json
from pathlib import Path

from osint_atlas.ocr_pipeline import compute_cer_wer, run_ocr_image

LAB_DIR = Path(__file__).resolve().parent.parent
REPO_ROOT = LAB_DIR.parents[2]
WORK_DIR = REPO_ROOT / "lab-work" / "lab-07-05"


def main() -> int:
    img = WORK_DIR / "notice_scan.png"
    assert img.is_file(), "Run setup_lab.py first."
    assert (WORK_DIR / "sample_16k.wav").is_file()
    assert (WORK_DIR / "audio_spectrogram.png").is_file()

    ocr_res = run_ocr_image(img, lang="eng", psm=6)
    ref_txt = (WORK_DIR / "ref_notice.txt").read_text(encoding="utf-8")
    err_ocr = compute_cer_wer(ref_txt, str(ocr_res["extracted_text"]))
    assert err_ocr.cer <= 0.15, f"OCR accuracy unexpectedly poor: {ocr_res['extracted_text']!r}"

    ref_asr = (WORK_DIR / "ref_transcript.txt").read_text(encoding="utf-8")
    noisy_asr = (WORK_DIR / "noisy_asr_transcript.txt").read_text(encoding="utf-8")
    err_asr = compute_cer_wer(ref_asr, noisy_asr)
    assert err_asr.char_edits > 0 and err_asr.word_edits == 2 and err_asr.wer > 0.25

    err_fixed = compute_cer_wer(ref_asr, ref_asr)
    assert err_fixed.cer == 0.0 and err_fixed.wer == 0.0

    (WORK_DIR / "ocr-asr-eval.json").write_text(
        json.dumps(
            {
                "ocr_extracted": ocr_res["extracted_text"],
                "ocr_cer": err_ocr.cer,
                "noisy_asr_cer": err_asr.cer,
                "noisy_asr_wer": err_asr.wer,
            },
            indent=2,
        ),
        encoding="utf-8",
    )
    print("[PASS] LAB-07-05 checks succeeded.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
