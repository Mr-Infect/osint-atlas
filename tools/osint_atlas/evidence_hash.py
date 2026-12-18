"""Evidence cryptographic hashing and integrity verification utility.

Supports SHA-256 (default), SHA-512, and BLAKE2b hashing for local evidence files
and directories without modifying source timestamps or contents.

MIT License - Copyright (c) 2026 OSINT-ATLAS Contributors.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import sys
from collections.abc import Sequence
from dataclasses import asdict, dataclass
from datetime import datetime, timezone
from pathlib import Path

from osint_atlas.logging_utils import configure_logging

SUPPORTED_ALGORITHMS = ("sha256", "sha512", "blake2b")
CHUNK_SIZE = 65536


@dataclass(frozen=True)
class HashRecord:
    """Cryptographic hash record for a single evidence file."""

    path: str
    algorithm: str
    digest: str
    size_bytes: int
    hashed_at_utc: str


def compute_file_hash(file_path: Path, algorithm: str = "sha256") -> HashRecord:
    """Compute a streaming cryptographic digest for a single regular file.

    Raises:
        ValueError: If algorithm is unsupported or path is not a regular file.
        OSError: If the file cannot be read.
    """
    algo = algorithm.lower()
    if algo not in SUPPORTED_ALGORITHMS:
        raise ValueError(
            f"Unsupported algorithm '{algorithm}'. Choose from: {', '.join(SUPPORTED_ALGORITHMS)}"
        )
    if not file_path.exists():
        raise FileNotFoundError(f"Evidence file not found: {file_path}")
    if not file_path.is_file():
        raise ValueError(f"Path is not a regular file: {file_path}")

    hasher = hashlib.new(algo)
    size = 0
    with file_path.open("rb") as handle:
        while chunk := handle.read(CHUNK_SIZE):
            hasher.update(chunk)
            size += len(chunk)

    return HashRecord(
        path=str(file_path),
        algorithm=algo,
        digest=hasher.hexdigest(),
        size_bytes=size,
        hashed_at_utc=datetime.now(timezone.utc).isoformat(),
    )


def hash_target(
    target: Path,
    algorithm: str = "sha256",
    recursive: bool = False,
) -> list[HashRecord]:
    """Hash a single file or directory of files deterministically sorted by path."""
    if not target.exists():
        raise FileNotFoundError(f"Target path does not exist: {target}")
    if target.is_file():
        return [compute_file_hash(target, algorithm=algorithm)]

    pattern = "**/*" if recursive else "*"
    files = sorted(p for p in target.glob(pattern) if p.is_file())
    return [compute_file_hash(p, algorithm=algorithm) for p in files]


def verify_hash_list(manifest_path: Path, base_dir: Path | None = None) -> tuple[bool, list[str]]:
    """Verify files against a JSON hash list or plain `digest  path` file.

    Returns:
        Tuple of (all_passed, list_of_messages).
    """
    if not manifest_path.is_file():
        raise FileNotFoundError(f"Manifest file not found: {manifest_path}")

    root = base_dir if base_dir is not None else manifest_path.parent
    raw = manifest_path.read_text(encoding="utf-8")
    records: list[tuple[str, str, str]] = []

    stripped = raw.lstrip()
    if stripped.startswith("[") or stripped.startswith("{"):
        parsed = json.loads(raw)
        items = parsed if isinstance(parsed, list) else parsed.get("files", [])
        for item in items:
            algo = str(item.get("algorithm", "sha256"))
            digest = str(item["digest"]) if "digest" in item else str(item["sha256"])
            rel_path = str(item["path"])
            records.append((algo, digest, rel_path))
    else:
        for line_no, line in enumerate(raw.splitlines(), start=1):
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            parts = line.split(None, 1)
            if len(parts) != 2:
                raise ValueError(f"Malformed checksum line {line_no}: {line}")
            records.append(("sha256", parts[0], parts[1].lstrip("*")))

    all_ok = True
    messages: list[str] = []
    for algo, expected_digest, rel_path in records:
        candidate = Path(rel_path)
        resolved = candidate if candidate.is_absolute() else (root / candidate)
        if not resolved.is_file():
            all_ok = False
            messages.append(f"MISSING: {rel_path}")
            continue
        actual = compute_file_hash(resolved, algorithm=algo).digest
        if actual == expected_digest.lower():
            messages.append(f"OK: {rel_path}")
        else:
            all_ok = False
            messages.append(
                f"MISMATCH: {rel_path} (expected {expected_digest.lower()}, got {actual})"
            )
    return all_ok, messages


def build_parser() -> argparse.ArgumentParser:
    """Create CLI argument parser."""
    parser = argparse.ArgumentParser(
        prog="osint-hash",
        description="Read-only local cryptographic hashing and verification for OSINT evidence.",
    )
    parser.add_argument("target", type=Path, help="File, directory, or manifest to process")
    parser.add_argument(
        "-a",
        "--algorithm",
        choices=SUPPORTED_ALGORITHMS,
        default="sha256",
        help="Cryptographic digest algorithm (default: sha256)",
    )
    parser.add_argument(
        "-r",
        "--recursive",
        action="store_true",
        help="Recursively hash regular files when target is a directory",
    )
    parser.add_argument(
        "--verify",
        action="store_true",
        help="Treat target as a checksum/JSON manifest and verify all listed files",
    )
    parser.add_argument(
        "--base-dir",
        type=Path,
        default=None,
        help="Base directory for resolving relative paths during --verify",
    )
    parser.add_argument(
        "--json",
        action="store_true",
        help="Emit structured JSON output",
    )
    parser.add_argument(
        "--log-level",
        default="WARNING",
        choices=("DEBUG", "INFO", "WARNING", "ERROR"),
        help="Logging verbosity (default: WARNING)",
    )
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    """CLI entry point for osint-hash."""
    parser = build_parser()
    args = parser.parse_args(list(argv) if argv is not None else None)
    logger = configure_logging(level=args.log_level, json_output=args.json)

    try:
        if args.verify:
            passed, messages = verify_hash_list(args.target, base_dir=args.base_dir)
            if args.json:
                print(json.dumps({"verified": passed, "results": messages}, indent=2))
            else:
                for msg in messages:
                    print(msg)
            return 0 if passed else 2

        records = hash_target(args.target, algorithm=args.algorithm, recursive=args.recursive)
        if args.json:
            print(json.dumps([asdict(r) for r in records], indent=2))
        else:
            for rec in records:
                print(f"{rec.digest}  {rec.path}")
        return 0
    except (FileNotFoundError, ValueError, OSError, json.JSONDecodeError) as exc:
        logger.error("%s", exc)
        return 1


if __name__ == "__main__":
    sys.exit(main())
