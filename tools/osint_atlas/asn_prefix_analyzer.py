"""IPv4/IPv6 CIDR calculator, BGP/RPKI ROV analyzer, and inventory auditor (`Local processing`).

MIT License - Copyright (c) 2026 OSINT-ATLAS Contributors.
"""

from __future__ import annotations

import argparse
import ipaddress
import json
import sys
from collections.abc import Sequence
from pathlib import Path

from osint_atlas.logging_utils import configure_logging

DOC_NETS = [
    (ipaddress.ip_network("192.0.2.0/24"), "TEST-NET-1 Documentation (RFC 5737)"),
    (ipaddress.ip_network("198.51.100.0/24"), "TEST-NET-2 Documentation (RFC 5737)"),
    (ipaddress.ip_network("203.0.113.0/24"), "TEST-NET-3 Documentation (RFC 5737)"),
    (ipaddress.ip_network("2001:db8::/32"), "IPv6 Documentation (RFC 3849)"),
    (ipaddress.ip_network("100.64.0.0/10"), "Carrier-Grade NAT Shared Space (RFC 6598)"),
]


def inspect_cidr(cidr_str: str) -> dict[str, object]:
    """Compute exact CIDR subnet metrics, IPv6 expansion, and RFC classification."""
    net = ipaddress.ip_network(cidr_str, strict=False)
    classification = "Public Routable"
    for ref_net, label in DOC_NETS:
        if net.version == ref_net.version and (net.subnet_of(ref_net) or net == ref_net):  # type: ignore[arg-type]
            classification = label
            break
    else:
        if net.is_private:
            classification = "Private / Non-Public (RFC 1918 / RFC 4193)"

    out: dict[str, object] = {
        "input": cidr_str,
        "version": net.version,
        "network_cidr": str(net),
        "network_address": str(net.network_address),
        "netmask": str(net.netmask),
        "total_addresses": net.num_addresses,
        "classification": classification,
    }
    if isinstance(net, ipaddress.IPv4Network):
        usable = net.num_addresses - 2 if net.prefixlen <= 30 else net.num_addresses
        first = str(net.network_address + 1) if net.prefixlen <= 30 else str(net.network_address)
        last = str(net.broadcast_address - 1) if net.prefixlen <= 30 else str(net.broadcast_address)
        out["broadcast_address"] = str(net.broadcast_address)
        out["usable_hosts"] = usable
        out["first_usable"] = first
        out["last_usable"] = last
    else:
        out["expanded_network"] = net.network_address.exploded
        out["compressed_cidr"] = net.compressed
    return out


def validate_bgp_against_roas(
    routes: list[dict[str, object]],
    roas: list[dict[str, object]] | None = None,
) -> dict[str, object]:
    """Evaluate BGP prefix origin announcements, AS_PATH prepending, and RPKI ROA states."""
    roas = roas or []
    parsed_roas: list[tuple[ipaddress.IPv4Network | ipaddress.IPv6Network, int, int]] = []
    for r in roas:
        net = ipaddress.ip_network(str(r["prefix"]), strict=False)
        asn_val = int(str(r["asn"]).upper().lstrip("AS"))
        max_len = int(str(r.get("max_length", net.prefixlen)))
        parsed_roas.append((net, asn_val, max_len))

    evaluated: list[dict[str, object]] = []
    for rt in routes:
        pnet = ipaddress.ip_network(str(rt["prefix"]), strict=False)
        raw_path = rt.get("as_path", [])
        as_path = (
            [int(str(a).upper().lstrip("AS")) for a in raw_path]
            if isinstance(raw_path, list)
            else []
        )
        origin_asn = as_path[-1] if as_path else None
        prepends = sum(1 for a in as_path if a == origin_asn) - 1 if origin_asn is not None else 0

        covering = [
            (rnet, rasn, rmax)
            for rnet, rasn, rmax in parsed_roas
            if pnet.version == rnet.version and (pnet == rnet or pnet.subnet_of(rnet))  # type: ignore[arg-type]
        ]
        if not covering:
            rov = "not_found"
        elif origin_asn is not None and any(
            rasn == origin_asn and pnet.prefixlen <= rmax for _, rasn, rmax in covering
        ):
            rov = "valid"
        elif origin_asn is not None and any(rasn == origin_asn for _, rasn, _ in covering):
            rov = "invalid_length"
        else:
            rov = "invalid_asn"

        evaluated.append(
            {
                "prefix": str(pnet),
                "as_path": as_path,
                "origin_asn": origin_asn,
                "origin_prepend_count": max(0, prepends),
                "rpki_rov_state": rov,
                "collector": rt.get("collector", "unspecified"),
            }
        )

    return {"route_count": len(evaluated), "routes": evaluated}


def audit_inventory_risk(inventory: list[dict[str, object]]) -> dict[str, object]:
    """Triage authorized org inventory for dangling CNAMEs, expiring TLS, and risky ports."""
    findings: list[dict[str, object]] = []
    risky_ports = {22, 23, 3389, 5432, 6379, 27017}

    for asset in inventory:
        host = str(asset.get("hostname", "unknown"))
        if asset.get("dangling_cname"):
            findings.append(
                {"hostname": host, "severity": "HIGH", "issue": "Dangling external CNAME candidate"}
            )
        ports = asset.get("open_ports", [])
        if isinstance(ports, list):
            hit = [int(str(p)) for p in ports if str(p).isdigit() and int(str(p)) in risky_ports]
            if hit:
                findings.append(
                    {
                        "hostname": host,
                        "severity": "HIGH",
                        "issue": f"Exposed management/DB ports: {hit}",
                    }
                )
        days_left = asset.get("cert_days_remaining")
        if isinstance(days_left, (int, float)) and days_left <= 14:
            findings.append(
                {
                    "hostname": host,
                    "severity": "MEDIUM",
                    "issue": f"TLS cert expires in {days_left}d",
                }
            )
        dmarc = str(asset.get("dmarc_policy", "")).lower()
        if dmarc in {"none", "missing"}:
            findings.append(
                {
                    "hostname": host,
                    "severity": "MEDIUM",
                    "issue": f"Permissive/absent DMARC ({dmarc})",
                }
            )

    return {"assets_reviewed": len(inventory), "finding_count": len(findings), "findings": findings}


def build_parser() -> argparse.ArgumentParser:
    """Create CLI parser for osint-asn."""
    p = argparse.ArgumentParser(
        prog="osint-asn",
        description="CIDR subnet math, BGP AS_PATH + RPKI ROA check, and inventory risk triage.",
    )
    sub = p.add_subparsers(dest="cmd", required=True)

    c = sub.add_parser("cidr", help="Compute IPv4/IPv6 CIDR metrics & RFC classification")
    c.add_argument("cidrs", nargs="+", help="One or more IPv4/IPv6 CIDR notations")

    b = sub.add_parser("bgp", help="Analyze BGP route JSON against optional RPKI ROA JSON")
    b.add_argument("routes_json", help="Path to BGP route list JSON")
    b.add_argument("--roa", default=None, help="Optional path to RPKI ROA JSON")

    inv = sub.add_parser(
        "inventory-audit", help="Audit authorized organization asset inventory JSON"
    )
    inv.add_argument("inventory_json", help="Path to authorized asset inventory JSON")

    return p


def main(argv: Sequence[str] | None = None) -> int:
    """CLI entry point for osint-asn."""
    parser = build_parser()
    args = parser.parse_args(list(argv) if argv is not None else None)
    logger = configure_logging(level="WARNING", json_output=False)
    try:
        if args.cmd == "cidr":
            out = [inspect_cidr(c) for c in args.cidrs]
            print(json.dumps({"results": out}, indent=2))
            return 0
        if args.cmd == "bgp":
            raw_rt = json.loads(Path(args.routes_json).read_text(encoding="utf-8"))
            routes = raw_rt.get("routes", raw_rt) if isinstance(raw_rt, dict) else raw_rt
            roas: list[dict[str, object]] = []
            if args.roa:
                raw_roa = json.loads(Path(args.roa).read_text(encoding="utf-8"))
                roas = raw_roa.get("roas", raw_roa) if isinstance(raw_roa, dict) else raw_roa
            print(json.dumps(validate_bgp_against_roas(routes, roas), indent=2))
            return 0
        raw_inv = json.loads(Path(args.inventory_json).read_text(encoding="utf-8"))
        items = raw_inv.get("assets", raw_inv) if isinstance(raw_inv, dict) else raw_inv
        print(json.dumps(audit_inventory_risk(items), indent=2))
        return 0
    except (OSError, ValueError, KeyError) as exc:
        logger.error("ASN/CIDR tool error: %s", exc)
        return 1


if __name__ == "__main__":
    sys.exit(main())
