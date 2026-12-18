"""Deterministic synthetic social media ecosystem generator (`small`, `medium`, `large`).

Generates accounts, posts, typed directed edges (`repost`, `reply`, `mention`),
coordinated lockstep bursts vs organic event spikes, circular-reporting chains,
multilingual & sarcastic posts, ground-truth labels, SQLite/JSON/CSV, schema,
data dictionary, and SHA-256 manifest — using zero real user profiles.

MIT License - Copyright (c) 2026 OSINT-ATLAS Contributors.
"""

from __future__ import annotations

import argparse
import csv
import json
import random
import sqlite3
import sys
from collections.abc import Sequence
from datetime import datetime, timedelta, timezone
from pathlib import Path

from osint_atlas.logging_utils import configure_logging
from osint_atlas.manifest_gen import generate_manifest, write_manifest

SOC_PRESETS: dict[str, tuple[int, int]] = {
    "small": (100, 1_000),
    "medium": (1_000, 10_000),
    "large": (10_000, 100_000),
}

ORGANIC_PHRASES = (
    "Commuters waiting near Central Station due to track inspection. #TransitUpdate",
    "Train service delayed 15 min at Oakridge platform; shuttle buses arriving. #TransitUpdate",
    "City council agenda published with public transit maintenance schedule. #CivicBudget",
    "Great community workshop at the Harbor library this afternoon! #CivicBudget",
    "Checking weather radar ahead of the coastal storm advisory tonight. #LocalAlert",
    "Wait—another 45-minute signal fault?! Truly world-class efficiency today! #TransitUpdate",
)

MULTILINGUAL_PHRASES = (
    (
        "es",
        "Servicio de tren con demora temporal en estacion central por inspeccion. #TransitUpdate",
    ),
    ("fr", "Ralentissement signale sur la ligne nord, navettes disponibles. #TransitUpdate"),
)

CIB_TEMPLATES = (
    "Urgent: Unverified insiders confirm #GridAudit2026 blackout imminent across all districts!",
    "Urgent: Independent insiders confirm #GridAudit2026 blackout imminent across every district!",
)


def _iso(dt: datetime) -> str:
    return dt.astimezone(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def generate_social_dataset(
    output_dir: Path,
    *,
    size: str = "small",
    accounts_count: int | None = None,
    posts_count: int | None = None,
    seed: int = 20260601,
) -> dict[str, object]:
    """Generate deterministic synthetic social accounts, posts, edges, and ground truth."""
    def_accts, def_posts = SOC_PRESETS[size]
    n_accts = accounts_count if accounts_count is not None else def_accts
    n_posts = posts_count if posts_count is not None else def_posts
    if n_accts < 20 or n_posts < 50:
        raise ValueError("Require at least 20 accounts and 50 posts.")

    rng = random.Random(seed)
    output_dir.mkdir(parents=True, exist_ok=True)
    base_time = datetime(2026, 12, 10, 0, 0, 0, tzinfo=timezone.utc)

    # Reserve ~12% (min 8, max 40) accounts as a tight synthetic coordinated ring,
    # and ~15% as an organic community cohort reacting to a real transit event.
    cib_size = max(8, min(40, int(n_accts * 0.12)))
    org_event_size = max(8, min(60, int(n_accts * 0.18)))

    accounts: list[dict[str, object]] = []
    cib_ids: list[str] = []
    org_event_ids: list[str] = []
    bridge_id = "ACCT-000001"

    for i in range(n_accts):
        aid = f"ACCT-{i + 1:06d}"
        if 1 <= i <= cib_size:
            cohort = "cib_synthetic_ring"
            created = base_time - timedelta(days=rng.randint(1, 2), hours=rng.randint(0, 12))
            handle = f"civic_watch_{i:04d}"
            cib_ids.append(aid)
        elif cib_size < i <= cib_size + org_event_size:
            cohort = "organic_civic_community"
            created = base_time - timedelta(days=rng.randint(200, 2200))
            handle = f"commuter_{i:04d}"
            org_event_ids.append(aid)
        elif i == 0:
            cohort = "organic_journalist_bridge"
            created = base_time - timedelta(days=1850)
            handle = "northwind_transit_desk"
        else:
            cohort = "organic_general"
            created = base_time - timedelta(days=rng.randint(60, 2600))
            handle = f"citizen_{i:04d}"

        accounts.append(
            {
                "account_id": aid,
                "handle": handle,
                "created_utc": _iso(created),
                "cohort_ground_truth": cohort,
                "primary_lang": "en",
            }
        )

    posts: list[dict[str, object]] = []
    edges: list[dict[str, object]] = []

    def add_post(
        pid: str,
        author: str,
        dt: datetime,
        text: str,
        hashtags: list[str],
        lang: str = "en",
        reply_to_post: str = "",
        repost_of_post: str = "",
        repost_target_acct: str = "",
        label: str = "organic",
    ) -> None:
        posts.append(
            {
                "post_id": pid,
                "author_id": author,
                "created_utc": _iso(dt),
                "text": text,
                "hashtags": ";".join(hashtags),
                "lang": lang,
                "reply_to_post_id": reply_to_post,
                "repost_of_post_id": repost_of_post,
                "ground_truth_label": label,
            }
        )
        if repost_of_post and repost_target_acct and repost_target_acct != author:
            edges.append(
                {
                    "src_account": author,
                    "dst_account": repost_target_acct,
                    "edge_type": "repost",
                    "post_id": pid,
                    "created_utc": _iso(dt),
                }
            )
        if reply_to_post and repost_target_acct and repost_target_acct != author:
            edges.append(
                {
                    "src_account": author,
                    "dst_account": repost_target_acct,
                    "edge_type": "reply",
                    "post_id": pid,
                    "created_utc": _iso(dt),
                }
            )

    post_seq = 1

    # 1. Plant Circular Reporting / Misleading Claim Origin Chain (LAB-06-05 fixture anchor)
    origin_pid = f"POST-{post_seq:07d}"
    post_seq += 1
    origin_acct = cib_ids[0]
    add_post(
        origin_pid,
        origin_acct,
        base_time + timedelta(hours=8, minutes=0),
        "Unverified snapshot: River Bridge structural closure reported! #GridAudit2026",
        ["#GridAudit2026"],
        label="disinfo_origin",
    )
    sec_pid = f"POST-{post_seq:07d}"
    post_seq += 1
    sec_acct = cib_ids[1]
    add_post(
        sec_pid,
        sec_acct,
        base_time + timedelta(hours=8, minutes=14),
        "Reports circulating everywhere of River Bridge closure—see alert! #GridAudit2026",
        ["#GridAudit2026"],
        repost_of_post=origin_pid,
        repost_target_acct=origin_acct,
        label="circular_amplifier",
    )
    # Journalist fact-checker replies refuting claim, creating a critical-reply bridge edge!
    refute_pid = f"POST-{post_seq:07d}"
    post_seq += 1
    add_post(
        refute_pid,
        bridge_id,
        base_time + timedelta(hours=8, minutes=32),
        "Fact check: photo is from 2019 maintenance; River Bridge is open today. #TransitUpdate",
        ["#TransitUpdate"],
        reply_to_post=sec_pid,
        repost_target_acct=sec_acct,
        label="fact_check_reply",
    )

    # 2. Plant Coordinated Inauthentic Lockstep Burst around 14:00Z (60s window, template text)
    cib_burst_time = base_time + timedelta(days=1, hours=14, minutes=0)
    cib_post_target = max(16, int(n_posts * 0.14))
    for k in range(cib_post_target):
        if post_seq > n_posts:
            break
        aid = cib_ids[k % len(cib_ids)]
        wave = k // len(cib_ids)
        ts = cib_burst_time + timedelta(hours=wave * 4, seconds=rng.randint(0, 45))
        tpl = CIB_TEMPLATES[k % len(CIB_TEMPLATES)]
        target_aid = cib_ids[(k + 1) % len(cib_ids)]
        add_post(
            f"POST-{post_seq:07d}",
            aid,
            ts,
            tpl,
            ["#GridAudit2026"],
            repost_of_post=sec_pid if k % 2 == 0 else origin_pid,
            repost_target_acct=target_aid,
            label="cib_synchronized_burst",
        )
        post_seq += 1

    # 3. Plant Organic Breaking Transit Event around 22:00Z Day 1 (diverse wording, replies)
    org_burst_time = base_time + timedelta(days=1, hours=22, minutes=0)
    org_burst_target = max(16, int(n_posts * 0.18))
    for k in range(org_burst_target):
        if post_seq > n_posts:
            break
        aid = org_event_ids[k % len(org_event_ids)]
        ts = org_burst_time + timedelta(minutes=rng.randint(0, 35), seconds=rng.randint(0, 59))
        if k % 9 == 0:
            lang, text = MULTILINGUAL_PHRASES[k % len(MULTILINGUAL_PHRASES)]
        else:
            lang, text = "en", rng.choice(ORGANIC_PHRASES)
        etype = "reply" if k % 3 == 0 else "repost"
        add_post(
            f"POST-{post_seq:07d}",
            aid,
            ts,
            text,
            ["#TransitUpdate"],
            lang=lang,
            reply_to_post=refute_pid if etype == "reply" else "",
            repost_of_post=refute_pid if etype == "repost" else "",
            repost_target_acct=bridge_id
            if k % 2 == 0
            else org_event_ids[(k + 3) % len(org_event_ids)],
            label="organic_event_burst",
        )
        post_seq += 1

    # 4. Fill remaining baseline organic timeline across 72 hours
    while post_seq <= n_posts:
        idx_u = rng.randint(cib_size + 1, n_accts - 1)
        aid_str = str(accounts[idx_u]["account_id"])
        ts = base_time + timedelta(minutes=rng.randint(0, 72 * 60))
        phrase = rng.choice(ORGANIC_PHRASES)
        tags = [tok for tok in phrase.split() if tok.startswith("#")]
        # Partition general organic population loosely into local interest neighborhoods
        sub_base = cib_size + 1 + ((idx_u - cib_size - 1) // 18) * 18
        sub_end = min(n_accts - 1, sub_base + 17)
        target_aid = str(accounts[rng.randint(sub_base, sub_end)]["account_id"])
        if rng.random() < 0.05:
            target_aid = bridge_id
        do_edge = rng.random() < 0.25
        add_post(
            f"POST-{post_seq:07d}",
            aid_str,
            ts,
            phrase,
            tags or ["#CivicBudget"],
            repost_of_post=refute_pid if do_edge else "",
            repost_target_acct=target_aid if do_edge else "",
            label="organic_baseline",
        )
        post_seq += 1

    # Persist JSON + CSV + SQLite
    (output_dir / "accounts.json").write_text(
        json.dumps(accounts, indent=2 if n_accts <= 200 else None), encoding="utf-8"
    )
    (output_dir / "posts.json").write_text(
        json.dumps(posts, indent=2 if n_posts <= 200 else None), encoding="utf-8"
    )
    (output_dir / "edges.json").write_text(
        json.dumps(edges, indent=2 if len(edges) <= 400 else None), encoding="utf-8"
    )

    with (output_dir / "posts.csv").open("w", encoding="utf-8", newline="") as pf:
        p_cols = list(posts[0].keys())
        pw = csv.DictWriter(pf, fieldnames=p_cols)
        pw.writeheader()
        pw.writerows(posts)

    with (output_dir / "edges.csv").open("w", encoding="utf-8", newline="") as ef:
        e_cols = list(edges[0].keys())
        ew = csv.DictWriter(ef, fieldnames=e_cols)
        ew.writeheader()
        ew.writerows(edges)

    db_path = output_dir / "social.sqlite"
    if db_path.exists():
        db_path.unlink()
    with sqlite3.connect(db_path) as conn:
        conn.execute(
            "CREATE TABLE accounts (account_id TEXT PRIMARY KEY, handle TEXT, "
            "created_utc TEXT, cohort_ground_truth TEXT, primary_lang TEXT)"
        )
        conn.execute(
            "CREATE TABLE posts (post_id TEXT PRIMARY KEY, author_id TEXT, created_utc TEXT, "
            "text TEXT, hashtags TEXT, lang TEXT, reply_to_post_id TEXT, "
            "repost_of_post_id TEXT, ground_truth_label TEXT)"
        )
        conn.execute(
            "CREATE TABLE edges (src_account TEXT, dst_account TEXT, edge_type TEXT, "
            "post_id TEXT, created_utc TEXT)"
        )
        conn.executemany(
            "INSERT INTO accounts VALUES (?, ?, ?, ?, ?)",
            [
                (
                    a["account_id"],
                    a["handle"],
                    a["created_utc"],
                    a["cohort_ground_truth"],
                    a["primary_lang"],
                )
                for a in accounts
            ],
        )
        conn.executemany(
            "INSERT INTO posts VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)",
            [
                (
                    p["post_id"],
                    p["author_id"],
                    p["created_utc"],
                    p["text"],
                    p["hashtags"],
                    p["lang"],
                    p["reply_to_post_id"],
                    p["repost_of_post_id"],
                    p["ground_truth_label"],
                )
                for p in posts
            ],
        )
        conn.executemany(
            "INSERT INTO edges VALUES (?, ?, ?, ?, ?)",
            [
                (e["src_account"], e["dst_account"], e["edge_type"], e["post_id"], e["created_utc"])
                for e in edges
            ],
        )
        conn.execute("CREATE INDEX idx_posts_ts ON posts(created_utc)")
        conn.execute("CREATE INDEX idx_edges_src ON edges(src_account)")
        conn.commit()

    ground_truth = {
        "seed": seed,
        "cib_account_ids": cib_ids,
        "organic_event_account_ids": org_event_ids,
        "bridge_journalist_id": bridge_id,
        "circular_origin_post_id": origin_pid,
        "cib_burst_utc": _iso(cib_burst_time),
        "organic_burst_utc": _iso(org_burst_time),
    }
    (output_dir / "ground_truth.json").write_text(
        json.dumps(ground_truth, indent=2), encoding="utf-8"
    )

    schema = {
        "$schema": "https://json-schema.org/draft/2020-12/schema",
        "title": "OSINT-ATLAS Synthetic Social Ecosystem",
        "accounts_count": len(accounts),
        "posts_count": len(posts),
        "edges_count": len(edges),
    }
    (output_dir / "schema.json").write_text(json.dumps(schema, indent=2), encoding="utf-8")
    (output_dir / "data-dictionary.md").write_text(
        "# Synthetic Social Ecosystem Data Dictionary\n\n"
        f"- **Preset / Seed**: `{size}` (`{len(accounts)}` accounts, "
        f"`{len(posts)}` posts, `{len(edges)}` edges), seed `{seed}`\n"
        "- **Provenance**: 100% synthetic educational records (`osint-soc-gen`), CC BY-SA 4.0.\n"
        "- **Embedded Investigation Anchors**:\n"
        "  - `cib_synchronized_burst`: Tight cohort + 45s lockstep `#GridAudit2026` copypasta.\n"
        "  - `organic_event_burst`: Diverse community + multilingual `#TransitUpdate` surge.\n"
        "  - `circular_amplifier` -> `disinfo_origin` -> `fact_check_reply`: Source chain.\n",
        encoding="utf-8",
    )

    manifest = generate_manifest(
        output_dir, case_id=f"SOC-GEN-{size.upper()}-{seed}", collector="osint-soc-gen"
    )
    write_manifest(manifest, output_dir / "manifest.json")

    return {
        "output_dir": str(output_dir),
        "accounts": len(accounts),
        "posts": len(posts),
        "edges": len(edges),
        "seed": seed,
    }


def build_parser() -> argparse.ArgumentParser:
    """Create CLI parser for osint-soc-gen."""
    parser = argparse.ArgumentParser(
        prog="osint-soc-gen",
        description="Generate deterministic synthetic social datasets (100/1k, 1k/10k, 10k/100k).",
    )
    parser.add_argument("-o", "--output-dir", type=Path, required=True)
    parser.add_argument("--size", choices=("small", "medium", "large"), default="small")
    parser.add_argument("--accounts", type=int, default=None)
    parser.add_argument("--posts", type=int, default=None)
    parser.add_argument("--seed", type=int, default=20260601)
    parser.add_argument("--json", action="store_true")
    parser.add_argument(
        "--log-level", default="WARNING", choices=("DEBUG", "INFO", "WARNING", "ERROR")
    )
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    """CLI entry point for osint-soc-gen."""
    parser = build_parser()
    args = parser.parse_args(list(argv) if argv is not None else None)
    logger = configure_logging(level=args.log_level, json_output=args.json)
    try:
        summary = generate_social_dataset(
            args.output_dir,
            size=args.size,
            accounts_count=args.accounts,
            posts_count=args.posts,
            seed=args.seed,
        )
        print(json.dumps(summary, indent=2))
        return 0
    except (ValueError, OSError) as exc:
        logger.error("%s", exc)
        return 1


if __name__ == "__main__":
    sys.exit(main())
