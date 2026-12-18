#!/usr/bin/env python3
"""Setup script for LAB-13-06: Searchable Intelligence Corpus with SQLite FTS5 & TF-IDF."""

from __future__ import annotations

import json
from pathlib import Path

LAB_ID = "LAB-13-06"
REPO_ROOT = Path(__file__).resolve().parents[4]
WORK_DIR = REPO_ROOT / "lab-work" / "lab-13-06-fts5-and-tfidf-corpus-search"


def main() -> int:
    WORK_DIR.mkdir(parents=True, exist_ok=True)
    from osint_atlas.corpus_search import rank_documents_tfidf
    from osint_atlas.intel_db import IntelligenceDatabase
    db = IntelligenceDatabase(WORK_DIR / "corpus.sqlite")
    db.create_case("C-SEARCH", "Search Corpus", "Offline")
    db.register_source("S1", "Sample Feed", "fixture")
    db.add_evidence(evidence_id="EV-S1", case_id="C-SEARCH", source_id="S1", sha256="a"*64, byte_size=40, raw_excerpt="Observed malicious mirror c2-mirror.test referencing CVE-2026-10042")
    fts_hits = db.search_fts("c2-mirror.test", case_id="C-SEARCH")
    tf_hits = rank_documents_tfidf([{"id": "EV-S1", "text": "Observed malicious mirror c2-mirror.test"}, {"id": "EV-S2", "text": "Unrelated cafeteria menu"}], "c2-mirror.test")
    (WORK_DIR / "search_eval.json").write_text(json.dumps({"fts": fts_hits, "tfidf": tf_hits}, indent=2), encoding="utf-8")
    print(f"[{LAB_ID}] Indexed & queried FTS5 + TF-IDF at {WORK_DIR}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
