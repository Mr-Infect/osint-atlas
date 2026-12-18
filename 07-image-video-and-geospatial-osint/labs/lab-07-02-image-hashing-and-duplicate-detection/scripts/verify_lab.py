"""Automated verification script for LAB-07-02."""

from __future__ import annotations

import json
from pathlib import Path

from osint_atlas.image_dup_detector import compare_image_directory
from osint_atlas.perceptual_hash import hamming_distance, hash_image_file

LAB_DIR = Path(__file__).resolve().parent.parent
REPO_ROOT = LAB_DIR.parents[2]
WORK_DIR = REPO_ROOT / "lab-work" / "lab-07-02"


def main() -> int:
    corpus = WORK_DIR / "corpus"
    assert (corpus / "orig.png").is_file(), "Run setup_lab.py first."

    h_orig = hash_image_file(corpus / "orig.png")
    h_res = hash_image_file(corpus / "resized_50pct.png")
    h_unrel = hash_image_file(corpus / "unrelated_scene.png")
    h_crop = hash_image_file(corpus / "cropped_35pct.png")

    assert h_orig.sha256 != h_res.sha256
    assert hamming_distance(h_orig.phash_hex, h_res.phash_hex) <= 6
    assert hamming_distance(h_orig.phash_hex, h_unrel.phash_hex) >= 14
    assert hamming_distance(h_orig.phash_hex, h_crop.phash_hex) > 8

    res_jpg = corpus / "recompressed_q45.jpg"
    if res_jpg.is_file():
        h_jpg = hash_image_file(res_jpg)
        assert h_orig.sha256 != h_jpg.sha256
        assert hamming_distance(h_orig.phash_hex, h_jpg.phash_hex) <= 6

    res = compare_image_directory(corpus, metric="phash", max_hamming=8)
    matched_names = {(p["left"], p["right"]) for p in res["matched_pairs"]}  # type: ignore[index]
    assert not any("unrelated_scene.png" in pair for pair in matched_names)
    (WORK_DIR / "hash-comparison.json").write_text(json.dumps(res, indent=2), encoding="utf-8")

    print("[PASS] LAB-07-02 checks succeeded.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
