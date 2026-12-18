"""Automated verification script for LAB-06-03."""

from __future__ import annotations

import json
from pathlib import Path

from osint_atlas.narrative_analyzer import analyze_narratives, score_lexicon_sentiment
from osint_atlas.temporal_analyzer import load_posts

LAB_DIR = Path(__file__).resolve().parent.parent
REPO_ROOT = LAB_DIR.parents[2]
WORK_DIR = REPO_ROOT / "lab-work" / "lab-06-03"


def main() -> int:
    posts_path = WORK_DIR / "posts.json"
    assert posts_path.is_file(), "Run setup_lab.py first."

    posts = load_posts(posts_path)
    rep = analyze_narratives(posts, similarity_threshold=0.85)
    clusters = rep.get("template_clusters", [])
    assert isinstance(clusters, list) and len(clusters) >= 5
    langs = rep.get("languages", {})
    assert isinstance(langs, dict) and "es" in langs and "fr" in langs
    sent = rep.get("sentiment_distribution", {})
    assert isinstance(sent, dict) and sent.get("unsupported_language", 0) >= 2

    # Verify explicit sarcasm & negation edge cases
    es_check = score_lexicon_sentiment("Servicio con demora", lang="es")
    assert es_check["label"] == "unsupported_language"
    neg_check = score_lexicon_sentiment("The audit is not great today", lang="en")
    assert neg_check["label"] == "negative"

    (WORK_DIR / "narratives.json").write_text(json.dumps(rep, indent=2), encoding="utf-8")
    print("[PASS] LAB-06-03 checks succeeded.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
