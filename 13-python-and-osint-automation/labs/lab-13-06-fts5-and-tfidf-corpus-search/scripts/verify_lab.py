#!/usr/bin/env python3
"""Verification script for LAB-13-06: Searchable Intelligence Corpus with SQLite FTS5 & TF-IDF."""

from __future__ import annotations

import json
from pathlib import Path

LAB_ID = "LAB-13-06"
REPO_ROOT = Path(__file__).resolve().parents[4]
WORK_DIR = REPO_ROOT / "lab-work" / "lab-13-06-fts5-and-tfidf-corpus-search"


def main() -> int:
    doc = json.loads((WORK_DIR / "search_eval.json").read_text(encoding="utf-8"))
    assert len(doc["fts"]) == 1 and doc["fts"][0]["evidence_id"] == "EV-S1"
    assert len(doc["tfidf"]) == 1 and doc["tfidf"][0]["doc_id"] == "EV-S1"
    print(f"[{LAB_ID}] PASS: FTS5 BM25 & TF-IDF both ranked EV-S1 cleanly.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
