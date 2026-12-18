"""Unit and integration tests for all 8 Module 08 Python utilities."""

from __future__ import annotations

import json
from pathlib import Path

from osint_atlas.asn_prefix_analyzer import (
    audit_inventory_risk,
    inspect_cidr,
    validate_bgp_against_roas,
)
from osint_atlas.asn_prefix_analyzer import main as asn_main
from osint_atlas.ct_analyzer import analyze_ct_entries, ct_merkle_leaf_hash, ct_merkle_root
from osint_atlas.dns_analyzer import analyze_dns_records
from osint_atlas.email_forensics import analyze_eml_file
from osint_atlas.infra_graph import build_infra_graph, export_infra_graphml, export_infra_svg
from osint_atlas.infra_timeline import merge_infra_timeline
from osint_atlas.rdap_processor import analyze_rdap_bundle
from osint_atlas.x509_inspector import inspect_x509_pem

REPO_ROOT = Path(__file__).resolve().parent.parent
M08_DS = REPO_ROOT / "08-network-and-infrastructure-osint" / "datasets"


def test_cidr_and_bgp_rpki_rov_calculations() -> None:
    v4 = inspect_cidr("198.51.100.193/26")
    assert v4["network_address"] == "198.51.100.192"
    assert v4["broadcast_address"] == "198.51.100.255"
    assert v4["usable_hosts"] == 62
    assert "RFC 5737" in str(v4["classification"])

    v6 = inspect_cidr("2001:db8:a::1f/48")
    assert v6["expanded_network"] == "2001:0db8:000a:0000:0000:0000:0000:0000"
    assert "RFC 3849" in str(v6["classification"])

    assert asn_main(["cidr", "192.0.2.129/28"]) == 0

    routes = json.loads((M08_DS / "synthetic_infra" / "bgp_routes.json").read_text("utf-8"))[
        "routes"
    ]
    roas = json.loads((M08_DS / "synthetic_infra" / "rpki_roas.json").read_text("utf-8"))["roas"]
    res = validate_bgp_against_roas(routes, roas)
    rows = res["routes"]
    assert isinstance(rows, list)
    by_p = {r["prefix"]: r for r in rows}
    assert by_p["198.51.100.0/24"]["rpki_rov_state"] == "valid"
    assert by_p["198.51.100.0/25"]["rpki_rov_state"] == "invalid_length"
    assert by_p["198.51.100.128/25"]["rpki_rov_state"] == "invalid_asn"
    assert by_p["203.0.113.0/24"]["rpki_rov_state"] == "not_found"


def test_dns_rdap_x509_and_ct_merkle() -> None:
    dns_raw = json.loads((M08_DS / "synthetic_infra" / "dns_records.json").read_text("utf-8"))
    dns_res = analyze_dns_records(dns_raw["records"])
    assert "org.example" in str(dns_res["dnssec_signed_domains"])
    assert dns_res["external_cnames"]

    rdap_raw = json.loads((M08_DS / "synthetic_infra" / "rdap_records.json").read_text("utf-8"))
    rdap_res = analyze_rdap_bundle(rdap_raw)
    assert rdap_res["count"] == 2

    cert_res = inspect_x509_pem(
        M08_DS / "synthetic_certs" / "leaf_portal.pem",
        ca_bundle=M08_DS / "synthetic_certs" / "ca_chain.pem",
    )
    assert cert_res["ca_verify_ok"] is True
    assert not cert_res["warnings"]

    ct_raw = json.loads((M08_DS / "synthetic_infra" / "ct_logs.json").read_text("utf-8"))["entries"]
    ct_res = analyze_ct_entries(ct_raw, san_warn_threshold=5)
    assert ct_res["raw_entries"] == 3
    assert ct_res["deduplicated_certificates"] == 2
    assert len(ct_res["multi_tenant_warnings"]) == 1  # type: ignore[arg-type]

    leaf = ct_merkle_leaf_hash(b"cert-entry")
    assert len(leaf) == 64
    assert ct_merkle_root([b"a", b"b"]) != ct_merkle_root([b"a", b"c"])


def test_email_forensics_alignment_and_infra_graph(tmp_path: Path) -> None:
    bad = analyze_eml_file(M08_DS / "synthetic_emails" / "notice_impersonation.eml")
    auth_bad = bad["authentication_summary"]
    assert isinstance(auth_bad, dict)
    assert auth_bad["spf"] == "pass"
    assert auth_bad["computed_dmarc_alignment_pass"] is False

    good = analyze_eml_file(M08_DS / "synthetic_emails" / "legitimate_forwarded.eml")
    auth_good = good["authentication_summary"]
    assert isinstance(auth_good, dict)
    assert auth_good["computed_dmarc_alignment_pass"] is True

    assets = json.loads((M08_DS / "synthetic_infra" / "cloud_inventory.json").read_text("utf-8"))[
        "assets"
    ]
    audit = audit_inventory_risk(assets)
    assert audit["finding_count"] == 3

    g = build_infra_graph(assets)
    assert "203.0.113.50" in g["excluded_supernodes"]  # type: ignore[operator]
    assert ["cafe-bakery.test"] in g["conservative_domain_clusters"]  # type: ignore[operator]
    gml = tmp_path / "infra.graphml"
    svg = tmp_path / "infra.svg"
    export_infra_graphml(g, gml)
    export_infra_svg(g, svg)
    assert "<graphml" in gml.read_text("utf-8") and "<svg" in svg.read_text("utf-8")

    hist = json.loads((M08_DS / "synthetic_infra" / "historical_dns.json").read_text("utf-8"))[
        "history"
    ]
    tl = merge_infra_timeline(
        dns_history=hist,
        ct_entries=json.loads((M08_DS / "synthetic_infra" / "ct_logs.json").read_text("utf-8"))[
            "entries"
        ],
    )
    assert tl["event_count"] == 7
