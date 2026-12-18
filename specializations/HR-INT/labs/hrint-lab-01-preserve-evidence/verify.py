import sys, tempfile
from pathlib import Path
from osint_atlas.evidence_cas import ContentAddressedEvidenceStore
def main() -> int:
    with tempfile.TemporaryDirectory() as td:
        cas = ContentAddressedEvidenceStore(Path(td) / "hr_cas")
        m = cas.ingest_bytes(b"Synthetic aid disruption log EV-HR-01", source_id="SRC-HR", filename="log.txt")
        assert cas.verify_integrity(str(m["sha256"]))["integrity_ok"] is True
    print("HRINT-LAB-01 VERIFIED PASS")
    return 0
if __name__ == "__main__": sys.exit(main())
