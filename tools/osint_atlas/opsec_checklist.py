"""Investigation OPSEC threat-tier checklist generator for OSINT-ATLAS.

Generates structured Markdown or JSON pre-investigation checklists scaled to
adversary capability tier (1-3), collection mode, and untrusted document exposure.

MIT License - Copyright (c) 2026 OSINT-ATLAS Contributors.
"""

from __future__ import annotations

import argparse
import json
import sys
from collections.abc import Sequence
from dataclasses import asdict, dataclass
from datetime import datetime, timezone
from pathlib import Path

from osint_atlas.logging_utils import configure_logging

COLLECTION_MODES = ("passive-only", "active-web", "passive-and-active")


@dataclass(frozen=True)
class OpsecPlan:
    """Structured OPSEC checklist output for a case."""

    case_id: str
    generated_at_utc: str
    adversary_tier: int
    collection_mode: str
    handles_untrusted_docs: bool
    recommended_isolation: str
    network_posture: str
    checklist_items: list[str]
    prohibited_actions: list[str]


def generate_opsec_checklist(
    case_id: str,
    adversary_tier: int = 1,
    collection_mode: str = "passive-only",
    handles_untrusted_docs: bool = False,
) -> OpsecPlan:
    """Build a proportional OPSEC checklist based on threat-model parameters."""
    if not case_id.strip():
        raise ValueError("case_id must be non-empty.")
    if adversary_tier not in (1, 2, 3):
        raise ValueError("adversary_tier must be 1, 2, or 3.")
    if collection_mode not in COLLECTION_MODES:
        raise ValueError(f"collection_mode must be one of {COLLECTION_MODES}.")

    if adversary_tier == 1:
        isolation = "Dedicated Firefox research profile + Python .venv"
        net = "Direct public query or verified research VPN; passive caches prioritized"
    elif adversary_tier == 2:
        isolation = "Clean snapshot Type-2 VM (VirtualBox/UTM) with shared clipboard disabled"
        net = "Verified non-attributable VPN or Tor Browser; enforce remote DNS (socks5h://)"
    else:
        isolation = (
            "Dedicated hardened VM or live OS; zero shared host folders or personal credentials"
        )
        net = (
            "Tor Browser (Safer/Safest security level) with isolated circuits; "
            "passive sources first"
        )

    items = [
        "Confirm written investigative scope and legal/ethical boundaries (ETHICS.md).",
        "Verify local network interfaces and DNS resolvers (`ip addr`, `/etc/resolv.conf`).",
        "Initialize UTC case notebook (`00-scope.md`, `01-collection-log.md`) and KeePassXC vault.",
        (
            "Collect passive mirrors/archives (Wayback/CT logs/registries) "
            "before direct target fetches."
        ),
    ]
    if collection_mode != "passive-only":
        items.append(
            "Verify browser fingerprint, Accept-Language, timezone, and WebRTC posture locally."
        )
        items.append(
            "Disable automatic link previews and defang URLs (`hxxps://example[.]org`) in notes."
        )
    if handles_untrusted_docs or adversary_tier >= 2:
        items.append(
            "Inspect downloaded PDF/Office/image files inside a `--network=none` "
            "container with `osint-meta`."
        )
    items.extend(
        [
            "Hash raw evidence immediately (`osint-manifest create`) and keep raw files read-only.",
            (
                "Strip outgoing report metadata (`osint-redact` / `exiftool -all=`) "
                "prior to dissemination."
            ),
            (
                "Encrypt sensitive case archives with GnuPG AES-256 and revert "
                "VM snapshots at closure."
            ),
        ]
    )

    prohibited = [
        "Do NOT open unvetted collected links or attachments on your personal host OS.",
        "Do NOT log into personal accounts or reuse personal phone/email recovery factors.",
        (
            "Do NOT bypass authentication, brute-force logins, or probe "
            "unauthorized private endpoints."
        ),
    ]

    return OpsecPlan(
        case_id=case_id.strip(),
        generated_at_utc=datetime.now(timezone.utc).isoformat(),
        adversary_tier=adversary_tier,
        collection_mode=collection_mode,
        handles_untrusted_docs=handles_untrusted_docs,
        recommended_isolation=isolation,
        network_posture=net,
        checklist_items=items,
        prohibited_actions=prohibited,
    )


def format_checklist_markdown(plan: OpsecPlan) -> str:
    """Render an OpsecPlan as a clean Markdown checklist."""
    lines = [
        f"# Pre-Investigation OPSEC Checklist: {plan.case_id}",
        f"- **Generated (UTC)**: `{plan.generated_at_utc}`",
        f"- **Adversary Tier**: `Tier {plan.adversary_tier}`",
        f"- **Collection Mode**: `{plan.collection_mode}`",
        f"- **Untrusted Documents**: `{plan.handles_untrusted_docs}`",
        f"- **Recommended Isolation**: {plan.recommended_isolation}",
        f"- **Network Posture**: {plan.network_posture}",
        "",
        "## Required Controls",
    ]
    for item in plan.checklist_items:
        lines.append(f"- [ ] {item}")
    lines.extend(["", "## Prohibited Actions"])
    for p in plan.prohibited_actions:
        lines.append(f"- **STOP**: {p}")
    return "\n".join(lines) + "\n"


def build_parser() -> argparse.ArgumentParser:
    """Create CLI parser for osint-opsec."""
    parser = argparse.ArgumentParser(
        prog="osint-opsec",
        description="Generate a threat-modeled pre-investigation OPSEC checklist.",
    )
    parser.add_argument("--case-id", required=True, help="Investigation or lab case ID")
    parser.add_argument(
        "--adversary-tier",
        type=int,
        choices=(1, 2, 3),
        default=1,
        help="1=Routine, 2=Alert/Technical, 3=Institutional/High-Risk",
    )
    parser.add_argument(
        "--collection-mode",
        choices=COLLECTION_MODES,
        default="passive-only",
    )
    parser.add_argument("--handles-untrusted-docs", action="store_true")
    parser.add_argument("-o", "--output", type=Path, default=None, help="Optional output file")
    parser.add_argument("--json", action="store_true", help="Emit JSON output")
    parser.add_argument(
        "--log-level",
        default="WARNING",
        choices=("DEBUG", "INFO", "WARNING", "ERROR"),
    )
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    """CLI entry point for osint-opsec."""
    parser = build_parser()
    args = parser.parse_args(list(argv) if argv is not None else None)
    logger = configure_logging(level=args.log_level, json_output=args.json)

    try:
        plan = generate_opsec_checklist(
            case_id=args.case_id,
            adversary_tier=args.adversary_tier,
            collection_mode=args.collection_mode,
            handles_untrusted_docs=args.handles_untrusted_docs,
        )
        rendered = (
            json.dumps(asdict(plan), indent=2) + "\n"
            if args.json
            else format_checklist_markdown(plan)
        )
        if args.output is not None:
            args.output.parent.mkdir(parents=True, exist_ok=True)
            args.output.write_text(rendered, encoding="utf-8")
            print(f"Wrote OPSEC checklist to {args.output}")
        else:
            print(rendered, end="")
        return 0
    except (ValueError, OSError) as exc:
        logger.error("%s", exc)
        return 1


if __name__ == "__main__":
    sys.exit(main())
