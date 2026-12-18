import sys
from osint_atlas.timeline_reconstructor import reconstruct_timeline
def main() -> int:
    tl = reconstruct_timeline([
        {"event_id": "E1", "timestamp": "2026-10-01T10:00:00-05:00", "title": "Endpoint write", "evidence_id": "EV-1"},
        {"event_id": "E2", "timestamp": "2026-10-01T14:30:00Z", "title": "Network DNS beacon", "evidence_id": "EV-2"},
    ])
    assert tl["events"][0]["event_id"] == "E2"
    print("DFIR-LAB-03 VERIFIED PASS")
    return 0
if __name__ == "__main__": sys.exit(main())
