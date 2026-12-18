"""Corporate record normalization and ISO 17442 LEI validator (`Local processing`).

MIT License - Copyright (c) 2026 OSINT-ATLAS Contributors.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from collections import defaultdict
from collections.abc import Sequence
from pathlib import Path

from osint_atlas.logging_utils import configure_logging

LEGAL_SUFFIXES = (
    "private limited",
    "pvt ltd",
    "limited",
    "corp.",
    "corporation",
    "incorporated",
    "l.l.c.",
    "llc",
    "ltd",
    "inc",
    "corp",
    "plc",
    "gmbh",
    "s.a.",
    "sarl",
)


def normalize_corp_name(raw_name: str) -> str:
    """Normalize corporate legal name by stripping punctuation and common entity suffixes."""
    collapsed = raw_name.lower().replace(".", "")
    cleaned = re.sub(r"[^a-z0-9\s]", " ", collapsed)
    cleaned = re.sub(r"\s+", " ", cleaned).strip()
    changed = True
    while changed and cleaned:
        changed = False
        for suf in LEGAL_SUFFIXES:
            tok = suf.replace(".", "").strip()
            if cleaned.endswith(f" {tok}"):
                cleaned = cleaned[: -len(tok)].strip()
                changed = True
                break
    return cleaned


def validate_lei(lei: str) -> dict[str, object]:
    """Validate 20-character ISO 17442 LEI checksum (`ISO 7064 Mod 97-10`)."""
    cand = lei.strip().upper()
    fmt_ok = bool(re.fullmatch(r"[A-Z0-9]{18}[0-9]{2}", cand))
    if not fmt_ok:
        return {"lei": cand, "valid": False, "reason": "Must be 18 alphanumeric + 2 check digits."}
    expanded = "".join(str(ord(ch) - 55) if ch.isalpha() else ch for ch in cand)
    mod_ok = (int(expanded) % 97) == 1
    return {
        "lei": cand,
        "valid": mod_ok,
        "lou_prefix": cand[:4],
        "reason": "ISO 7064 Mod 97-10 valid" if mod_ok else "Invalid checksum (mod 97 != 1)",
    }


def normalize_corporate_records(
    records: list[dict[str, object]], *, agent_hub_threshold: int = 3
) -> dict[str, object]:
    """Normalize entity records, check LEIs, and flag shared registered-agent hubs."""
    normalized: list[dict[str, object]] = []
    name_groups: dict[str, list[str]] = defaultdict(list)
    addr_counts: dict[str, list[str]] = defaultdict(list)

    for rec in records:
        raw_name = str(rec.get("legal_name") or rec.get("name") or "")
        norm = normalize_corp_name(raw_name)
        jur = str(rec.get("jurisdiction", "unknown")).lower()
        reg_no = str(rec.get("company_number", ""))
        uid = f"{jur}:{reg_no}" if reg_no else norm
        lei_val = str(rec.get("lei", ""))
        lei_check = validate_lei(lei_val) if lei_val else None
        addr = str(rec.get("registered_address", "")).strip().lower()

        if norm:
            name_groups[norm].append(uid)
        if addr:
            addr_counts[addr].append(uid)

        normalized.append(
            {
                "entity_uid": uid,
                "legal_name": raw_name,
                "normalized_name": norm,
                "jurisdiction": jur,
                "company_number": reg_no,
                "status": rec.get("status", "unknown"),
                "lei_validation": lei_check,
                "registered_address": rec.get("registered_address"),
            }
        )

    name_collisions = {k: v for k, v in name_groups.items() if len(v) > 1}
    shared_agent_hubs = {k: v for k, v in addr_counts.items() if len(v) >= agent_hub_threshold}

    return {
        "record_count": len(normalized),
        "normalized_records": normalized,
        "name_collision_groups": name_collisions,
        "shared_registered_agent_hubs": shared_agent_hubs,
        "caveat": (
            "Shared registered-agent addresses and matching normalized names are "
            "insufficient proof of common beneficial ownership."
        ),
    }


def build_parser() -> argparse.ArgumentParser:
    """Create CLI parser for osint-corp-norm."""
    p = argparse.ArgumentParser(
        prog="osint-corp-norm",
        description="Normalize corporate registry records and validate ISO 17442 LEI checksums.",
    )
    p.add_argument("input", nargs="?", help="JSON corporate records file")
    p.add_argument("--lei", default=None, help="Validate a single 20-char LEI identifier")
    p.add_argument("--agent-threshold", type=int, default=3)
    p.add_argument("-o", "--output", default=None)
    return p


def main(argv: Sequence[str] | None = None) -> int:
    """CLI entry point for osint-corp-norm."""
    parser = build_parser()
    args = parser.parse_args(list(argv) if argv is not None else None)
    logger = configure_logging(level="WARNING", json_output=False)
    try:
        if args.lei:
            print(json.dumps(validate_lei(args.lei), indent=2))
            return 0
        if not args.input:
            parser.error("Provide a corporate JSON file or --lei.")
            return 2
        raw = json.loads(Path(args.input).read_text(encoding="utf-8"))
        rows = raw.get("entities", raw) if isinstance(raw, dict) else raw
        res = normalize_corporate_records(rows, agent_hub_threshold=args.agent_threshold)
        out = json.dumps(res, indent=2)
        if args.output:
            Path(args.output).write_text(out, encoding="utf-8")
        else:
            print(out)
        return 0
    except (OSError, ValueError) as exc:
        logger.error("Corporate normalization failed: %s", exc)
        return 1


if __name__ == "__main__":
    sys.exit(main())
