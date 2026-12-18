"""Deterministic synthetic digital identity dataset generator (zero real PII).

Generates Small (100), Medium (10,000), and Large (100,000) datasets using fixed
random seeds, reserved RFC 2606 domains, and non-dialable fictional telephone
ranges (`+1-555-01xx`, `+44-7700-900xxx`), alongside ambiguous collisions,
typos, conflicting attributes, ground-truth entity labels, JSON/CSV/SQLite outputs,
data dictionary, JSON Schema, and SHA-256 manifest.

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
from dataclasses import asdict, dataclass
from pathlib import Path

from osint_atlas.logging_utils import configure_logging
from osint_atlas.manifest_gen import generate_manifest, write_manifest

PRESET_COUNTS: dict[str, int] = {
    "small": 100,
    "medium": 10_000,
    "large": 100_000,
}

FIRST_NAMES = (
    "Morgan",
    "Jordan",
    "Avery",
    "Samira",
    "Kenji",
    "Tomasz",
    "Elena",
    "Devon",
    "Nadia",
    "Priya",
    "Lukas",
    "Hana",
    "Mateo",
    "Clara",
    "Rowan",
    "Idris",
    "Sora",
    "Klara",
    "Tariq",
    "Leila",
)

LAST_NAMES = (
    "Ellis",
    "Patel",
    "Vance",
    "Mercer",
    "Tanaka",
    "Kowalski",
    "Alvarez",
    "Okafor",
    "Lindqvist",
    "Haddad",
    "Novak",
    "Bauer",
    "Cho",
    "Moreau",
    "Reyes",
    "Sato",
    "Keller",
    "Costa",
    "Farah",
    "Grant",
)

ORGS = (
    ("Northwind Civic Systems", "northwind-civic.example"),
    ("Bluejay Harbor Logistics", "bluejay-harbor.example"),
    ("Kestrel Meridian Audit", "kestrel-audit.example"),
    ("Harbor Freight Research", "harbor-freight.example"),
    ("Redwood Transit Cooperative", "redwood-transit.example"),
    ("Alder River Analytics", "alder-analytics.example"),
)

ROLES = (
    "Systems Auditor",
    "Civic Data Engineer",
    "Procurement Analyst",
    "Transit Planner",
    "Security Architect",
    "Compliance Specialist",
    "Operations Coordinator",
)

CITIES = ("Seattle", "Bristol", "Toronto", "Zurich", "Osaka", "Gdansk", "Montreal")

SOURCES = ("vendor_registry", "public_code_forge", "conference_roster", "community_forum")


@dataclass(frozen=True)
class SyntheticIdentityRecord:
    """Single fictional public identity observation."""

    record_id: str
    true_entity_id: str
    source_platform: str
    full_name: str
    username: str
    email: str
    phone_e164: str
    organization: str
    org_domain: str
    city: str
    role: str
    birth_year: int
    created_utc: str
    bio: str
    collision_tag: str


def _synthetic_phone(rng: random.Random) -> str:
    """Return a non-dialable NANP 555-01xx or UK Ofcom 07700-900xxx E.164 value."""
    if rng.random() < 0.7:
        return f"+155501{rng.randint(0, 9999):04d}"
    return f"+447700900{rng.randint(0, 999):03d}"


def _mutate_name(rng: random.Random, first: str, last: str) -> str:
    """Introduce realistic formatting or minor typo variance without altering ground truth."""
    mode = rng.random()
    if mode < 0.25:
        return f"{last}, {first}"
    if mode < 0.45 and len(first) > 3:
        return f"{first[:-1]} {last}"
    return f"{first} {last}"


def _mutate_handle(rng: random.Random, base_handle: str, first: str, last: str) -> str:
    """Produce realistic handle formatting variations across platforms."""
    mode = rng.random()
    if mode < 0.35:
        return base_handle.replace(".", "_")
    if mode < 0.65:
        return base_handle.replace(".", "")
    if mode < 0.85:
        return f"{first[0].lower()}.{last.lower()}"
    return f"{base_handle}_dev"


def generate_identity_dataset(
    output_dir: Path,
    *,
    size: str = "small",
    count: int | None = None,
    seed: int = 20260501,
) -> dict[str, object]:
    """Generate a deterministic synthetic identity dataset cleanly into JSON/CSV/SQLite."""
    total_records = count if count is not None else PRESET_COUNTS[size]
    if total_records < 10:
        raise ValueError("Dataset record count must be at least 10.")

    rng = random.Random(seed)
    output_dir.mkdir(parents=True, exist_ok=True)

    # Roughly ~60% unique latent entities, leaving ~40% multi-source duplicates/variants
    entity_count = max(5, int(total_records * 0.62))
    entities: list[dict[str, object]] = []
    # Keep a subset of deliberate collision pairs sharing name & handle pattern
    collision_templates: list[tuple[str, str, str]] = [
        ("Morgan", "Ellis", "m_ellis_sec"),
        ("Jordan", "Patel", "j.patel_ops"),
        ("Avery", "Vance", "avery_vance"),
    ]

    for idx in range(entity_count):
        eid = f"ENT-{idx + 1:06d}"
        if idx < 6 and total_records >= 20:
            # Deliberately create two distinct entities per template sharing name & handle
            t_first, t_last, t_handle = collision_templates[idx // 2]
            first, last, base_handle = t_first, t_last, t_handle
            tag = "deliberate_name_handle_collision"
        else:
            first = rng.choice(FIRST_NAMES)
            last = rng.choice(LAST_NAMES)
            base_handle = f"{first.lower()}.{last.lower()}{idx % 97 if idx >= 20 else ''}"
            tag = "standard"

        org_name, org_dom = rng.choice(ORGS)
        uses_webmail = rng.random() < 0.25
        email_dom = rng.choice(("example.org", "example.com")) if uses_webmail else org_dom
        email = f"{first.lower()}.{last.lower()}{idx}@{(email_dom)}"
        entities.append(
            {
                "eid": eid,
                "first": first,
                "last": last,
                "handle": base_handle,
                "org": org_name,
                "org_dom": org_dom,
                "email": email,
                "phone": _synthetic_phone(rng),
                "city": rng.choice(CITIES),
                "role": rng.choice(ROLES),
                "birth_year": rng.randint(1968, 2001),
                "created_year": rng.randint(2016, 2025),
                "tag": tag,
            }
        )

    records: list[SyntheticIdentityRecord] = []
    # First give each entity at least 1 primary observation, then sample extra cross-platform links
    assignments = list(range(entity_count))
    while len(assignments) < total_records:
        # Bias early collision entities + some random entities to appear multiple times
        if len(assignments) < entity_count + min(12, total_records // 5):
            assignments.append(rng.randint(0, min(entity_count - 1, 25)))
        else:
            assignments.append(rng.randint(0, entity_count - 1))
    assignments = assignments[:total_records]

    seen_per_entity: dict[str, int] = {}
    for rec_idx, ent_idx in enumerate(assignments):
        ent = entities[ent_idx]
        eid = str(ent["eid"])
        occ = seen_per_entity.get(eid, 0)
        seen_per_entity[eid] = occ + 1

        first = str(ent["first"])
        last = str(ent["last"])
        base_handle = str(ent["handle"])
        org_name = str(ent["org"])
        org_dom = str(ent["org_dom"])
        email = str(ent["email"])
        phone = str(ent["phone"])
        city = str(ent["city"])
        role = str(ent["role"])
        birth_year = int(str(ent["birth_year"]))
        created_year = int(str(ent["created_year"]))
        tag = str(ent["tag"])

        if occ == 0:
            full_name = f"{first} {last}"
            handle = base_handle
            email_out = email
            phone_out = phone
            org_out = org_name
        else:
            full_name = _mutate_name(rng, first, last)
            handle = _mutate_handle(rng, base_handle, first, last)
            local, dom = email.split("@", 1)
            if rng.random() < 0.3:
                email_out = f"{local}+audit@{dom}"
            elif rng.random() < 0.2:
                email_out = ""
            else:
                email_out = email
            phone_out = phone if rng.random() < 0.65 else ""
            org_out = (
                org_name.replace(" Systems", "").replace(" Logistics", "")
                if rng.random() < 0.35
                else org_name
            )
            if rng.random() < 0.15:
                city = rng.choice(CITIES)

        source = SOURCES[(ent_idx + occ) % len(SOURCES)]
        yr = min(2026, created_year + (occ % 2))
        mo = rng.randint(1, 12)
        dy = rng.randint(1, 28)
        created_utc = f"{yr}-{mo:02d}-{dy:02d}T10:00:00Z"
        rec = SyntheticIdentityRecord(
            record_id=f"REC-{rec_idx + 1:06d}",
            true_entity_id=eid,
            source_platform=source,
            full_name=full_name,
            username=handle,
            email=email_out,
            phone_e164=phone_out,
            organization=org_out,
            org_domain=org_dom,
            city=city,
            role=role,
            birth_year=birth_year,
            created_utc=created_utc,
            bio=f"{role} collaborating with {org_out} in {city}.",
            collision_tag=tag,
        )
        records.append(rec)

    # Write CSV
    csv_path = output_dir / "identities.csv"
    fieldnames = list(SyntheticIdentityRecord.__dataclass_fields__.keys())
    with csv_path.open("w", encoding="utf-8", newline="") as cf:
        writer = csv.DictWriter(cf, fieldnames=fieldnames)
        writer.writeheader()
        for r in records:
            writer.writerow(asdict(r))

    # Build ground-truth multi-record clusters & pairwise links
    clusters: dict[str, list[str]] = {}
    for r in records:
        clusters.setdefault(r.true_entity_id, []).append(r.record_id)
    true_pairs: list[list[str]] = []
    for rec_ids in clusters.values():
        if len(rec_ids) > 1:
            sorted_ids = sorted(rec_ids)
            for i in range(len(sorted_ids)):
                for j in range(i + 1, len(sorted_ids)):
                    true_pairs.append([sorted_ids[i], sorted_ids[j]])

    gt_path = output_dir / "ground_truth_links.json"
    gt_payload = {
        "seed": seed,
        "total_records": len(records),
        "unique_entities": len(clusters),
        "true_pair_count": len(true_pairs),
        "true_pairs": true_pairs,
        "clusters": {k: v for k, v in clusters.items() if len(v) > 1},
    }
    gt_path.write_text(json.dumps(gt_payload, indent=2), encoding="utf-8")

    # Write JSON (for large sizes keep indent compact to avoid 100MB whitespace bloat)
    indent = 2 if total_records <= 1000 else None
    json_path = output_dir / "identities.json"
    json_payload = {
        "metadata": {
            "dataset": f"osint-atlas-synthetic-identities-{size}",
            "seed": seed,
            "record_count": len(records),
            "license": "CC-BY-SA-4.0",
            "pii_guarantee": (
                "100% synthetic names, RFC 2606 *.example domains, "
                "reserved 555-01xx/07700-900xxx numbers"
            ),
        },
        "records": [asdict(r) for r in records],
    }
    json_path.write_text(json.dumps(json_payload, indent=indent), encoding="utf-8")

    # Write indexed SQLite DB cleanly in batched executemany
    db_path = output_dir / "identities.sqlite"
    if db_path.exists():
        db_path.unlink()
    with sqlite3.connect(db_path) as conn:
        conn.execute(
            """
            CREATE TABLE records (
                record_id TEXT PRIMARY KEY,
                source_platform TEXT,
                full_name TEXT,
                username TEXT,
                email TEXT,
                phone_e164 TEXT,
                organization TEXT,
                org_domain TEXT,
                city TEXT,
                role TEXT,
                birth_year INTEGER,
                created_utc TEXT,
                bio TEXT,
                collision_tag TEXT
            )
            """
        )
        conn.execute(
            "CREATE TABLE ground_truth_clusters (record_id TEXT PRIMARY KEY, true_entity_id TEXT)"
        )
        conn.executemany(
            "INSERT INTO records VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
            [
                (
                    r.record_id,
                    r.source_platform,
                    r.full_name,
                    r.username,
                    r.email,
                    r.phone_e164,
                    r.organization,
                    r.org_domain,
                    r.city,
                    r.role,
                    r.birth_year,
                    r.created_utc,
                    r.bio,
                    r.collision_tag,
                )
                for r in records
            ],
        )
        conn.executemany(
            "INSERT INTO ground_truth_clusters VALUES (?, ?)",
            [(r.record_id, r.true_entity_id) for r in records],
        )
        conn.execute("CREATE INDEX idx_rec_username ON records(username)")
        conn.execute("CREATE INDEX idx_rec_email ON records(email)")
        conn.commit()

    # Schema & Data Dictionary
    schema = {
        "$schema": "https://json-schema.org/draft/2020-12/schema",
        "title": "OSINT-ATLAS Synthetic Identity Observation",
        "type": "object",
        "required": ["record_id", "true_entity_id", "full_name", "username", "created_utc"],
        "properties": {
            k: {"type": "integer" if k == "birth_year" else "string"} for k in fieldnames
        },
    }
    (output_dir / "schema.json").write_text(json.dumps(schema, indent=2), encoding="utf-8")
    (output_dir / "data-dictionary.md").write_text(
        "# Synthetic Identity Dataset Data Dictionary\n\n"
        f"- **Preset / Seed**: `{size}` (`{len(records)}` rows), seed `{seed}`\n"
        "- **Provenance**: 100% deterministically generated (`osint-id-gen`), CC BY-SA 4.0.\n"
        "- **Safety Guarantees**: Fictional names, RFC 2606 `*.example`/`example.org` domains, "
        "non-dialable ranges (`+155501xxxx`, `+447700900xxx`).\n\n"
        "| Column | Type | Description |\n|---|---|---|\n"
        "| `record_id` | string | Unique synthetic observation key (`REC-000001`) |\n"
        "| `true_entity_id` | string | Ground-truth cluster ID (strip before blind linking) |\n"
        "| `source_platform` | string | Simulated platform provenance (`vendor_registry`, etc.) |\n"
        "| `full_name` | string | Name string with realistic delimiter swaps or minor typos |\n"
        "| `username` | string | Platform handle with deliberate collision fixtures |\n"
        "| `email` | string | Reserved-domain email, `+audit` sub-address, or blank |\n"
        "| `phone_e164` | string | Fictional E.164 value (sometimes omitted across sources) |\n"
        "| `organization` | string | Associated synthetic organization name |\n"
        "| `org_domain` | string | Synthetic `.example` domain |\n"
        "| `city` | string | City attribute (may drift across observations) |\n"
        "| `role` | string | Functional job role |\n"
        "| `birth_year` | integer | Birth year used for chronological conflict vetoes |\n"
        "| `created_utc` | string | ISO 8601 UTC account creation timestamp |\n"
        "| `collision_tag` | string | Marks deliberate multi-entity collision test cases |\n",
        encoding="utf-8",
    )

    manifest = generate_manifest(
        output_dir, case_id=f"ID-GEN-{size.upper()}-{seed}", collector="osint-id-gen"
    )
    write_manifest(manifest, output_dir / "manifest.json")

    return {
        "output_dir": str(output_dir),
        "record_count": len(records),
        "unique_entities": len(clusters),
        "true_pairs": len(true_pairs),
        "seed": seed,
    }


def build_parser() -> argparse.ArgumentParser:
    """Create CLI parser for osint-id-gen."""
    parser = argparse.ArgumentParser(
        prog="osint-id-gen",
        description="Generate deterministic synthetic identity datasets (100, 10k, 100k rows).",
    )
    parser.add_argument("-o", "--output-dir", type=Path, required=True)
    parser.add_argument("--size", choices=("small", "medium", "large"), default="small")
    parser.add_argument("--count", type=int, default=None, help="Override exact row count")
    parser.add_argument("--seed", type=int, default=20260501)
    parser.add_argument("--json", action="store_true")
    parser.add_argument(
        "--log-level", default="WARNING", choices=("DEBUG", "INFO", "WARNING", "ERROR")
    )
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    """CLI entry point for osint-id-gen."""
    parser = build_parser()
    args = parser.parse_args(list(argv) if argv is not None else None)
    logger = configure_logging(level=args.log_level, json_output=args.json)
    try:
        summary = generate_identity_dataset(
            args.output_dir, size=args.size, count=args.count, seed=args.seed
        )
        print(json.dumps(summary, indent=2))
        return 0
    except (ValueError, OSError) as exc:
        logger.error("%s", exc)
        return 1


if __name__ == "__main__":
    sys.exit(main())
