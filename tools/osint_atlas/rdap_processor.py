"""Structured RDAP domain and RIR IP/ASN JSON analyzer (`Local processing`).

MIT License - Copyright (c) 2026 OSINT-ATLAS Contributors.
"""

from __future__ import annotations

import argparse
import json
import sys
from collections.abc import Sequence
from pathlib import Path

from osint_atlas.logging_utils import configure_logging

ALERT_EPP_STATUSES = {
    "client hold",
    "clienthold",
    "server hold",
    "serverhold",
    "pending delete",
    "pendingdelete",
    "redemption period",
    "redemptionperiod",
}


def _extract_vcard_fn(entity: dict[str, object]) -> str | None:
    vcard = entity.get("vcardArray")
    if isinstance(vcard, list) and len(vcard) >= 2 and isinstance(vcard[1], list):
        for prop in vcard[1]:
            if isinstance(prop, list) and len(prop) >= 4 and prop[0] == "fn":
                return str(prop[3])
    return None


def parse_rdap_object(obj: dict[str, object]) -> dict[str, object]:
    """Parse one RDAP domain or IP network response (`RFC 7483`) safely offline."""
    cls = str(obj.get("objectClassName", "unknown"))
    identifier = str(
        obj.get("ldhName")
        or obj.get("handle")
        or obj.get("name")
        or obj.get("startAddress", "unknown")
    )
    raw_status = obj.get("status")
    statuses = [str(s) for s in raw_status] if isinstance(raw_status, list) else []
    status_alerts = [s for s in statuses if s.lower() in ALERT_EPP_STATUSES]

    events: dict[str, str] = {}
    raw_events = obj.get("events")
    if isinstance(raw_events, list):
        for ev in raw_events:
            if isinstance(ev, dict) and ev.get("eventAction") and ev.get("eventDate"):
                events[str(ev["eventAction"])] = str(ev["eventDate"])

    roles_map: dict[str, list[str]] = {}
    redacted_fields: list[str] = []
    raw_entities = obj.get("entities")
    if isinstance(raw_entities, list):
        for ent in raw_entities:
            if not isinstance(ent, dict):
                continue
            fn = _extract_vcard_fn(ent) or str(ent.get("handle") or "unknown")
            roles = (
                [str(r) for r in (ent.get("roles") or [])]
                if isinstance(ent.get("roles"), list)
                else ["unspecified"]
            )
            for r in roles:
                roles_map.setdefault(r, []).append(fn)
            if "redacted" in fn.lower() or "privacy" in fn.lower() or "proxy" in fn.lower():
                redacted_fields.extend(roles)

    raw_notices = obj.get("notices")
    if isinstance(raw_notices, list):
        for n in raw_notices:
            if isinstance(n, dict) and "redact" in str(n.get("title", "")).lower():
                redacted_fields.append("rdap_notice_redaction")

    out: dict[str, object] = {
        "object_class": cls,
        "identifier": identifier,
        "statuses": statuses,
        "status_alerts": status_alerts,
        "events": events,
        "entities_by_role": roles_map,
        "privacy_or_redaction_flags": sorted(set(redacted_fields)),
    }
    if cls == "ip network":
        out["rir_or_source"] = obj.get("rir", "unspecified")
        out["start_address"] = obj.get("startAddress")
        out["end_address"] = obj.get("endAddress")
        out["allocation_type"] = obj.get("type")
        out["attribution_caveat"] = (
            "RIR records reflect administrative stewardship, "
            "not physical location or sub-tenant identity."
        )
    return out


def analyze_rdap_bundle(payload: object) -> dict[str, object]:
    """Parse single RDAP object or list of RDAP records."""
    items = (
        payload.get("records", [payload])
        if isinstance(payload, dict) and "records" in payload
        else (payload if isinstance(payload, list) else [payload])
    )
    parsed = [parse_rdap_object(x) for x in items if isinstance(x, dict)]
    return {"count": len(parsed), "records": parsed}


def build_parser() -> argparse.ArgumentParser:
    """Create CLI parser for osint-rdap."""
    p = argparse.ArgumentParser(
        prog="osint-rdap",
        description="Parse RDAP domain and RIR IP allocation JSON records cleanly offline.",
    )
    p.add_argument("input", help="Path to RDAP JSON file")
    p.add_argument("-o", "--output", help="Write normalized JSON to path")
    p.add_argument("--log-level", default="WARNING", choices=["DEBUG", "INFO", "WARNING", "ERROR"])
    return p


def main(argv: Sequence[str] | None = None) -> int:
    """CLI entry point for osint-rdap."""
    parser = build_parser()
    args = parser.parse_args(list(argv) if argv is not None else None)
    logger = configure_logging(level=args.log_level, json_output=False)
    try:
        raw = json.loads(Path(args.input).read_text(encoding="utf-8"))
        out = json.dumps(analyze_rdap_bundle(raw), indent=2)
        if args.output:
            Path(args.output).write_text(out, encoding="utf-8")
        else:
            print(out)
        return 0
    except (OSError, ValueError) as exc:
        logger.error("RDAP parse failed: %s", exc)
        return 1


if __name__ == "__main__":
    sys.exit(main())
