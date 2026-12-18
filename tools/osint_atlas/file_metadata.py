"""Safe local file metadata extractor using the Python standard library.

Inspects filesystem properties, magic-byte file signatures, PNG dimensions/chunks,
JPEG markers, PDF header/info dictionary hints, ZIP member counts, and text encoding
indicators without executing untrusted files or invoking external binaries.

MIT License - Copyright (c) 2026 OSINT-ATLAS Contributors.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import mimetypes
import re
import struct
import sys
import zipfile
from collections.abc import Sequence
from dataclasses import asdict, dataclass, field
from datetime import datetime, timezone
from pathlib import Path

from osint_atlas.logging_utils import configure_logging

PNG_MAGIC = b"\x89PNG\r\n\x1a\n"
JPEG_MAGIC = b"\xff\xd8\xff"
PDF_MAGIC = b"%PDF-"
ZIP_MAGIC = b"PK\x03\x04"

PDF_INFO_PATTERN = re.compile(
    rb"/(Author|Creator|Producer|Title|Subject|CreationDate|ModDate)\s*\(([^)]{0,256})\)"
)


@dataclass
class FileMetadata:
    """Extracted structural and filesystem metadata for an evidence artifact."""

    path: str
    filename: str
    size_bytes: int
    sha256: str
    detected_format: str
    mime_guess: str
    modified_utc: str
    permissions_octal: str
    details: dict[str, object] = field(default_factory=dict)
    warnings: list[str] = field(default_factory=list)


def _detect_format(header: bytes, path: Path) -> str:
    if header.startswith(PNG_MAGIC):
        return "PNG"
    if header.startswith(JPEG_MAGIC):
        return "JPEG"
    if header.startswith(PDF_MAGIC):
        return "PDF"
    if header.startswith(ZIP_MAGIC):
        return "ZIP"
    if header.startswith(b"{") or header.startswith(b"["):
        return "JSON-like"
    try:
        header.decode("utf-8")
        return f"Text ({path.suffix.lstrip('.').upper() or 'PLAIN'})"
    except UnicodeDecodeError:
        return "Binary"


def _inspect_png(data: bytes) -> dict[str, object]:
    details: dict[str, object] = {}
    if len(data) >= 24 and data[12:16] == b"IHDR":
        width, height, bit_depth, color_type = struct.unpack(">IIBB", data[16:26])
        details["width_px"] = width
        details["height_px"] = height
        details["bit_depth"] = bit_depth
        details["color_type"] = color_type
    text_keys: list[str] = []
    offset = 8
    while offset + 8 <= len(data):
        length = struct.unpack(">I", data[offset : offset + 4])[0]
        chunk_type = data[offset + 4 : offset + 8]
        if chunk_type in (b"tEXt", b"iTXt", b"zTXt"):
            chunk_body = data[offset + 8 : offset + 8 + min(length, 128)]
            key = chunk_body.split(b"\x00", 1)[0].decode("latin-1", errors="replace")
            text_keys.append(key)
        if chunk_type == b"IEND":
            break
        offset += 12 + length
        if length > len(data):
            break
    if text_keys:
        details["text_chunk_keys"] = text_keys
    return details


def _inspect_jpeg(data: bytes) -> dict[str, object]:
    details: dict[str, object] = {}
    has_exif = b"Exif\x00\x00" in data[:65536]
    has_xmp = b"http://ns.adobe.com/xap/" in data[:131072]
    details["has_exif_segment"] = has_exif
    details["has_xmp_segment"] = has_xmp
    return details


def _inspect_pdf(data: bytes) -> dict[str, object]:
    details: dict[str, object] = {}
    first_line = data.splitlines()[0].decode("latin-1", errors="replace")
    details["pdf_version"] = first_line.removeprefix("%PDF-")
    extracted: dict[str, str] = {}
    for match in PDF_INFO_PATTERN.finditer(data[:524288]):
        key = match.group(1).decode("ascii", errors="replace")
        val = match.group(2).decode("latin-1", errors="replace")
        extracted[key] = val
    if extracted:
        details["info_fields"] = extracted
    return details


def _inspect_zip(path: Path) -> tuple[dict[str, object], list[str]]:
    details: dict[str, object] = {}
    warnings: list[str] = []
    try:
        with zipfile.ZipFile(path, "r") as zf:
            infos = zf.infolist()
            details["entry_count"] = len(infos)
            details["entries_preview"] = [info.filename for info in infos[:15]]
            for info in infos:
                if info.filename.startswith("/") or ".." in Path(info.filename).parts:
                    warnings.append(f"Suspicious archive path traversal member: {info.filename}")
    except zipfile.BadZipFile:
        warnings.append("File has ZIP magic bytes but failed ZipFile structural parsing.")
    return details, warnings


def extract_metadata(path: Path) -> FileMetadata:
    """Safely extract structural and filesystem metadata from a regular file."""
    if not path.exists():
        raise FileNotFoundError(f"File not found: {path}")
    if not path.is_file():
        raise ValueError(f"Path is not a regular file: {path}")

    stat = path.stat()
    raw = path.read_bytes()
    sha256 = hashlib.sha256(raw).hexdigest()
    header = raw[:4096]
    detected = _detect_format(header, path)
    mime_guess, _ = mimetypes.guess_type(path.name)
    modified_utc = datetime.fromtimestamp(stat.st_mtime, tz=timezone.utc).isoformat()
    permissions = oct(stat.st_mode & 0o777)

    details: dict[str, object] = {}
    warnings: list[str] = []

    if detected == "PNG":
        details = _inspect_png(raw)
    elif detected == "JPEG":
        details = _inspect_jpeg(raw)
    elif detected == "PDF":
        details = _inspect_pdf(raw)
    elif detected == "ZIP":
        details, warnings = _inspect_zip(path)
    elif detected.startswith("Text"):
        text = raw.decode("utf-8", errors="replace")
        details = {
            "line_count": len(text.splitlines()),
            "char_count": len(text),
        }

    ext = path.suffix.lstrip(".").upper()
    if (
        ext
        and detected in ("PNG", "JPEG", "PDF", "ZIP")
        and ext != detected
        and not (ext == "JPG" and detected == "JPEG")
    ):
        warnings.append(
            f"Extension mismatch: filename ends in .{ext.lower()} but signature is {detected}"
        )

    return FileMetadata(
        path=str(path),
        filename=path.name,
        size_bytes=stat.st_size,
        sha256=sha256,
        detected_format=detected,
        mime_guess=mime_guess or "application/octet-stream",
        modified_utc=modified_utc,
        permissions_octal=permissions,
        details=details,
        warnings=warnings,
    )


def build_parser() -> argparse.ArgumentParser:
    """Create CLI argument parser for osint-meta."""
    parser = argparse.ArgumentParser(
        prog="osint-meta",
        description="Local, read-only structural and filesystem metadata extractor.",
    )
    parser.add_argument("target", type=Path, help="File or directory to inspect")
    parser.add_argument(
        "-r",
        "--recursive",
        action="store_true",
        help="Recursively inspect files in a directory",
    )
    parser.add_argument(
        "--json",
        action="store_true",
        help="Output machine-readable JSON",
    )
    parser.add_argument(
        "--log-level",
        default="WARNING",
        choices=("DEBUG", "INFO", "WARNING", "ERROR"),
        help="Logging verbosity",
    )
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    """CLI entry point for osint-meta."""
    parser = build_parser()
    args = parser.parse_args(list(argv) if argv is not None else None)
    logger = configure_logging(level=args.log_level, json_output=args.json)

    try:
        if not args.target.exists():
            raise FileNotFoundError(f"Target not found: {args.target}")
        if args.target.is_file():
            files = [args.target]
        else:
            pattern = "**/*" if args.recursive else "*"
            files = sorted(p for p in args.target.glob(pattern) if p.is_file())

        results = [extract_metadata(f) for f in files]
        if args.json:
            print(json.dumps([asdict(r) for r in results], indent=2))
        else:
            for item in results:
                print(
                    f"{item.filename} | format={item.detected_format} | "
                    f"bytes={item.size_bytes} | sha256={item.sha256[:16]}..."
                )
                if item.details:
                    print(f"  details: {json.dumps(item.details)}")
                for warn in item.warnings:
                    print(f"  WARNING: {warn}")
        return 0
    except (FileNotFoundError, ValueError, OSError) as exc:
        logger.error("%s", exc)
        return 1


if __name__ == "__main__":
    sys.exit(main())
