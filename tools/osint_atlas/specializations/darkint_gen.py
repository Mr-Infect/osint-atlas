"""Deterministic Synthetic DARKINT Dataset Generator (Small / Medium / Large).

Generates strictly fictional accounts, forum posts, advertisements, exposure
claims (new, corroborated, confirmed, recycled/historical, fabricated), and
synthetic ledger transactions with known ground truth and SHA-256 manifests.
Zero real personal data or stolen credentials. Uses RFC 2606 / documentation zones.

MIT License - Copyright (c) 2026 OSINT-ATLAS Contributors.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import random
import sys
from collections.abc import Sequence
from dataclasses import dataclass
from pathlib import Path
from typing import Any

SCALE_PROFILES: dict[str, dict[str, int]] = {
    "small": {"accounts": 100, "posts": 1000, "ads": 100, "claims": 50, "transactions": 500},
    "medium": {"accounts": 1000, "posts": 10000, "ads": 1000, "claims": 500, "transactions": 10000},
    "large": {
        "accounts": 5000,
        "posts": 100000,
        "ads": 10000,
        "claims": 2000,
        "transactions": 100000,
    },
}

FICTIONAL_ORGS = (
    "Meridian Freight Ltd",
    "Pelagic Charter Corp",
    "Nordhaven Port Authority",
    "Vanguard Baltic Group",
    "Kestrel Energy Logistics",
)
CLAIM_CATEGORIES = (
    "unverified",
    "corroborated_public",
    "confirmed_org",
    "recycled_historical",
    "fabricated",
)


@dataclass(frozen=True)
class DarkintDatasetSummary:
    """Metadata & SHA-256 manifest summary of one generated DARKINT profile."""

    dataset_id: str
    scale: str
    seed: int
    counts: dict[str, int]
    manifest_sha256: dict[str, str]
    output_dir: str


def generate_darkint_dataset(
    output_dir: Path,
    *,
    scale: str = "small",
    seed: int = 20261218,
) -> DarkintDatasetSummary:
    """Generate deterministic JSONL datasets + manifest for Small/Medium/Large profiles."""
    if scale not in SCALE_PROFILES:
        raise ValueError(f"Unknown scale '{scale}'; choose from {sorted(SCALE_PROFILES)}")
    counts = SCALE_PROFILES[scale]
    rng = random.Random(seed)
    output_dir.mkdir(parents=True, exist_ok=True)

    # 1. Accounts
    acc_path = output_dir / "accounts.jsonl"
    acc_ids: list[str] = []
    with acc_path.open("w", encoding="utf-8") as fh:
        for i in range(1, counts["accounts"] + 1):
            aid = f"SYN-ACT-{i:05d}"
            acc_ids.append(aid)
            rec = {
                "account_id": aid,
                "handle": f"vendor_{i:04d}.example.test",
                "role": "vendor" if i % 5 == 0 else "member",
                "registered_utc": (
                    f"202{(i % 5) + 1}-{(i % 12) + 1:02d}-{(i % 28) + 1:02d}T00:00:00Z"
                ),
                "synthetic_rep_flag": (i % 17 == 0),
                "shared_cluster_hint": f"CLUST-{(i % 20):02d}" if i % 11 == 0 else "",
            }
            fh.write(json.dumps(rec) + "\n")

    # 2. Forum Posts
    post_path = output_dir / "forum_posts.jsonl"
    with post_path.open("w", encoding="utf-8") as fh:
        for i in range(1, counts["posts"] + 1):
            aid = acc_ids[(i - 1) % len(acc_ids)]
            org = FICTIONAL_ORGS[i % len(FICTIONAL_ORGS)]
            rec = {
                "post_id": f"SYN-POST-{i:06d}",
                "thread_id": f"SYN-THR-{(i // 8) + 1:05d}",
                "account_id": aid,
                "timestamp_utc": (
                    f"2026-{(i % 12) + 1:02d}-{(i % 28) + 1:02d}T{(i % 24):02d}:15:00Z"
                ),
                "topic": "ransom_claim"
                if i % 7 == 0
                else "access_rumor"
                if i % 5 == 0
                else "chatter",
                "duplicate_of": f"SYN-POST-{i - 1:06d}" if i % 13 == 0 else "",
                "excerpt": (
                    f"Synthetic post #{i} referencing fictional org {org} at node.example.test."
                ),
            }
            fh.write(json.dumps(rec) + "\n")

    # 3. Advertisements
    ad_path = output_dir / "advertisements.jsonl"
    with ad_path.open("w", encoding="utf-8") as fh:
        for i in range(1, counts["ads"] + 1):
            aid = acc_ids[(i * 5 - 1) % len(acc_ids)]
            rec = {
                "ad_id": f"SYN-AD-{i:05d}",
                "account_id": aid,
                "listing_type": "mock_access_claim" if i % 3 == 0 else "mock_service_listing",
                "escrow_flag": (i % 2 == 0),
                "repost_group": f"DUP-{(i % 15):02d}",
                "domain_ref": f"ad-node-{i % 30}.example.org",
            }
            fh.write(json.dumps(rec) + "\n")

    # 4. Exposure Claims with Ground Truth
    claim_path = output_dir / "exposure_claims.jsonl"
    truth: dict[str, str] = {}
    with claim_path.open("w", encoding="utf-8") as fh:
        for i in range(1, counts["claims"] + 1):
            cid = f"SYN-CLM-{i:05d}"
            cat = CLAIM_CATEGORIES[(i - 1) % len(CLAIM_CATEGORIES)]
            org = FICTIONAL_ORGS[i % len(FICTIONAL_ORGS)]
            truth[cid] = cat
            claim_rec: dict[str, Any] = {
                "claim_id": cid,
                "target_org": org,
                "claimed_date_utc": "2022-05-10T00:00:00Z"
                if cat == "recycled_historical"
                else "2026-11-18T12:00:00Z",
                "archive_first_seen_utc": "2022-05-10T00:00:00Z"
                if cat == "recycled_historical"
                else "2026-11-18T12:00:00Z",
                "has_org_advisory": (cat in {"confirmed_org", "corroborated_public"}),
                "independent_corroboration_count": 3
                if cat == "corroborated_public"
                else 1
                if cat == "confirmed_org"
                else 0,
                "fabricated_sample_contradiction": (cat == "fabricated"),
                "root_origin_id": f"ROOT-{(i % 7):02d}",
                "summary": f"Fictional claim {cid} targeting {org} ({cat} fixture).",
            }
            fh.write(json.dumps(claim_rec) + "\n")

    # 5. Synthetic Blockchain Transactions
    tx_path = output_dir / "transactions.jsonl"
    with tx_path.open("w", encoding="utf-8") as fh:
        for i in range(1, counts["transactions"] + 1):
            src = f"bc1qsyn{(i % 40):04d}example"
            dst = f"bc1qsyn{((i + rng.randint(1, 7)) % 40):04d}example"
            tx_rec: dict[str, Any] = {
                "tx_hash": hashlib.sha256(f"tx-{seed}-{i}".encode()).hexdigest(),
                "block_height": 900000 + (i // 10),
                "timestamp_utc": f"2026-{(i % 12) + 1:02d}-{(i % 28) + 1:02d}T10:00:00Z",
                "from_address": src,
                "to_address": dst,
                "amount_units": round(0.05 + (i % 25) * 0.125, 4),
                "fee_units": 0.0002,
                "cluster_ambiguity_flag": (i % 9 == 0),
            }
            fh.write(json.dumps(tx_rec) + "\n")

    truth_path = output_dir / "ground_truth.json"
    truth_path.write_text(
        json.dumps(
            {
                "dataset_id": f"DARKINT-{scale.upper()}-{seed}",
                "license": "CC-BY-SA-4.0 (Synthetic Educational Fixture)",
                "data_classification": "SYNTHETIC_NON_SENSITIVE",
                "seed": seed,
                "claim_ground_truth": truth,
                "known_limitations": (
                    "Addresses and handles are purely synthetic; cluster flags reflect "
                    "deliberate false-positive fixtures."
                ),
            },
            indent=2,
        )
        + "\n",
        encoding="utf-8",
    )

    manifest: dict[str, str] = {}
    for fp in (acc_path, post_path, ad_path, claim_path, tx_path, truth_path):
        h = hashlib.sha256()
        with fp.open("rb") as fbin:
            for chunk in iter(lambda: fbin.read(65536), b""):
                h.update(chunk)
        manifest[fp.name] = h.hexdigest()

    (output_dir / "manifest.sha256.json").write_text(
        json.dumps({"scale": scale, "seed": seed, "counts": counts, "files": manifest}, indent=2)
        + "\n",
        encoding="utf-8",
    )
    return DarkintDatasetSummary(
        dataset_id=f"DARKINT-{scale.upper()}-{seed}",
        scale=scale,
        seed=seed,
        counts=counts,
        manifest_sha256=manifest,
        output_dir=str(output_dir),
    )


def main(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="osint-darkint-gen",
        description="Generate Small/Medium/Large deterministic synthetic DARKINT datasets.",
    )
    parser.add_argument("--scale", choices=tuple(SCALE_PROFILES.keys()), default="small")
    parser.add_argument("--seed", type=int, default=20261218)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args(list(argv) if argv is not None else None)
    summary = generate_darkint_dataset(args.out, scale=args.scale, seed=args.seed)
    print(json.dumps(summary.__dict__, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
