"""Unit and integration tests for Module 06 Python utilities."""

from __future__ import annotations

import json
import sqlite3
from pathlib import Path

from osint_atlas.narrative_analyzer import (
    analyze_narratives,
    score_lexicon_sentiment,
    tokenize_social_text,
)
from osint_atlas.narrative_analyzer import main as narrative_main
from osint_atlas.social_dataset_gen import generate_social_dataset
from osint_atlas.social_dataset_gen import main as soc_gen_main
from osint_atlas.social_graph_analyzer import analyze_social_graph, export_graphml
from osint_atlas.social_graph_analyzer import main as graph_main
from osint_atlas.temporal_analyzer import analyze_temporal_activity
from osint_atlas.temporal_analyzer import main as temporal_main


def test_social_graph_exact_manual_metrics() -> None:
    # Manual worked 4-node directed graph from Lesson 06-04: (A,B), (A,C), (B,C), (D,C)
    nodes = ["A", "B", "C", "D"]
    edges = [
        ("A", "B", "repost"),
        ("A", "C", "repost"),
        ("B", "C", "repost"),
        ("D", "C", "repost"),
    ]
    res = analyze_social_graph(nodes, edges, directed=True)
    assert res["density"] == round(4 / 12, 6)
    node_map = res["nodes"]
    assert isinstance(node_map, dict)
    assert node_map["A"]["out_degree"] == 2
    assert node_map["C"]["in_degree"] == 3


def test_narrative_tokens_and_sentiment_caveats() -> None:
    toks = tokenize_social_text("Train not delayed https://example.org/x #TransitUpdate")
    assert "not" in toks
    assert "#transitupdate" in toks
    assert "https" not in toks

    neg = score_lexicon_sentiment("The bridge is not open today", lang="en")
    assert neg["label"] == "negative"
    es = score_lexicon_sentiment("Demora grave", lang="es")
    assert es["label"] == "unsupported_language"


def test_social_dataset_and_clis_end_to_end(tmp_path: Path) -> None:
    ds1 = tmp_path / "soc1"
    ds2 = tmp_path / "soc2"
    assert soc_gen_main(["-o", str(ds1), "--accounts", "40", "--posts", "200", "--seed", "77"]) == 0
    generate_social_dataset(ds2, accounts_count=40, posts_count=200, seed=77)
    assert (ds1 / "posts.csv").read_text(encoding="utf-8") == (ds2 / "posts.csv").read_text(
        encoding="utf-8"
    )

    with sqlite3.connect(ds1 / "social.sqlite") as conn:
        assert conn.execute("SELECT COUNT(*) FROM posts").fetchone()[0] == 200

    g_out = tmp_path / "g.json"
    gml_out = tmp_path / "g.graphml"
    svg_out = tmp_path / "g.svg"
    assert (
        graph_main(
            [
                str(ds1 / "edges.json"),
                "-o",
                str(g_out),
                "--graphml",
                str(gml_out),
                "--svg",
                str(svg_out),
            ]
        )
        == 0
    )
    assert "graphml" in gml_out.read_text(encoding="utf-8")

    t_out = tmp_path / "t.json"
    t_svg = tmp_path / "t.svg"
    assert (
        temporal_main(
            [
                str(ds1 / "posts.json"),
                "--bin-minutes",
                "15",
                "-o",
                str(t_out),
                "--svg",
                str(t_svg),
            ]
        )
        == 0
    )
    assert json.loads(t_out.read_text(encoding="utf-8"))["post_count"] == 200

    n_out = tmp_path / "n.json"
    assert narrative_main([str(ds1 / "posts.json"), "-o", str(n_out)]) == 0
    assert json.loads(n_out.read_text(encoding="utf-8"))["post_count"] == 200

    # Verify library API parity
    assert export_graphml is not None
    assert analyze_temporal_activity is not None
    assert analyze_narratives is not None
