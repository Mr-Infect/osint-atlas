"""SHA-256 Content-Addressed Storage (CAS) & immutable evidence chain manager (`Local processing`).

Stores read-only byte-identical artifacts sharded by SHA-256, tracks append-only custody
events, verifies bit-level integrity, enforces safe archive extraction & path bounds, and
distinguishes hash verification from factual truthfulness.
MIT License - Copyright (c) 2026 OSINT-ATLAS Contributors.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import sys
import tarfile
from collections.abc import Sequence
from datetime import datetime, timezone
from pathlib import Path

from osint_atlas.logging_utils import configure_logging


def _utc_now() -> str:
    return datetime.now(timezone.utc).isoformat().replace("+00:00", "Z")


def safe_resolve_child(base_dir: Path, rel_path: str) -> Path:
    """Prevent path traversal outside base_dir cleanly."""
    candidate = (base_dir / rel_path).resolve()
    root_res = base_dir.resolve()
    if root_res != candidate and root_res not in candidate.parents:
        raise ValueError(f"Blocked path traversal attempt outside store root: '{rel_path}'")
    return candidate


def safe_extract_tar(tar_path: Path, dest_dir: Path, *, max_files: int = 200) -> list[str]:
    """Safely extract regular files from a tar archive blocking symlinks and `..` paths."""
    dest_dir.mkdir(parents=True, exist_ok=True)
    extracted: list[str] = []
    with tarfile.open(tar_path, "r:*") as tf:
        members = tf.getmembers()
        if len(members) > max_files:
            raise ValueError(f"Tar archive exceeds safe limit of {max_files} entries.")
        for m in members:
            if m.issym() or m.islnk() or not (m.isfile() or m.isdir()):
                raise ValueError(f"Blocked unsafe tar member type: '{m.name}'")
            if Path(m.name).is_absolute() or ".." in Path(m.name).parts:
                raise ValueError(f"Blocked path traversal member inside archive: '{m.name}'")
            target = safe_resolve_child(dest_dir, m.name)
            if m.isdir():
                target.mkdir(parents=True, exist_ok=True)
            else:
                target.parent.mkdir(parents=True, exist_ok=True)
                fobj = tf.extractfile(m)
                if fobj is not None:
                    target.write_bytes(fobj.read())
                    extracted.append(str(target))
    return extracted


class ContentAddressedEvidenceStore:
    """Immutable SHA-256 evidence repository with custody event logging."""

    def __init__(self, store_root: Path) -> None:
        self.root = store_root.resolve()
        self.objects_dir = self.root / "objects"
        self.meta_dir = self.root / "metadata"
        self.custody_log = self.root / "chain_of_custody.jsonl"
        self.objects_dir.mkdir(parents=True, exist_ok=True)
        self.meta_dir.mkdir(parents=True, exist_ok=True)

    def _blob_path(self, sha256: str) -> Path:
        return self.objects_dir / sha256[:2] / sha256[2:4] / sha256

    def ingest_bytes(
        self,
        raw_bytes: bytes,
        *,
        source_id: str,
        filename: str,
        actor: str = "analyst",
        classification: str = "TLP:GREEN",
    ) -> dict[str, object]:
        """Store immutable bytes by SHA-256, deduplicate identical blobs, log custody event."""
        sha = hashlib.sha256(raw_bytes).hexdigest()
        blob = self._blob_path(sha)
        deduplicated = blob.is_file()
        if not deduplicated:
            blob.parent.mkdir(parents=True, exist_ok=True)
            blob.write_bytes(raw_bytes)
            blob.chmod(0o444)

        now = _utc_now()
        meta_path = self.meta_dir / f"{sha}.json"
        if not meta_path.is_file():
            meta_doc = {
                "sha256": sha,
                "byte_size": len(raw_bytes),
                "source_id": source_id,
                "original_filename": Path(filename).name,
                "first_acquired_utc": now,
                "classification": classification,
                "integrity_disclaimer": (
                    "SHA-256 verifies bit stability after ingestion, NOT underlying factual truth."
                ),
            }
            meta_path.write_text(json.dumps(meta_doc, indent=2) + "\n", encoding="utf-8")

        event = {
            "timestamp_utc": now,
            "action": "INGEST_DUPLICATE" if deduplicated else "INGEST_NEW",
            "sha256": sha,
            "actor": actor,
            "source_id": source_id,
        }
        with self.custody_log.open("a", encoding="utf-8") as fh:
            fh.write(json.dumps(event) + "\n")
        return {
            "sha256": sha,
            "byte_size": len(raw_bytes),
            "deduplicated": deduplicated,
            "blob_path": str(blob),
        }

    def verify_integrity(self, sha256: str) -> dict[str, object]:
        """Re-hash stored CAS blob and compare against recorded SHA-256 key."""
        blob = self._blob_path(sha256)
        if not blob.is_file():
            raise FileNotFoundError(f"Evidence blob '{sha256}' not present in CAS.")
        actual = hashlib.sha256(blob.read_bytes()).hexdigest()
        ok = actual == sha256
        event = {
            "timestamp_utc": _utc_now(),
            "action": "VERIFY_OK" if ok else "VERIFY_CORRUPTED",
            "sha256": sha256,
        }
        with self.custody_log.open("a", encoding="utf-8") as fh:
            fh.write(json.dumps(event) + "\n")
        return {"sha256": sha256, "actual_sha256": actual, "integrity_ok": ok}


def build_parser() -> argparse.ArgumentParser:
    """Create CLI parser for osint-cas."""
    p = argparse.ArgumentParser(
        prog="osint-cas",
        description="Immutable SHA-256 Content-Addressed Evidence Store with custody ledger.",
    )
    p.add_argument("--store", default="lab-work/evidence-cas", help="CAS directory root")
    sub = p.add_subparsers(dest="cmd", required=True)
    ing = sub.add_parser("ingest", help="Ingest a local file into immutable SHA-256 CAS")
    ing.add_argument("file", help="Path to local evidence artifact")
    ing.add_argument("--source-id", default="local_file")
    ver = sub.add_parser("verify", help="Verify bit integrity of a stored SHA-256 blob")
    ver.add_argument("sha256", help="64-hex SHA-256 object identifier")
    return p


def main(argv: Sequence[str] | None = None) -> int:
    """CLI entry point for osint-cas."""
    parser = build_parser()
    args = parser.parse_args(list(argv) if argv is not None else None)
    logger = configure_logging(level="WARNING", json_output=False)
    try:
        cas = ContentAddressedEvidenceStore(Path(args.store))
        if args.cmd == "ingest":
            src = Path(args.file)
            res = cas.ingest_bytes(src.read_bytes(), source_id=args.source_id, filename=src.name)
        else:
            res = cas.verify_integrity(str(args.sha256))
        print(json.dumps(res, indent=2))
        return 0
    except (OSError, ValueError) as exc:
        logger.error("CAS command failed: %s", exc)
        return 1


if __name__ == "__main__":
    sys.exit(main())
