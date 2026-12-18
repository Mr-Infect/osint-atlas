"""Binary image metadata & structural forensics parser (PNG, JPEG APP1 EXIF/XMP/IFD1).

Pure-Python read-only parser inspecting PNG chunks (`IHDR`, `tEXt`, `iTXt`, `eXIf`)
and JPEG segments (`SOF`, `DQT`, `APP1 EXIF`, `IFD1` thumbnail, `APP1 XMP`), plus
consistency checks without treating missing/present EXIF as authenticity proof.

MIT License - Copyright (c) 2026 OSINT-ATLAS Contributors.
"""

from __future__ import annotations

import argparse
import contextlib
import json
import re
import struct
import sys
import zlib
from collections.abc import Sequence
from dataclasses import asdict, dataclass
from pathlib import Path

from osint_atlas.evidence_hash import compute_file_hash
from osint_atlas.logging_utils import configure_logging

TIFF_TAG_NAMES: dict[int, str] = {
    0x010F: "Make",
    0x0110: "Model",
    0x0112: "Orientation",
    0x0131: "Software",
    0x0132: "ModifyDate",
    0x8769: "ExifIFDPointer",
    0x8825: "GPSInfoIFDPointer",
    0x9003: "DateTimeOriginal",
    0x9004: "CreateDate",
    0x9011: "OffsetTimeOriginal",
}

GPS_TAG_NAMES: dict[int, str] = {
    0x0001: "GPSLatitudeRef",
    0x0002: "GPSLatitude",
    0x0003: "GPSLongitudeRef",
    0x0004: "GPSLongitude",
    0x001D: "GPSDateStamp",
}


@dataclass(frozen=True)
class ImageMetadataReport:
    """Structured read-only forensic metadata summary."""

    file_path: str
    file_size_bytes: int
    sha256: str
    detected_format: str
    extension_matches: bool
    width: int | None
    height: int | None
    bit_depth: int | None
    dqt_table_count: int
    has_ifd1_thumbnail: bool
    exif_tags: dict[str, object]
    xmp_tags: dict[str, str]
    text_chunks: dict[str, str]
    warnings: list[str]


def _read_tiff_ifd(
    tiff_bytes: bytes,
    offset: int,
    endian: str,
    tag_map: dict[int, str],
) -> tuple[dict[str, object], int]:
    """Parse a single TIFF IFD table safely, returning `{tag_name: value}` and next_ifd."""
    if offset <= 0 or offset + 2 > len(tiff_bytes):
        return {}, 0
    count = struct.unpack_from(f"{endian}H", tiff_bytes, offset)[0]
    tags: dict[str, object] = {}
    pos = offset + 2
    type_sizes = {1: 1, 2: 1, 3: 2, 4: 4, 5: 8, 7: 1, 9: 4, 10: 8}

    for _ in range(min(count, 256)):
        if pos + 12 > len(tiff_bytes):
            break
        tag_id, dtype, val_count, val_raw = struct.unpack_from(f"{endian}HHII", tiff_bytes, pos)
        pos += 12
        elem_sz = type_sizes.get(dtype, 1)
        total_sz = elem_sz * val_count
        if total_sz <= 4:
            data = tiff_bytes[pos - 4 : pos - 4 + total_sz]
        elif val_raw + total_sz <= len(tiff_bytes):
            data = tiff_bytes[val_raw : val_raw + total_sz]
        else:
            continue

        name = tag_map.get(tag_id, f"0x{tag_id:04X}")
        if dtype == 2:
            tags[name] = data.split(b"\x00", 1)[0].decode("utf-8", errors="replace").strip()
        elif dtype == 3 and len(data) >= 2:
            tags[name] = struct.unpack_from(f"{endian}H", data, 0)[0]
        elif dtype == 4 and len(data) >= 4:
            tags[name] = struct.unpack_from(f"{endian}I", data, 0)[0]
        elif dtype == 5 and len(data) >= 8 * val_count:
            rats: list[float] = []
            for r_i in range(val_count):
                num, den = struct.unpack_from(f"{endian}II", data, r_i * 8)
                rats.append(round(num / den, 6) if den else 0.0)
            tags[name] = rats[0] if len(rats) == 1 else rats

    next_ifd = 0
    if pos + 4 <= len(tiff_bytes):
        next_ifd = struct.unpack_from(f"{endian}I", tiff_bytes, pos)[0]
    return tags, next_ifd


def _parse_exif_tiff_blob(tiff_bytes: bytes) -> tuple[dict[str, object], bool]:
    """Parse TIFF header + IFD0 + ExifIFD + GPSInfo + IFD1 thumbnail presence."""
    if len(tiff_bytes) < 8:
        return {}, False
    if tiff_bytes[:2] == b"II":
        endian = "<"
    elif tiff_bytes[:2] == b"MM":
        endian = ">"
    else:
        return {}, False

    magic = struct.unpack_from(f"{endian}H", tiff_bytes, 2)[0]
    if magic != 42:
        return {}, False
    ifd0_off = struct.unpack_from(f"{endian}I", tiff_bytes, 4)[0]
    all_tags, ifd1_off = _read_tiff_ifd(tiff_bytes, ifd0_off, endian, TIFF_TAG_NAMES)

    exif_ptr = all_tags.get("ExifIFDPointer")
    if isinstance(exif_ptr, int):
        sub_exif, _ = _read_tiff_ifd(tiff_bytes, exif_ptr, endian, TIFF_TAG_NAMES)
        all_tags.update(sub_exif)

    gps_ptr = all_tags.get("GPSInfoIFDPointer")
    if isinstance(gps_ptr, int):
        sub_gps, _ = _read_tiff_ifd(tiff_bytes, gps_ptr, endian, GPS_TAG_NAMES)
        all_tags.update(sub_gps)

    # Convert DMS tuple GPS coordinates when both coordinate & Ref exist cleanly
    lat_dms = all_tags.get("GPSLatitude")
    lon_dms = all_tags.get("GPSLongitude")
    if isinstance(lat_dms, list) and len(lat_dms) == 3:
        dd_lat = float(lat_dms[0]) + float(lat_dms[1]) / 60.0 + float(lat_dms[2]) / 3600.0
        if str(all_tags.get("GPSLatitudeRef", "N")).upper().startswith("S"):
            dd_lat = -dd_lat
        all_tags["GPSLatitudeDD"] = round(dd_lat, 6)
    if isinstance(lon_dms, list) and len(lon_dms) == 3:
        dd_lon = float(lon_dms[0]) + float(lon_dms[1]) / 60.0 + float(lon_dms[2]) / 3600.0
        if str(all_tags.get("GPSLongitudeRef", "E")).upper().startswith("W"):
            dd_lon = -dd_lon
        all_tags["GPSLongitudeDD"] = round(dd_lon, 6)

    return all_tags, ifd1_off > 0


def _parse_xmp_packet(xml_text: str) -> dict[str, str]:
    """Extract common XMP attributes/elements using safe regex over UTF-8 text."""
    found: dict[str, str] = {}
    for key in ("CreatorTool", "CreateDate", "ModifyDate", "MetadataDate", "History", "Credit"):
        attr_m = re.search(rf'xmp:{key}="([^"]+)"', xml_text)
        elem_m = re.search(rf"<[^:>]+:{key}>([^<]+)</", xml_text)
        if attr_m:
            found[key] = attr_m.group(1).strip()
        elif elem_m:
            found[key] = elem_m.group(1).strip()
    return found


def inspect_image_metadata(path: Path) -> ImageMetadataReport:
    """Inspect binary headers, chunks/markers, EXIF/XMP/IFD1, and consistency anomalies."""
    if not path.is_file():
        raise FileNotFoundError(f"Image file not found: {path}")
    raw = path.read_bytes()
    sha256 = compute_file_hash(path).digest
    ext = path.suffix.lower()

    detected = "unknown"
    width: int | None = None
    height: int | None = None
    bit_depth: int | None = None
    dqt_cnt = 0
    has_ifd1 = False
    exif_tags: dict[str, object] = {}
    xmp_tags: dict[str, str] = {}
    text_chunks: dict[str, str] = {}
    warnings: list[str] = []

    if raw.startswith(b"\x89PNG\r\n\x1a\n"):
        detected = "PNG"
        pos = 8
        while pos + 12 <= len(raw):
            clen = struct.unpack_from(">I", raw, pos)[0]
            ctype = raw[pos + 4 : pos + 8].decode("latin1")
            cdata = raw[pos + 8 : pos + 8 + clen]
            pos += 12 + clen
            if ctype == "IHDR" and len(cdata) >= 13:
                width, height, bit_depth = struct.unpack_from(">IIB", cdata, 0)
            elif ctype == "tEXt" and b"\x00" in cdata:
                k, v = cdata.split(b"\x00", 1)
                val_s = v.decode("latin1", errors="replace")
                key_s = k.decode("latin1")
                text_chunks[key_s] = val_s
                if key_s.startswith("XML:com.adobe.xmp"):
                    xmp_tags.update(_parse_xmp_packet(val_s))
            elif ctype == "zTXt" and b"\x00" in cdata:
                k, rest = cdata.split(b"\x00", 1)
                if len(rest) > 1:
                    with contextlib.suppress(zlib.error):
                        text_chunks[k.decode("latin1")] = zlib.decompress(rest[1:]).decode(
                            "utf-8", errors="replace"
                        )
            elif ctype == "eXIf":
                ex, thumb = _parse_exif_tiff_blob(cdata)
                exif_tags.update(ex)
                has_ifd1 = has_ifd1 or thumb
            elif ctype == "IEND":
                break
    elif raw.startswith(b"\xff\xd8"):
        detected = "JPEG"
        pos = 2
        while pos + 4 <= len(raw):
            if raw[pos] != 0xFF:
                pos += 1
                continue
            marker = raw[pos + 1]
            pos += 2
            if marker in (0xD8, 0xD9) or 0xD0 <= marker <= 0xD7:
                if marker == 0xD9:
                    break
                continue
            if marker == 0xDA:  # Start of Scan -> pixel stream begins
                break
            if pos + 2 > len(raw):
                break
            seg_len = struct.unpack_from(">H", raw, pos)[0]
            seg = raw[pos + 2 : pos + seg_len]
            pos += seg_len
            if marker == 0xDB:
                dqt_cnt += 1
            elif marker in (0xC0, 0xC2) and len(seg) >= 5:
                bit_depth, height, width = struct.unpack_from(">BHH", seg, 0)
            elif marker == 0xE1:
                if seg.startswith(b"Exif\x00\x00"):
                    ex, thumb = _parse_exif_tiff_blob(seg[6:])
                    exif_tags.update(ex)
                    has_ifd1 = has_ifd1 or thumb
                elif seg.startswith(b"http://ns.adobe.com/xap/1.0/\x00"):
                    xmp_tags.update(_parse_xmp_packet(seg[29:].decode("utf-8", errors="replace")))
    elif raw.startswith(b"RIFF") and raw[8:12] == b"WEBP":
        detected = "WebP"
    elif raw.startswith(b"BM") and len(raw) >= 26:
        detected = "BMP"
        width, height = struct.unpack_from("<ii", raw, 18)
        height = abs(height)
        bit_depth = struct.unpack_from("<H", raw, 28)[0]

    ext_ok = (
        (detected == "PNG" and ext == ".png")
        or (detected == "JPEG" and ext in (".jpg", ".jpeg"))
        or (detected == "WebP" and ext == ".webp")
        or (detected == "BMP" and ext == ".bmp")
    )
    if not ext_ok:
        warnings.append(
            f"Extension mismatch: file extension '{ext}' vs binary header '{detected}'."
        )

    dt_orig = str(exif_tags.get("DateTimeOriginal", ""))
    dt_mod = str(exif_tags.get("ModifyDate", ""))
    if dt_orig and dt_mod and dt_mod < dt_orig:
        warnings.append(
            f"Chronological contradiction: ModifyDate ({dt_mod}) precedes DateTime ({dt_orig})."
        )
    gps_date = str(exif_tags.get("GPSDateStamp", ""))
    if dt_orig and gps_date and dt_orig[:10].replace(":", "-") != gps_date.replace(":", "-"):
        warnings.append(
            f"Clock mismatch: EXIF date ({dt_orig[:10]}) differs from GPSDateStamp ({gps_date})."
        )
    software = str(exif_tags.get("Software") or xmp_tags.get("CreatorTool") or "")
    if any(ed in software.lower() for ed in ("gimp", "photoshop", "imagemagick", "pillow")):
        warnings.append(f"Editing/processing software tag detected: '{software}'.")
    if has_ifd1:
        warnings.append("Embedded IFD1 thumbnail present: inspect visually for crop mismatch.")
    if not exif_tags and not xmp_tags and not text_chunks:
        warnings.append("No EXIF/XMP metadata present (normal for social/CDN-stripped imagery).")

    return ImageMetadataReport(
        file_path=str(path),
        file_size_bytes=len(raw),
        sha256=sha256,
        detected_format=detected,
        extension_matches=ext_ok,
        width=width,
        height=height,
        bit_depth=bit_depth,
        dqt_table_count=dqt_cnt,
        has_ifd1_thumbnail=has_ifd1,
        exif_tags=exif_tags,
        xmp_tags=xmp_tags,
        text_chunks=text_chunks,
        warnings=warnings,
    )


def build_parser() -> argparse.ArgumentParser:
    """Create CLI parser for osint-img-meta."""
    parser = argparse.ArgumentParser(
        prog="osint-img-meta",
        description="Read-only binary image header, EXIF/XMP/IFD1, and contradiction analyzer.",
    )
    parser.add_argument("image_path", type=Path)
    parser.add_argument("--json", action="store_true")
    parser.add_argument("-o", "--output", type=Path, default=None)
    parser.add_argument(
        "--log-level", default="WARNING", choices=("DEBUG", "INFO", "WARNING", "ERROR")
    )
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    """CLI entry point for osint-img-meta."""
    parser = build_parser()
    args = parser.parse_args(list(argv) if argv is not None else None)
    logger = configure_logging(level=args.log_level, json_output=args.json)
    try:
        rep = inspect_image_metadata(args.image_path)
        payload = json.dumps(asdict(rep), indent=2)
        if args.output is not None:
            args.output.parent.mkdir(parents=True, exist_ok=True)
            args.output.write_text(payload, encoding="utf-8")
        print(payload)
        return 0
    except (FileNotFoundError, ValueError, OSError) as exc:
        logger.error("%s", exc)
        return 1


if __name__ == "__main__":
    sys.exit(main())
