"""Integrated Corporate Due Diligence scorecard & sanctions collision adjudicator.

MIT License - Copyright (c) 2026 OSINT-ATLAS Contributors.
"""

from __future__ import annotations

import argparse
import json
import sys
from collections.abc import Sequence
from pathlib import Path

from osint_atlas.corp_ownership_graph import analyze_ownership_graph
from osint_atlas.corp_record_normalizer import normalize_corp_name, normalize_corporate_records
from osint_atlas.financial_analyzer import analyze_financial_statements
from osint_atlas.logging_utils import configure_logging


def adjudicate_sanctions_hits(
    entities: list[dict[str, object]], sanctions: list[dict[str, object]]
) -> dict[str, object]:
    """Screen entities against watchlist JSON while clearing phonetic false collisions."""
    corroborated_hits: list[dict[str, object]] = []
    false_positives_cleared: list[dict[str, object]] = []

    for ent in entities:
        e_norm = normalize_corp_name(str(ent.get("legal_name") or ent.get("name") or ""))
        e_jur = str(ent.get("jurisdiction", "")).lower()
        e_reg = str(ent.get("company_number", "")).strip()

        for s in sanctions:
            s_norm = normalize_corp_name(str(s.get("name", "")))
            if not e_norm or (e_norm != s_norm and e_norm not in s_norm and s_norm not in e_norm):
                continue
            s_jur = str(s.get("jurisdiction", "")).lower()
            s_reg = str(s.get("company_number", "")).strip()
            match_jur = bool(e_jur and s_jur and e_jur == s_jur)
            match_reg = bool(e_reg and s_reg and e_reg == s_reg)

            entry = {
                "entity": ent.get("legal_name", ent.get("name")),
                "watchlist_entry": s.get("name"),
                "list_source": s.get("list_source", "synthetic"),
                "jurisdiction_match": match_jur,
                "reg_number_match": match_reg,
            }
            if match_reg or match_jur:
                entry["decision"] = "ESCALATE_CORROBORATED_HIT"
                corroborated_hits.append(entry)
            else:
                entry["decision"] = "CLEARED_NAME_COLLISION"
                false_positives_cleared.append(entry)

    return {
        "corroborated_hits": corroborated_hits,
        "cleared_name_collisions": false_positives_cleared,
    }


def generate_due_diligence_report(
    *,
    entities: list[dict[str, object]],
    ownership_edges: list[dict[str, object]],
    financial_periods: list[dict[str, object]],
    sanctions: list[dict[str, object]],
    target_name: str,
) -> dict[str, object]:
    """Synthesize corporate registries, UBO tree, financial ratios, and sanctions triage."""
    norm = normalize_corporate_records(entities)
    ubo = analyze_ownership_graph(ownership_edges, target=target_name)
    fin = analyze_financial_statements(financial_periods)
    sanc = adjudicate_sanctions_hits(entities, sanctions)

    hits = sanc["corroborated_hits"]
    elevated = (
        (isinstance(hits, list) and len(hits) > 0)
        or bool(ubo["ofac_50pct_rule_triggered"])
        or any(bool(p["risk_indicators"]) for p in fin["periods"])  # type: ignore[attr-defined]
    )
    return {
        "target": target_name,
        "overall_triage": "ELEVATED_REVIEW" if elevated else "STANDARD_CLEAR",
        "registry_summary": norm,
        "ownership_summary": ubo,
        "financial_summary": fin,
        "sanctions_adjudication": sanc,
    }


def build_parser() -> argparse.ArgumentParser:
    """Create CLI parser for osint-corp-dd."""
    p = argparse.ArgumentParser(
        prog="osint-corp-dd",
        description="Generate unified Corporate Due Diligence scorecard safely offline.",
    )
    p.add_argument("--entities", required=True)
    p.add_argument("--ownership", required=True)
    p.add_argument("--financials", required=True)
    p.add_argument("--sanctions", required=True)
    p.add_argument("--target", default="Target Operating Vendor Co.")
    p.add_argument("-o", "--output", default=None)
    return p


def _load_list(path: str, key: str) -> list[dict[str, object]]:
    raw = json.loads(Path(path).read_text(encoding="utf-8"))
    if isinstance(raw, list):
        return raw
    if isinstance(raw, dict):
        val = raw.get(key)
        if isinstance(val, list):
            return val
    return []


def main(argv: Sequence[str] | None = None) -> int:
    """CLI entry point for osint-corp-dd."""
    parser = build_parser()
    args = parser.parse_args(list(argv) if argv is not None else None)
    logger = configure_logging(level="WARNING", json_output=False)
    try:
        res = generate_due_diligence_report(
            entities=_load_list(args.entities, "entities"),
            ownership_edges=_load_list(args.ownership, "edges"),
            financial_periods=_load_list(args.financials, "periods"),
            sanctions=_load_list(args.sanctions, "watchlist"),
            target_name=args.target,
        )
        out = json.dumps(res, indent=2)
        if args.output:
            Path(args.output).write_text(out, encoding="utf-8")
        else:
            print(out)
        return 0
    except (OSError, ValueError) as exc:
        logger.error("Due diligence report failed: %s", exc)
        return 1


if __name__ == "__main__":
    sys.exit(main())
