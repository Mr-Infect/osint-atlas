"""Automated verification script for LAB-03-05."""

from __future__ import annotations

import json
from pathlib import Path

from osint_atlas.search_query_builder import build_search_query

LAB_DIR = Path(__file__).resolve().parent.parent
REPO_ROOT = LAB_DIR.parents[2]
WORK_DIR = REPO_ROOT / "lab-work" / "lab-03-05"


def main() -> int:
    spec = json.loads((WORK_DIR / "query-de.json").read_text(encoding="utf-8"))
    built = build_search_query(**spec)
    assert "site:.de" in built.query and '"HRB 99412"' in built.query
    assert "(Handelsregister OR Bekanntmachung)" in built.query

    corpus = json.loads((WORK_DIR / "multilingual-corpus.json").read_text(encoding="utf-8"))
    rec_de = corpus["records"][0]
    rec_es = corpus["records"][1]
    assert "nicht" in rec_de["original_text"]
    assert rec_de["verified_facts"]["affiliated_with_northstar"] is False
    assert rec_de["verified_facts"]["share_capital_eur"] == 1250000.0
    assert rec_es["verified_facts"]["iso_registration_date"] == "2025-11-04"

    print("[PASS] LAB-03-05 checks succeeded.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
