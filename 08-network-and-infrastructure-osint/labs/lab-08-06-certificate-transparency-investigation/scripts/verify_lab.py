"""Automated verifier for LAB-08-06."""
from __future__ import annotations
import json
from pathlib import Path
from osint_atlas.ct_analyzer import analyze_ct_entries, ct_merkle_leaf_hash, ct_merkle_root

LAB_DIR = Path(__file__).resolve().parent.parent
REPO_ROOT = LAB_DIR.parents[2]
WORK_DIR = REPO_ROOT / "lab-work" / "lab-08-06"

def main() -> int:
    entries = json.loads((WORK_DIR / "ct_logs.json").read_text(encoding="utf-8"))["entries"]
    res = analyze_ct_entries(entries, san_warn_threshold=5)
    assert res["raw_entries"] == 3
    assert res["deduplicated_certificates"] == 2
    assert "staging-api.org.example" in res["discovered_hostnames"]  # type: ignore[operator]
    assert len(res["multi_tenant_warnings"]) == 1  # type: ignore[arg-type]

    h1 = ct_merkle_leaf_hash(b"leaf-a")
    root_a = ct_merkle_root([b"leaf-a", b"leaf-b"])
    root_b = ct_merkle_root([b"leaf-a", b"leaf-tampered"])
    assert len(h1) == 64 and root_a != root_b
    print("[PASS] LAB-08-06 checks succeeded.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
