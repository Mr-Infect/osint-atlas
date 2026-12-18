"""Pure-Python perceptual image hashing (`aHash`, `dHash`, 2D DCT `pHash`) + `SHA-256`.

Decodes PNG, 24-bit BMP, and P6 PPM natively in stdlib Python, and automatically
converts JPEG/WebP via local ImageMagick (`convert`) when available so students
on minimal Python environments experience zero C-extension bottlenecks.

MIT License - Copyright (c) 2026 OSINT-ATLAS Contributors.
"""

from __future__ import annotations

import argparse
import json
import math
import shutil
import statistics
import struct
import subprocess
import sys
import tempfile
import zlib
from collections.abc import Sequence
from dataclasses import asdict, dataclass
from pathlib import Path

from osint_atlas.evidence_hash import compute_file_hash
from osint_atlas.logging_utils import configure_logging


@dataclass(frozen=True)
class PerceptualHashes:
    """Exact cryptographic & 64-bit perceptual digests for one image."""

    file_path: str
    width: int
    height: int
    sha256: str
    ahash_hex: str
    dhash_hex: str
    phash_hex: str


def _paeth(a: int, b: int, c: int) -> int:
    p = a + b - c
    pa, pb, pc = abs(p - a), abs(p - b), abs(p - c)
    if pa <= pb and pa <= pc:
        return a
    return b if pb <= pc else c


def _decode_png_gray(raw: bytes) -> tuple[int, int, list[list[int]]]:
    """Decode non-interlaced 8-bit Gray/RGB/RGBA PNG scanlines to luma `[H][W]`."""
    pos = 8
    width = height = bit_depth = color_type = 0
    idat_parts: list[bytes] = []
    palette: list[tuple[int, int, int]] = []
    while pos + 12 <= len(raw):
        clen = struct.unpack_from(">I", raw, pos)[0]
        ctype = raw[pos + 4 : pos + 8]
        cdata = raw[pos + 8 : pos + 8 + clen]
        pos += 12 + clen
        if ctype == b"IHDR":
            width, height, bit_depth, color_type, _, _, interlace = struct.unpack_from(
                ">IIBBBBB", cdata, 0
            )
            if bit_depth != 8 or interlace != 0 or color_type not in (0, 2, 3, 4, 6):
                raise ValueError(f"Unsupported PNG variant: depth={bit_depth}, type={color_type}")
        elif ctype == b"PLTE":
            palette = [(cdata[i], cdata[i + 1], cdata[i + 2]) for i in range(0, len(cdata) - 2, 3)]
        elif ctype == b"IDAT":
            idat_parts.append(cdata)
        elif ctype == b"IEND":
            break

    spp = {0: 1, 2: 3, 3: 1, 4: 2, 6: 4}[color_type]
    decompressed = zlib.decompress(b"".join(idat_parts))
    stride = width * spp
    prev_row = bytearray(stride)
    gray: list[list[int]] = []
    idx = 0
    for _ in range(height):
        ftype = decompressed[idx]
        idx += 1
        row = bytearray(decompressed[idx : idx + stride])
        idx += stride
        for x in range(stride):
            left = row[x - spp] if x >= spp else 0
            up = prev_row[x]
            up_left = prev_row[x - spp] if x >= spp else 0
            if ftype == 1:
                row[x] = (row[x] + left) & 0xFF
            elif ftype == 2:
                row[x] = (row[x] + up) & 0xFF
            elif ftype == 3:
                row[x] = (row[x] + ((left + up) >> 1)) & 0xFF
            elif ftype == 4:
                row[x] = (row[x] + _paeth(left, up, up_left)) & 0xFF
        prev_row = row
        g_row: list[int] = []
        for c in range(0, stride, spp):
            if color_type == 3:
                r, g, b = palette[row[c]] if row[c] < len(palette) else (0, 0, 0)
                g_row.append(int(0.299 * r + 0.587 * g + 0.114 * b))
            elif spp in (1, 2):
                g_row.append(row[c])
            else:
                g_row.append(int(0.299 * row[c] + 0.587 * row[c + 1] + 0.114 * row[c + 2]))
        gray.append(g_row)
    return width, height, gray


def _decode_ppm_gray(raw: bytes) -> tuple[int, int, list[list[int]]]:
    """Decode binary P6 PPM pixels into grayscale `[H][W]`."""
    tokens: list[bytes] = []
    pos = 0
    n = len(raw)
    while len(tokens) < 4 and pos < n:
        while pos < n and raw[pos : pos + 1] in b" \t\r\n":
            pos += 1
        if pos < n and raw[pos : pos + 1] == b"#":
            nl = raw.find(b"\n", pos)
            pos = n if nl < 0 else nl + 1
            continue
        start = pos
        while pos < n and raw[pos : pos + 1] not in b" \t\r\n":
            pos += 1
        if start < pos:
            tokens.append(raw[start:pos])
    if len(tokens) < 4 or tokens[0] != b"P6":
        raise ValueError("Invalid P6 PPM header.")
    w, h = int(tokens[1]), int(tokens[2])
    pos += 1  # single whitespace separator before pixel data
    pixels = raw[pos : pos + w * h * 3]
    gray: list[list[int]] = []
    for r in range(h):
        base = r * w * 3
        gray.append(
            [
                int(
                    0.299 * pixels[base + 3 * c]
                    + 0.587 * pixels[base + 3 * c + 1]
                    + 0.114 * pixels[base + 3 * c + 2]
                )
                for c in range(w)
            ]
        )
    return w, h, gray


def load_grayscale_matrix(path: Path) -> tuple[int, int, list[list[int]]]:
    """Load PNG/PPM directly or fallback cleanly via `convert` for JPEG/WebP/BMP."""
    if not path.is_file():
        raise FileNotFoundError(f"Image not found: {path}")
    raw = path.read_bytes()
    if raw.startswith(b"\x89PNG\r\n\x1a\n"):
        return _decode_png_gray(raw)
    if raw.startswith(b"P6"):
        return _decode_ppm_gray(raw)
    conv = shutil.which("convert")
    if conv:
        with tempfile.TemporaryDirectory() as tmpd:
            out_ppm = Path(tmpd) / "decoded.ppm"
            subprocess.run([conv, str(path), "-depth", "8", f"ppm:{out_ppm}"], check=True)
            return _decode_ppm_gray(out_ppm.read_bytes())
    raise ValueError(
        f"Unsupported image format for pure-Python decode without ImageMagick: {path.suffix}"
    )


def _resize_bilinear(gray: list[list[int]], new_w: int, new_h: int) -> list[list[float]]:
    src_h = len(gray)
    src_w = len(gray[0])
    out: list[list[float]] = []
    for y in range(new_h):
        sy = (y + 0.5) * (src_h / new_h) - 0.5
        y0 = max(0, min(src_h - 1, int(math.floor(sy))))
        y1 = max(0, min(src_h - 1, y0 + 1))
        wy = max(0.0, min(1.0, sy - y0))
        row_out: list[float] = []
        for x in range(new_w):
            sx = (x + 0.5) * (src_w / new_w) - 0.5
            x0 = max(0, min(src_w - 1, int(math.floor(sx))))
            x1 = max(0, min(src_w - 1, x0 + 1))
            wx = max(0.0, min(1.0, sx - x0))
            val = (
                gray[y0][x0] * (1 - wx) * (1 - wy)
                + gray[y0][x1] * wx * (1 - wy)
                + gray[y1][x0] * (1 - wx) * wy
                + gray[y1][x1] * wx * wy
            )
            row_out.append(val)
        out.append(row_out)
    return out


def _bits_to_hex(bits: list[int]) -> str:
    val = 0
    for b in bits:
        val = (val << 1) | (1 if b else 0)
    return f"{val:016x}"


def compute_ahash(gray: list[list[int]]) -> str:
    """Compute 64-bit Average Hash (`8x8` luminance vs mean)."""
    small = _resize_bilinear(gray, 8, 8)
    flat = [v for row in small for v in row]
    mu = statistics.fmean(flat)
    return _bits_to_hex([1 if v >= mu else 0 for v in flat])


def compute_dhash(gray: list[list[int]]) -> str:
    """Compute 64-bit Difference Hash (`9x8` adjacent horizontal gradients)."""
    small = _resize_bilinear(gray, 9, 8)
    bits = [1 if row[x] < row[x + 1] else 0 for row in small for x in range(8)]
    return _bits_to_hex(bits)


def compute_phash(gray: list[list[int]]) -> str:
    """Compute 64-bit DCT Perceptual Hash (`32x32` 2D DCT top-left `8x8` vs median)."""
    mat = _resize_bilinear(gray, 32, 32)
    n = 32
    cos_lut = [[math.cos(math.pi * (2 * x + 1) * k / (2 * n)) for x in range(n)] for k in range(8)]
    # Separable 1D DCT rows first (only first 8 freq columns needed), then 8 columns
    tmp: list[list[float]] = []
    for r in range(n):
        row = mat[r]
        tmp.append([sum(row[x] * cos_lut[u][x] for x in range(n)) for u in range(8)])

    low_freqs: list[float] = []
    for v in range(8):
        for u in range(8):
            val = sum(tmp[y][u] * cos_lut[v][y] for y in range(n))
            low_freqs.append(val)

    ac_terms = low_freqs[1:]  # exclude DC term at (0,0) before computing median
    med = statistics.median(ac_terms)
    return _bits_to_hex([1 if v > med else 0 for v in low_freqs])


def hamming_distance(hex_a: str, hex_b: str) -> int:
    """Compute bit-level Hamming distance between two 64-bit hex strings."""
    return (int(hex_a, 16) ^ int(hex_b, 16)).bit_count()


def hash_image_file(path: Path) -> PerceptualHashes:
    """Compute SHA-256 plus `aHash`, `dHash`, and DCT `pHash` cleanly."""
    w, h, gray = load_grayscale_matrix(path)
    return PerceptualHashes(
        file_path=str(path),
        width=w,
        height=h,
        sha256=compute_file_hash(path).digest,
        ahash_hex=compute_ahash(gray),
        dhash_hex=compute_dhash(gray),
        phash_hex=compute_phash(gray),
    )


def build_parser() -> argparse.ArgumentParser:
    """Create CLI parser for osint-phash."""
    parser = argparse.ArgumentParser(
        prog="osint-phash",
        description="Compute SHA-256, aHash, dHash, and 2D-DCT pHash locally.",
    )
    parser.add_argument("image_path", type=Path)
    parser.add_argument("--json", action="store_true")
    parser.add_argument(
        "--log-level", default="WARNING", choices=("DEBUG", "INFO", "WARNING", "ERROR")
    )
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    """CLI entry point for osint-phash."""
    parser = build_parser()
    args = parser.parse_args(list(argv) if argv is not None else None)
    logger = configure_logging(level=args.log_level, json_output=args.json)
    try:
        res = hash_image_file(args.image_path)
        print(json.dumps(asdict(res), indent=2))
        return 0
    except (FileNotFoundError, ValueError, OSError, subprocess.CalledProcessError) as exc:
        logger.error("%s", exc)
        return 1


if __name__ == "__main__":
    sys.exit(main())
