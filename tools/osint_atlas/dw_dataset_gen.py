"""Deterministic synthetic Dark Web ecosystem, CTI & blockchain dataset generator.

Creates harmless, fictional forum threads, exposure notices (ZERO real passwords/tokens),
search indexes, ransomware advisories, STIX 2.1 bundles, and UTXO ledgers cleanly.
MIT License - Copyright (c) 2026 OSINT-ATLAS Contributors.
"""

from __future__ import annotations

import argparse
import json
import sys
import uuid
from collections.abc import Sequence
from pathlib import Path

from osint_atlas.logging_utils import configure_logging


def generate_dw_datasets(out_dir: Path, *, seed: int = 2026) -> dict[str, int]:
    """Generate deterministic Module 10 synthetic datasets and cyber-range seeds."""
    out_dir.mkdir(parents=True, exist_ok=True)

    forum_posts = [
        {
            "thread_id": "THR-101",
            "post_id": "P-01",
            "author": "BrokerZero_99",
            "account_created_utc": "2026-12-01T09:00:00Z",
            "timestamp_utc": "2026-12-04T11:15:00Z",
            "reputation": 12,
            "pgp_fpr": "NONE",
            "body": (
                "FRESH Dec 2026 riverwatch.example dump! Sample column: legacy_fax_pager, "
                "domain: old-contractor-2020.test, advisory: CVE-2024-99999."
            ),
            "vouched_by": ["SockVouch_1", "SockVouch_2", "SockVouch_3", "SockVouch_4"],
        },
        {
            "thread_id": "THR-101",
            "post_id": "P-02",
            "author": "SockVouch_1",
            "account_created_utc": "2026-12-02T01:00:00Z",
            "timestamp_utc": "2026-12-04T11:22:00Z",
            "reputation": 2,
            "pgp_fpr": "NONE",
            "body": "Verified seller legit vouch!",
            "vouched_by": [],
        },
        {
            "thread_id": "THR-204",
            "post_id": "P-03",
            "author": "ArchivistDoc",
            "account_created_utc": "2022-03-14T10:00:00Z",
            "timestamp_utc": "2026-12-05T08:00:00Z",
            "reputation": 95,
            "pgp_fpr": "9A4E11223344556677889900AABBCCDDEEFFC110",
            "body": (
                "Caution: BrokerZero_99 reposted a 2021 contractor mailing list matching "
                "archived hashes from legacy incident DOC-2021-04. Check T1486 / T1566."
            ),
            "vouched_by": [],
        },
    ]
    (out_dir / "synthetic_forum.json").write_text(
        json.dumps({"seed": seed, "posts": forum_posts}, indent=2), encoding="utf-8"
    )

    advisories = [
        {
            "id": "ADV-CISA-SYNTH-01",
            "source": "CISA Public Summary (Synthetic Mirror)",
            "published_utc": "2026-12-06T12:00:00Z",
            "admiralty": "A1",
            "title": "Synthetic RaaS VortexVault Advisory & Ransomware Fragmentation",
            "summary": (
                "Exploits CVE-2024-99999 via T1190 and T1486. Observed staging on "
                "https://stage.riverwatch-emergency.test and 198.51.100.99. Exclude 8.8.8.8. "
                "SHA256=e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855."
            ),
        },
        {
            "id": "ADV-DUPE-02",
            "source": "Secondary Aggregator Feed (Echo)",
            "published_utc": "2026-12-06T16:00:00Z",
            "admiralty": "C3",
            "title": "Mirror Digest: CVE-2024-99999 on stage.riverwatch-emergency.test",
            "summary": (
                "Re-syndicated report citing 198.51.100.99 and T1486 for riverwatch.example review."
            ),
        },
    ]
    (out_dir / "synthetic_advisories.json").write_text(
        json.dumps({"advisories": advisories}, indent=2), encoding="utf-8"
    )

    ns = uuid.UUID("12345678-1234-5678-1234-567812345678")
    id_actor = f"intrusion-set--{uuid.uuid5(ns, 'VortexVault-Doc')}"
    id_ind = f"indicator--{uuid.uuid5(ns, 'riverwatch-emergency.test')}"
    id_pat = f"attack-pattern--{uuid.uuid5(ns, 'T1486')}"
    stix_bundle = {
        "type": "bundle",
        "id": f"bundle--{uuid.uuid5(ns, f'bundle-{seed}')}",
        "objects": [
            {
                "type": "marking-definition",
                "spec_version": "2.1",
                "id": "marking-definition--34098fce-860f-48ae-8e50-ebd3cc5e41da",
                "definition_type": "tlp",
                "name": "TLP:GREEN",
                "definition": {"tlp": "green"},
            },
            {
                "type": "intrusion-set",
                "spec_version": "2.1",
                "id": id_actor,
                "created": "2026-12-06T00:00:00.000Z",
                "modified": "2026-12-06T00:00:00.000Z",
                "name": "VortexVault-Doc",
                "confidence": 65,
            },
            {
                "type": "attack-pattern",
                "spec_version": "2.1",
                "id": id_pat,
                "created": "2026-12-06T00:00:00.000Z",
                "modified": "2026-12-06T00:00:00.000Z",
                "name": "Data Encrypted for Impact",
                "external_references": [{"source_name": "mitre-attack", "external_id": "T1486"}],
            },
            {
                "type": "indicator",
                "spec_version": "2.1",
                "id": id_ind,
                "created": "2026-12-06T00:00:00.000Z",
                "modified": "2026-12-06T00:00:00.000Z",
                "name": "Lookalike extortion staging host",
                "pattern": "[domain-name:value = 'riverwatch-emergency.test']",
                "pattern_type": "stix",
                "valid_from": "2026-12-06T00:00:00Z",
                "confidence": 75,
            },
            {
                "type": "relationship",
                "spec_version": "2.1",
                "id": f"relationship--{uuid.uuid5(ns, 'rel-uses')}",
                "created": "2026-12-06T00:00:00.000Z",
                "modified": "2026-12-06T00:00:00.000Z",
                "relationship_type": "uses",
                "source_ref": id_actor,
                "target_ref": id_pat,
            },
            {
                "type": "relationship",
                "spec_version": "2.1",
                "id": f"relationship--{uuid.uuid5(ns, 'rel-ind')}",
                "created": "2026-12-06T00:00:00.000Z",
                "modified": "2026-12-06T00:00:00.000Z",
                "relationship_type": "indicates",
                "source_ref": id_ind,
                "target_ref": id_actor,
            },
        ],
    }
    (out_dir / "synthetic_stix_bundle.json").write_text(
        json.dumps(stix_bundle, indent=2), encoding="utf-8"
    )

    chain = {
        "transactions": [
            {
                "txid": "TX_101",
                "timestamp_utc": "2026-12-06T13:00:00Z",
                "tx_type": "standard_utxo",
                "inputs": [
                    {"address": "tb1qextort001", "amount": 4.10},
                    {"address": "tb1qextort002", "amount": 1.40},
                ],
                "outputs": [
                    {"address": "tb1qinter009", "amount": 5.20},
                    {"address": "tb1qchg001", "amount": 0.299},
                ],
            },
            {
                "txid": "TX_205",
                "timestamp_utc": "2026-12-06T15:30:00Z",
                "tx_type": "coinjoin",
                "inputs": [
                    {"address": "tb1qinter009", "amount": 1.00},
                    {"address": "tb1qstrangerA", "amount": 1.00},
                    {"address": "tb1qstrangerB", "amount": 1.00},
                    {"address": "tb1qstrangerC", "amount": 1.00},
                    {"address": "tb1qstrangerD", "amount": 1.00},
                ],
                "outputs": [
                    {"address": "tb1qmixout1", "amount": 1.00},
                    {"address": "tb1qmixout2", "amount": 1.00},
                    {"address": "tb1qmixout3", "amount": 1.00},
                    {"address": "tb1qmixout4", "amount": 1.00},
                    {"address": "tb1qmixout5", "amount": 1.00},
                ],
            },
            {
                "txid": "TX_300",
                "timestamp_utc": "2026-12-06T16:10:00Z",
                "tx_type": "custodial_sweep",
                "inputs": [{"address": "tb1qchg001", "amount": 0.299}],
                "outputs": [{"address": "VASP_Exchange_Deposit_77", "amount": 0.298}],
            },
        ],
        "labels": {"VASP_Exchange_Deposit_77": "Regulated VASP Hot Wallet (KYC Boundary)"},
    }
    (out_dir / "synthetic_blockchain.json").write_text(
        json.dumps(chain, indent=2), encoding="utf-8"
    )
    return {
        "forum_posts": len(forum_posts),
        "advisories": len(advisories),
        "stix_objects": 6,
        "txs": 3,
    }


def build_parser() -> argparse.ArgumentParser:
    """Create CLI parser for osint-dw-gen."""
    p = argparse.ArgumentParser(
        prog="osint-dw-gen", description="Generate synthetic Module 10 datasets."
    )
    p.add_argument("-o", "--out-dir", default="10-dark-web-intelligence/datasets")
    p.add_argument("--seed", type=int, default=2026)
    return p


def main(argv: Sequence[str] | None = None) -> int:
    """CLI entry point for osint-dw-gen."""
    parser = build_parser()
    args = parser.parse_args(list(argv) if argv is not None else None)
    logger = configure_logging(level="WARNING", json_output=False)
    try:
        counts = generate_dw_datasets(Path(args.out_dir), seed=args.seed)
        print(json.dumps({"status": "ok", "counts": counts}, indent=2))
        return 0
    except OSError as exc:
        logger.error("Dataset generation failed: %s", exc)
        return 1


if __name__ == "__main__":
    sys.exit(main())
