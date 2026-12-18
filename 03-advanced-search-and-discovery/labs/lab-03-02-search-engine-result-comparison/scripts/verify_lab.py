"""Automated verification script for LAB-03-02."""

from __future__ import annotations

from pathlib import Path

from osint_atlas.search_comparator import compare_serps

LAB_DIR = Path(__file__).resolve().parent.parent
REPO_ROOT = LAB_DIR.parents[2]
WORK_DIR = REPO_ROOT / "lab-work" / "lab-03-02"


def main() -> int:
    report = compare_serps(
        [
            WORK_DIR / "serp-google.json",
            WORK_DIR / "serp-bing.json",
            WORK_DIR / "serp-brave.json",
        ]
    )
    assert report["total_unique_urls"] == 5
    unique_map = report["unique_to_engine"]
    assert isinstance(unique_map, dict)
    assert "https://nordstern-gmbh.example/filings/2025-de.pdf" in unique_map["brave"]
    assert "https://port-authority.gov.example/berth-schedule.csv" in unique_map["bing"]
    print("[PASS] LAB-03-02 checks succeeded.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
