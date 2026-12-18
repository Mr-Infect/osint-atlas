"""Unit tests for Module 02 OPSEC, exposure, metadata redaction, and DNS log utilities."""

from __future__ import annotations

import json
import struct
import zlib
from pathlib import Path

import pytest

from osint_atlas.dns_log_analyzer import analyze_dns_log, shannon_entropy
from osint_atlas.http_analyzer import analyze_headers, parse_headers_input
from osint_atlas.metadata_redactor import redact_file_metadata
from osint_atlas.opsec_checklist import format_checklist_markdown, generate_opsec_checklist


def _leaky_png() -> bytes:
    def chunk(tag: bytes, data: bytes) -> bytes:
        crc = zlib.crc32(tag + data) & 0xFFFFFFFF
        return struct.pack(">I", len(data)) + tag + data + struct.pack(">I", crc)

    ihdr = chunk(b"IHDR", struct.pack(">IIBBBBB", 8, 8, 8, 2, 0, 0, 0))
    txt = chunk(b"tEXt", b"Author\x00TestUser")
    iend = chunk(b"IEND", b"")
    return b"\x89PNG\r\n\x1a\n" + ihdr + txt + iend


def test_http_analyzer_flags_exposure(tmp_path: Path) -> None:
    hdr_file = tmp_path / "hdr.json"
    hdr_file.write_text(
        json.dumps(
            {
                "headers": {
                    "User-Agent": "curl/8.5.0",
                    "Sec-CH-UA-Platform": '"Linux"',
                    "Referer": "https://internal.example/case",
                    "Cookie": "sid=1",
                }
            }
        ),
        encoding="utf-8",
    )
    parsed = parse_headers_input(hdr_file)
    report = analyze_headers(parsed)
    assert report.estimated_exposure_level == "HIGH"
    assert any(f.header == "Referer" for f in report.findings)


def test_metadata_redactor_png_and_jpeg(tmp_path: Path) -> None:
    png_in = tmp_path / "in.png"
    png_out = tmp_path / "out.png"
    png_in.write_bytes(_leaky_png())
    res = redact_file_metadata(png_in, png_out)
    assert res.detected_format == "PNG"
    assert res.removed_items == ["tEXt"]
    assert b"TestUser" not in png_out.read_bytes()

    with pytest.raises(ValueError, match="must differ"):
        redact_file_metadata(png_in, png_in)


def test_opsec_checklist_generation() -> None:
    plan = generate_opsec_checklist(
        case_id="CASE-T3",
        adversary_tier=3,
        collection_mode="active-web",
        handles_untrusted_docs=True,
    )
    md = format_checklist_markdown(plan)
    assert "Tier 3" in md
    assert "Tor Browser" in md
    assert "--network=none" in md


def test_dns_log_analyzer_detects_leaks_and_canary(tmp_path: Path) -> None:
    log = tmp_path / "dns.log"
    log.write_text(
        "2026-12-16T08:00:00Z src=192.168.1.5 resolver=192.0.2.53 proto=UDP/53 "
        "qname=z9x8c7v6b5n4m3k2j1.canary.example qtype=A\n",
        encoding="utf-8",
    )
    assert shannon_entropy("z9x8c7v6b5n4m3k2j1") > 3.3
    report = analyze_dns_log(log)
    assert report.plaintext_do53_count == 1
    assert report.canary_suspect_count == 1
    assert len(report.findings) == 2
