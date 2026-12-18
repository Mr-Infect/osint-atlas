"""Deterministic synthetic SigMF I/Q and wireless PCAP dataset generator (`Local processing`).

Generates harmless offline I/Q complex float32 captures (`.sigmf-data` + `.sigmf-meta`)
and synthetic `.pcap` metadata frames for Module 11 hardware-free laboratories.
MIT License - Copyright (c) 2026 OSINT-ATLAS Contributors.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import math
import random
import struct
import sys
from collections.abc import Sequence
from pathlib import Path

from osint_atlas.logging_utils import configure_logging


def generate_synthetic_sigmf(
    out_dir: Path,
    stem: str = "synth_ism_433mhz",
    *,
    sample_rate: float = 1_024_000.0,
    center_freq: float = 433_920_000.0,
    num_samples: int = 2048,
    seed: int = 2026,
) -> dict[str, object]:
    """Generate a deterministic complex float32 (`cf32_le`) SigMF IQ + meta archive."""
    out_dir.mkdir(parents=True, exist_ok=True)
    rng = random.Random(seed)
    tones_hz = [125_000.0, -240_000.0]

    data_path = out_dir / f"{stem}.sigmf-data"
    meta_path = out_dir / f"{stem}.sigmf-meta"
    buf = bytearray()
    for n in range(num_samples):
        t = n / sample_rate
        i_val = 0.02 * rng.gauss(0.0, 1.0)
        q_val = 0.02 * rng.gauss(0.0, 1.0)
        # Tone 1 continuous CW beacon; Tone 2 pulsed FSK/OOK burst for first half
        i_val += 0.65 * math.cos(2.0 * math.pi * tones_hz[0] * t)
        q_val += 0.65 * math.sin(2.0 * math.pi * tones_hz[0] * t)
        if n < num_samples // 2:
            i_val += 0.40 * math.cos(2.0 * math.pi * tones_hz[1] * t)
            q_val += 0.40 * math.sin(2.0 * math.pi * tones_hz[1] * t)
        buf.extend(struct.pack("<ff", i_val, q_val))

    raw_bytes = bytes(buf)
    data_path.write_bytes(raw_bytes)
    data_sha = hashlib.sha512(raw_bytes).hexdigest()

    meta = {
        "global": {
            "core:datatype": "cf32_le",
            "core:sample_rate": sample_rate,
            "core:version": "1.0.0",
            "core:description": (
                "OSINT-ATLAS deterministic synthetic IQ fixture (offline hardware-free)."
            ),
            "core:author": "OSINT-ATLAS Module 11 Generator",
            "core:license": "https://creativecommons.org/licenses/by-sa/4.0/",
            "core:sha512": data_sha,
            "core:hw": "Synthetic Pure-Python Mathematical Signal Generator (RX-only sim)",
        },
        "captures": [
            {
                "core:sample_start": 0,
                "core:frequency": center_freq,
                "core:datetime": "2026-12-01T12:00:00.000000Z",
            }
        ],
        "annotations": [
            {
                "core:sample_start": 0,
                "core:sample_count": num_samples,
                "core:freq_lower_edge": center_freq + 120_000.0,
                "core:freq_upper_edge": center_freq + 130_000.0,
                "core:label": "Synthetic Calibration Beacon CW (+125 kHz)",
            },
            {
                "core:sample_start": 0,
                "core:sample_count": num_samples // 2,
                "core:freq_lower_edge": center_freq - 245_000.0,
                "core:freq_upper_edge": center_freq - 235_000.0,
                "core:label": "Synthetic Telemetry Burst (-240 kHz)",
            },
        ],
    }
    meta_path.write_text(json.dumps(meta, indent=2) + "\n", encoding="utf-8")
    return {
        "data_file": str(data_path),
        "meta_file": str(meta_path),
        "num_samples": num_samples,
        "sample_rate": sample_rate,
        "expected_tone_offsets_hz": tones_hz,
    }


def _build_ieee80211_beacon(bssid_bytes: bytes, ssid: str, channel: int) -> bytes:
    """Construct a minimal synthetic IEEE 802.11 Beacon frame body."""
    frame_ctrl = b"\x80\x00"  # Type 0 (Mgmt), Subtype 8 (Beacon)
    dur = b"\x00\x00"
    da = b"\xff\xff\xff\xff\xff\xff"
    sa = bssid_bytes
    bssid = bssid_bytes
    seq = b"\x10\x00"
    fixed = b"\x00" * 8 + b"\x64\x00" + b"\x11\x04"  # timestamp + interval + capab
    ssid_raw = ssid.encode("utf-8")[:32]
    tag_ssid = b"\x00" + bytes([len(ssid_raw)]) + ssid_raw
    tag_ds = b"\x03\x01" + bytes([channel])
    return frame_ctrl + dur + da + sa + bssid + seq + fixed + tag_ssid + tag_ds


def _build_ieee80211_probe_req(src_mac: bytes, ssid: str) -> bytes:
    """Construct a synthetic IEEE 802.11 Probe Request frame."""
    frame_ctrl = b"\x40\x00"  # Type 0 (Mgmt), Subtype 4 (Probe Request)
    dur = b"\x00\x00"
    da = b"\xff\xff\xff\xff\xff\xff"
    sa = src_mac
    bssid = b"\xff\xff\xff\xff\xff\xff"
    seq = b"\x20\x00"
    ssid_raw = ssid.encode("utf-8")[:32]
    tag_ssid = b"\x00" + bytes([len(ssid_raw)]) + ssid_raw
    return frame_ctrl + dur + da + sa + bssid + seq + tag_ssid


def generate_synthetic_wireless_pcap(out_path: Path) -> dict[str, object]:
    """Write a standard libpcap IEEE 802.11 (`DLT_IEEE802_11 = 105`) offline fixture."""
    out_path.parent.mkdir(parents=True, exist_ok=True)
    # Global PCAP header: magic 0xa1b2c3d4, ver 2.4, snaplen 65535, linktype 105 (IEEE 802.11)
    ghdr = struct.pack("<IHHiIII", 0xA1B2C3D4, 2, 4, 0, 0, 65535, 105)
    frames = [
        # Globally administered corporate/test AP (bit 1 of first octet == 0 -> 0x00)
        (
            1701432000,
            1000,
            _build_ieee80211_beacon(b"\x00\x11\x22\x33\x44\x55", "Corp-Guest-Test", 6),
        ),
        # Rogue/authorized test twin AP using locally administered MAC (bit 1 == 1 -> 0x02)
        (
            1701432001,
            2000,
            _build_ieee80211_beacon(b"\x02\xaa\xbb\xcc\xdd\x01", "Corp-Guest-Test", 11),
        ),
        # Device randomized probe request #1 (0xda -> bit 1 = 1 -> locally administered random MAC)
        (1701432002, 5000, _build_ieee80211_probe_req(b"\xda\x10\x20\x30\x40\x01", "")),
        # Same physical phone rotating randomized MAC #2 (0x2e -> bit 1 = 1)
        (
            1701432009,
            8000,
            _build_ieee80211_probe_req(b"\x2e\x99\x88\x77\x66\x02", "Cafe-Test-Net"),
        ),
        # IoT static vendor sensor OUI (0x00 -> globally administered)
        (
            1701432015,
            3000,
            _build_ieee80211_probe_req(b"\x00\x50\xf2\x11\x22\x33", "Warehouse-Mesh"),
        ),
    ]
    buf = bytearray(ghdr)
    for ts_s, ts_us, payload in frames:
        buf.extend(struct.pack("<IIII", ts_s, ts_us, len(payload), len(payload)))
        buf.extend(payload)
    out_path.write_bytes(bytes(buf))
    return {"pcap_file": str(out_path), "frame_count": len(frames), "linktype": 105}


def build_parser() -> argparse.ArgumentParser:
    """Create CLI parser for osint-rf-gen."""
    p = argparse.ArgumentParser(
        prog="osint-rf-gen",
        description="Generate deterministic synthetic SigMF IQ and 802.11 PCAP datasets offline.",
    )
    p.add_argument(
        "--out-dir",
        default="11-wireless-and-technical-osint/datasets",
        help="Destination directory for Module 11 datasets",
    )
    p.add_argument("--samples", type=int, default=2048, help="Power-of-two sample count")
    p.add_argument("--seed", type=int, default=2026, help="Deterministic RNG seed")
    return p


def main(argv: Sequence[str] | None = None) -> int:
    """CLI entry point for osint-rf-gen."""
    parser = build_parser()
    args = parser.parse_args(list(argv) if argv is not None else None)
    logger = configure_logging(level="WARNING", json_output=False)
    try:
        out_dir = Path(args.out_dir)
        sig_res = generate_synthetic_sigmf(
            out_dir, num_samples=int(args.samples), seed=int(args.seed)
        )
        pcap_res = generate_synthetic_wireless_pcap(out_dir / "synth_80211_capture.pcap")
        print(json.dumps({"sigmf": sig_res, "pcap": pcap_res}, indent=2))
        return 0
    except (OSError, ValueError) as exc:
        logger.error("RF generation failed: %s", exc)
        return 1


if __name__ == "__main__":
    sys.exit(main())
