"""Unit and integration tests for Module 09 corporate utilities."""

from __future__ import annotations

import json
from pathlib import Path

from osint_atlas.corp_dd_report import generate_due_diligence_report
from osint_atlas.corp_dd_report import main as dd_main
from osint_atlas.corp_ownership_graph import (
    analyze_ownership_graph,
    export_corp_graphml,
    export_corp_svg,
)
from osint_atlas.corp_record_normalizer import (
    normalize_corp_name,
    normalize_corporate_records,
    validate_lei,
)
from osint_atlas.financial_analyzer import analyze_financial_statements

M09_DS = (
    Path(__file__).resolve().parent.parent / "09-business-and-corporate-intelligence" / "datasets"
)


def test_corp_normalization_and_lei_checksum() -> None:
    assert normalize_corp_name("Meridian Freight Solutions Ltd.") == "meridian freight solutions"
    assert normalize_corp_name("Harbor Cloud Logistics, L.L.C.") == "harbor cloud logistics"
    assert validate_lei("5493001KJTIIGC8Y1R12")["valid"] is True
    assert validate_lei("5493001KJTIIGC8Y1R99")["valid"] is False

    rows = json.loads((M09_DS / "synthetic_corporates.json").read_text("utf-8"))["entities"]
    res = normalize_corporate_records(rows, agent_hub_threshold=3)
    assert "meridian freight solutions" in res["name_collision_groups"]  # type: ignore[operator]
    assert res["shared_registered_agent_hubs"]


def test_ubo_graph_cycles_and_ofac_aggregation(tmp_path: Path) -> None:
    edges = json.loads((M09_DS / "synthetic_ownership.json").read_text("utf-8"))["edges"]
    res = analyze_ownership_graph(edges, target="Target Operating Vendor", ubo_threshold_pct=25.0)
    ubos = {u["owner"]: u["effective_pct"] for u in res["confirmed_ubos"]}  # type: ignore[attr-defined]
    assert ubos["Elena Vance (Person A)"] == 40.0

    # Verify cycle guard & OFAC 50% aggregation rule
    cyc_edges = [
        {
            "owner": "Sanctioned A",
            "owner_type": "natural_person",
            "owner_sanctioned": True,
            "owned": "HoldCo",
            "share_pct": 60.0,
        },
        {"owner": "HoldCo", "owner_type": "company", "owned": "Target", "share_pct": 50.0},
        {
            "owner": "Sanctioned B",
            "owner_type": "natural_person",
            "owner_sanctioned": True,
            "owned": "Target",
            "share_pct": 25.0,
        },
        {"owner": "Target", "owner_type": "company", "owned": "HoldCo", "share_pct": 10.0},
    ]
    c_res = analyze_ownership_graph(cyc_edges, target="Target")
    assert c_res["cycle_warning"] is True
    assert c_res["aggregate_sanctioned_equity_pct"] == 55.0
    assert c_res["ofac_50pct_rule_triggered"] is True

    gml = tmp_path / "ubo.graphml"
    svg = tmp_path / "ubo.svg"
    export_corp_graphml(edges, gml)
    export_corp_svg(res, svg)
    assert "<graphml" in gml.read_text("utf-8") and "<svg" in svg.read_text("utf-8")


def test_financials_and_due_diligence_cli(tmp_path: Path) -> None:
    periods = json.loads((M09_DS / "synthetic_financials.json").read_text("utf-8"))["periods"]
    fin = analyze_financial_statements(periods)
    p26 = fin["periods"][1]  # type: ignore[index]
    assert p26["current_ratio"] == 0.9
    assert p26["quick_ratio"] == 0.6
    assert p26["ocf_to_net_income"] == -0.3

    out_dd = tmp_path / "dd.json"
    assert (
        dd_main(
            [
                "--entities",
                str(M09_DS / "synthetic_corporates.json"),
                "--ownership",
                str(M09_DS / "synthetic_ownership.json"),
                "--financials",
                str(M09_DS / "synthetic_financials.json"),
                "--sanctions",
                str(M09_DS / "synthetic_sanctions.json"),
                "--target",
                "Target Operating Vendor",
                "-o",
                str(out_dd),
            ]
        )
        == 0
    )
    dd = json.loads(out_dd.read_text("utf-8"))
    assert dd["overall_triage"] == "ELEVATED_REVIEW"
    assert dd["sanctions_adjudication"]["corroborated_hits"] == []
    assert len(dd["sanctions_adjudication"]["cleared_name_collisions"]) >= 1
    _ = generate_due_diligence_report
