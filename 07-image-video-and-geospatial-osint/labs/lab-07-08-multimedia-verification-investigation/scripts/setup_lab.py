"""Setup script for LAB-07-08."""

from __future__ import annotations

import shutil
import struct
import subprocess
import zlib
from pathlib import Path

LAB_DIR = Path(__file__).resolve().parent.parent
REPO_ROOT = LAB_DIR.parents[2]
WORK_DIR = REPO_ROOT / "lab-work" / "lab-07-08"


def _write_png(path: Path, w: int, h: int) -> None:
    def chunk(ct: bytes, d: bytes) -> bytes:
        return struct.pack(">I", len(d)) + ct + d + struct.pack(">I", zlib.crc32(ct + d) & 0xFFFFFFFF)

    rows = []
    for y in range(h):
        row = bytearray()
        for x in range(w):
            r, g, b = (220, 225, 235) if y < 60 else (70, 90, 110)
            if 50 <= x <= 85 and 35 <= y <= 125:
                r, g, b = 35, 45, 65
            row.extend((r, g, b))
        rows.append(b"\x00" + bytes(row))
    ihdr = struct.pack(">IIBBBBB", w, h, 8, 2, 0, 0, 0)
    path.write_bytes(
        b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", ihdr) + chunk(b"IDAT", zlib.compress(b"".join(rows))) + chunk(b"IEND", b"")
    )


def main() -> int:
    ev = WORK_DIR / "evidence"
    ev.mkdir(parents=True, exist_ok=True)
    shutil.copy2(LAB_DIR / "fixtures" / "case_dossier.json", ev / "case_dossier.json")

    arch = ev / "archive_plaza_2021.png"
    _write_png(arch, 200, 140)
    conv = shutil.which("convert")
    if conv:
        subprocess.run([conv, str(arch), "-resize", "75%", str(ev / "viral_plaza_crop.png")], check=True)
    else:
        _write_png(ev / "viral_plaza_crop.png", 150, 105)
    print(f"[OK] LAB-07-08 workspace prepared at {WORK_DIR}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
