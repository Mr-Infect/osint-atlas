"""Deterministic synthetic evidence generator for CAP-P4-01 (`Multimedia & Infrastructure`)."""

from __future__ import annotations

import json
import shutil
import struct
import subprocess
import tempfile
import zlib
from pathlib import Path

from osint_atlas.manifest_gen import generate_manifest, write_manifest

CAP_DIR = Path(__file__).resolve().parent.parent
REPO_ROOT = CAP_DIR.parents[1]
WORK_DIR = REPO_ROOT / "lab-work" / "cap-p4-01"
EV_DIR = WORK_DIR / "evidence"


def _png_chunk(ctype: bytes, data: bytes) -> bytes:
    return struct.pack(">I", len(data)) + ctype + data + struct.pack(">I", zlib.crc32(ctype + data) & 0xFFFFFFFF)


def _write_scene_png(path: Path, *, crop_px: int = 0, delta_rgb: int = 0, claim_text: str | None = None) -> None:
    w, h = 96, 64
    rows = bytearray()
    for y in range(crop_px, h - crop_px):
        rows.append(0)
        for x in range(crop_px, w - crop_px):
            r = min(255, max(0, int((x * 2 + y) % 256) + delta_rgb))
            g = min(255, max(0, (180 if y < 32 else 45) + delta_rgb))
            b = min(255, max(0, (220 if x > 48 else 60) + delta_rgb))
            rows.extend((r, g, b))
    ihdr = struct.pack(">IIBBBBB", w - 2 * crop_px, h - 2 * crop_px, 8, 2, 0, 0, 0)
    chunks = [_png_chunk(b"IHDR", ihdr)]
    if claim_text:
        chunks.append(_png_chunk(b"tEXt", f"Description\x00{claim_text}".encode("latin-1")))
    chunks.extend([_png_chunk(b"IDAT", zlib.compress(bytes(rows))), _png_chunk(b"IEND", b"")])
    path.write_bytes(b"\x89PNG\r\n\x1a\n" + b"".join(chunks))


def main() -> int:
    if WORK_DIR.exists():
        shutil.rmtree(WORK_DIR)
    EV_DIR.mkdir(parents=True, exist_ok=True)

    # 1. Multimedia: Original 2022 archive vs lightly cropped/brightened 2026 claimed image
    _write_scene_png(EV_DIR / "archive_2022_pump.png", crop_px=0, delta_rgb=0, claim_text="Archived 2022 Flood Record")
    _write_scene_png(
        EV_DIR / "claim_flood_2026.png",
        crop_px=4,
        delta_rgb=10,
        claim_text="Claimed 2026-11-18 01:30 Local Flood",
    )

    convert_bin = shutil.which("convert")
    if convert_bin:
        subprocess.run(
            [
                convert_bin,
                "-size", "720x140", "xc:white", "-fill", "black",
                "-gravity", "center", "-pointsize", "28",
                "-annotate", "+0+0", "STATION PUMP-B NORMAL OPERATIONS",
                str(EV_DIR / "station_notice.png"),
            ],
            check=True, capture_output=True,
        )

    ffmpeg_bin = shutil.which("ffmpeg")
    if ffmpeg_bin:
        subprocess.run(
            [
                ffmpeg_bin, "-y", "-v", "error",
                "-f", "lavfi", "-i", "testsrc=duration=2:size=320x240:rate=15",
                "-f", "lavfi", "-i", "sine=frequency=440:duration=2",
                "-c:v", "libx264", "-c:a", "aac", "-shortest",
                str(EV_DIR / "station_clip.mp4"),
            ],
            check=True, capture_output=True,
        )

    # 2. Geospatial & Multispectral Rasters
    (EV_DIR / "basin_zone.geojson").write_text(
        json.dumps(
            {
                "type": "FeatureCollection",
                "features": [
                    {
                        "type": "Feature",
                        "properties": {"name": "Municipal Flood Basin"},
                        "geometry": {
                            "type": "Polygon",
                            "coordinates": [[[-74.02, 40.70], [-73.99, 40.70], [-73.99, 40.73], [-74.02, 40.73], [-74.02, 40.70]]],
                        },
                    },
                    {
                        "type": "Feature",
                        "properties": {"name": "Pumping Station B"},
                        "geometry": {"type": "Point", "coordinates": [-74.0060, 40.7128]},
                    },
                ],
            },
            indent=2,
        ),
        encoding="utf-8",
    )
    (EV_DIR / "raster_2022_flood.json").write_text(
        json.dumps({"red": [[0.32, 0.35], [0.30, 0.33]], "nir": [[0.08, 0.09], [0.07, 0.08]]}, indent=2),
        encoding="utf-8",
    )
    (EV_DIR / "raster_2026_dry.json").write_text(
        json.dumps({"red": [[0.10, 0.11], [0.10, 0.12]], "nir": [[0.72, 0.70], [0.68, 0.74]]}, indent=2),
        encoding="utf-8",
    )

    # 3. Infrastructure & Email Fixtures
    (EV_DIR / "rdap_records.json").write_text(
        json.dumps(
            {
                "records": [
                    {
                        "objectClassName": "domain",
                        "ldhName": "RIVERWATCH.EXAMPLE",
                        "status": ["client transfer prohibited"],
                        "events": [{"eventAction": "registration", "eventDate": "2018-04-01T00:00:00Z"}],
                    },
                    {
                        "objectClassName": "domain",
                        "ldhName": "RIVERWATCH-EMERGENCY.TEST",
                        "status": ["active"],
                        "events": [{"eventAction": "registration", "eventDate": "2026-12-05T04:00:00Z"}],
                    },
                ]
            },
            indent=2,
        ),
        encoding="utf-8",
    )
    (EV_DIR / "bgp_routes.json").write_text(
        json.dumps(
            {
                "routes": [
                    {"prefix": "198.51.100.0/24", "as_path": ["AS64510", "AS64512", "AS64520"], "collector": "routeviews-doc"},
                    {"prefix": "198.51.100.128/25", "as_path": ["AS64510", "AS64515", "AS64599"], "collector": "ripe-ris-doc"},
                ]
            },
            indent=2,
        ),
        encoding="utf-8",
    )
    (EV_DIR / "rpki_roas.json").write_text(
        json.dumps({"roas": [{"prefix": "198.51.100.0/24", "asn": "AS64520", "max_length": 24}]}, indent=2),
        encoding="utf-8",
    )
    (EV_DIR / "ct_logs.json").write_text(
        json.dumps(
            {
                "entries": [
                    {
                        "issuer": "CN=CDN Shared Public CA",
                        "serial_number": "8811C",
                        "not_before": "2026-12-05T04:30:00Z",
                        "san_domains": [
                            "riverwatch-emergency.test",
                            "greenmarket-coop.test",
                            "civic-choir.test",
                            "corner-books.test",
                            "harbor-cafe.test",
                            "local-sports.test",
                        ],
                    }
                ]
            },
            indent=2,
        ),
        encoding="utf-8",
    )
    (EV_DIR / "cloud_inventory.json").write_text(
        json.dumps(
            {
                "assets": [
                    {"hostname": "riverwatch.example", "ips": ["198.51.100.20"], "asn": "AS64520", "hosting_model": "dedicated_owned", "nameserver": "ns1.riverwatch.example"},
                    {"hostname": "riverwatch-emergency.test", "ips": ["203.0.113.50"], "asn": "AS64530", "hosting_model": "shared_cdn_edge", "cert_serial": "8811C", "multi_tenant_cert": True},
                    {"hostname": "greenmarket-coop.test", "ips": ["203.0.113.50"], "asn": "AS64530", "hosting_model": "shared_cdn_edge", "cert_serial": "8811C", "multi_tenant_cert": True},
                    {"hostname": "civic-choir.test", "ips": ["203.0.113.50"], "asn": "AS64530", "hosting_model": "shared_cdn_edge", "cert_serial": "8811C", "multi_tenant_cert": True},
                ]
            },
            indent=2,
        ),
        encoding="utf-8",
    )

    openssl_bin = shutil.which("openssl")
    if openssl_bin:
        with tempfile.TemporaryDirectory() as tmp:
            td = Path(tmp)
            subprocess.run([openssl_bin, "req", "-x509", "-newkey", "rsa:2048", "-nodes", "-keyout", str(td / "ca.key"), "-out", str(EV_DIR / "ca_chain.pem"), "-days", "365", "-subj", "/CN=CAP-P4 Synthetic CA"], check=True, capture_output=True)
            ext = td / "ext.cnf"
            ext.write_text("subjectAltName=DNS:riverwatch-emergency.test,DNS:greenmarket-coop.test\n", encoding="utf-8")
            subprocess.run([openssl_bin, "req", "-newkey", "rsa:2048", "-nodes", "-keyout", str(td / "l.key"), "-out", str(td / "l.csr"), "-subj", "/CN=riverwatch-emergency.test"], check=True, capture_output=True)
            subprocess.run([openssl_bin, "x509", "-req", "-in", str(td / "l.csr"), "-CA", str(EV_DIR / "ca_chain.pem"), "-CAkey", str(td / "ca.key"), "-CAcreateserial", "-out", str(EV_DIR / "leaf_emergency.pem"), "-days", "90", "-extfile", str(ext)], check=True, capture_output=True)

    (EV_DIR / "urgent_pump_notice.eml").write_text(
        "\r\n".join(
            [
                "Return-Path: <bounce@riverwatch-emergency.test>",
                "Received: from mx.riverwatch.example ([198.51.100.25]) by mailstore.riverwatch.example; Sat, 05 Dec 2026 06:10:05 +0000",
                "Received: from smtp.riverwatch-emergency.test ([192.0.2.99]) by mx.riverwatch.example; Sat, 05 Dec 2026 06:10:01 +0000",
                "Received: from forged.host.local ([10.1.2.3]) by smtp.riverwatch-emergency.test; Sat, 05 Dec 2026 09:00:00 +0000",
                "Authentication-Results: mx.riverwatch.example; spf=pass smtp.mailfrom=riverwatch-emergency.test; dkim=pass header.d=riverwatch-emergency.test; dmarc=fail",
                "DKIM-Signature: v=1; a=rsa-sha256; d=riverwatch-emergency.test; s=k1; b=SYNTH==",
                'From: "Flood Alerts" <alerts@riverwatch.example>',
                "Reply-To: desk@riverwatch-emergency.test",
                "To: hearing@riverwatch.example",
                "Subject: Immediate Pumping Station Closure Notice",
                "MIME-Version: 1.0",
                "Content-Type: text/plain; charset=utf-8",
                "",
                "Synthetic capstone test notice.",
            ]
        ) + "\r\n",
        encoding="utf-8",
    )

    manifest = generate_manifest(EV_DIR, case_id="CAP-P4-01", collector="cap-p4-setup")
    write_manifest(manifest, EV_DIR / "evidence-manifest.json")
    print(f"[OK] CAP-P4-01 workspace prepared at {WORK_DIR}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
