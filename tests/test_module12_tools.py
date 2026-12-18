"""Unit and integration tests for Module 12 Advanced Analytical Python utilities."""

from __future__ import annotations

import json
from pathlib import Path

import pytest

from osint_atlas.ach_engine import evaluate_ach_matrix, render_ach_markdown
from osint_atlas.bayesian_analyzer import bayes_update, evaluate_classification
from osint_atlas.intel_graph import analyze_intelligence_graph, export_intel_graphml
from osint_atlas.source_eval import evaluate_sources, render_worksheet_markdown
from osint_atlas.timeline_reconstructor import (
    export_timeline_html,
    normalize_to_utc,
    reconstruct_timeline,
)


def test_source_eval_circular_and_edge_cases(tmp_path: Path) -> None:
    items: list[dict[str, object]] = [
        {
            "item_id": "S1",
            "source_id": "mirror1",
            "root_origin_id": "paste_root",
            "reliability": "D",
            "credibility": "4",
        },
        {
            "item_id": "S2",
            "source_id": "mirror2",
            "root_origin_id": "paste_root",
            "reliability": "E",
            "credibility": "4",
        },
        {
            "item_id": "S3",
            "source_id": "trusted_csirt",
            "root_origin_id": "trusted_csirt",
            "reliability": "A",
            "credibility": "5",
        },
    ]
    res = evaluate_sources(items)
    assert res["independent_root_count"] == 2
    assert "paste_root" in res["circular_reporting_clusters"]  # type: ignore[operator]
    md = render_worksheet_markdown(res)
    assert "**A5**" in md
    assert "NOT numerical probabilities" in md


def test_ach_matrix_dependency_discount_and_sensitivity() -> None:
    case: dict[str, object] = {
        "question": "Attribution test",
        "hypotheses": [{"id": "H1", "title": "Recycled"}, {"id": "H2", "title": "Novel"}],
        "evidence": [
            {
                "id": "E1",
                "description": "Legacy hash",
                "reliability": "high",
                "ratings": {"H1": "CC", "H2": "II"},
            },
            {
                "id": "E2",
                "description": "Duplicate mirror",
                "reliability": "high",
                "dependency_group": "g1",
                "ratings": {"H1": "CC", "H2": "II"},
            },
            {
                "id": "E3",
                "description": "Duplicate mirror 2",
                "reliability": "high",
                "dependency_group": "g1",
                "ratings": {"H1": "CC", "H2": "II"},
            },
        ],
    }
    res = evaluate_ach_matrix(case)
    assert res["least_disproven_hypothesis"] == "H1"
    md = render_ach_markdown(res)
    assert "NOT mathematical posterior probabilities" in md


def test_bayesian_base_rate_confusion_and_brier() -> None:
    upd = bayes_update(prior=0.01, sensitivity=0.98, false_positive_rate=0.02)
    assert float(str(upd["posterior_probability"])) == pytest.approx(0.331081, abs=1e-3)
    cls = evaluate_classification([1, 1, 0, 0], [1, 0, 0, 0], forecast_probs=[0.9, 0.8, 0.1, 0.1])
    assert cls["precision"] == 0.5
    assert cls["recall_sensitivity"] == 1.0
    assert float(str(cls["brier_score"])) < 0.25


def test_intel_graph_enforces_provenance_and_centrality(tmp_path: Path) -> None:
    with pytest.raises(ValueError, match="missing mandatory 'evidence_ref'"):
        analyze_intelligence_graph([{"id": "A"}], [{"source": "A", "target": "B"}])

    res = analyze_intelligence_graph(
        [{"id": "A"}, {"id": "HUB"}, {"id": "B"}],
        [
            {"source": "A", "target": "HUB", "evidence_ref": "EV-1"},
            {"source": "HUB", "target": "B", "evidence_ref": "EV-1"},
        ],
    )
    metrics = json.loads(json.dumps(res["node_metrics"]))
    assert metrics["HUB"]["betweenness"] > 0.0
    export_intel_graphml(res, tmp_path / "kg.graphml")
    assert (tmp_path / "kg.graphml").is_file()


def test_timeline_reconstructor_utc_escaping_and_contradiction(tmp_path: Path) -> None:
    assert normalize_to_utc("Thu, 01 Dec 2026 09:00:00 -0500") == "2026-12-01T14:00:00Z"
    tl = reconstruct_timeline(
        [
            {
                "event_id": "E1",
                "timestamp": "2026-12-01T15:00:00Z",
                "title": "<script>alert(1)</script>",
                "precedes_event_id": "E2",
            },
            {
                "event_id": "E2",
                "timestamp": "Thu, 01 Dec 2026 09:00:00 -0500",
                "title": "Earlier event",
            },
        ]
    )
    assert len(tl["contradictions_detected"]) == 1  # type: ignore[arg-type]
    html_out = tmp_path / "tl.html"
    export_timeline_html(tl, html_out)
    body = html_out.read_text(encoding="utf-8")
    assert "<script>alert(1)</script>" not in body
    assert "&lt;script&gt;alert(1)&lt;/script&gt;" in body
