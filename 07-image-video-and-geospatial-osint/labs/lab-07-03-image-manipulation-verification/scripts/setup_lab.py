"""Setup script for LAB-07-03: synthetic authentic, recompressed & spliced imagery."""

from __future__ import annotations

import shutil
import struct
import subprocess
import zlib
from pathlib import Path

LAB_DIR = Path(__file__).resolve().parent.parent
REPO_ROOT = LAB_DIR.parents[2]
WORK_DIR = REPO_ROOT / "lab-work" / "lab-07-03"


def _write_png(path: Path, w: int, h: int, pixels: list[list[tuple[int, int, int]]]) -> None:
    def chunk(ct: bytes, d: bytes) -> bytes:
        return struct.pack(">I", len(d)) + ct + d + struct.pack(">I", zlib.crc32(ct + d) & 0xFFFFFFFF)

    ihdr = struct.pack(">IIBBBBB", w, h, 8, 2, 0, 0, 0)
    raw_scan = b"".join(
        b"\x00" + bytes(v for rgb in row for v in rgb) for row in pixels
    )
    path.write_bytes(
        b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", ihdr) + chunk(b"IDAT", zlib.compress(raw_scan)) + chunk(b"IEND", b"")
    )


def main() -> int:
    WORK_DIR.mkdir(parents=True, exist_ok=True)
    w, h = 160, 120
    base: list[list[tuple[int, int, int]]] = []
    spliced: list[list[tuple[int, int, int]]] = []
    for y in range(h):
        r_row: list[tuple[int, int, int]] = []
        s_row: list[tuple[int, int, int]] = []
        for x in range(w):
            rgb = (30 + (x % 120), 60 + (y % 90), 90)
            r_row.append(rgb)
            # Splice a bright artificial box in quadrant [40..85, 50..110]
            if 40 <= y <= 85 and 50 <= x <= 110:
                s_row.append((250, 250, 240))
            else:
                s_row.append(rgb)
        base.append(r_row)
        spliced.append(s_row)

    orig = WORK_DIR / "original_scene.png"
    mod_png = WORK_DIR / "_tmp_mod.png"
    _write_png(orig, w, h, base)
    _write_png(mod_png, w, h, spliced)

    conv = shutil.which("convert")
    if conv:
        subprocess.run([conv, str(orig), "-quality", "80", str(WORK_DIR / "social_reupload_q80.jpg")], check=True)
        subprocess.run([conv, str(mod_png), "-quality", "85", str(WORK_DIR / "modified_splice.jpg")], check=True)
        mod_png.unlink()
    else:
        shutil.copy2(orig, WORK_DIR / "social_reupload_q80.png")
        mod_png.rename(WORK_DIR / "modified_splice.png")

    print(f"[OK] LAB-07-03 workspace prepared at {WORK_DIR}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
