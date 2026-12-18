import sys
from osint_atlas.timeline_reconstructor import reconstruct_timeline
def main() -> int:
    tl = reconstruct_timeline([
        {"event_id": "R1", "timestamp": "2026-08-10T08:00:00Z", "title": "Weather flood alert", "evidence_id": "EV-W1"},
        {"event_id": "R2", "timestamp": "2026-08-10T11:15:00Z", "title": "Public bridge closure", "evidence_id": "EV-B1"},
    ])
    assert tl["events"][0]["event_id"] == "R1"
    print("HRINT-LAB-02 VERIFIED PASS")
    return 0
if __name__ == "__main__": sys.exit(main())
