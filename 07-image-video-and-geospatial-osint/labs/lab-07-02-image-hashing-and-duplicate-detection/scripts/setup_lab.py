"""Setup script for LAB-07-02: deterministic synthetic perceptual-hash test corpus."""

from __future__ import annotations

import shutil
import struct
import subprocess
import zlib
from pathlib import Path

LAB_DIR = Path(__file__).resolve().parent.parent
REPO_ROOT = LAB_DIR.parents[2]
WORK_DIR = REPO_ROOT / "lab-work" / "lab-07-02"


def _write_png(path: Path, w: int, h: int, rows: list[bytes]) -> None:
    def chunk(ct: bytes, d: bytes) -> bytes:
        return struct.pack(">I", len(d)) + ct + d + struct.pack(">I", zlib.crc32(ct + d) & 0xFFFFFFFF)

    ihdr = struct.pack(">IIBBBBB", w, h, 8, 2, 0, 0, 0)
    raw_scan = b"".join(b"\x00" + row for row in rows)
    data = b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", ihdr) + chunk(b"IDAT", zlib.compress(raw_scan)) + chunk(b"IEND", b"")
    path.write_bytes(data)


def main() -> int:
    corpus = WORK_DIR / "corpus"
    corpus.mkdir(parents=True, exist_ok=True)
    w, h = 240, 160

    # Original structured landmark-like synthetic pattern (asymmetric diagonal + tower block + gradient sky)
    orig_rows: list[bytes] = []
    for y in range(h):
        row = bytearray()
        for x in range(w):
            r = int((x / w) * 200)
            g = int((y / h) * 180)
            b = 220 if (y < 70 and x > 140) else 40
            if 30 <= x <= 80 and y >= 40:
                r, g, b = 240, 210, 50  # bright asymmetric tower silhouette
            if abs((y - 20) - int(0.5 * x)) < 6:
                r, g, b = 20, 20, 20  # diagonal bridge span
            row.extend((r, g, b))
        orig_rows.append(bytes(row))
    orig_path = corpus / "orig.png"
    _write_png(orig_path, w, h, orig_rows)

    # Unrelated high-contrast horizontal stripe/checkerboard pattern
    unrel_rows: list[bytes] = []
    for y in range(h):
        row = bytearray()
        for x in range(w):
            val = 235 if ((x // 24 + y // 20) % 2 == 0) else 15
            row.extend((val, 255 - val, val // 2))
        unrel_rows.append(bytes(row))
    _write_png(corpus / "unrelated_scene.png", w, h, unrel_rows)

    conv = shutil.which("convert")
    if conv:
        subprocess.run([conv, str(orig_path), "-resize", "50%", str(corpus / "resized_50pct.png")], check=True)
        subprocess.run([conv, str(orig_path), "-quality", "45", str(corpus / "recompressed_q45.jpg")], check=True)
        subprocess.run([conv, str(orig_path), "-colorspace", "Gray", str(corpus / "grayscale.png")], check=True)
        subprocess.run([conv, str(orig_path), "-crop", "150x100+80+50", "+repage", str(corpus / "cropped_35pct.png")], check=True)
    else:
        # Pure-Python fallback transforms if ImageMagick unavailable
        _write_png(corpus / "resized_50pct.png", w // 2, h // 2, [r[::2] for r in orig_rows[::2]])
        _write_png(corpus / "cropped_35pct.png", 150, 100, [r[80 * 3 : 230 * 3] for r in orig_rows[50:150]])

    print(f"[OK] LAB-07-02 workspace prepared at {corpus}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
