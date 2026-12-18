"""Offline RFC 5322 `.eml` MIME parser: hops, SPF/DKIM/DMARC alignment (`Local processing`).

MIT License - Copyright (c) 2026 OSINT-ATLAS Contributors.
"""

from __future__ import annotations

import argparse
import email
import email.policy
import ipaddress
import json
import re
import sys
from collections.abc import Sequence
from datetime import timezone
from email.parser import BytesParser
from email.utils import parseaddr, parsedate_to_datetime
from pathlib import Path

from osint_atlas.logging_utils import configure_logging


def _domain_of(addr_header: str) -> str:
    _, email_addr = parseaddr(addr_header)
    if "@" in email_addr:
        return email_addr.rsplit("@", 1)[1].strip().lower()
    return ""


def _org_domain(domain: str) -> str:
    parts = [p for p in domain.lower().strip(".").split(".") if p]
    return ".".join(parts[-2:]) if len(parts) >= 2 else domain.lower()


def _classify_ip(ip_str: str) -> str:
    try:
        ip = ipaddress.ip_address(ip_str)
    except ValueError:
        return "invalid"
    for cidr, label in (
        ("192.0.2.0/24", "RFC5737_DOC"),
        ("198.51.100.0/24", "RFC5737_DOC"),
        ("203.0.113.0/24", "RFC5737_DOC"),
        ("2001:db8::/32", "RFC3849_DOC"),
        ("100.64.0.0/10", "RFC6598_CGNAT"),
    ):
        if ip in ipaddress.ip_network(cidr):
            return label
    if ip.is_private:
        return "RFC1918_PRIVATE"
    if ip.is_loopback:
        return "LOOPBACK"
    return "PUBLIC_ROUTABLE"


def analyze_eml_file(eml_path: Path) -> dict[str, object]:
    """Parse raw .eml bytes safely without rendering HTML or loading remote resources."""
    if not eml_path.is_file():
        raise FileNotFoundError(f"Email file not found: {eml_path}")
    msg = BytesParser(policy=email.policy.default).parsebytes(eml_path.read_bytes())

    from_hdr = str(msg.get("From", ""))
    return_path = str(msg.get("Return-Path", ""))
    reply_to = str(msg.get("Reply-To", ""))
    subject = str(msg.get("Subject", ""))
    message_id = str(msg.get("Message-ID", ""))

    from_dom = _domain_of(from_hdr)
    rp_dom = _domain_of(return_path)
    rt_dom = _domain_of(reply_to)

    # Reverse Received: headers so hop 1 is earliest claimed origin -> top is final boundary MTA.
    raw_received = [str(h) for h in msg.get_all("Received", [])]
    chronological_hops: list[dict[str, object]] = []
    prev_epoch: float | None = None
    clock_anomalies: list[str] = []

    for idx, hdr in enumerate(reversed(raw_received), start=1):
        ips = re.findall(r"\[([0-9a-fA-F:\.]+)\]", hdr)
        ts_iso: str | None = None
        epoch: float | None = None
        if ";" in hdr:
            ts_raw = hdr.rsplit(";", 1)[1].strip()
            try:
                dt = parsedate_to_datetime(ts_raw)
                if dt.tzinfo is None:
                    dt = dt.replace(tzinfo=timezone.utc)
                dt_utc = dt.astimezone(timezone.utc)
                ts_iso = dt_utc.isoformat().replace("+00:00", "Z")
                epoch = dt_utc.timestamp()
                if prev_epoch is not None and (epoch - prev_epoch) < -180.0:
                    clock_anomalies.append(
                        f"Hop {idx} timestamp jumps backward by {round(prev_epoch - epoch, 1)}s "
                        "(skew or forged pre-boundary header)."
                    )
                prev_epoch = epoch
            except (TypeError, ValueError):
                pass

        chronological_hops.append(
            {
                "hop_index": idx,
                "raw_header": hdr.strip(),
                "observed_ips": [{"ip": ip, "class": _classify_ip(ip)} for ip in ips],
                "timestamp_utc": ts_iso,
            }
        )

    auth_results = [str(a) for a in msg.get_all("Authentication-Results", [])]
    joined_auth = " | ".join(auth_results).lower()
    spf_status = m.group(1) if (m := re.search(r"spf=([a-z]+)", joined_auth)) else "missing"
    dkim_status = m.group(1) if (m := re.search(r"dkim=([a-z]+)", joined_auth)) else "missing"
    dmarc_status = m.group(1) if (m := re.search(r"dmarc=([a-z]+)", joined_auth)) else "missing"

    dkim_sigs = [str(s) for s in msg.get_all("DKIM-Signature", [])]
    dkim_domains = [m.group(1).lower() for s in dkim_sigs if (m := re.search(r"\bd=([^;\s]+)", s))]

    spf_aligned = bool(from_dom and rp_dom and _org_domain(from_dom) == _org_domain(rp_dom))
    dkim_aligned = any(
        bool(from_dom and _org_domain(from_dom) == _org_domain(d)) for d in dkim_domains
    )

    impersonation_cues: list[str] = list(clock_anomalies)
    if from_dom and rt_dom and _org_domain(from_dom) != _org_domain(rt_dom):
        impersonation_cues.append(
            f"Reply-To domain ({rt_dom}) differs from visible From domain ({from_dom})."
        )
    if spf_status == "pass" and not spf_aligned:
        impersonation_cues.append(
            f"SPF passed for Return-Path ({rp_dom}), unaligned with Header From ({from_dom})."
        )
    if dkim_status == "pass" and dkim_domains and not dkim_aligned:
        impersonation_cues.append(
            f"DKIM passed for d={dkim_domains} which does NOT align with Header From ({from_dom})."
        )
    if dmarc_status in {"fail", "none", "missing"} and (not spf_aligned and not dkim_aligned):
        impersonation_cues.append(
            "No identifier alignment with Header From domain (DMARC alignment fails)."
        )

    return {
        "file_path": str(eml_path),
        "subject": subject,
        "from_header": from_hdr,
        "from_domain": from_dom,
        "return_path": return_path,
        "return_path_domain": rp_dom,
        "reply_to": reply_to,
        "reply_to_domain": rt_dom,
        "message_id": message_id,
        "hop_count": len(chronological_hops),
        "received_hops_bottom_to_top": chronological_hops,
        "authentication_summary": {
            "spf": spf_status,
            "spf_aligned_with_from": spf_aligned,
            "dkim": dkim_status,
            "dkim_d_domains": dkim_domains,
            "dkim_aligned_with_from": dkim_aligned,
            "dmarc_reported": dmarc_status,
            "computed_dmarc_alignment_pass": (spf_status == "pass" and spf_aligned)
            or (dkim_status == "pass" and dkim_aligned),
        },
        "impersonation_or_tamper_cues": impersonation_cues,
    }


def build_parser() -> argparse.ArgumentParser:
    """Create CLI parser for osint-eml."""
    p = argparse.ArgumentParser(
        prog="osint-eml",
        description="Safely inspect .eml Received hop chain and SPF/DKIM/DMARC alignment offline.",
    )
    p.add_argument("eml_path", help="Path to saved RFC 5322 .eml file")
    p.add_argument("-o", "--output", help="Optional output JSON file")
    p.add_argument("--log-level", default="WARNING", choices=["DEBUG", "INFO", "WARNING", "ERROR"])
    return p


def main(argv: Sequence[str] | None = None) -> int:
    """CLI entry point for osint-eml."""
    parser = build_parser()
    args = parser.parse_args(list(argv) if argv is not None else None)
    logger = configure_logging(level=args.log_level, json_output=False)
    try:
        res = analyze_eml_file(Path(args.eml_path))
        out = json.dumps(res, indent=2)
        if args.output:
            Path(args.output).write_text(out, encoding="utf-8")
        else:
            print(out)
        return 0
    except (OSError, ValueError) as exc:
        logger.error("Email inspection failed: %s", exc)
        return 1


if __name__ == "__main__":
    sys.exit(main())
