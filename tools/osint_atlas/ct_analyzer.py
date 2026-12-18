"""Certificate Transparency (CT) log analyzer & RFC 6962 Merkle proof helper (`Local processing`).

MIT License - Copyright (c) 2026 OSINT-ATLAS Contributors.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import sys
from collections import Counter
from collections.abc import Sequence
from pathlib import Path

from osint_atlas.logging_utils import configure_logging


def ct_merkle_leaf_hash(entry_bytes: bytes) -> str:
    """Compute RFC 6962 Section 2.1 MerkleTreeHash leaf digest (`SHA-256(0x00 || entry)`)."""
    return hashlib.sha256(b"\x00" + entry_bytes).hexdigest()


def ct_merkle_root(leaves: list[bytes]) -> str:
    """Compute RFC 6962 binary Merkle Tree Root hex digest from raw leaf byte strings."""
    if not leaves:
        return hashlib.sha256(b"").hexdigest()
    nodes = [hashlib.sha256(b"\x00" + leaf).digest() for leaf in leaves]
    while len(nodes) > 1:
        nxt: list[bytes] = []
        for i in range(0, len(nodes), 2):
            if i + 1 < len(nodes):
                nxt.append(hashlib.sha256(b"\x01" + nodes[i] + nodes[i + 1]).digest())
            else:
                nxt.append(nodes[i])
        nodes = nxt
    return nodes[0].hex()


def analyze_ct_entries(
    entries: list[dict[str, object]],
    *,
    san_warn_threshold: int = 5,
    target_apex: str | None = None,
) -> dict[str, object]:
    """Deduplicate precert/leaf CT entries, collect subdomains, and flag multi-tenant CDN SANs."""
    seen_serials: set[tuple[str, str]] = set()
    unique_certs: list[dict[str, object]] = []
    subdomains: set[str] = set()
    multi_tenant_certs: list[dict[str, object]] = []
    issuer_counts: Counter[str] = Counter()

    for row in entries:
        issuer = str(row.get("issuer_name") or row.get("issuer") or "unknown")
        serial = str(row.get("serial_number") or row.get("serial") or "")
        key = (issuer, serial)
        if serial and key in seen_serials:
            continue
        if serial:
            seen_serials.add(key)

        raw_sans = row.get("san_domains") or row.get("name_value") or []
        if isinstance(raw_sans, str):
            sans = [s.strip().lower() for s in raw_sans.splitlines() if s.strip()]
        elif isinstance(raw_sans, list):
            sans = [str(s).strip().lower() for s in raw_sans if str(s).strip()]
        else:
            sans = []

        issuer_counts[issuer] += 1
        apexes = {".".join(s.lstrip("*.").split(".")[-2:]) for s in sans if "." in s}
        is_multi_tenant = len(apexes) >= san_warn_threshold or len(sans) >= (san_warn_threshold * 2)

        if is_multi_tenant:
            multi_tenant_certs.append(
                {
                    "serial": serial,
                    "issuer": issuer,
                    "distinct_apex_count": len(apexes),
                    "san_count": len(sans),
                    "warning": "Multi-tenant SAN certificate: DO NOT link unrelated apex domains.",
                }
            )
        for s in sans:
            if target_apex is None or s.endswith(target_apex.lower()):
                subdomains.add(s)

        unique_certs.append(
            {
                "serial": serial,
                "issuer": issuer,
                "not_before": row.get("not_before"),
                "not_after": row.get("not_after"),
                "san_count": len(sans),
                "multi_tenant": is_multi_tenant,
            }
        )

    return {
        "raw_entries": len(entries),
        "deduplicated_certificates": len(unique_certs),
        "issuer_distribution": dict(issuer_counts),
        "discovered_hostnames": sorted(subdomains),
        "multi_tenant_warnings": multi_tenant_certs,
        "certificates": unique_certs,
    }


def build_parser() -> argparse.ArgumentParser:
    """Create CLI parser for osint-ct."""
    p = argparse.ArgumentParser(
        prog="osint-ct",
        description="Analyze CT JSON logs offline with multi-tenant SAN guardrails.",
    )
    p.add_argument("input", help="Path to CT log JSON fixture")
    p.add_argument("--san-warn-threshold", type=int, default=5)
    p.add_argument("--target-apex", default=None, help="Filter discovered hostnames to apex suffix")
    p.add_argument("-o", "--output", help="Write summary JSON to file")
    p.add_argument("--log-level", default="WARNING", choices=["DEBUG", "INFO", "WARNING", "ERROR"])
    return p


def main(argv: Sequence[str] | None = None) -> int:
    """CLI entry point for osint-ct."""
    parser = build_parser()
    args = parser.parse_args(list(argv) if argv is not None else None)
    logger = configure_logging(level=args.log_level, json_output=False)
    try:
        raw = json.loads(Path(args.input).read_text(encoding="utf-8"))
        entries = raw.get("entries", raw) if isinstance(raw, dict) else raw
        if not isinstance(entries, list):
            raise ValueError("CT input JSON must be a list or dict with 'entries' list.")
        res = analyze_ct_entries(
            entries,
            san_warn_threshold=args.san_warn_threshold,
            target_apex=args.target_apex,
        )
        out = json.dumps(res, indent=2)
        if args.output:
            Path(args.output).write_text(out, encoding="utf-8")
        else:
            print(out)
        return 0
    except (OSError, ValueError) as exc:
        logger.error("CT analysis failed: %s", exc)
        return 1


if __name__ == "__main__":
    sys.exit(main())
