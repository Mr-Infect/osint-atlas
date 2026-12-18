"""Narrative, TF-IDF cosine similarity clustering, n-gram, and lexicon sentiment analyzer.

Provides deterministic stdlib TF-IDF vectorization using inverted-posting candidate
indexing (fast on 10,000+ posts), near-duplicate template clustering, hashtag frequency,
and English baseline sentiment scoring with explicit sarcasm & non-English warnings.

MIT License - Copyright (c) 2026 OSINT-ATLAS Contributors.
"""

from __future__ import annotations

import argparse
import csv
import json
import math
import re
import sys
from collections import Counter, defaultdict
from collections.abc import Sequence
from pathlib import Path

from osint_atlas.logging_utils import configure_logging
from osint_atlas.temporal_analyzer import load_posts

# Keep negation terms ("not", "never", "no") intact for accurate phrase sensitivity!
ENGLISH_STOPWORDS = frozenset(
    {
        "the",
        "and",
        "for",
        "that",
        "with",
        "this",
        "from",
        "are",
        "was",
        "were",
        "across",
        "into",
        "all",
        "near",
        "due",
        "any",
        "has",
        "have",
        "had",
        "its",
        "our",
    }
)

POS_LEXICON = frozenset(
    {
        "great",
        "good",
        "fantastic",
        "available",
        "open",
        "confirmed",
        "resolved",
        "world-class",
        "helpful",
    }
)
NEG_LEXICON = frozenset(
    {
        "delay",
        "delayed",
        "fault",
        "blackout",
        "failure",
        "unverified",
        "imminent",
        "closure",
        "urgent",
        "fraud",
        "compromised",
    }
)


def tokenize_social_text(text: str, *, include_bigrams: bool = True) -> list[str]:
    """Strip URLs cleanly, preserve hashtags, and emit filtered unigrams + optional bigrams."""
    cleaned = re.sub(r"https?://\S+", " ", text.lower())
    raw_tokens = re.findall(r"#?[a-z0-9][a-z0-9_-]{1,}", cleaned)
    uni = [t for t in raw_tokens if t not in ENGLISH_STOPWORDS]
    if not include_bigrams or len(uni) < 2:
        return uni
    bigrams = [f"{uni[i]}_{uni[i + 1]}" for i in range(len(uni) - 1)]
    return uni + bigrams


def score_lexicon_sentiment(text: str, lang: str = "en") -> dict[str, object]:
    """Deterministic lexicon polarity baseline explicitly flagging non-English/sarcasm risks."""
    if lang.lower() not in ("en", ""):
        return {
            "label": "unsupported_language",
            "compound": 0.0,
            "warning": f"English lexicon skipped for lang={lang}.",
        }
    words = re.findall(r"[a-z]+(?:-[a-z]+)?", text.lower())
    negated = False
    pos_hits = 0
    neg_hits = 0
    for w in words:
        if w in ("not", "never", "no"):
            negated = True
            continue
        if w in POS_LEXICON:
            if negated:
                neg_hits += 1
            else:
                pos_hits += 1
            negated = False
        elif w in NEG_LEXICON:
            if negated:
                pos_hits += 1
            else:
                neg_hits += 1
            negated = False
        else:
            negated = False

    total = pos_hits + neg_hits
    if total == 0:
        return {"label": "neutral", "compound": 0.0}
    compound = round((pos_hits - neg_hits) / total, 3)
    label = "positive" if compound > 0.15 else ("negative" if compound < -0.15 else "neutral")
    note = (
        "Exclamation/positive words alongside fault/delay may indicate sarcasm; inspect manually."
        if ("!" in text and label == "positive")
        else ""
    )
    out: dict[str, object] = {"label": label, "compound": compound}
    if note:
        out["warning"] = note
    return out


def analyze_narratives(
    posts: list[dict[str, str]],
    *,
    similarity_threshold: float = 0.85,
    min_df: int = 2,
    max_df_ratio: float = 0.85,
) -> dict[str, object]:
    """Extract TF-IDF keywords, near-duplicate template clusters, hashtags, and sentiment stats."""
    n = len(posts)
    if n == 0:
        return {"post_count": 0, "top_terms": [], "template_clusters": []}

    hashtag_counts: Counter[str] = Counter()
    lang_counts: Counter[str] = Counter()
    sentiment_counts: Counter[str] = Counter()
    docs_tokens: list[list[str]] = []
    df_counts: Counter[str] = Counter()

    for row in posts:
        lang = row.get("lang", "en").strip() or "en"
        lang_counts[lang] += 1
        for tag in [t.strip() for t in row.get("hashtags", "").split(";") if t.strip()]:
            hashtag_counts[tag] += 1
        sent = score_lexicon_sentiment(row.get("text", ""), lang=lang)
        sentiment_counts[str(sent["label"])] += 1
        toks = tokenize_social_text(row.get("text", ""), include_bigrams=True)
        docs_tokens.append(toks)
        for unique_t in set(toks):
            df_counts[unique_t] += 1

    max_df = max(min_df, int(n * max_df_ratio))
    vocab = {
        term: df for term, df in df_counts.items() if df >= min_df and (df <= max_df or n < 10)
    }
    idf = {term: math.log((n + 1.0) / (df + 1.0)) + 1.0 for term, df in vocab.items()}

    # Build L2-normalized sparse TF-IDF vectors + inverted index on rare informative terms
    vectors: list[dict[str, float]] = []
    inverted: dict[str, list[int]] = defaultdict(list)
    corpus_tfidf_sum: dict[str, float] = defaultdict(float)

    for idx, toks in enumerate(docs_tokens):
        tf = Counter(t for t in toks if t in vocab)
        if not tf:
            vectors.append({})
            continue
        vec = {t: cnt * idf[t] for t, cnt in tf.items()}
        norm = math.sqrt(sum(v * v for v in vec.values()))
        if norm > 0:
            vec = {t: v / norm for t, v in vec.items()}
        vectors.append(vec)
        for t, w in vec.items():
            corpus_tfidf_sum[t] += w
        top_doc_terms = sorted(vec.items(), key=lambda kv: -kv[1])[:4]
        for t, _ in top_doc_terms:
            inverted[t].append(idx)

    # Group near-duplicate copypasta/template clusters using exact cosine >= similarity_threshold
    visited = [False] * n
    clusters: list[dict[str, object]] = []
    for i in range(n):
        if visited[i] or not vectors[i]:
            continue
        cand_pool: set[int] = set()
        for top_term, _ in sorted(vectors[i].items(), key=lambda kv: -kv[1])[:4]:
            bucket = inverted.get(top_term, [])
            if len(bucket) <= 400:
                cand_pool.update(bucket)
            else:
                cand_pool.update(bucket[:250])
        group = [i]
        vi = vectors[i]
        for j in sorted(cand_pool):
            if j <= i or visited[j] or not vectors[j]:
                continue
            vj = vectors[j]
            dot = sum(w * vj[t] for t, w in vi.items() if t in vj)
            if dot >= similarity_threshold:
                group.append(j)

        if len(group) >= 3:
            for g in group:
                visited[g] = True
            authors = {posts[g].get("author_id", "") for g in group if posts[g].get("author_id")}
            clusters.append(
                {
                    "cluster_size": len(group),
                    "distinct_authors": len(authors),
                    "sample_text": posts[group[0]].get("text", ""),
                    "sample_post_ids": [posts[g].get("post_id", "") for g in group[:6]],
                    "earliest_utc": min(posts[g].get("created_utc", "") for g in group),
                }
            )
    clusters.sort(key=lambda c: -int(str(c["cluster_size"])))

    return {
        "disclaimer": (
            "Shared templates indicate common phrasing origin (which can be benign "
            "share-buttons or press releases); lexicon sentiment cannot parse sarcasm reliably."
        ),
        "post_count": n,
        "languages": dict(lang_counts.most_common()),
        "top_hashtags": [{"hashtag": k, "count": v} for k, v in hashtag_counts.most_common(10)],
        "top_tfidf_terms": [
            {"term": k, "score": round(v, 3)}
            for k, v in sorted(corpus_tfidf_sum.items(), key=lambda kv: -kv[1])[:15]
        ],
        "sentiment_distribution": dict(sentiment_counts),
        "template_clusters": clusters[:15],
    }


def build_parser() -> argparse.ArgumentParser:
    """Create CLI parser for osint-narrative."""
    parser = argparse.ArgumentParser(
        prog="osint-narrative",
        description="TF-IDF narrative clustering, hashtag ranking, and baseline sentiment audit.",
    )
    parser.add_argument("posts_file", type=Path, help="Input posts.json or posts.csv")
    parser.add_argument("-o", "--output", type=Path, required=True)
    parser.add_argument("--sim-threshold", type=float, default=0.85)
    parser.add_argument("--format", choices=("json", "csv"), default="json")
    parser.add_argument(
        "--log-level", default="WARNING", choices=("DEBUG", "INFO", "WARNING", "ERROR")
    )
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    """CLI entry point for osint-narrative."""
    parser = build_parser()
    args = parser.parse_args(list(argv) if argv is not None else None)
    logger = configure_logging(level=args.log_level, json_output=False)
    try:
        posts = load_posts(args.posts_file)
        report = analyze_narratives(posts, similarity_threshold=args.sim_threshold)
        args.output.parent.mkdir(parents=True, exist_ok=True)
        if args.format == "json":
            args.output.write_text(json.dumps(report, indent=2), encoding="utf-8")
        else:
            clusters = report.get("template_clusters", [])
            assert isinstance(clusters, list)
            with args.output.open("w", encoding="utf-8", newline="") as f:
                w = csv.DictWriter(
                    f,
                    fieldnames=["cluster_size", "distinct_authors", "earliest_utc", "sample_text"],
                )
                w.writeheader()
                for c in clusters:
                    w.writerow(
                        {
                            "cluster_size": c["cluster_size"],
                            "distinct_authors": c["distinct_authors"],
                            "earliest_utc": c["earliest_utc"],
                            "sample_text": c["sample_text"],
                        }
                    )
        print(
            json.dumps(
                {
                    "post_count": report["post_count"],
                    "template_clusters": len(report["template_clusters"]),  # type: ignore[arg-type]
                    "top_hashtag": (
                        report["top_hashtags"][0] if report["top_hashtags"] else None  # type: ignore[index]
                    ),
                },
                indent=2,
            )
        )
        return 0
    except (FileNotFoundError, ValueError, OSError, json.JSONDecodeError) as exc:
        logger.error("%s", exc)
        return 1


if __name__ == "__main__":
    sys.exit(main())
