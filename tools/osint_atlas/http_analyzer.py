"""HTTP header attribution and security posture analyzer for OSINT-ATLAS.

Inspects locally captured HTTP request or response headers (JSON or raw HTTP lines)
to flag attribution risks (User-Agent, Client Hints, Referer, Accept-Language) and
missing cookie/security protections without making external network calls.

MIT License - Copyright (c) 2026 OSINT-ATLAS Contributors.
"""

from __future__ import annotations

import argparse
import json
import sys
from collections.abc import Sequence
from dataclasses import asdict, dataclass, field
from pathlib import Path

from osint_atlas.logging_utils import configure_logging

CLIENT_HINT_HEADERS = (
    "sec-ch-ua",
    "sec-ch-ua-platform",
    "sec-ch-ua-platform-version",
    "sec-ch-ua-arch",
    "sec-ch-ua-full-version-list",
    "sec-ch-ua-model",
)


@dataclass(frozen=True)
class HeaderFinding:
    """Single attribution or security observation derived from HTTP headers."""

    severity: str
    header: str
    finding: str
    mitigation: str


@dataclass
class HeaderAnalysisReport:
    """Structured report for a parsed HTTP header set."""

    source: str
    header_count: int
    estimated_exposure_level: str
    findings: list[HeaderFinding] = field(default_factory=list)


def parse_headers_input(path: Path) -> dict[str, list[str]]:
    """Load HTTP headers from JSON object or raw `Name: Value` text lines."""
    if not path.is_file():
        raise FileNotFoundError(f"Header input file not found: {path}")
    raw = path.read_text(encoding="utf-8")
    stripped = raw.lstrip()
    normalized: dict[str, list[str]] = {}

    if stripped.startswith("{"):
        data = json.loads(raw)
        if not isinstance(data, dict):
            raise ValueError(
                "JSON header fixture must be an object mapping header names to values."
            )
        target = data.get("headers", data)
        if not isinstance(target, dict):
            raise ValueError("'headers' field must be an object.")
        for k, v in target.items():
            key = str(k).strip().lower()
            vals = [str(item) for item in v] if isinstance(v, list) else [str(v)]
            normalized.setdefault(key, []).extend(vals)
        return normalized

    for line in raw.splitlines():
        line = line.strip()
        if not line or line.startswith(("GET ", "POST ", "HEAD ", "HTTP/")):
            continue
        if ":" not in line:
            continue
        name, val = line.split(":", 1)
        normalized.setdefault(name.strip().lower(), []).append(val.strip())

    if not normalized:
        raise ValueError(f"No valid HTTP headers parsed from {path}")
    return normalized


def analyze_headers(headers: dict[str, list[str]], source: str = "inline") -> HeaderAnalysisReport:
    """Evaluate parsed HTTP headers for investigator attribution and tracking vectors."""
    findings: list[HeaderFinding] = []
    score = 0

    for ua in headers.get("user-agent", []):
        lower = ua.lower()
        if any(cli in lower for cli in ("curl/", "python-requests", "python-urllib", "wget/")):
            score += 2
            findings.append(
                HeaderFinding(
                    severity="MEDIUM",
                    header="User-Agent",
                    finding=f"Automated CLI signature detected: '{ua}'",
                    mitigation=(
                        "Expect WAF/403 triggers; use an isolated browser profile "
                        "when parity is required."
                    ),
                )
            )
        elif ua:
            score += 1
            findings.append(
                HeaderFinding(
                    severity="LOW",
                    header="User-Agent",
                    finding=f"OS/browser version string transmitted: '{ua}'",
                    mitigation=(
                        "Standardize on Tor Browser or uniform browser profiles "
                        "to expand anonymity set."
                    ),
                )
            )

    for ch in CLIENT_HINT_HEADERS:
        if ch in headers:
            score += 2
            findings.append(
                HeaderFinding(
                    severity="HIGH" if "version" in ch or "arch" in ch else "MEDIUM",
                    header=ch,
                    finding=f"Client Hint header exposes device detail: {headers[ch][0]}",
                    mitigation="Avoid high-entropy Client Hints on sensitive research profiles.",
                )
            )

    if "referer" in headers:
        score += 2
        findings.append(
            HeaderFinding(
                severity="HIGH",
                header="Referer",
                finding=f"Origin/navigation URL leaked in Referer: {headers['referer'][0]}",
                mitigation=(
                    "Set Referrer-Policy / network.http.referer.XOriginPolicy "
                    "or open links cleanly."
                ),
            )
        )

    for lang in headers.get("accept-language", []):
        normalized_lang = lang.replace(" ", "").lower()
        if normalized_lang not in ("en-us", "en-us,en;q=0.5"):
            score += 1
            findings.append(
                HeaderFinding(
                    severity="MEDIUM",
                    header="Accept-Language",
                    finding=f"Regional/multilingual preference adds fingerprint entropy: '{lang}'",
                    mitigation=(
                        "Normalize Accept-Language to uniform 'en-US,en;q=0.5' "
                        "in research profiles."
                    ),
                )
            )

    if "cookie" in headers or "if-none-match" in headers:
        score += 2
        findings.append(
            HeaderFinding(
                severity="HIGH",
                header="Cookie / If-None-Match",
                finding="Stateful tracking or cache-ETag validator sent on request.",
                mitigation=(
                    "Use partitioned/ephemeral profiles and clear site cache "
                    "between unrelated targets."
                ),
            )
        )

    for sc in headers.get("set-cookie", []):
        sc_lower = sc.lower()
        missing = [flag for flag in ("httponly", "secure", "samesite") if flag not in sc_lower]
        if missing:
            findings.append(
                HeaderFinding(
                    severity="MEDIUM",
                    header="Set-Cookie",
                    finding=f"Server cookie missing hardening attributes: {', '.join(missing)}",
                    mitigation="Verify cookie scope in DevTools Storage/Application panel.",
                )
            )

    if score >= 5:
        level = "HIGH"
    elif score >= 2:
        level = "MODERATE"
    else:
        level = "LOW"

    return HeaderAnalysisReport(
        source=source,
        header_count=sum(len(v) for v in headers.values()),
        estimated_exposure_level=level,
        findings=findings,
    )


def build_parser() -> argparse.ArgumentParser:
    """Create CLI parser for osint-headers."""
    parser = argparse.ArgumentParser(
        prog="osint-headers",
        description="Local HTTP header attribution and tracking risk analyzer.",
    )
    parser.add_argument("input_path", type=Path, help="JSON or raw HTTP header file")
    parser.add_argument("--json", action="store_true", help="Emit JSON report")
    parser.add_argument(
        "--log-level",
        default="WARNING",
        choices=("DEBUG", "INFO", "WARNING", "ERROR"),
    )
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    """CLI entry point for osint-headers."""
    parser = build_parser()
    args = parser.parse_args(list(argv) if argv is not None else None)
    logger = configure_logging(level=args.log_level, json_output=args.json)

    try:
        parsed = parse_headers_input(args.input_path)
        report = analyze_headers(parsed, source=str(args.input_path))
        if args.json:
            print(json.dumps(asdict(report), indent=2))
        else:
            print(
                f"Source: {report.source} | Headers: {report.header_count} | "
                f"Exposure Level: {report.estimated_exposure_level}"
            )
            for item in report.findings:
                print(f"  [{item.severity}] {item.header}: {item.finding}")
                print(f"    Mitigation: {item.mitigation}")
        return 0
    except (FileNotFoundError, ValueError, OSError, json.JSONDecodeError) as exc:
        logger.error("%s", exc)
        return 1


if __name__ == "__main__":
    sys.exit(main())
