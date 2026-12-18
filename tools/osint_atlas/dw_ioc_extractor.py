"""Threat Intelligence IOC, CVE & MITRE ATT&CK extractor with defanging & warninglists.

MIT License - Copyright (c) 2026 OSINT-ATLAS Contributors.
"""

from __future__ import annotations

import argparse
import ipaddress
import json
import re
import sys
from collections.abc import Sequence
from pathlib import Path

from osint_atlas.logging_utils import configure_logging

WARNINGLIST_IPS = {"8.8.8.8", "8.8.4.4", "1.1.1.1", "9.9.9.9", "127.0.0.1"}
WARNINGLIST_DOMAINS = {"cdn-edge.test", "googleapis.com"}

RE_IPV4 = re.compile(r"\b(?:\d{1,3}\.){3}\d{1,3}\b")
RE_DOMAIN = re.compile(r"\b(?:[a-zA-Z0-9-]+\.)+(?:example|test|net|org|com|onion)\b")
RE_SHA256 = re.compile(r"\b[a-fA-F0-9]{64}\b")
RE_CVE = re.compile(r"\bCVE-\d{4}-\d{4,7}\b", re.IGNORECASE)
RE_ATTACK = re.compile(r"\bT\d{4}(?:\.\d{3})?\b")


def defang_ioc(val: str) -> str:
    """Safely defang URLs/IPs/domains for human-readable CTI reports."""
    return val.replace(".", "[.]").replace("http://", "hxxp://").replace("https://", "hxxps://")


def extract_indicators(text: str) -> dict[str, object]:
    """Extract and validate IOCs, CVEs, and ATT&CK IDs while filtering warninglist hubs."""
    raw_ips = set(RE_IPV4.findall(text))
    valid_ips: list[str] = []
    filtered_warninglist: list[str] = []
    for ip_s in sorted(raw_ips):
        try:
            ipaddress.ip_address(ip_s)
        except ValueError:
            continue
        if ip_s in WARNINGLIST_IPS:
            filtered_warninglist.append(ip_s)
        else:
            valid_ips.append(ip_s)

    raw_domains = sorted({d.lower() for d in RE_DOMAIN.findall(text)})
    kept_domains = [d for d in raw_domains if d not in WARNINGLIST_DOMAINS]
    filtered_warninglist.extend([d for d in raw_domains if d in WARNINGLIST_DOMAINS])

    hashes = sorted({h.lower() for h in RE_SHA256.findall(text)})
    cves = sorted({c.upper() for c in RE_CVE.findall(text)})
    ttps = sorted(set(RE_ATTACK.findall(text)))

    return {
        "ipv4": [{"raw": ip, "defanged": defang_ioc(ip)} for ip in valid_ips],
        "domains": [{"raw": d, "defanged": defang_ioc(d)} for d in kept_domains],
        "sha256": hashes,
        "cves": cves,
        "attack_techniques": ttps,
        "warninglist_suppressed": sorted(set(filtered_warninglist)),
    }


def build_parser() -> argparse.ArgumentParser:
    """Create CLI parser for osint-dw-ioc."""
    p = argparse.ArgumentParser(
        prog="osint-dw-ioc",
        description="Extract, validate, defang, and warninglist-filter CTI indicators offline.",
    )
    p.add_argument("input", help="JSON advisory or plaintext report file")
    p.add_argument("-o", "--output", default=None)
    return p


def main(argv: Sequence[str] | None = None) -> int:
    """CLI entry point for osint-dw-ioc."""
    parser = build_parser()
    args = parser.parse_args(list(argv) if argv is not None else None)
    logger = configure_logging(level="WARNING", json_output=False)
    try:
        text = Path(args.input).read_text(encoding="utf-8")
        out = json.dumps(extract_indicators(text), indent=2)
        if args.output:
            Path(args.output).write_text(out, encoding="utf-8")
        else:
            print(out)
        return 0
    except OSError as exc:
        logger.error("IOC extraction failed: %s", exc)
        return 1


if __name__ == "__main__":
    sys.exit(main())
