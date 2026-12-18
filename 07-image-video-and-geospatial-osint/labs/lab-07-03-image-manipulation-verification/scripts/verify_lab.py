"""Automated verification script for LAB-07-03."""

from __future__ import annotations

import json
import statistics
from pathlib import Path

from osint_atlas.image_metadata import inspect_image_metadata
from osint_atlas.perceptual_hash import load_grayscale_matrix

LAB_DIR = Path(__file__).resolve().parent.parent
REPO_ROOT = LAB_DIR.parents[2]
WORK_DIR = REPO_ROOT / "lab-work" / "lab-07-03"


def main() -> int:
    orig_p = WORK_DIR / "original_scene.png"
    assert orig_p.is_file(), "Run setup_lab.py first."

    reup_p = WORK_DIR / "social_reupload_q80.jpg"
    mod_p = WORK_DIR / "modified_splice.jpg"
    if not reup_p.is_file():
        reup_p = WORK_DIR / "social_reupload_q80.png"
        mod_p = WORK_DIR / "modified_splice.png"

    meta_reup = inspect_image_metadata(reup_p)
    assert meta_reup.detected_format in ("JPEG", "PNG")

    _, _, g_orig = load_grayscale_matrix(orig_p)
    _, _, g_reup = load_grayscale_matrix(reup_p)
    _, _, g_mod = load_grayscale_matrix(mod_p)

    diffs_reup = [
        abs(g_orig[y][x] - g_reup[y][x]) for y in range(len(g_orig)) for x in range(len(g_orig[0]))
    ]
    diffs_mod = [
        abs(g_orig[y][x] - g_mod[y][x]) for y in range(len(g_orig)) for x in range(len(g_orig[0]))
    ]

    mae_reup = statistics.fmean(diffs_reup)
    mae_mod = statistics.fmean(diffs_mod)
    assert mae_reup < 6.0, f"Expected subtle recompression residual, got {mae_reup}"
    assert max(diffs_mod) >= 100 and mae_mod > mae_reup * 3.0

    verdict = {
        "mae_reupload_authentic": round(mae_reup, 2),
        "mae_modified_splice": round(mae_mod, 2),
        "max_local_delta_splice": max(diffs_mod),
        "uncertainty_note": (
            "Pixel residuals confirm localized change only relative to original_scene.png; standalone "
            "ELA or stripped EXIF without an anchor baseline remains inconclusive."
        ),
    }
    (WORK_DIR / "manipulation-report.json").write_text(json.dumps(verdict, indent=2), encoding="utf-8")
    print("[PASS] LAB-07-03 checks succeeded.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
