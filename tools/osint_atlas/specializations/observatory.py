"""ATLAS Underground Intelligence Observatory — Synthetic DARKINT Analytical Platform.

Operates strictly over synthetic or approved public fixtures. Implements
5-class exposure claim taxonomy (unverified, corroborated_public, confirmed_org,
recycled_historical, fabricated), duplicate detection, source grading, and
synthetic transaction graph traversal integrated with Phase 6/7 components.

MIT License - Copyright (c) 2026 OSINT-ATLAS Contributors.
"""

from __future__ import annotations

import json
from collections import deque
from dataclasses import dataclass
from pathlib import Path
from typing import Any


@dataclass(frozen=True)
class ClaimClassificationResult:
    """Evidence-backed classification distinguishing 5 exposure claim states."""

    claim_id: str
    target_org: str
    classification: str
    confidence: str
    rationale: str


def classify_exposure_claim(claim: dict[str, Any]) -> ClaimClassificationResult:
    """Classify synthetic claim deterministically across the 5 exposure states."""
    cid = str(claim["claim_id"])
    org = str(claim.get("target_org", "Unknown Org"))
    if claim.get("fabricated_sample_contradiction"):
        return ClaimClassificationResult(
            cid,
            org,
            "fabricated",
            "high",
            "Contradicts verified organizational schema/records; sample consistency check failed.",
        )
    claimed = str(claim.get("claimed_date_utc", ""))
    first_seen = str(claim.get("archive_first_seen_utc", ""))
    if first_seen and claimed and first_seen < "2024-01-01":
        return ClaimClassificationResult(
            cid,
            org,
            "recycled_historical",
            "high",
            f"Archive first-seen ({first_seen}) indicates historical breach republication.",
        )
    if claim.get("has_org_advisory") and int(claim.get("independent_corroboration_count", 0)) >= 2:
        return ClaimClassificationResult(
            cid,
            org,
            "corroborated_public",
            "high",
            "Multiple independent public sources + advisory corroborate incident scope.",
        )
    if claim.get("has_org_advisory"):
        return ClaimClassificationResult(
            cid,
            org,
            "confirmed_org",
            "high",
            "Primary organizational disclosure confirmed incident parameters.",
        )
    return ClaimClassificationResult(
        cid,
        org,
        "unverified",
        "low",
        "Insufficient independent corroboration or primary confirmation; remains unverified claim.",
    )


class UndergroundObservatory:
    """Observatory analyzer bridging synthetic DARKINT datasets with graph/RAG checks."""

    def __init__(self, dataset_dir: Path | None = None) -> None:
        self.dataset_dir = dataset_dir

    def load_jsonl(self, filename: str, *, limit: int = 5000) -> list[dict[str, Any]]:
        if self.dataset_dir is None:
            return []
        fp = self.dataset_dir / filename
        if not fp.is_file():
            return []
        rows: list[dict[str, Any]] = []
        with fp.open("r", encoding="utf-8") as fh:
            for line in fh:
                if line.strip():
                    rows.append(json.loads(line))
                    if len(rows) >= limit:
                        break
        return rows

    def analyze_exposure_claims(self) -> dict[str, Any]:
        claims = self.load_jsonl("exposure_claims.jsonl")
        classified = [classify_exposure_claim(c) for c in claims]
        counts: dict[str, int] = {}
        for r in classified:
            counts[r.classification] = counts.get(r.classification, 0) + 1
        return {
            "total_claims": len(classified),
            "by_classification": counts,
            "samples": [r.__dict__ for r in classified[:15]],
        }

    def detect_duplicate_ads(self) -> dict[str, Any]:
        ads = self.load_jsonl("advertisements.jsonl")
        groups: dict[str, list[str]] = {}
        for a in ads:
            grp = str(a.get("repost_group", ""))
            if grp:
                groups.setdefault(grp, []).append(str(a["ad_id"]))
        dups = {g: ids for g, ids in groups.items() if len(ids) > 1}
        return {
            "total_ads": len(ads),
            "duplicate_clusters": len(dups),
            "top_clusters": dict(list(dups.items())[:5]),
        }

    def trace_transaction_hops(self, seed_address: str, *, max_hops: int = 2) -> dict[str, Any]:
        txs = self.load_jsonl("transactions.jsonl")
        adj: dict[str, list[dict[str, Any]]] = {}
        for t in txs:
            src = str(t["from_address"])
            adj.setdefault(src, []).append(t)

        visited = {seed_address}
        q: deque[tuple[str, int]] = deque([(seed_address, 0)])
        edges: list[dict[str, Any]] = []
        ambiguous_count = 0
        while q:
            addr, depth = q.popleft()
            if depth >= max_hops:
                continue
            for tx in adj.get(addr, []):
                dst = str(tx["to_address"])
                edges.append(tx)
                if tx.get("cluster_ambiguity_flag"):
                    ambiguous_count += 1
                if dst not in visited:
                    visited.add(dst)
                    q.append((dst, depth + 1))

        return {
            "seed_address": seed_address,
            "max_hops": max_hops,
            "reachable_addresses": len(visited),
            "traversed_edges": len(edges),
            "cluster_ambiguity_warnings": ambiguous_count,
            "attribution_note": (
                "Address hops demonstrate graph adjacency only, NOT wallet ownership identity."
            ),
        }
