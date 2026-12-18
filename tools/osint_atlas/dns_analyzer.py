"""DNS record, DNSSEC, CNAME vendor, and TTL analyzer (`Local processing` + optional `dig`).

MIT License - Copyright (c) 2026 OSINT-ATLAS Contributors.
"""

from __future__ import annotations

import argparse
import json
import shutil
import subprocess
import sys
from collections import Counter
from collections.abc import Sequence
from pathlib import Path

from osint_atlas.logging_utils import configure_logging

SUPPORTED_RR_TYPES = {
    "A",
    "AAAA",
    "CNAME",
    "MX",
    "NS",
    "TXT",
    "SOA",
    "PTR",
    "SRV",
    "CAA",
    "DS",
    "DNSKEY",
    "RRSIG",
}


def analyze_dns_records(
    records: list[dict[str, object]], *, min_ttl_warn: int = 120
) -> dict[str, object]:
    """Analyze normalized DNS records for DNSSEC, external CNAMEs, TXT hints, and short TTLs."""
    rr_counts: Counter[str] = Counter()
    low_ttl: list[dict[str, object]] = []
    external_cnames: list[dict[str, object]] = []
    txt_findings: list[dict[str, object]] = []
    dnssec_domains: set[str] = set()
    caa_domains: set[str] = set()

    for rec in records:
        qname = str(rec.get("qname", "")).rstrip(".").lower()
        rrtype = str(rec.get("rrtype", "")).upper()
        rdata = str(rec.get("rdata", ""))
        ttl_raw = rec.get("ttl", 300)
        ttl = (
            int(ttl_raw)
            if isinstance(ttl_raw, (int, float, str)) and str(ttl_raw).isdigit()
            else 300
        )
        rr_counts[rrtype] += 1

        if ttl <= min_ttl_warn:
            low_ttl.append(
                {"qname": qname, "rrtype": rrtype, "ttl": ttl, "note": "Rapid rotation / low-TTL"}
            )

        if rrtype == "CNAME":
            target = rdata.rstrip(".").lower()
            base_q = ".".join(qname.split(".")[-2:])
            base_t = ".".join(target.split(".")[-2:])
            if base_q and base_t and base_q != base_t:
                dangling_flag = bool(rec.get("target_nxdomain", False))
                external_cnames.append(
                    {
                        "qname": qname,
                        "target": target,
                        "dangling_candidate": dangling_flag,
                    }
                )

        if rrtype == "TXT":
            low = rdata.lower()
            if "v=spf1" in low or "v=dmarc1" in low or "verify" in low:
                txt_findings.append({"qname": qname, "rdata": rdata})

        if rrtype in {"DS", "DNSKEY", "RRSIG"} and qname:
            dnssec_domains.add(qname)
        if rrtype == "CAA" and qname:
            caa_domains.add(qname)

    return {
        "total_records": len(records),
        "rrtype_counts": dict(sorted(rr_counts.items())),
        "dnssec_signed_domains": sorted(dnssec_domains),
        "caa_configured_domains": sorted(caa_domains),
        "external_cnames": external_cnames,
        "txt_policy_and_verification": txt_findings,
        "low_ttl_records": low_ttl,
    }


def query_live_dig(domain: str, rrtype: str = "A", resolver: str | None = None) -> str:
    """Execute read-only dig query (`Direct network interaction` unless pointed at local lab)."""
    dig_bin = shutil.which("dig")
    if not dig_bin:
        raise RuntimeError("dig binary not found on PATH.")
    if rrtype.upper() not in SUPPORTED_RR_TYPES:
        raise ValueError(f"Unsupported record type: {rrtype}")
    cmd = [dig_bin]
    if resolver:
        cmd.append(f"@{resolver}")
    cmd.extend([domain, rrtype.upper(), "+noall", "+answer", "+comments"])
    proc = subprocess.run(cmd, capture_output=True, text=True, check=True, timeout=10)
    return proc.stdout


def build_parser() -> argparse.ArgumentParser:
    """Create CLI parser for osint-dns."""
    p = argparse.ArgumentParser(
        prog="osint-dns",
        description="Analyze DNS record JSON fixtures (CNAME/DNSSEC/TTL/TXT) or query dig.",
    )
    p.add_argument("input", help="JSON file of DNS records, OR domain name with --live-dig")
    p.add_argument(
        "--check-ttl", action="store_true", help="Highlight low-TTL records (<= threshold)"
    )
    p.add_argument("--min-ttl", type=int, default=120)
    p.add_argument("--detect-cnames", action="store_true", help="Print external CNAME focus note")
    p.add_argument(
        "--live-dig",
        action="store_true",
        help="Direct network request via dig (authorized use only)",
    )
    p.add_argument("--rrtype", default="A")
    p.add_argument("--resolver", default=None)
    p.add_argument("-o", "--output", help="Write JSON output to file")
    p.add_argument("--log-level", default="WARNING", choices=["DEBUG", "INFO", "WARNING", "ERROR"])
    return p


def main(argv: Sequence[str] | None = None) -> int:
    """CLI entry point for osint-dns."""
    parser = build_parser()
    args = parser.parse_args(list(argv) if argv is not None else None)
    logger = configure_logging(level=args.log_level, json_output=False)
    try:
        if args.live_dig:
            out_txt = query_live_dig(args.input, rrtype=args.rrtype, resolver=args.resolver)
            print(out_txt)
            return 0
        src = Path(args.input)
        raw = json.loads(src.read_text(encoding="utf-8"))
        records = raw.get("records", raw) if isinstance(raw, dict) else raw
        if not isinstance(records, list):
            raise ValueError("DNS JSON must be a list or dict with 'records' list.")
        res = analyze_dns_records(records, min_ttl_warn=args.min_ttl)
        payload = json.dumps(res, indent=2)
        if args.output:
            Path(args.output).write_text(payload, encoding="utf-8")
        else:
            print(payload)
        return 0
    except (OSError, ValueError, RuntimeError, subprocess.CalledProcessError) as exc:
        logger.error("DNS analysis failed: %s", exc)
        return 1


if __name__ == "__main__":
    sys.exit(main())
