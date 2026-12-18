"""Tests for osint_atlas.file_metadata."""

from __future__ import annotations

import struct
import zlib
from pathlib import Path
from zipfile import ZipFile

from osint_atlas.file_metadata import extract_metadata


def _minimal_png(width: int = 16, height: int = 8) -> bytes:
    ihdr_data = struct.pack(">IIBBBBB", width, height, 8, 2, 0, 0, 0)
    ihdr_crc = zlib.crc32(b"IHDR" + ihdr_data) & 0xFFFFFFFF
    ihdr = struct.pack(">I", len(ihdr_data)) + b"IHDR" + ihdr_data + struct.pack(">I", ihdr_crc)
    iend_crc = zlib.crc32(b"IEND") & 0xFFFFFFFF
    iend = struct.pack(">I", 0) + b"IEND" + struct.pack(">I", iend_crc)
    return b"\x89PNG\r\n\x1a\n" + ihdr + iend


def test_png_and_extension_mismatch(tmp_path: Path) -> None:
    disguised = tmp_path / "fake.txt"
    disguised.write_bytes(_minimal_png(32, 24))

    meta = extract_metadata(disguised)
    assert meta.detected_format == "PNG"
    assert meta.details["width_px"] == 32
    assert meta.details["height_px"] == 24
    assert any("Extension mismatch" in w for w in meta.warnings)


def test_pdf_info_and_zip_traversal_warning(tmp_path: Path) -> None:
    pdf_path = tmp_path / "doc.pdf"
    pdf_path.write_bytes(b"%PDF-1.7\n<< /Author (Atlas Bot) /Title (Sample) >>\n%%EOF\n")
    pdf_meta = extract_metadata(pdf_path)
    assert pdf_meta.detected_format == "PDF"
    assert pdf_meta.details["pdf_version"] == "1.7"
    info = pdf_meta.details["info_fields"]
    assert isinstance(info, dict)
    assert info["Author"] == "Atlas Bot"

    zip_path = tmp_path / "archive.zip"
    with ZipFile(zip_path, "w") as zf:
        zf.writestr("../escape.txt", "unsafe")
    zip_meta = extract_metadata(zip_path)
    assert zip_meta.detected_format == "ZIP"
    assert any("traversal" in w.lower() for w in zip_meta.warnings)
