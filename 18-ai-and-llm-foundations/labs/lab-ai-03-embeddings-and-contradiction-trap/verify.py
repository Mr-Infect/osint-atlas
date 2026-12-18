"""Offline verification script for LAB-AI-03."""
import sys

from osint_atlas.ai.embeddings import DeterministicHashEmbedder, rank_by_similarity


def main() -> int:
    embedder = DeterministicHashEmbedder(dimensions=128)
    query = "Nordhaven Logistics vessel ownership transfer March 2025"
    docs = [
        ("EV-AFFIRM", "Nordhaven Logistics confirmed vessel ownership transfer in March 2025."),
        ("EV-NEGATE", "Nordhaven Logistics denied vessel ownership transfer in March 2025."),
        ("EV-UNREL", "Boreal bakery published sourdough bread pricing for winter."),
    ]
    ranked = rank_by_similarity(query, docs, embedder)
    scores = {r.item_id: r.score for r in ranked}
    assert scores["EV-AFFIRM"] > 0.55 and scores["EV-NEGATE"] > 0.55
    assert scores["EV-UNREL"] < 0.20
    assert abs(scores["EV-AFFIRM"] - scores["EV-NEGATE"]) < 0.15
    print("LAB-AI-03 VERIFIED PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
