import sys, tempfile
from pathlib import Path
from osint_atlas.evidence_cas import ContentAddressedEvidenceStore
def main() -> int:
    with tempfile.TemporaryDirectory() as td:
        cas = ContentAddressedEvidenceStore(Path(td) / "cas")
        meta = cas.ingest_bytes(b"%PDF-1.7 synthetic dfir artifact", source_id="SRC-DFIR", filename="sample.pdf")
        v = cas.verify_integrity(str(meta["sha256"]))
        assert v["integrity_ok"] is True
    print("DFIR-LAB-01 VERIFIED PASS")
    return 0
if __name__ == "__main__": sys.exit(main())
