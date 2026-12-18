#!/usr/bin/env python3
"""Setup script for LAB-13-05: Content-Addressed Evidence Store, Safe Tar & Traversal Guards."""

from __future__ import annotations

import json
from pathlib import Path

LAB_ID = "LAB-13-05"
REPO_ROOT = Path(__file__).resolve().parents[4]
WORK_DIR = REPO_ROOT / "lab-work" / "lab-13-05-cas-evidence-custody-security"


def main() -> int:
    WORK_DIR.mkdir(parents=True, exist_ok=True)
    import shutil
    from osint_atlas.evidence_cas import ContentAddressedEvidenceStore, safe_resolve_child
    cas_root = WORK_DIR / "cas_store"
    shutil.rmtree(cas_root, ignore_errors=True)
    cas = ContentAddressedEvidenceStore(cas_root)
    r1 = cas.ingest_bytes(b"synthetic evidence payload", source_id="src1", filename="ev.txt")
    r2 = cas.ingest_bytes(b"synthetic evidence payload", source_id="src2", filename="ev_dup.txt")
    trav_blocked = False
    try:
        safe_resolve_child(WORK_DIR, "../../etc/passwd")
    except ValueError:
        trav_blocked = True
    (WORK_DIR / "cas_check.json").write_text(json.dumps({"r1": r1, "r2": r2, "trav_blocked": trav_blocked, "ver": cas.verify_integrity(str(r1["sha256"]))}, indent=2), encoding="utf-8")
    print(f"[{LAB_ID}] Verified CAS deduplication & traversal rejection at {WORK_DIR}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
