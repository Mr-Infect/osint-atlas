"""Automated verification script for LAB-07-01."""

from __future__ import annotations

from pathlib import Path

from osint_atlas.image_metadata import inspect_image_metadata

LAB_DIR = Path(__file__).resolve().parent.parent
REPO_ROOT = LAB_DIR.parents[2]
WORK_DIR = REPO_ROOT / "lab-work" / "lab-07-01"


def main() -> int:
    r1 = inspect_image_metadata(WORK_DIR / "landmark_unedited.png")
    assert r1.detected_format == "PNG"
    assert r1.extension_matches is True
    assert round(float(str(r1.exif_tags["GPSLatitudeDD"])), 4) == 47.6062
    assert round(float(str(r1.exif_tags["GPSLongitudeDD"])), 4) == -122.3321

    r2 = inspect_image_metadata(WORK_DIR / "contradictory_export.jpg")
    assert r2.detected_format == "JPEG"
    assert r2.has_ifd1_thumbnail is True
    assert r2.xmp_tags.get("CreatorTool") == "GIMP 2.10"
    assert any("Chronological contradiction" in w for w in r2.warnings)
    assert any("Clock mismatch" in w for w in r2.warnings)

    r3 = inspect_image_metadata(WORK_DIR / "spoofed_ext.jpg")
    assert r3.detected_format == "PNG"
    assert r3.extension_matches is False

    print("[PASS] LAB-07-01 checks succeeded.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
