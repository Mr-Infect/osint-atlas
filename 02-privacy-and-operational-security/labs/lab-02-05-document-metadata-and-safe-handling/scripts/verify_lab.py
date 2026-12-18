"""Automated verification script for LAB-02-05."""

from __future__ import annotations

from pathlib import Path

from osint_atlas.file_metadata import extract_metadata

LAB_DIR = Path(__file__).resolve().parent.parent
REPO_ROOT = LAB_DIR.parents[2]
WORK_DIR = REPO_ROOT / "lab-work" / "lab-02-05"


def main() -> int:
    raw_png = extract_metadata(WORK_DIR / "raw" / "leaky-screenshot.png")
    raw_jpg = extract_metadata(WORK_DIR / "raw" / "leaky-photo.jpg")
    raw_pdf = extract_metadata(WORK_DIR / "raw" / "invoice-notice.pdf")

    assert raw_png.details.get("text_chunk_keys") == ["Author", "Comment"]
    assert raw_jpg.details.get("has_exif_segment") is True
    assert raw_jpg.details.get("has_xmp_segment") is True
    info = raw_pdf.details.get("info_fields", {})
    assert isinstance(info, dict) and info.get("Author") == "Analyst-Workstation-09"
    assert b"canary.example/doc-991" in (WORK_DIR / "raw" / "invoice-notice.pdf").read_bytes()

    clean_png_path = WORK_DIR / "clean" / "clean-screenshot.png"
    clean_jpg_path = WORK_DIR / "clean" / "clean-photo.jpg"
    assert clean_png_path.is_file() and clean_jpg_path.is_file(), "Run osint-redact strip first."

    clean_png = extract_metadata(clean_png_path)
    clean_jpg = extract_metadata(clean_jpg_path)
    assert "text_chunk_keys" not in clean_png.details
    assert clean_jpg.details.get("has_exif_segment") is False
    assert clean_jpg.details.get("has_xmp_segment") is False

    print("[PASS] LAB-02-05 checks succeeded.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
