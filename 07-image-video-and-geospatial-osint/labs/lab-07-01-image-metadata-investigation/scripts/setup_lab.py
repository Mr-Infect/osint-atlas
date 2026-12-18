"""Setup script for LAB-07-01: generates controlled EXIF/XMP/IFD1 PNG & JPEG fixtures."""

from __future__ import annotations

import struct
import zlib
from pathlib import Path

LAB_DIR = Path(__file__).resolve().parent.parent
REPO_ROOT = LAB_DIR.parents[2]
WORK_DIR = REPO_ROOT / "lab-work" / "lab-07-01"


def _png_chunk(ctype: bytes, data: bytes) -> bytes:
    return struct.pack(">I", len(data)) + ctype + data + struct.pack(">I", zlib.crc32(ctype + data) & 0xFFFFFFFF)


def _make_minimal_png(w: int, h: int, extra_chunks: list[bytes] | None = None) -> bytes:
    ihdr = struct.pack(">IIBBBBB", w, h, 8, 2, 0, 0, 0)
    raw_scanlines = b"".join(b"\x00" + (b"\x20\x60\xb0" * w) for _ in range(h))
    idat = zlib.compress(raw_scanlines)
    chunks = [_png_chunk(b"IHDR", ihdr), _png_chunk(b"IDAT", idat)]
    if extra_chunks:
        chunks[1:1] = extra_chunks
    chunks.append(_png_chunk(b"IEND", b""))
    return b"\x89PNG\r\n\x1a\n" + b"".join(chunks)


def _build_tiff_exif(
    *,
    make: str,
    software: str,
    dt_orig: str,
    dt_mod: str,
    gps_date: str,
    include_ifd1: bool,
) -> bytes:
    """Construct a valid little-endian TIFF EXIF blob cleanly."""
    # Pack ASCII & Rational values at end of IFD0/ExifIFD/GPS blocks dynamically
    blob = bytearray(b"II*\x00\x08\x00\x00\x00")
    entries_ifd0: list[tuple[int, int, int, bytes]] = []
    extra_data = bytearray()

    # Reserve fixed header size estimate: IFD0 max 6 entries (2 + 72 + 4 = 78 bytes), so ExifIFD starts at 8 + 78 = 86
    # Instead write clean two-pass offset builder:
    def make_str(s: str) -> bytes:
        return s.encode("ascii") + b"\x00"

    str_vals: list[tuple[int, str]] = [
        (0x010F, make),
        (0x0131, software),
        (0x0132, dt_mod),
    ]
    # Build payload offsets cleanly starting after IFD tables
    ifd0_len = 2 + 5 * 12 + 4
    exif_ifd_off = 8 + ifd0_len
    exif_len = 2 + 1 * 12 + 4
    gps_ifd_off = exif_ifd_off + exif_len
    gps_len = 2 + 5 * 12 + 4
    data_start = gps_ifd_off + gps_len

    def alloc(raw_b: bytes) -> int:
        off = data_start + len(extra_data)
        extra_data.extend(raw_b)
        return off

    # IFD0 entries
    for tid, s in str_vals:
        b = make_str(s)
        entries_ifd0.append((tid, 2, len(b), struct.pack("<I", alloc(b))))
    entries_ifd0.append((0x8769, 4, 1, struct.pack("<I", exif_ifd_off)))
    entries_ifd0.append((0x8825, 4, 1, struct.pack("<I", gps_ifd_off)))

    # ExifIFD (DateTimeOriginal)
    dto_b = make_str(dt_orig)
    entries_exif = [(0x9003, 2, len(dto_b), struct.pack("<I", alloc(dto_b)))]

    # GPSIFD (47 36 22.32 N, 122 19 55.56 W, GPSDateStamp)
    lat_r = struct.pack("<IIIIII", 47, 1, 36, 1, 2232, 100)
    lon_r = struct.pack("<IIIIII", 122, 1, 19, 1, 5556, 100)
    gps_d_b = make_str(gps_date)
    entries_gps = [
        (0x0001, 2, 2, b"N\x00\x00\x00"),
        (0x0002, 5, 3, struct.pack("<I", alloc(lat_r))),
        (0x0003, 2, 2, b"W\x00\x00\x00"),
        (0x0004, 5, 3, struct.pack("<I", alloc(lon_r))),
        (0x001D, 2, len(gps_d_b), struct.pack("<I", alloc(gps_d_b))),
    ]

    ifd1_off = (data_start + len(extra_data)) if include_ifd1 else 0
    blob.extend(struct.pack("<H", len(entries_ifd0)))
    for tid, dt, cnt, raw4 in entries_ifd0:
        blob.extend(struct.pack("<HHI", tid, dt, cnt) + raw4)
    blob.extend(struct.pack("<I", ifd1_off))

    blob.extend(struct.pack("<H", len(entries_exif)))
    for tid, dt, cnt, raw4 in entries_exif:
        blob.extend(struct.pack("<HHI", tid, dt, cnt) + raw4)
    blob.extend(struct.pack("<I", 0))

    blob.extend(struct.pack("<H", len(entries_gps)))
    for tid, dt, cnt, raw4 in entries_gps:
        blob.extend(struct.pack("<HHI", tid, dt, cnt) + raw4)
    blob.extend(struct.pack("<I", 0))

    blob.extend(extra_data)
    if include_ifd1:
        blob.extend(struct.pack("<HI", 0, 0))
    return bytes(blob)


def main() -> int:
    WORK_DIR.mkdir(parents=True, exist_ok=True)
    # 1. Consistent unedited PNG with eXIf chunk
    good_exif = _build_tiff_exif(
        make="AtlasCam",
        software="AtlasFirmware 1.0",
        dt_orig="2026:10:12 15:00:00",
        dt_mod="2026:10:12 15:00:00",
        gps_date="2026:10:12",
        include_ifd1=False,
    )
    png1 = _make_minimal_png(64, 48, [_png_chunk(b"eXIf", good_exif)])
    (WORK_DIR / "landmark_unedited.png").write_bytes(png1)

    # 2. Contradictory JPEG (APP1 EXIF + APP1 XMP + SOF0 + DQT + EOI)
    bad_exif = _build_tiff_exif(
        make="AtlasCam",
        software="GIMP 2.10",
        dt_orig="2026:10:12 15:00:00",
        dt_mod="2025:01:02 09:00:00",
        gps_date="2024:06:01",
        include_ifd1=True,
    )
    app1_exif = b"Exif\x00\x00" + bad_exif
    xmp_body = b'<x:xmpmeta xmlns:x="adobe:ns:meta/"><rdf:RDF xmlns:rdf="http://www.w3.org/1999/02/22-rdf-syntax-ns#" xmlns:xmp="http://ns.adobe.com/xap/1.0/"><rdf:Description xmp:CreatorTool="GIMP 2.10"/></rdf:RDF></x:xmpmeta>'
    app1_xmp = b"http://ns.adobe.com/xap/1.0/\x00" + xmp_body
    sof0 = struct.pack(">BHHB", 8, 48, 64, 3) + b"\x01\x11\x00" * 3
    dqt = b"\x00" + (b"\x10" * 64)

    def jseg(marker: int, payload: bytes) -> bytes:
        return bytes([0xFF, marker]) + struct.pack(">H", len(payload) + 2) + payload

    jpg_bytes = (
        b"\xff\xd8"
        + jseg(0xE1, app1_exif)
        + jseg(0xE1, app1_xmp)
        + jseg(0xDB, dqt)
        + jseg(0xC0, sof0)
        + b"\xff\xd9"
    )
    (WORK_DIR / "contradictory_export.jpg").write_bytes(jpg_bytes)

    # 3. Spoofed extension (PNG bytes saved as .jpg)
    (WORK_DIR / "spoofed_ext.jpg").write_bytes(png1)
    print(f"[OK] LAB-07-01 workspace prepared at {WORK_DIR}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
