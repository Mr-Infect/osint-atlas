"""Offline libpcap IEEE 802.11 management frame & MAC randomization analyzer (`Local processing`).

Parses `DLT_IEEE802_11` (`linktype = 105`) synthetic captures in pure Python stdlib
without monitor-mode interfaces or packet injection, explicitly separating globally unique
OUIs from locally administered (randomized) MAC addresses.
MIT License - Copyright (c) 2026 OSINT-ATLAS Contributors.
"""

from __future__ import annotations

import argparse
import json
import struct
import sys
from collections import defaultdict
from collections.abc import Sequence
from pathlib import Path

from osint_atlas.logging_utils import configure_logging


def format_mac(raw: bytes) -> str:
    """Format 6 MAC bytes cleanly as lowercase colon-separated hex."""
    return ":".join(f"{b:02x}" for b in raw)


def is_locally_administered_mac(raw: bytes) -> bool:
    """Return True if IEEE 802.3 U/L bit (bit 1 of octet 0, 0x02) indicates randomization/local."""
    if len(raw) != 6:
        raise ValueError("MAC address must be 6 bytes.")
    return bool(raw[0] & 0x02)


def _extract_ssid_tag(tagged_params: bytes) -> str:
    """Parse first Tag 0 (SSID) element safely from 802.11 management tagged parameters."""
    idx = 0
    while idx + 2 <= len(tagged_params):
        tag_num = tagged_params[idx]
        tag_len = tagged_params[idx + 1]
        end = idx + 2 + tag_len
        if end > len(tagged_params):
            break
        if tag_num == 0:
            return tagged_params[idx + 2 : end].decode("utf-8", errors="replace")
        idx = end
    return ""


def analyze_wireless_pcap(pcap_path: Path) -> dict[str, object]:
    """Analyze offline IEEE 802.11 management frames and classify MAC randomization & SSIDs."""
    raw = pcap_path.read_bytes()
    if len(raw) < 24:
        raise ValueError("File shorter than 24-byte libpcap global header.")
    magic, _, _, _, _, _, linktype = struct.unpack_from("<IHHiIII", raw, 0)
    if magic != 0xA1B2C3D4:
        raise ValueError(
            f"Unsupported libpcap magic 0x{magic:08x}; expected little-endian standard."
        )
    if linktype != 105:
        raise ValueError(f"Expected DLT_IEEE802_11 (105); found linktype={linktype}.")

    pos = 24
    beacons: list[dict[str, object]] = []
    probes: list[dict[str, object]] = []
    ssid_bssids: dict[str, set[str]] = defaultdict(set)
    randomized_macs: set[str] = set()
    global_macs: set[str] = set()

    while pos + 16 <= len(raw):
        ts_sec, _, incl_len, _ = struct.unpack_from("<IIII", raw, pos)
        pos += 16
        frame = raw[pos : pos + incl_len]
        pos += incl_len
        if len(frame) < 24:
            continue

        fc_byte0 = frame[0]
        ftype = (fc_byte0 >> 2) & 0x03
        subtype = (fc_byte0 >> 4) & 0x0F
        if ftype != 0:
            continue

        sa_raw = frame[10:16]
        bssid_raw = frame[16:22]
        sa_mac = format_mac(sa_raw)
        is_rand = is_locally_administered_mac(sa_raw)
        (randomized_macs if is_rand else global_macs).add(sa_mac)

        if subtype == 8 and len(frame) >= 36:  # Beacon
            ssid = _extract_ssid_tag(frame[36:])
            bssid = format_mac(bssid_raw)
            ssid_bssids[ssid].add(bssid)
            beacons.append(
                {
                    "timestamp_sec": ts_sec,
                    "ssid": ssid,
                    "bssid": bssid,
                    "locally_administered_mac": is_rand,
                }
            )
        elif subtype == 4:  # Probe Request
            ssid = _extract_ssid_tag(frame[24:])
            probes.append(
                {
                    "timestamp_sec": ts_sec,
                    "src_mac": sa_mac,
                    "probed_ssid": ssid or "<wildcard>",
                    "locally_administered_mac": is_rand,
                }
            )

    multi_bssid_ssids = {s: sorted(b) for s, b in ssid_bssids.items() if len(b) > 1}
    return {
        "pcap_file": str(pcap_path),
        "beacon_count": len(beacons),
        "probe_request_count": len(probes),
        "unique_global_macs": sorted(global_macs),
        "unique_randomized_local_macs": sorted(randomized_macs),
        "ssid_multi_bssid_collisions": multi_bssid_ssids,
        "privacy_warning": (
            "Randomized locally-administered MACs (U/L=1) prevent equating distinct probe MACs "
            "with distinct physical devices or real individuals."
        ),
        "beacons": beacons,
        "probes": probes,
    }


def build_parser() -> argparse.ArgumentParser:
    """Create CLI parser for osint-wifi."""
    p = argparse.ArgumentParser(
        prog="osint-wifi",
        description="Analyze offline 802.11 PCAP beacons, probes, and randomized MACs.",
    )
    p.add_argument("pcap_file", help="Path to offline DLT_IEEE802_11 (.pcap) file")
    p.add_argument("-o", "--output", default=None)
    return p


def main(argv: Sequence[str] | None = None) -> int:
    """CLI entry point for osint-wifi."""
    parser = build_parser()
    args = parser.parse_args(list(argv) if argv is not None else None)
    logger = configure_logging(level="WARNING", json_output=False)
    try:
        res = analyze_wireless_pcap(Path(args.pcap_file))
        out = json.dumps(res, indent=2)
        if args.output:
            Path(args.output).write_text(out + "\n", encoding="utf-8")
        else:
            print(out)
        return 0
    except (OSError, ValueError) as exc:
        logger.error("Wireless PCAP analysis failed: %s", exc)
        return 1


if __name__ == "__main__":
    sys.exit(main())
