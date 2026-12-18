"""Setup script for LAB-02-05: generates synthetic PNG, JPEG, and PDF with intentional metadata."""

from __future__ import annotations

import shutil
import struct
import zlib
from pathlib import Path

LAB_DIR = Path(__file__).resolve().parent.parent
REPO_ROOT = LAB_DIR.parents[2]
WORK_DIR = REPO_ROOT / "lab-work" / "lab-02-05"


def _png_chunk(chunk_type: bytes, data: bytes) -> bytes:
    crc = zlib.crc32(chunk_type + data) & 0xFFFFFFFF
    return struct.pack(">I", len(data)) + chunk_type + data + struct.pack(">I", crc)


def _build_leaky_png() -> bytes:
    ihdr = _png_chunk(b"IHDR", struct.pack(">IIBBBBB", 16, 16, 8, 2, 0, 0, 0))
    txt1 = _png_chunk(b"tEXt", b"Author\x00Analyst-Laptop-Ubuntu")
    txt2 = _png_chunk(b"tEXt", b"Comment\x00Internal Case 2026-05")
    iend = _png_chunk(b"IEND", b"")
    return b"\x89PNG\r\n\x1a\n" + ihdr + txt1 + txt2 + iend


def _build_leaky_jpeg() -> bytes:
    app1_exif = b"Exif\x00\x00SyntheticExifGPS=0.0,0.0"
    app1_xmp = b"http://ns.adobe.com/xap/1.0/\x00<xmp:CreatorTool>LabCam</xmp:CreatorTool>"
    seg1 = b"\xff\xe1" + struct.pack(">H", len(app1_exif) + 2) + app1_exif
    seg2 = b"\xff\xe1" + struct.pack(">H", len(app1_xmp) + 2) + app1_xmp
    sos = b"\xff\xda\x00\x08\x01\x01\x00\x00\x3f\x00\x00\xff\xd9"
    return b"\xff\xd8" + seg1 + seg2 + sos


def _build_leaky_pdf() -> bytes:
    return (
        b"%PDF-1.4\n"
        b"1 0 obj\n<< /Type /Catalog /OpenAction << /S /URI /URI (https://canary.example/doc-991) >> >>\nendobj\n"
        b"2 0 obj\n<< /Author (Analyst-Workstation-09) /Creator (LibreOffice 24.8) >>\nendobj\n"
        b"%%EOF\n"
    )


def main() -> int:
    if WORK_DIR.exists():
        shutil.rmtree(WORK_DIR)
    raw_dir = WORK_DIR / "raw"
    clean_dir = WORK_DIR / "clean"
    raw_dir.mkdir(parents=True)
    clean_dir.mkdir(parents=True)

    (raw_dir / "leaky-screenshot.png").write_bytes(_build_leaky_png())
    (raw_dir / "leaky-photo.jpg").write_bytes(_build_leaky_jpeg())
    (raw_dir / "invoice-notice.pdf").write_bytes(_build_leaky_pdf())
    print(f"Generated synthetic metadata fixtures at {raw_dir}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
