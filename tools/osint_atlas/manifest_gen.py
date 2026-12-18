"""Evidence manifest generator and verifier for reproducible OSINT investigations.

Produces deterministic JSON chain-of-custody manifests containing SHA-256 digests,
byte sizes, relative paths, collector attribution, and case identifiers.

MIT License - Copyright (c) 2026 OSINT-ATLAS Contributors.
"""

from __future__ import annotations

import argparse
import json
import sys
from collections.abc import Sequence
from datetime import datetime, timezone
from pathlib import Path

from osint_atlas.evidence_hash import compute_file_hash, verify_hash_list
from osint_atlas.logging_utils import configure_logging


def generate_manifest(
    evidence_dir: Path,
    case_id: str,
    collector: str = "osint-atlas-analyst",
    exclude_names: set[str] | None = None,
) -> dict[str, object]:
    """Build a deterministic SHA-256 evidence manifest dictionary for a directory."""
    if not evidence_dir.is_dir():
        raise NotADirectoryError(f"Evidence directory does not exist: {evidence_dir}")
    if not case_id.strip():
        raise ValueError("case_id must be a non-empty string")

    excluded = exclude_names or {"manifest.json", "SHA256SUMS"}
    files = sorted(p for p in evidence_dir.rglob("*") if p.is_file() and p.name not in excluded)

    entries: list[dict[str, object]] = []
    for file_path in files:
        rec = compute_file_hash(file_path, algorithm="sha256")
        rel = file_path.relative_to(evidence_dir).as_posix()
        entries.append(
            {
                "path": rel,
                "algorithm": "sha256",
                "digest": rec.digest,
                "size_bytes": rec.size_bytes,
                "hashed_at_utc": rec.hashed_at_utc,
            }
        )

    return {
        "schema_version": "1.0",
        "case_id": case_id.strip(),
        "collector": collector.strip() or "osint-atlas-analyst",
        "generated_at_utc": datetime.now(timezone.utc).isoformat(),
        "evidence_root": evidence_dir.name,
        "file_count": len(entries),
        "files": entries,
    }


def write_manifest(manifest: dict[str, object], output_path: Path) -> None:
    """Persist manifest JSON with stable formatting."""
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")


def build_parser() -> argparse.ArgumentParser:
    """Create CLI argument parser for osint-manifest."""
    parser = argparse.ArgumentParser(
        prog="osint-manifest",
        description="Generate or verify an OSINT evidence SHA-256 chain-of-custody manifest.",
    )
    sub = parser.add_subparsers(dest="command", required=True)

    create_p = sub.add_parser("create", help="Create a manifest for an evidence directory")
    create_p.add_argument("evidence_dir", type=Path, help="Directory holding collected evidence")
    create_p.add_argument("--case-id", required=True, help="Investigation or lab case identifier")
    create_p.add_argument(
        "--collector",
        default="osint-atlas-analyst",
        help="Collector handle or pseudonym",
    )
    create_p.add_argument(
        "-o",
        "--output",
        type=Path,
        default=None,
        help="Output JSON path (defaults to <evidence_dir>/manifest.json)",
    )

    verify_p = sub.add_parser("verify", help="Verify an existing manifest.json")
    verify_p.add_argument("manifest_path", type=Path, help="Path to manifest.json")
    verify_p.add_argument(
        "--base-dir",
        type=Path,
        default=None,
        help="Base directory containing evidence files (defaults to manifest parent)",
    )

    parser.add_argument(
        "--log-level",
        default="WARNING",
        choices=("DEBUG", "INFO", "WARNING", "ERROR"),
        help="Logging verbosity",
    )
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    """CLI entry point for osint-manifest."""
    parser = build_parser()
    args = parser.parse_args(list(argv) if argv is not None else None)
    logger = configure_logging(level=args.log_level)

    try:
        if args.command == "create":
            manifest = generate_manifest(
                evidence_dir=args.evidence_dir,
                case_id=args.case_id,
                collector=args.collector,
            )
            out_path = args.output or (args.evidence_dir / "manifest.json")
            write_manifest(manifest, out_path)
            print(f"Wrote manifest ({manifest['file_count']} files) to {out_path}")
            return 0

        passed, messages = verify_hash_list(args.manifest_path, base_dir=args.base_dir)
        for msg in messages:
            print(msg)
        return 0 if passed else 2
    except (
        FileNotFoundError,
        NotADirectoryError,
        ValueError,
        OSError,
        json.JSONDecodeError,
    ) as exc:
        logger.error("%s", exc)
        return 1


if __name__ == "__main__":
    sys.exit(main())
