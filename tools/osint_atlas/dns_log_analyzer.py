"""Sanitized DNS log analyzer for detecting leaks and high-entropy canary subdomains.

Reads offline sanitized DNS query logs (plain space/tab lines or JSONL) and flags:
1. Unencrypted Do53 queries sent to local/ISP resolvers instead of an isolated stub.
2. High-entropy first-label subdomains typical of DNS canary tokens or telemetry beacons.
3. Queries leaking internal corporate/workstation suffixes (e.g., `.corp`, `.local`).

MIT License - Copyright (c) 2026 OSINT-ATLAS Contributors.
"""

from __future__ import annotations

import argparse
import json
import math
import re
import sys
from collections import Counter
from collections.abc import Sequence
from dataclasses import asdict, dataclass, field
from pathlib import Path

from osint_atlas.logging_utils import configure_logging

LOG_LINE_RE = re.compile(
    r"^(?P<ts>\S+)\s+src=(?P<src>\S+)\s+resolver=(?P<resolver>\S+)\s+"
    r"proto=(?P<proto>\S+)\s+qname=(?P<qname>\S+)\s+qtype=(?P<qtype>\S+)"
)


@dataclass(frozen=True)
class DnsFinding:
    """Single privacy or canary-token risk detected in a DNS log entry."""

    severity: str
    timestamp: str
    qname: str
    resolver: str
    reason: str


@dataclass
class DnsLogReport:
    """Summary report across a sanitized DNS log file."""

    log_path: str
    queries_parsed: int
    plaintext_do53_count: int
    canary_suspect_count: int
    findings: list[DnsFinding] = field(default_factory=list)


def shannon_entropy(text: str) -> float:
    """Compute Shannon entropy in bits per character."""
    if not text:
        return 0.0
    counts = Counter(text)
    length = len(text)
    return -sum((c / length) * math.log2(c / length) for c in counts.values())


def analyze_dns_log(path: Path) -> DnsLogReport:
    """Parse and evaluate a sanitized DNS query log file."""
    if not path.is_file():
        raise FileNotFoundError(f"DNS log file not found: {path}")

    queries = 0
    do53_count = 0
    canary_count = 0
    findings: list[DnsFinding] = []

    for line_no, raw_line in enumerate(path.read_text(encoding="utf-8").splitlines(), start=1):
        line = raw_line.strip()
        if not line or line.startswith("#"):
            continue
        if line.startswith("{"):
            row = json.loads(line)
            ts = str(row["timestamp"])
            resolver = str(row["resolver"])
            proto = str(row["proto"]).upper()
            qname = str(row["qname"]).rstrip(".")
        else:
            match = LOG_LINE_RE.match(line)
            if not match:
                raise ValueError(f"Unrecognized DNS log format on line {line_no}: {line}")
            ts = match.group("ts")
            resolver = match.group("resolver")
            proto = match.group("proto").upper()
            qname = match.group("qname").rstrip(".")

        queries += 1
        if proto in ("UDP/53", "TCP/53", "DO53"):
            do53_count += 1
            if not resolver.startswith("127.") and resolver != "::1":
                findings.append(
                    DnsFinding(
                        severity="HIGH",
                        timestamp=ts,
                        qname=qname,
                        resolver=resolver,
                        reason=(
                            f"Plaintext {proto} query sent to non-loopback resolver "
                            f"{resolver} (potential DNS leak)."
                        ),
                    )
                )

        first_label = qname.split(".", 1)[0]
        if len(first_label) >= 16 and shannon_entropy(first_label) >= 3.3:
            canary_count += 1
            findings.append(
                DnsFinding(
                    severity="HIGH",
                    timestamp=ts,
                    qname=qname,
                    resolver=resolver,
                    reason=(
                        f"High-entropy subdomain label '{first_label}' "
                        f"(H={shannon_entropy(first_label):.2f} bits) matches DNS canary pattern."
                    ),
                )
            )

        if qname.endswith((".internal", ".corp", ".home.arpa")):
            findings.append(
                DnsFinding(
                    severity="MEDIUM",
                    timestamp=ts,
                    qname=qname,
                    resolver=resolver,
                    reason="Internal naming suffix queried via external/shared resolver.",
                )
            )

    return DnsLogReport(
        log_path=str(path),
        queries_parsed=queries,
        plaintext_do53_count=do53_count,
        canary_suspect_count=canary_count,
        findings=findings,
    )


def build_parser() -> argparse.ArgumentParser:
    """Create CLI parser for osint-dnslog."""
    parser = argparse.ArgumentParser(
        prog="osint-dnslog",
        description="Analyze sanitized local DNS query logs for leaks and canary tokens.",
    )
    parser.add_argument("log_path", type=Path, help="Path to sanitized DNS log")
    parser.add_argument("--json", action="store_true", help="Emit structured JSON report")
    parser.add_argument(
        "--log-level",
        default="WARNING",
        choices=("DEBUG", "INFO", "WARNING", "ERROR"),
    )
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    """CLI entry point for osint-dnslog."""
    parser = build_parser()
    args = parser.parse_args(list(argv) if argv is not None else None)
    logger = configure_logging(level=args.log_level, json_output=args.json)

    try:
        report = analyze_dns_log(args.log_path)
        if args.json:
            print(json.dumps(asdict(report), indent=2))
        else:
            print(
                f"DNS Log: {report.log_path} | Queries: {report.queries_parsed} | "
                f"Plaintext Do53: {report.plaintext_do53_count} | "
                f"Canary Suspects: {report.canary_suspect_count}"
            )
            for item in report.findings:
                print(
                    f"  [{item.severity}] {item.timestamp} {item.qname} "
                    f"(via {item.resolver}) -> {item.reason}"
                )
        return 0
    except (FileNotFoundError, ValueError, OSError, json.JSONDecodeError) as exc:
        logger.error("%s", exc)
        return 1


if __name__ == "__main__":
    sys.exit(main())
