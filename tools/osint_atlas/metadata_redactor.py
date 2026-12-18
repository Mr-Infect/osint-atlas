"""Safe local metadata inspection and redaction utility for JPEG and PNG files.

Strips JPEG APP1..APP15 and COM metadata segments (EXIF, XMP, Adobe comments) and
PNG tEXt/iTXt/zTXt/eXIf ancillary metadata chunks into a new clean file, while
preserving original evidence files untouched.

MIT License - Copyright (c) 2026 OSINT-ATLAS Contributors.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import struct
import sys
from collections.abc import Sequence
from dataclasses import asdict, dataclass
from pathlib import Path

from osint_atlas.logging_utils import configure_logging

PNG_MAGIC = b"\x89PNG\r\n\x1a\n"
PNG_STRIP_CHUNKS = {b"tEXt", b"iTXt", b"zTXt", b"eXIf", b"tIME"}


@dataclass(frozen=True)
class RedactionResult:
    """Summary of metadata redaction performed on a file copy."""

    input_path: str
    output_path: str
    detected_format: str
    removed_items: list[str]
    input_sha256: str
    output_sha256: str


def strip_png_metadata(data: bytes) -> tuple[bytes, list[str]]:
    """Remove text, EXIF, and timestamp chunks from a PNG byte stream."""
    if not data.startswith(PNG_MAGIC):
        raise ValueError("Input is not a valid PNG file.")
    out = bytearray(PNG_MAGIC)
    removed: list[str] = []
    offset = len(PNG_MAGIC)

    while offset + 12 <= len(data):
        length = struct.unpack(">I", data[offset : offset + 4])[0]
        chunk_type = data[offset + 4 : offset + 8]
        total_chunk = 12 + length
        if offset + total_chunk > len(data):
            raise ValueError("Truncated PNG chunk encountered.")
        if chunk_type in PNG_STRIP_CHUNKS:
            removed.append(chunk_type.decode("ascii", errors="replace"))
        else:
            out.extend(data[offset : offset + total_chunk])
        offset += total_chunk
        if chunk_type == b"IEND":
            break
    return bytes(out), removed


def strip_jpeg_metadata(data: bytes) -> tuple[bytes, list[str]]:
    """Remove APP1-APP15 and COM segments from a JPEG byte stream (preserving APP0/JFIF)."""
    if not data.startswith(b"\xff\xd8"):
        raise ValueError("Input is not a valid JPEG file.")
    out = bytearray(b"\xff\xd8")
    removed: list[str] = []
    offset = 2

    while offset < len(data):
        if data[offset] != 0xFF:
            out.extend(data[offset:])
            break
        if offset + 1 >= len(data):
            break
        marker = data[offset + 1]
        if marker == 0xDA:  # Start of Scan (entropy-coded image data follows until EOI)
            out.extend(data[offset:])
            break
        if marker == 0xD9:  # End of Image
            out.extend(data[offset : offset + 2])
            break
        if marker == 0x00 or (0xD0 <= marker <= 0xD7):
            out.extend(data[offset : offset + 2])
            offset += 2
            continue
        if offset + 4 > len(data):
            raise ValueError("Truncated JPEG segment.")
        seg_len = struct.unpack(">H", data[offset + 2 : offset + 4])[0]
        seg_end = offset + 2 + seg_len
        if seg_end > len(data):
            raise ValueError("Invalid JPEG segment length.")
        if (0xE1 <= marker <= 0xEF) or marker == 0xFE:
            removed.append(f"0xFF{marker:02X}")
        else:
            out.extend(data[offset:seg_end])
        offset = seg_end

    return bytes(out), removed


def redact_file_metadata(input_path: Path, output_path: Path) -> RedactionResult:
    """Create a metadata-stripped copy of a PNG or JPEG file without modifying input."""
    if not input_path.is_file():
        raise FileNotFoundError(f"Input file not found: {input_path}")
    if input_path.resolve() == output_path.resolve():
        raise ValueError("Output path must differ from input path to preserve raw evidence.")

    raw = input_path.read_bytes()
    in_hash = hashlib.sha256(raw).hexdigest()

    if raw.startswith(PNG_MAGIC):
        cleaned, removed = strip_png_metadata(raw)
        fmt = "PNG"
    elif raw.startswith(b"\xff\xd8"):
        cleaned, removed = strip_jpeg_metadata(raw)
        fmt = "JPEG"
    else:
        raise ValueError(
            "Unsupported format for binary redaction (supported: PNG, JPEG). "
            "For PDFs, use linearized re-rendering or qpdf/ImageMagick inside an isolated VM."
        )

    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_bytes(cleaned)
    out_hash = hashlib.sha256(cleaned).hexdigest()

    return RedactionResult(
        input_path=str(input_path),
        output_path=str(output_path),
        detected_format=fmt,
        removed_items=removed,
        input_sha256=in_hash,
        output_sha256=out_hash,
    )


def build_parser() -> argparse.ArgumentParser:
    """Create CLI parser for osint-redact."""
    parser = argparse.ArgumentParser(
        prog="osint-redact",
        description="Safely strip EXIF/XMP/tEXt metadata from PNG/JPEG into a clean output file.",
    )
    sub = parser.add_subparsers(dest="command", required=True)
    strip_p = sub.add_parser("strip", help="Write a metadata-stripped copy of an image")
    strip_p.add_argument("input_path", type=Path, help="Original image path (preserved read-only)")
    strip_p.add_argument("-o", "--output", type=Path, required=True, help="Clean output file path")
    strip_p.add_argument("--json", action="store_true", help="Emit structured JSON output")
    parser.add_argument(
        "--log-level",
        default="WARNING",
        choices=("DEBUG", "INFO", "WARNING", "ERROR"),
    )
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    """CLI entry point for osint-redact."""
    parser = build_parser()
    args = parser.parse_args(list(argv) if argv is not None else None)
    logger = configure_logging(level=args.log_level, json_output=getattr(args, "json", False))

    try:
        res = redact_file_metadata(args.input_path, args.output)
        if args.json:
            print(json.dumps(asdict(res), indent=2))
        else:
            removed_str = ", ".join(res.removed_items) or "none"
            print(
                f"Redacted {res.detected_format}: {res.input_path} -> {res.output_path} "
                f"(removed {len(res.removed_items)} metadata block(s): {removed_str})"
            )
        return 0
    except (FileNotFoundError, ValueError, OSError) as exc:
        logger.error("%s", exc)
        return 1


if __name__ == "__main__":
    sys.exit(main())
