"""Verify LAB-AI-12."""
import sys
from osint_atlas.ai.extraction import StructuredExtractor

def main() -> int:
    text = "On 2026-03-14T10:00:00Z Pelagic Shipping Ltd registered pelagic-freight.example.org via AS64512 on 198.51.100.42."
    res = StructuredExtractor().extract(evidence_id="EV-101", text=text)
    vals = {i["value"] for i in res.indicators}
    assert "pelagic-freight.example.org" in vals and "198.51.100.42" in vals and "AS64512" in vals
    assert res.requires_human_approval is True and len(res.timeline_events) == 1
    assert all(i["source_span"] in text for i in res.indicators)
    print("LAB-AI-12 VERIFIED PASS")
    return 0

if __name__ == "__main__":
    sys.exit(main())
