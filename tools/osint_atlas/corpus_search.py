"""Searchable local intelligence corpus indexing & BM25 + TF-IDF explanation (`Local processing`).

Combines SQLite FTS5 persistent search with pure-Python TF-IDF cosine ranking explanations for
offline verification and Phase 7 retrieval parity.
MIT License - Copyright (c) 2026 OSINT-ATLAS Contributors.
"""

from __future__ import annotations

import argparse
import json
import math
import re
import sys
from collections import Counter
from collections.abc import Sequence
from pathlib import Path

from osint_atlas.intel_db import IntelligenceDatabase
from osint_atlas.logging_utils import configure_logging

TOKEN_RE = re.compile(r"[a-zA-Z0-9][a-zA-Z0-9._-]{1,}")


def tokenize_corpus_text(text: str) -> list[str]:
    """Extract normalized alphanumeric/indicator tokens consistently."""
    return [t.lower() for t in TOKEN_RE.findall(text)]


def rank_documents_tfidf(
    documents: list[dict[str, object]], query: str, *, top_k: int = 10
) -> list[dict[str, object]]:
    """Rank synthetic documents cleanly via pure-Python TF-IDF cosine similarity + rationale."""
    q_tokens = tokenize_corpus_text(query)
    if not q_tokens or not documents:
        return []

    doc_tokens = [tokenize_corpus_text(str(d.get("text", ""))) for d in documents]
    n_docs = len(documents)
    df: Counter[str] = Counter()
    for toks in doc_tokens:
        df.update(set(toks))

    idf = {term: math.log((n_docs + 1) / (df_val + 1)) + 1.0 for term, df_val in df.items()}
    scored: list[dict[str, object]] = []

    q_tf = Counter(q_tokens)
    for doc, toks in zip(documents, doc_tokens, strict=True):
        if not toks:
            continue
        tf = Counter(toks)
        score = 0.0
        matched_terms: list[str] = []
        for term, q_cnt in q_tf.items():
            if term in tf:
                w_d = (1.0 + math.log(tf[term])) * idf.get(term, 1.0)
                w_q = q_cnt * idf.get(term, 1.0)
                score += w_d * w_q
                matched_terms.append(term)
        if score > 0.0:
            norm = (
                math.sqrt(sum(((1.0 + math.log(c)) * idf.get(t, 1.0)) ** 2 for t, c in tf.items()))
                or 1.0
            )
            scored.append(
                {
                    "doc_id": str(doc.get("id", "")),
                    "score": round(score / norm, 4),
                    "matched_terms": sorted(set(matched_terms)),
                    "source_id": str(doc.get("source_id", "unknown")),
                }
            )

    scored.sort(key=lambda r: (-float(str(r["score"])), str(r["doc_id"])))
    return scored[:top_k]


def build_parser() -> argparse.ArgumentParser:
    """Create CLI parser for osint-corpus."""
    p = argparse.ArgumentParser(
        prog="osint-corpus",
        description="Search offline JSON corpus (TF-IDF) or SQLite FTS5 intelligence DB.",
    )
    p.add_argument("query", help="Search query string")
    p.add_argument("--db", default=None, help="Path to SQLite FTS5 intelligence DB")
    p.add_argument("--corpus-json", default=None, help="Path to JSON list of {'id','text'} docs")
    return p


def main(argv: Sequence[str] | None = None) -> int:
    """CLI entry point for osint-corpus."""
    parser = build_parser()
    args = parser.parse_args(list(argv) if argv is not None else None)
    logger = configure_logging(level="WARNING", json_output=False)
    try:
        results: dict[str, object] = {"query": args.query}
        if args.db:
            db = IntelligenceDatabase(Path(args.db))
            results["fts5_hits"] = db.search_fts(args.query)
        if args.corpus_json:
            docs = json.loads(Path(args.corpus_json).read_text(encoding="utf-8"))
            rows = docs if isinstance(docs, list) else docs.get("documents", [])
            results["tfidf_hits"] = rank_documents_tfidf(rows, args.query)
        print(json.dumps(results, indent=2))
        return 0
    except (OSError, ValueError, json.JSONDecodeError) as exc:
        logger.error("Corpus search failed: %s", exc)
        return 1


if __name__ == "__main__":
    sys.exit(main())
