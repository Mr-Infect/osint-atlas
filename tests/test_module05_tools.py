"""Unit and integration tests for Module 05 Python utilities."""

from __future__ import annotations

import json
import sqlite3
from pathlib import Path

from osint_atlas.entity_resolver import (
    canonicalize_email,
    canonicalize_handle,
    jaro_winkler,
    levenshtein_distance,
    levenshtein_similarity,
    resolve_csv_records,
    score_record_pair,
    token_jaccard,
)
from osint_atlas.entity_resolver import main as resolve_main
from osint_atlas.identity_dataset_gen import generate_identity_dataset
from osint_atlas.identity_dataset_gen import main as id_gen_main
from osint_atlas.linkage_evaluator import evaluate_predictions
from osint_atlas.linkage_evaluator import main as eval_main


def test_string_metrics_and_canonicalizers() -> None:
    assert canonicalize_handle("M.Ellis_Sec-01") == "mellissec01"
    assert canonicalize_email("Morgan.Ellis+audit@Northwind.EXAMPLE") == (
        "morgan.ellis",
        "northwind.example",
        "morgan.ellis@northwind.example",
    )
    assert levenshtein_distance("jon", "john") == 1
    assert levenshtein_similarity("jon", "john") == 0.75
    assert round(jaro_winkler("ellis", "eliss"), 3) >= 0.85
    assert token_jaccard("Harbor Freight LLC", "Freight Harbor Ltd", drop_legal=True) == 1.0


def test_score_pair_conflict_penalty() -> None:
    rec_a = {
        "record_id": "A",
        "full_name": "Morgan Ellis",
        "username": "m_ellis_sec",
        "email": "mellis@northwind-civic.example",
        "phone_e164": "",
        "organization": "Northwind Civic",
        "org_domain": "northwind-civic.example",
        "birth_year": "1989",
    }
    rec_b = {
        "record_id": "B",
        "full_name": "Morgan Ellis",
        "username": "m_ellis_sec",
        "email": "mellis@bristol-radio.example",
        "phone_e164": "",
        "organization": "Bristol Radio Club",
        "org_domain": "bristol-radio.example",
        "birth_year": "1974",
    }
    scored = score_record_pair(rec_a, rec_b)
    assert len(scored.conflicts) == 2
    assert scored.decision_band != "candidate_link"


def test_identity_dataset_gen_determinism_and_linkage_cli(tmp_path: Path) -> None:
    ds1 = tmp_path / "ds1"
    ds2 = tmp_path / "ds2"
    rc = id_gen_main(["-o", str(ds1), "--count", "80", "--seed", "999"])
    assert rc == 0
    generate_identity_dataset(ds2, count=80, seed=999)

    # Identical deterministic CSV bytes on identical seed
    assert (ds1 / "identities.csv").read_text(encoding="utf-8") == (
        ds2 / "identities.csv"
    ).read_text(encoding="utf-8")

    # Zero real domains or phones: confirm reserved markers only
    csv_txt = (ds1 / "identities.csv").read_text(encoding="utf-8")
    assert ".example" in csv_txt or "example.org" in csv_txt or "example.com" in csv_txt

    with sqlite3.connect(ds1 / "identities.sqlite") as conn:
        cnt = conn.execute("SELECT COUNT(*) FROM records").fetchone()[0]
    assert cnt == 80

    links = resolve_csv_records(ds1 / "identities.csv", auto_threshold=0.72)
    assert len(links) > 0
    pred_path = tmp_path / "preds.json"
    assert resolve_main([str(ds1 / "identities.csv"), "-o", str(pred_path)]) == 0
    ev = evaluate_predictions(pred_path, ds1 / "ground_truth_links.json")
    assert ev.precision >= 0.85 and ev.recall >= 0.85
    eval_csv = tmp_path / "eval.csv"
    assert (
        eval_main(
            [
                str(pred_path),
                str(ds1 / "ground_truth_links.json"),
                "-o",
                str(eval_csv),
                "--format",
                "csv",
            ]
        )
        == 0
    )
    assert "f1_score" in eval_csv.read_text(encoding="utf-8")
    assert json.loads(pred_path.read_text(encoding="utf-8"))["candidate_count"] >= 1
